import json
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills" / "brand-entity-specialist-agent"
sys.path.insert(0, str(ROOT / "scripts"))
import entity_consistency as ec  # noqa: E402

FACTS = json.loads((ROOT / "assets" / "facts.example.json").read_text())


def test_variant_spelling_is_a_mismatch():
    found = ec.name_findings("Welcome to EXAMPLE and Ex-ample docs. Example is here.", "Example")
    variants = [m for lvl, _, m in found if lvl == "MISMATCH"]
    assert any("'EXAMPLE'" in m for m in variants) and any("Ex-ample" in m for m in variants)


def test_lowercase_ordinary_word_is_only_a_warning():
    found = ec.name_findings("Use it, for example in docs. Example works.", "Example")
    assert found and all(lvl == "WARN" for lvl, _, _ in found)


def test_legal_form_drift():
    found = ec.legal_findings("Copyright Example Labs Limited", "Example Labs Ltd")
    assert found and found[0][0] == "MISMATCH"
    assert ec.legal_findings("Copyright Example Labs Ltd", "Example Labs Ltd") == []


def test_jsonld_checks_name_and_sameas():
    html = ('<script type="application/ld+json">{"@graph":[{"@type":"Organization","name":"Example Inc",'
            '"url":"https://www.example.com/","sameAs":["https://github.com/example","https://unknown.example/x"]}]}</script>')
    msgs = [m for _, _, m in ec.jsonld_findings(html, FACTS)]
    assert any("Example Inc" in m for m in msgs)
    assert any("unknown.example" in m for m in msgs)
    assert not any("github.com/example'" in m and "not in" in m for m in msgs)


def test_bad_jsonld_block():
    assert ec.jsonld_findings('<script type="application/ld+json">{oops</script>', FACTS)[0][0] == "MISMATCH"


def test_founded_year_drift():
    assert ec.founded_findings("Founded in 2023 by Sam.", "2025-01-15")
    assert ec.founded_findings("Founded in 2025 by Sam.", "2025-01-15") == []


def test_consistent_page_passes_end_to_end():
    page = (f"<html><body><h1>Example</h1><p>{FACTS['summary']}</p><footer>Example Labs Ltd, founded 2025</footer>"
            '<script type="application/ld+json">{"@type":"Organization","name":"Example","url":"https://www.example.com",'
            '"sameAs":["https://github.com/example"]}</script></body></html>')
    with tempfile.TemporaryDirectory() as tmp:
        f = pathlib.Path(tmp) / "home.html"
        f.write_text(page, encoding="utf-8")
        assert ec.main([str(ROOT / "assets" / "facts.example.json"), str(f)]) == 0

def test_known_misspelling_is_a_mismatch():
    found = ec.misspelling_findings("Try Exampel today.", FACTS)
    assert [lvl for lvl, _, _ in found] == ["MISMATCH"]


def test_former_name_is_a_warning_and_clean_text_passes():
    found = ec.misspelling_findings("Example, formerly Exampler, ships docs.", FACTS)
    assert [lvl for lvl, kind, _ in found] == ["WARN"]
    assert ec.misspelling_findings("Example ships docs.", FACTS) == []


def _in_empty_dir(body):
    import os
    import tempfile
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            assert not os.path.exists(".crew")
            body(tmp)
        finally:
            os.chdir(old)


def test_scripts_run_with_no_crew_folder():
    import os
    import subprocess
    import sys as _sys
    scripts = sorted((pathlib.Path(__file__).resolve().parents[1] / "skills").glob("*/scripts/*.py"))
    assert scripts
    def body(tmp):
        for s in scripts:
            r = subprocess.run([_sys.executable, "-I", str(s), "--help"], capture_output=True, text=True, cwd=tmp,
                               timeout=60)
            assert r.returncode == 0, (s.name, r.stderr)
        assert not os.path.exists(".crew")
    _in_empty_dir(body)
