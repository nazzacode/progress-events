#!/usr/bin/env python3
"""Read half of the sync: source calendars → on-theme upcoming events, geo-tagged.

  fetch.py [sources.json]  → JSON list on stdout, table on stderr
Stdlib only. No auth: uses Luma's public calendar feed.
"""
import json, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0"}
FEED = "https://api.lu.ma/calendar/get-items?calendar_api_id={}&period=future&pagination_limit=50{}"


def get(url, waits=(20, 60)):  # Luma throttles per IP (429, sometimes 403) → back off, then give up
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            return r.read().decode()
    except urllib.error.HTTPError as e:
        if e.code not in (403, 429) or not waits:
            raise
        time.sleep(waits[0])
        return get(url, waits[1:])


def safe_feed(c):  # one throttled/broken calendar never sinks the run
    try:
        time.sleep(1)
        return feed(c["id"])
    except Exception as e:
        print(f"  ! {c['name']}: {e}", file=sys.stderr)
        return []


def feed(cal_id, cursor=None):
    d = json.loads(get(FEED.format(cal_id, f"&pagination_cursor={cursor}" if cursor else "")))
    more = feed(cal_id, d["next_cursor"]) if d.get("has_more") and d.get("next_cursor") else []
    return [e["event"] for e in d["entries"]] + more


def geo_tags(ev):
    g = ev.get("geo_address_info") or {}
    cc, text = g.get("country_code"), " ".join(str(g.get(k) or "") for k in ("city", "city_state", "full_address"))
    if not g:
        return ["Online"] if ev.get("location_type") != "offline" else ["TBA"]
    if cc == "GB" or "United Kingdom" in text:
        return ["London", "UK"] if "London" in text else ["UK"]
    hidden_uk = not (cc or g.get("country")) and ev.get("timezone") == "Europe/London"  # address hidden until RSVP
    return ["UK"] if hidden_uk else [g.get("country") or cc or "Elsewhere"]


def row(ev, source):
    g = ev.get("geo_address_info") or {}
    return {"id": ev["api_id"], "start": ev["start_at"], "name": ev["name"], "source": source,
            "city": g.get("city") or "", "tags": geo_tags(ev), "url": f"https://lu.ma/{ev['url']}"}


def collect(cfg):
    pat, skip = re.compile(cfg["match"], re.I), re.compile(cfg.get("exclude", "(?!)"), re.I)
    horizon = (datetime.now(timezone.utc) + timedelta(days=400)).isoformat()  # placeholder-dated "events" (e.g. 2030)
    keep = lambda c, ev: (c["mode"] == "all" or pat.search(ev["name"])) \
        and ev["start_at"] < horizon and not skip.search(ev["name"]) \
        and (not c.get("uk_only") or "UK" in geo_tags(ev))  # global orgs: UK chapter only
    cal = [row(ev, c["name"]) for c in cfg["calendars"] for ev in safe_feed(c)
           if ev.get("visibility") == "public" and keep(c, ev)]
    uniq = {r["id"]: r for r in cal}
    return sorted(uniq.values(), key=lambda r: r["start"])


if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("sources.json")
    rows = collect(json.loads(src.read_text()))
    for r in rows:
        print(f"{r['start'][:16]}  {'/'.join(r['tags']):11} {r['source'][:22]:22} {r['name'][:60]:60} {r['url']}", file=sys.stderr)
    json.dump(rows, sys.stdout, indent=1)
