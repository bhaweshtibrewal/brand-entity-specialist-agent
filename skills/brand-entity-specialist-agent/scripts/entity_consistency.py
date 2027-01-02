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
Text a reader meets outside the page body counts too: title, meta description, social title and image alt text.
A source without readable text is an ERROR, because nothing in it could be compared. So is a page that sends you on to
another host: give that address yourself if it is yours.
Exit code 0 no mismatch, 1 a MISMATCH or an ERROR, 2 when no source at all could be checked.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

LEGAL_FORMS = [("ltd", "limited"), ("inc", "incorporated"), ("llc", "limited liability company"),
               ("pvt", "private"), ("co", "company"), ("corp", "corporation")]


SAID = r"(?:og:|twitter:)?(?:title|description|site_name|site|image:alt|application-name|author)"
META = re.compile(rf"(?is)\b(?:name|property)\s*=\s*(?:[\"']{SAID}[\"']|{SAID}(?=[\s/>]))")  # a built page often has no quotes
ATTR = re.compile(r"(?is)\b(?:alt|aria-label)\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s\"'>]+))")
CONTENT = re.compile(r"(?is)\bcontent\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s\"'>]+))")
MAX = 2_000_000  # bytes of a fetched page
STRICT = {"inc", "incorporated", "ltd", "llc", "pvt", "corp", "corporation"}  # "company" and "limited" are ordinary words too


def decode(raw) -> str:
    """UTF-8 with or without a byte order mark, UTF-16 with one or the older Windows letters."""
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", errors="replace")
    if raw[:4] in (b"PK\x03\x04", b"%PDF") or b"\0" in raw:
        raise ValueError("not a text file. Save its text as .txt or .html and check that")
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252", errors="replace")


def read_text(path) -> str:
    return decode(Path(path).read_bytes())


def as_list(value) -> list:
    """One text where a list belongs counts as a list of one, never as a list of letters."""
    return [value] if isinstance(value, str) else [v for v in value or [] if isinstance(v, str)]


def fold(text: str) -> str:
    return " ".join(text.split())


def solid(text: str) -> str:
    """Without any space: a bold word leaves a space before the comma after it."""
    return "".join(text.split())


