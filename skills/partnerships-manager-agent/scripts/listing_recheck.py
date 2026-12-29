#!/usr/bin/env python3
"""Recheck listings from the register CSV and record timestamped proof. Standard library only.

  listing_recheck.py register.csv [--out recheck.csv] [--timeout 15]

Register columns (case does not matter): directory, url. Optional: api_url, expect.
- url: the public listing page. Its HTTP status is recorded.
- api_url + expect: a public registry JSON endpoint and a string that must appear in the answer (your name or id).
State per row: live (200 and, when given, expect found), missing (404 or 410, or expect not found),
blocked (401, 403, 429, 503 or a bot challenge page), error (anything else, with the reason).
Never writes "listed" from a guess: blocked rows stay unverified.
"""
import argparse
import csv
import datetime as dt
import sys
import urllib.error
import urllib.request

UA = "listing-recheck/1.0 (+https://github.com/bhaweshtibrewal/partnerships-manager-agent)"
CHALLENGE = ("cf-chl", "captcha", "challenge-platform", "are you a robot", "verify you are human")


def fetch(url, timeout=15):
    """Return (status, body_text). Network errors return (None, reason)."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(200_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        body = e.read(50_000).decode("utf-8", "replace") if e.fp else ""
        return e.code, body
    except Exception as e:  # noqa: BLE001 - the reason is the evidence
        return None, f"{type(e).__name__}: {e}"


def classify(status, body, expect=""):
    low = (body or "").lower()
    if status in (401, 403, 429, 503) or (status == 200 and any(c in low for c in CHALLENGE)):
        return "blocked"
    if status in (404, 410):
        return "missing"
    if status == 200:
        if expect and expect.lower() not in low:
            return "missing"
        return "live"
    return "error"


def recheck(rows, fetcher=fetch, now=None):
    now = now or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = []
    for r in rows:
        r = {k.strip().lower(): (v or "").strip() for k, v in r.items() if k}
        res = {"directory": r.get("directory", ""), "checked_at": now}
        if r.get("url"):
            s, b = fetcher(r["url"])
            res["page_status"] = s if s is not None else b
            res["page_state"] = classify(s, b) if s is not None else "error"
        else:
            res["page_status"], res["page_state"] = "", ""
        if r.get("api_url"):
            s, b = fetcher(r["api_url"])
            res["api_status"] = s if s is not None else b
            res["api_state"] = classify(s, b, r.get("expect", "")) if s is not None else "error"
        else:
            res["api_status"], res["api_state"] = "", ""
        states = [x for x in (res["page_state"], res["api_state"]) if x]
        if not states:
            res["state"] = "error"
        elif "missing" in states:
            res["state"] = "missing"
        elif all(x == "live" for x in states):
            res["state"] = "live"
        elif "blocked" in states:
            res["state"] = "unverified (blocked)"
        else:
            res["state"] = "error"
        out.append(res)
    return out


FIELDS = ["directory", "state", "page_status", "page_state", "api_status", "api_state", "checked_at"]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("register")
    p.add_argument("--out", default="")
    p.add_argument("--timeout", type=int, default=15)
    a = p.parse_args(argv)
    with open(a.register, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    res = recheck(rows, lambda u: fetch(u, a.timeout))
    out = open(a.out, "w", newline="", encoding="utf-8") if a.out else sys.stdout
    w = csv.DictWriter(out, fieldnames=FIELDS)
    w.writeheader()
    w.writerows(res)
    if a.out:
        out.close()
    bad = sum(1 for r in res if r["state"] != "live")
    print(f"{len(res)} listings checked, {bad} not proven live", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
