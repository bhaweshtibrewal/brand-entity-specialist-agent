"""Hard inputs that once crashed the check or gave a false "consistent"."""
import contextlib
import io
import json
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills" / "brand-entity-specialist-agent"
sys.path.insert(0, str(ROOT / "scripts"))
import entity_consistency as ec  # noqa: E402

FACTS = {"name": "Exampleo", "legal_name": "Exampleo Pvt Ltd", "founded": 2021, "url": "https://www.example.com",
         "common_misspellings": ["Exampel", "Exam pleo"], "former_names": "Olddocs"}


def run(page, facts=FACTS, *more):
    with tempfile.TemporaryDirectory() as d:
        f, p = pathlib.Path(d, "f.json"), pathlib.Path(d, "p.html")
        f.write_bytes(facts if isinstance(facts, bytes) else json.dumps(facts).encode())
        p.write_bytes(page if isinstance(page, bytes) else page.encode("utf-8"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = ec.main([str(f), str(p), *more, "--no-summary"])
        return code, out.getvalue()


def bad(page, words, facts=FACTS):
    code, text = run(page, facts)
    assert code == 1 and words in text, (page, text)


def test_founding_year_as_a_number_or_in_words():
    for founded in (2021, "2021", "2021-05-01", "May 2021"):
        facts = dict(FACTS, founded=founded)
        assert run("<p>Exampleo, founded in 2021</p>", facts)[0] == 0, run("<p>Exampleo, founded in 2021</p>", facts)[1]
        bad("<p>Exampleo, founded in 2019</p>", "says 2021", facts)
    bad("<p>Exampleo. Founded on January 15, 2019</p>", "says 2021")
    bad('<p>Exampleo</p><script type="application/ld+json">{"@type":"Organization","foundingDate":"2019-01-01"}</script>', "foundingDate")
    assert run("<p>Exampleo</p>", dict(FACTS, founded="soon"))[0] == 2


def test_a_page_without_text_is_not_consistent():
    for page in ("", "<html><script>var x = 1</script><div id='root'></div></html>"):
        code, text = run(page)
        assert code == 2 and "nothing was checked" in text and "consistent" not in text, (page, text)
    with tempfile.TemporaryDirectory() as d:
        good = pathlib.Path(d, "g.html")
        good.write_text("<p>Exampleo</p>", encoding="utf-8")
        code, text = run("", FACTS, str(good))
        assert code == 1 and "ERROR" in text and "g.html: consistent" in text, text


def test_misspelling_in_any_case_over_a_line_and_in_meta():
    for page in ("<p>Exampleo and exampel</p>", "<p>Exampleo, EXAMPEL</p>", "<p>Exampleo Exam\npleo</p>",
                 '<p>Exampleo</p><meta name="description" content="Exampel docs">', '<p>Exampleo</p><img alt="Exampel logo">'):
        bad(page, "known misspelling")


def test_one_text_where_a_list_belongs():
    code, text = run("<p>Exampleo, once Olddocs. O l d</p>")
    assert code == 0 and "former name 'Olddocs'" in text and text.count("WARN") == 1, text


def test_legal_name_with_two_forms():
    bad("<p>Exampleo Private Limited</p>", "'private limited'")
    bad("<p>Exampleo\n Pvt. Limited</p>", "'pvt limited'")
    assert run("<p>Exampleo Pvt. Ltd.</p>")[0] == 0


def test_name_with_codes_in_the_page():
    code, text = run("<p>Ex &amp;\n Co</p>", {"name": "Ex & Co"})
    assert code == 0 and "consistent" in text, text
    assert run("<p>Ex &amp; Co, not Ex Co</p>", {"name": "Ex & Co"})[0] == 1


def test_odd_json_ld_does_not_crash():
    bad('<p>Exampleo</p><script type="application/ld+json">{"@type":["NewsMediaOrganization",3],"name":["A"],"url":{"a":1},"sameAs":[null]}</script>', "not one text")


def test_fact_sheet_with_a_mark_or_broken():
    assert run("<p>Exampleo</p>", json.dumps(FACTS).encode("utf-8-sig"))[0] == 0
    for facts in (b"", b"{", b"[]", b'{"name": " "}'):
        assert run("<p>Exampleo</p>", facts)[0] == 2, facts


@contextlib.contextmanager
def server(answers):
    """A web server on this machine. answers: path -> (status, headers, body). Gives its address and the paths it was asked for."""
    import http.server
    import threading
    asked = []

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            asked.append(self.path)
            status, headers, body = answers.get(self.path, (404, {}, ""))
            self.send_response(status)
            for k, v in headers.items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(body.encode("utf-8"))

        def log_message(self, *args):
            pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{srv.server_port}", asked
    finally:
        srv.shutdown()
        srv.server_close()


def test_a_redirect_to_another_host_is_an_error_and_not_followed():
    with server({"/private": (200, {}, "Exampleo inside")}) as (inside, asked):
        far = inside.replace("127.0.0.1", "localhost") + "/private"
        with server({"/": (302, {"Location": far}, ""), "/a": (302, {"Location": "/b"}, ""), "/b": (200, {}, "Exampleo")}) as (at, _):
            with tempfile.TemporaryDirectory() as d:
                f = pathlib.Path(d, "f.json")
                f.write_text(json.dumps(FACTS))
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    code = ec.main([str(f), "--fetch", "--no-summary", at + "/", at + "/a"])
    said = out.getvalue()
    assert code == 1 and asked == [] and f"sends you on to '{far}'" in said and f"== {at}/a: consistent" in said, said


def test_a_hostile_page_costs_no_extra_time():
    import time
    start = time.perf_counter()
    for piece in ("<!--", "<script ", "<a", "<", "<meta ", "<meta name=", "a-", "a.", "a-a.", "<script application/ld+json ", "alt=", "content='"):
        page = piece * (300_000 // len(piece))
        ec.check(page, FACTS, True)
        ec.check(page + ">", FACTS, True)
    assert time.perf_counter() - start < 60, time.perf_counter() - start
    run('<p>Exampleo</p><script type="application/ld+json">' + "[" * 200_000 + "</script>")


def test_text_is_still_cut_the_same_way():
    page = ("<!-- no --><script>no()</script><meta property='og:title' content='Yes one'><meta content=\"Yes two\" name=\"description\">"
            "<meta name='viewport' content='no'><img alt='Yes three'> Yes <!-- four see www.no-no.example.com or no.example")
    said = " ".join(ec.visible_text(page).split())
    assert said.count("Yes") == 4 and "no" not in said, said


# Mistakes found on 2027-01-02.
def test_tags_without_quotes_are_read():
    for page in ('<p>Exampleo</p><meta name=description content="Exampel docs">', "<p>Exampleo</p><meta content=Exampel property=og:title>",
                 "<p>Exampleo</p><img src=a.png alt=Exampel>", "<p>Exampleo</p><meta name=author content=Exampel />"):
        bad(page, "known misspelling")
    assert run('<p>Exampleo</p><meta name=viewport content=Exampel><meta name=titles content="Exampel"><img data-alt=Exampel>')[0] in (0, 1)
    assert "Exampel" not in ec.visible_text("<meta name=viewport content=Exampel><meta name=titles content=Exampel>")


def test_another_legal_form_is_a_mismatch():
    for used in ("Exampleo Inc.", "Exampleo LLC", "Exampleo Ltd"):
        bad(f"<p>Exampleo</p><footer>{used}</footer>", "frozen legal name is 'Exampleo Pvt Ltd'")
    for fine in ("Exampleo Pvt Ltd company number 7", "an Exampleo company", "Exampleo co-founder", "Exampleo limited offer", "Exampleo private beta"):
        assert run(f"<p>{fine}</p>")[0] == 0, run(f"<p>{fine}</p>")[1]


def test_a_name_that_looks_like_a_domain():
    facts = {"name": "Exampleo.ai", "common_misspellings": ["Exampelo.ai"], "former_names": ["Olddocs.io"]}
    code, text = run("<p>Exampleo.ai writes docs. See exampleo.ai or www.other.com</p>", facts)
    assert code == 0 and "consistent" in text, text
    bad("<p>Exampleo.ai and exampelo.ai</p>", "known misspelling", facts)
    assert "former name 'Olddocs.io'" in run("<p>Exampleo.ai, once Olddocs.io</p>", facts)[1]
    bad("<p>Exampleo.ai and Exampleo ai</p>", "variant spelling 'Exampleo ai'", facts)


def test_a_year_in_code_is_no_founding_year():
    assert run("<p>Exampleo</p><script>/* started 2019 */</script><!-- since 2018 --><style>/* since 2017 */</style>")[0] == 0
    bad('<p>Exampleo</p><script type="application/ld+json">{"description":"Founded in 2019"}</script>', "says 2021")
    bad("<dl><dt>Founded</dt><dd>2019</dd></dl>Exampleo", "says 2021")


def test_a_brand_from_before_1900():
    facts = dict(FACTS, founded=1886)
    assert run("<p>Exampleo, since 1886</p>", facts)[0] == 0
    bad("<p>Exampleo, since 1889</p>", "says 1886", facts)
    assert run("<p>Exampleo started with 1800 users</p>")[0] == 0


def test_a_file_that_is_not_text_is_an_error():
    for raw in (b"PK\3\4Exampleo word/document.xml", b"%PDF-1.7 Exampleo", b"\x89PNG\0\0Exampleo"):
        code, text = run(raw)
        assert code == 2 and "ERROR" in text and "not a text file" in text, text


def test_an_old_windows_text_is_read_with_its_accents():
    assert "consistent" in run("<p>Caféo</p>".encode("cp1252"), {"name": "Caféo"})[1]


def test_a_page_that_is_too_long_is_not_read_in_part():
    with server({"/": (200, {}, "<p>Exampleo</p>" + " " * 2_000_000 + "Exampel"), "/ok": (200, {}, "<p>Exampleo</p>")}) as (at, _):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d, "f.json")
            f.write_text(json.dumps(FACTS))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = ec.main([str(f), "--fetch", "--no-summary", at + "/", at + "/ok"])
    assert code == 1 and "over 2,000,000 bytes" in out.getvalue() and "/ok: consistent" in out.getvalue(), out.getvalue()


def test_a_summary_with_bold_words_or_codes_is_still_word_for_word():
    facts = {"name": "Exampleo", "summary": "Exampleo, the team's docs at example.com."}
    for page in ("<b>Exampleo</b>, the <i>team</i>'s docs at example.com.", "Exampleo, the team&#39;s docs at example.com."):
        assert ec.check(page, facts, True) == [], page
    assert ec.check("Exampleo, the docs at example.com.", facts, True)
