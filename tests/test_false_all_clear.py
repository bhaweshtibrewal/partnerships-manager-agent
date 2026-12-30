"""Hard inputs that once gave a false "live". No network: the fetch is replaced."""
import contextlib
import importlib.util
import io
import pathlib
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills/partnerships-manager-agent/scripts/listing_recheck.py"
spec = importlib.util.spec_from_file_location("listing_recheck", P)
lr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lr)

PAGES = {"https://d.example/ok": (200, "<h1>Tools &amp;\n Co</h1>"), "https://d.example/soft": (200, "This listing was not found")}
lr.fetch = lambda url, timeout=15: PAGES.get(url, (None, "offline"))


def run(body, *args):
    with tempfile.TemporaryDirectory() as d:
        if body is not None:
            pathlib.Path(d, "r.csv").write_bytes(body if isinstance(body, bytes) else body.encode("utf-8"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = lr.main([str(pathlib.Path(d, "r.csv")), *[a.replace("@", d + "/") for a in args]])
        return code, out.getvalue()


def test_page_that_says_not_found_is_missing():
    code, text = run("directory,url,expect\nA,https://d.example/soft,Tools & Co\n")
    assert code == 1 and "A,missing" in text, text


def test_expected_text_on_the_page_is_live():
    code, text = run("directory,url,expect\nA,https://d.example/ok,tools & co\n")
    assert code == 0 and "A,live" in text and "note:" not in text, text


def test_no_expect_text_is_said():
    code, text = run("directory,url\nA,https://d.example/soft\n")
    assert code == 0 and "1 row(s) have no expect text" in text, text


def test_register_saved_by_excel():
    body = "Directory,URL,Expect\r\nA,https://d.example/soft,Tools\r\n,,\r\n"
    for raw in (body.encode("utf-8-sig"), body.encode("utf-16"), body.replace(",", ";").encode()):
        code, text = run(raw)
        assert code == 1 and "A,missing" in text and "1 listings checked" in text, text


def test_nothing_checked_is_exit_2():
    for body in (None, "", "directory,url\n", "directory,url\n,\n", "directory,link\nA,https://d.example/ok\n"):
        code, text = run(body)
        assert code == 2 and "nothing was checked" in text, (body, text)


def test_out_never_overwrites_the_register():
    code, text = run("directory,url\nA,https://d.example/ok\n", "--out", "@r.csv")
    assert code == 2 and "register itself" in text, text
