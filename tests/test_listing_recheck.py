import contextlib
import csv
import importlib.util
import io
import ipaddress
import pathlib
import socket
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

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


# Found by an independent review on 2026-12-31. The servers are on this machine and stand in for the open internet.
def run(body, *args):
    with tempfile.TemporaryDirectory() as d:
        reg = pathlib.Path(d, "r.csv")
        reg.write_text(body.replace("@", d), encoding="utf-8")
        pathlib.Path(d, "secret.txt").write_text("TOP SECRET KEY=abc")
        pathlib.Path(d, "old.csv").write_text("old proof")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = lr.main([str(reg), "--timeout", "3", *[a.replace("@", d) for a in args]])
        return code, out.getvalue(), err.getvalue(), pathlib.Path(d, "old.csv").read_text()


def test_a_file_or_a_private_address_is_never_read():
    for url in ("file://@/secret.txt", "ftp://a.example/x", "http://127.0.0.1:9/", "http://localhost:9/", "http://10.0.0.1/", "http://[::1]/", "http://169.254.169.254/"):
        code, out, err, _ = run(f"directory,url,api_url\nA,{url},{url}\n")
        assert code == 1 and "SECRET" not in out + err and out.count("not asked") == 2, (url, out, err)


def test_redirects_are_followed_with_care():
    seen = []

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            seen.append(self.path)
            to = {"/private": f"http://localhost:{port}/secret", "/file": "file:///etc/hosts", "/other": f"http://two.example:{port}/end", "/www": f"http://www.one.example:{port}/end"}.get(self.path)
            self.send_response(302 if to else 200)
            if to:
                self.send_header("Location", to)
            self.end_headers()
            self.wfile.write(b"" if to else b"our-tool")
    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    real, near = socket.getaddrinfo, lr.ipaddress.ip_address

    class Public:
        is_global = True
    asked = []

    def names(host, *a, **k):
        asked.append(host)
        return real("127.0.0.1" if str(host).endswith(".example") else host, *a, **k)
    socket.getaddrinfo = names
    lr.ipaddress = type("I", (), {"ip_address": staticmethod(lambda t: Public if str(asked[-1]).endswith(".example") else near(t))})
    try:
        for path in ("private", "file"):
            code, out, err, _ = run(f"directory,url,expect\nA,http://one.example:{port}/{path},our-tool\n")
            assert code == 1 and "A,error" in out and "/secret" not in seen, (out, seen)
        code, out, err, _ = run(f"directory,url,expect\nA,http://one.example:{port}/other,our-tool\n")
        assert code == 0 and f"http://two.example:{port}/end" in out and "another host" in err, (out, err)
        code, out, err, _ = run(f"directory,url,expect\nA,http://one.example:{port}/www,our-tool\n")
        assert code == 0 and "www." not in out and "another host" not in err, (out, err)
    finally:
        socket.getaddrinfo, lr.ipaddress = real, ipaddress
        srv.shutdown()
        srv.server_close()


def test_older_proof_is_never_replaced():
    code, out, err, old = run("directory,url\nA,file:///x\n", "--out", "@/old.csv")
    assert code == 2 and "exists already" in err and old == "old proof", err


def test_names_do_not_steer_the_screen_or_a_spreadsheet():
    code, out, err, _ = run('directory,url\n"=HYPERLINK(""http://evil"")",file:///x\nx\x1b[2J\u202e,file:///x\n+1,file:///x\n')
    rows = list(csv.reader(io.StringIO(out)))
    assert [r[0] for r in rows[1:]] == ["'=HYPERLINK(\"http://evil\")", "x[2J", "'+1"] and "\x1b" not in out and "\u202e" not in out, rows
