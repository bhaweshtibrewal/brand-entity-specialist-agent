#!/usr/bin/env python3
"""Check that every place a brand describes itself agrees with one frozen fact sheet.

Python standard library only. Read-only: it reads local files and, with --fetch, public URLs.

Examples:
    python3 entity_consistency.py facts.json page.html about.html llms.txt profile-notes.txt
    python3 entity_consistency.py facts.json --fetch https://www.example.com/ https://www.example.com/about

What it checks in each source:
    name        the exact brand spelling appears; near misses (other casing, split or joined words) are flagged
    legal       the legal name appears in one form only (for example "Ltd" in one place and "Limited" in another)
    summary     the frozen one-line summary appears word for word on pages that should carry it
    jsonld      each Organization node keeps the frozen name, url plus logo; sameAs holds only known profiles
    founded     a founding year that differs from the fact sheet
    misspelled  any spelling listed in common_misspellings (MISMATCH) or any former_names still in use (WARN)
Exit code 1 when any MISMATCH is found.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

LEGAL_FORMS = [("ltd", "limited"), ("inc", "incorporated"), ("llc", "limited liability company"),
               ("pvt", "private"), ("co", "company"), ("corp", "corporation")]


def load_source(ref: str, fetch: bool) -> str:
    if fetch and ref.startswith(("http://", "https://")):
        req = urllib.request.Request(ref, headers={"User-Agent": "entity-consistency/0.1"})
        with urllib.request.urlopen(req, timeout=15) as res:
            return res.read(2_000_000).decode("utf-8", "replace")
    return Path(ref).read_text(encoding="utf-8", errors="replace")


def squash(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def visible_text(text: str) -> str:
    """Drop scripts, tags, URLs and domain names so only readable words are compared."""
    text = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"https?://\S+", " ", text)
    return re.sub(r"\b[\w-]+(\.[\w-]+)*\.[a-z]{2,}\b", " ", text)


def name_findings(text: str, name: str) -> list[tuple]:
    out = []
    words = visible_text(text)
    exact = len(re.findall(r"(?<![\w])" + re.escape(name) + r"(?![\w])", words))
    tokens = re.findall(r"[A-Za-z0-9][A-Za-z0-9.-]*[A-Za-z0-9]|[A-Za-z0-9]", words)
    size = max(1, len(name.split()))
    near = set()
    for n in {size, size + 1, max(1, size - 1)}:
        for i in range(len(tokens) - n + 1):
            cand = " ".join(tokens[i:i + n])
            if squash(cand) == squash(name) and cand != name:
                near.add(cand)
    if exact == 0 and not near:
        out.append(("WARN", "name", f"exact name {name!r} not found"))
    for variant in sorted(near):
        if variant == name.lower():
            # Could be the ordinary word (for example a common-word brand used in a sentence). A person decides.
            out.append(("WARN", "name", f"lowercase {variant!r} found; fine if it is the ordinary word"))
        else:
            out.append(("MISMATCH", "name", f"variant spelling {variant!r} (frozen: {name!r})"))
    return out


def legal_findings(text: str, legal: str) -> list[tuple]:
    if not legal:
        return []
    out = []
    base = re.sub(r"[.,]", "", legal.lower())
    for short, long in LEGAL_FORMS:
        uses_short = re.search(r"\b" + short + r"\b", base)
        uses_long = long in base
        other = long if uses_short else (short if uses_long else None)
        if other is None:
            continue
        stem = re.sub(r"\b(" + short + "|" + long + r")\b\.?", "", base).strip()
        if stem and re.search(re.escape(stem) + r"[\s,]+" + re.escape(other) + r"\b", text.lower()):
            out.append(("MISMATCH", "legal", f"legal form {other!r} used; frozen legal name is {legal!r}"))
    return out


def jsonld_nodes(text: str) -> list[dict]:
    nodes = []
    for block in re.findall(r"<script[^>]+application/ld\+json[^>]*>(.*?)</script>", text, re.S | re.I):
        try:
            data = json.loads(block)
        except ValueError:
            nodes.append({"__error__": True})
            continue
        stack = [data]
        while stack:
            cur = stack.pop()
            if isinstance(cur, dict):
                nodes.append(cur)
                stack.extend(cur.values())
            elif isinstance(cur, list):
                stack.extend(cur)
    return nodes


def jsonld_findings(text: str, facts: dict) -> list[tuple]:
    out = []
    profiles = {p.rstrip("/").lower() for p in facts.get("profiles", [])}
    for node in jsonld_nodes(text):
        if node.get("__error__"):
            out.append(("MISMATCH", "jsonld", "a JSON-LD block does not parse"))
            continue
        types = node.get("@type")
        types = types if isinstance(types, list) else [types]
        if not any(t in ("Organization", "Corporation", "LocalBusiness", "OnlineBusiness") for t in types):
            continue
        if node.get("name") and node["name"] != facts["name"]:
            out.append(("MISMATCH", "jsonld", f"Organization name {node['name']!r} differs from {facts['name']!r}"))
        if node.get("url") and facts.get("url") and node["url"].rstrip("/") != facts["url"].rstrip("/"):
            out.append(("MISMATCH", "jsonld", f"Organization url {node['url']!r} differs from {facts['url']!r}"))
        logo = node.get("logo")
        logo = logo.get("url") if isinstance(logo, dict) else logo
        if logo and facts.get("logo") and logo != facts["logo"]:
            out.append(("WARN", "jsonld", f"logo {logo!r} differs from the frozen logo"))
        same = node.get("sameAs", [])
        for link in ([same] if isinstance(same, str) else same):
            if link.rstrip("/").lower() not in profiles:
                out.append(("MISMATCH", "jsonld", f"sameAs {link!r} is not in the fact sheet's profiles"))
    return out


def founded_findings(text: str, founded: str) -> list[tuple]:
    if not founded:
        return []
    year = founded[:4]
    out = []
    for m in re.finditer(r"(?i)(founded|established|since|started)\D{0,12}((?:19|20)\d\d)", text):
        if m.group(2) != year:
            out.append(("MISMATCH", "founded", f"{m.group(0)!r} but the fact sheet says {year}"))
    return out


def misspelling_findings(text: str, facts: dict) -> list[tuple]:
    """Known misspellings are mismatches. Former names are warnings: fine on a history page, not in a bio."""
    out = []
    words = visible_text(text)
    for wrong in facts.get("common_misspellings", []):
        if wrong and re.search(r"(?<![\w])" + re.escape(wrong) + r"(?![\w])", words):
            out.append(("MISMATCH", "misspelled", f"known misspelling {wrong!r} (frozen: {facts['name']!r})"))
    for old in facts.get("former_names", []):
        if old and re.search(r"(?<![\w])" + re.escape(old) + r"(?![\w])", words):
            out.append(("WARN", "former", f"former name {old!r} still used; fine only where the history is explained"))
    return out


def check(text: str, facts: dict, wants_summary: bool) -> list[tuple]:
    out = name_findings(text, facts["name"])
    out += legal_findings(text, facts.get("legal_name", ""))
    out += jsonld_findings(text, facts)
    out += founded_findings(text, facts.get("founded", ""))
    out += misspelling_findings(text, facts)
    summary = facts.get("summary", "")
    if wants_summary and summary and " ".join(summary.split()) not in " ".join(text.split()):
        out.append(("WARN", "summary", "the frozen one-line summary is not used word for word"))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("facts", help="the frozen fact sheet (JSON)")
    ap.add_argument("sources", nargs="+", help="files or, with --fetch, URLs")
    ap.add_argument("--fetch", action="store_true", help="allow http(s) sources to be fetched (read-only)")
    ap.add_argument("--no-summary", action="store_true", help="do not require the one-line summary in each source")
    a = ap.parse_args(argv)
    facts = json.loads(Path(a.facts).read_text(encoding="utf-8"))
    if not facts.get("name"):
        print("the fact sheet needs at least a name", file=sys.stderr)
        return 2
    mismatches = 0
    for ref in a.sources:
        try:
            text = load_source(ref, a.fetch)
        except Exception as err:
            print(f"ERROR     {ref}: {type(err).__name__}: {err}")
            mismatches += 1
            continue
        found = check(text, facts, not a.no_summary)
        print(f"== {ref}: " + ("consistent" if not found else f"{len(found)} findings"))
        for level, area, msg in found:
            print(f"{level:9} {area:8} {msg}")
            mismatches += level == "MISMATCH"
    print(f"{mismatches} mismatches")
    return 1 if mismatches else 0


if __name__ == "__main__":
    raise SystemExit(main())