class SameHost(urllib.request.HTTPRedirectHandler):
    """Follow a redirect only on the host the user typed, with or without www."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        old, new = urlsplit(req.full_url), urlsplit(newurl)
        same = (old.hostname or "").removeprefix("www.") == (new.hostname or "").removeprefix("www.")
        if new.scheme not in ("http", "https") or not same or new.port not in (None, 80, 443, old.port):
            raise urllib.error.URLError(f"the page sends you on to {newurl[:200]!r}. Give that address yourself if it is yours")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def load_source(ref: str, fetch: bool) -> str:
    if fetch and ref.startswith(("http://", "https://")):
        req = urllib.request.Request(ref, headers={"User-Agent": "entity-consistency/0.1"})
        with urllib.request.build_opener(SameHost).open(req, timeout=15) as res:
            raw = res.read(MAX + 1)
        if len(raw) > MAX:
            raise ValueError(f"the page is over {MAX:,} bytes, so it was not read. Save the part you need as a file")
        return decode(raw)
    return read_text(ref)


def squash(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def without_blocks(text, names):
    """The page without comments and without these elements. It is read once from start to end, so a page full of
    openings that never end costs no extra time. One without an end stays in."""
    out, at, endless = [], 0, set()
    for m in re.finditer(rf"(?i)<({names})\b|<!--", text):
        kind = (m.group(1) or "").lower()
        if m.start() < at or kind in endless:
            continue
        end = re.compile(rf"(?i)</{kind}\s*>" if kind else "-->").search(text, m.end())
        if end:
            out += [text[at:m.start()], " "]
            at = end.end()
        else:
            endless.add(kind)
    return "".join(out) + text[at:]


def replace_tags(pattern, new, text):
    """re.sub for tags. Nothing after the last > can be a tag, so that part is not searched."""
    end = text.rfind(">") + 1
    return re.sub(pattern, new, text[:end]) + text[end:]


def visible_text(text: str, keep=()) -> str:
    """Drop scripts, tags, URLs and domain names so only readable words are compared. A domain in `keep` is a name and stays."""
    text = without_blocks(text, "script|style")
    metas = re.findall(r"(?i)<meta\b[^>]*>", text[:text.rfind(">") + 1])
    said = [m for tag in metas if META.search(tag) for m in CONTENT.findall(tag)] + ATTR.findall(text)
    text = replace_tags(r"<[^>]+>", " ", text) + "".join(f"\n{a or b or c}\n" for a, b, c in said)
    text = html.unescape(text)
    text = re.sub(r"https?://\S+", " ", text)
    return re.sub(r"(?<![\w-])[\w-]{1,63}(?:\.[\w-]{1,63}){0,5}\.[a-z]{2,63}\b", lambda m: m.group(0) if m.group(0) in keep else " ", text)


def name_findings(text: str, name: str) -> list[tuple]:
    out = []
    words = visible_text(text, name.split())
    exact = len(re.findall(r"(?<![\w])" + re.escape(fold(name)) + r"(?![\w])", fold(words)))
    word = r"[A-Za-z0-9][A-Za-z0-9.-]*[A-Za-z0-9]|[A-Za-z0-9]"
    tokens = re.findall(word, words)
    bare, seen_bare = " ".join(re.findall(word, name)), 0  # "Ex & Co" is read as "Ex Co"
    size = max(1, len(name.split()))
    near = set()
    for n in {size, size + 1, max(1, size - 1)}:
        for i in range(len(tokens) - n + 1):
            cand = " ".join(tokens[i:i + n])
            if squash(cand) == squash(name) and cand != name:
                seen_bare += cand == bare
                if cand != bare or seen_bare > exact:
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
    canon = {long: short for short, long in LEGAL_FORMS} | {short: short for short, _ in LEGAL_FORMS}
    forms = "|".join(sorted(map(re.escape, canon), key=len, reverse=True))

    def tokens(part):
        return re.findall(rf"\b(?:{forms})\b", part)

    base = fold(re.sub(r"[.,]", " ", legal.lower()))
    tail = re.search(rf"(?:\s(?:{forms}))+$", base)
    if not tail or not base[:tail.start()].strip():
        return []
    frozen, stem, seen, out = tokens(tail.group(0)), base[:tail.start()].strip(), set(), []
    page = fold(re.sub(r"[.,]", " ", html.unescape(replace_tags(r"<[^>]+>", " ", text) + " " + text).lower()))
    for m in re.finditer(rf"(?<!\w){re.escape(stem)}((?:\s(?:{forms})\b)+)", page):
        full = tokens(m.group(1))
        used = full[:len(frozen)]
        same = [canon[t] for t in used] == [canon[t] for t in frozen]
        if not same and STRICT.intersection(full):  # Inc where the sheet says Ltd
            used = full
        if used != frozen and (same or STRICT.intersection(full)) and tuple(used) not in seen:
            seen.add(tuple(used))
            out.append(("MISMATCH", "legal", f"legal form {' '.join(used)!r} used; frozen legal name is {legal!r}"))
    return out


def jsonld_blocks(text: str) -> list[str]:
    out, at = [], 0
    for m in re.finditer(r"(?i)<script\b", text):
        if m.start() < at:
            continue
        start = text.find(">", m.end()) + 1
        end = re.compile(r"(?i)</script\s*>").search(text, start) if start else None
        if not end:
            break
        if "application/ld+json" in text[m.end():start].lower():
            out.append(text[start:end.start()])
        at = end.end()
    return out


def jsonld_nodes(text: str) -> list[dict]:
    nodes = []
    for block in jsonld_blocks(text):
        try:
            data = json.loads(block)
        except (ValueError, RecursionError):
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
    profiles = {p.rstrip("/").lower() for p in as_list(facts.get("profiles"))}
    for node in jsonld_nodes(text):
        if node.get("__error__"):
            out.append(("MISMATCH", "jsonld", "a JSON-LD block does not parse"))
            continue
        types = node.get("@type")
        types = types if isinstance(types, list) else [types]
        if not any(isinstance(t, str) and t.endswith(("Organization", "Corporation", "Business")) for t in types):
            continue
        node = {k: v for k, v in node.items() if v is not None}
        for key in ("name", "url"):
            if key in node and not isinstance(node[key], str):
                out.append(("MISMATCH", "jsonld", f"Organization {key} is not one text: {str(node.pop(key))[:60]}"))
        founded = founded_year(node.get("foundingDate"))
        fixed = founded_year(facts.get("founded"))
        if founded and fixed and founded != fixed:
            out.append(("MISMATCH", "founded", f"foundingDate {node['foundingDate']!r} but the fact sheet says {fixed}"))
        if node.get("name") and node["name"] != facts["name"]:
            out.append(("MISMATCH", "jsonld", f"Organization name {node['name']!r} differs from {facts['name']!r}"))
        if node.get("url") and facts.get("url") and node["url"].rstrip("/") != facts["url"].rstrip("/"):
            out.append(("MISMATCH", "jsonld", f"Organization url {node['url']!r} differs from {facts['url']!r}"))
        logo = node.get("logo")
        logo = logo.get("url") if isinstance(logo, dict) else logo
        if logo and facts.get("logo") and logo != facts["logo"]:
            out.append(("WARN", "jsonld", f"logo {logo!r} differs from the frozen logo"))
        for link in as_list(node.get("sameAs")):
            if link.rstrip("/").lower() not in profiles:
                out.append(("MISMATCH", "jsonld", f"sameAs {link!r} is not in the fact sheet's profiles"))
    return out


def founded_year(founded) -> str:
    """The year in 2021, "2021", "2021-01-15" or "January 2021"."""
    m = re.search(r"(?<!\d)(?:1[6-9]|20)\d\d(?!\d)", str(founded or ""))
    return m.group(0) if m else ""


def founded_findings(text: str, founded) -> list[tuple]:
    year = founded_year(founded)
    if not year:
        return []
    out = []
    text = "\n".join([visible_text(text), *jsonld_blocks(text)])  # a year in code or in a comment says nothing about the brand
    century = "1[6-9]|20" if year < "1900" else "19|20"  # "started with 1800 users" is no year
    for m in re.finditer(rf"(?i)(founded|established|since|started)(?:\D|\d{{1,2}}(?=\D)){{0,20}}?((?:{century})\d\d)(?!\d)", text):
        if m.group(2) != year:
            out.append(("MISMATCH", "founded", f"{m.group(0)!r} but the fact sheet says {year}"))
    return out


def misspelling_findings(text: str, facts: dict) -> list[tuple]:
    """Known misspellings are mismatches. Former names are warnings: fine on a history page, not in a bio."""
    out = []
    names = {w for n in as_list(facts.get("common_misspellings")) + as_list(facts.get("former_names")) for w in n.split()}
    words = fold(visible_text(text, names | {w.lower() for w in names}))
    for wrong in map(fold, as_list(facts.get("common_misspellings"))):
        case = 0 if wrong.lower() == facts["name"].lower() else re.I  # a wrong case of the right name needs its exact case
        if wrong and re.search(r"(?<![\w])" + re.escape(wrong) + r"(?![\w])", words, case):
            out.append(("MISMATCH", "misspelled", f"known misspelling {wrong!r} (frozen: {facts['name']!r})"))
    for old in map(fold, as_list(facts.get("former_names"))):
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
    if wants_summary and summary and not any(solid(summary) in solid(t) for t in (text, html.unescape(text), visible_text(text, {w.strip('.,;:!?()') for w in summary.split()}))):
        out.append(("WARN", "summary", "the frozen one-line summary is not used word for word"))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("facts", help="the frozen fact sheet (JSON)")
    ap.add_argument("sources", nargs="+", help="files or, with --fetch, URLs")
    ap.add_argument("--fetch", action="store_true", help="allow http(s) sources to be fetched (read-only)")
    ap.add_argument("--no-summary", action="store_true", help="do not require the one-line summary in each source")
    a = ap.parse_args(argv)
    try:
        facts = json.loads(read_text(a.facts))
    except (OSError, ValueError) as err:
        print(f"nothing was checked: the fact sheet cannot be read: {err}", file=sys.stderr)
        return 2
    if not isinstance(facts, dict) or not isinstance(facts.get("name"), str) or not facts["name"].strip():
        print("the fact sheet needs at least a name", file=sys.stderr)
        return 2
    if facts.get("founded") and not founded_year(facts["founded"]):
        print(f"nothing was checked: founded {facts['founded']!r} holds no year", file=sys.stderr)
        return 2
    mismatches = checked = 0
    for ref in a.sources:
        try:
            text = load_source(ref, a.fetch)
        except Exception as err:
            print(f"ERROR     {ref}: {type(err).__name__}: {err}")
            mismatches += 1
            continue
        if not visible_text(text).strip():
            print(f"ERROR     {ref}: no readable text, so nothing was compared (a page built by JavaScript has none in its file)")
            mismatches += 1
            continue
        checked += 1
        found = check(text, facts, not a.no_summary)
        print(f"== {ref}: " + ("consistent" if not found else f"{len(found)} findings"))
        for level, area, msg in found:
            print(f"{level:9} {area:8} {msg}")
            mismatches += level == "MISMATCH"
    if not checked:
        print("nothing was checked: no source could be read")
        return 2
    print(f"{mismatches} mismatches")
    return 1 if mismatches else 0


if __name__ == "__main__":
    raise SystemExit(main())
