import importlib.util
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "skills/partnerships-manager-agent/scripts/listing_recheck.py"
spec = importlib.util.spec_from_file_location("listing_recheck", P)
lr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lr)

PAGES = {
    "https://dir.example/ok": (200, "<html>Our Tool listing</html>"),
    "https://dir.example/gone": (404, "not found"),
    "https://dir.example/wall": (403, "forbidden"),
    "https://dir.example/challenge": (200, "<div id='cf-chl-widget'>verify you are human</div>"),
    "https://api.example/search": (200, '{"servers":[{"name":"our-tool","version":"1.2.0"}]}'),
}


def fake(url):
    return PAGES.get(url, (None, "URLError: offline"))


def test_classify_states():
    assert lr.classify(200, "hello") == "live"
    assert lr.classify(404, "") == "missing"
    assert lr.classify(429, "") == "blocked"
    assert lr.classify(200, "please solve the captcha") == "blocked"
    assert lr.classify(200, '{"x":1}', expect="our-tool") == "missing"


def test_recheck_rows_and_timestamp():
    rows = [
        {"Directory": "A", "URL": "https://dir.example/ok", "api_url": "https://api.example/search", "expect": "our-tool"},
        {"Directory": "B", "URL": "https://dir.example/gone"},
        {"Directory": "C", "URL": "https://dir.example/wall"},
        {"Directory": "D", "URL": "https://dir.example/challenge"},
        {"Directory": "E", "URL": "https://down.example/"},
    ]
    res = lr.recheck(rows, fake, now="2026-01-01T00:00:00Z")
    states = {r["directory"]: r["state"] for r in res}
    assert states == {"A": "live", "B": "missing", "C": "unverified (blocked)", "D": "unverified (blocked)", "E": "error"}
    assert all(r["checked_at"] == "2026-01-01T00:00:00Z" for r in res)
    assert "URLError" in str(res[4]["page_status"])
