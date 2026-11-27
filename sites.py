#!/usr/bin/env python3
"""Non-Luma half of the read side: org websites → upcoming events as `external` entries.

  sites.py [--fresh] [name-substring]   → table on stderr, JSON on stdout

Kinds (sources.json "sites"):
  ical  — an iCal feed (e.g. WordPress The Events Calendar `?ical=1`). Parsed directly.
  page  — any events listing page (think-tank site, Eventbrite organiser, Tickettailor).
          Page → text + links → `claude -p` (Haiku) extracts events → each one is verified
          against the page (its URL must be a link on the page, its title must appear in the text).
Results cached 24h per site in ~/.cache/luma-progress/sites.json so the 6-hourly timer costs ~1 LLM call/site/day.
Stdlib only (+ the `claude` CLI for `page`).
"""
import html, json, re, shutil, subprocess, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36",
      "Accept": "text/html,text/calendar,*/*", "Accept-Language": "en-GB,en"}
CACHE = Path.home() / ".cache/luma-progress/sites.json"
TTL = 24 * 3600
MAX_TEXT = 40_000
CLAUDE = shutil.which("claude") or "/run/current-system/sw/bin/claude"  # systemd PATH may lack it
UK_WORDS = re.compile(r"\b(UK|United Kingdom|England|Scotland|Wales|Northern Ireland|Manchester|Birmingham|Leeds|"
                      r"Liverpool|Bristol|Glasgow|Edinburgh|Cardiff|Oxford|Cambridge|Newcastle|Sheffield|Belfast)\b", re.I)


def get(url, tries=2):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
            return r.geturl(), r.read().decode("utf8", "replace")
    except TimeoutError:
        if tries <= 1:
            raise
        return get(url, tries - 1)


# ── tags ────────────────────────────────────────────────────────────────────
def geo_tags(location, online):
    loc = location or ""
    tags = (["London", "UK"] if "london" in loc.lower() else ["UK"] if UK_WORDS.search(loc) else []) if loc else []
    return tags + (["Online"] if online else []) or ["London", "UK"]  # UK orgs: unknown venue ≈ London


def to_external(ev, site):
    start = datetime.fromisoformat(ev["start"].replace("Z", "+00:00"))
    start = start if start.tzinfo else start.replace(tzinfo=_london(start))
    end = ev.get("end")
    end = datetime.fromisoformat(end.replace("Z", "+00:00")) if end else None
    end = (end if end.tzinfo else end.replace(tzinfo=start.tzinfo)) if end else None
    mins = int((end - start).total_seconds() // 60) if end and end > start else 90
    mins = min(mins, 12 * 60)
    return {"name": ev["name"].strip()[:140], "host": site.get("host", site["name"]), "url": ev["url"],
            "start_at": start.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
            "duration": f"PT{mins // 60}H{mins % 60}M", "timezone": "Europe/London",
            "tags": geo_tags(ev.get("location"), ev.get("online")), "source": site["name"]}


def _london(dt):  # naive local time → BST/GMT (last Sun Mar 01:00 UTC → last Sun Oct 01:00 UTC)
    last_sun = lambda m: max(d for d in (datetime(dt.year, m, 31 - i) for i in range(7)) if d.weekday() == 6)
    bst = last_sun(3) <= dt.replace(tzinfo=None) < last_sun(10)
    return timezone(timedelta(hours=1 if bst else 0))


# ── ical ────────────────────────────────────────────────────────────────────
def ical(site):
    _, text = get(site["url"])
    text = re.sub(r"\r?\n[ \t]", "", text)  # unfold
    out = []
    for block in re.findall(r"BEGIN:VEVENT(.*?)END:VEVENT", text, re.S):
        f = {}
        for line in block.strip().splitlines():
            k, _, v = line.partition(":")
            f.setdefault(k.split(";")[0], (k, v))
        val = lambda k: f.get(k, ("", ""))[1].replace("\\,", ",").replace("\\n", " ").replace("\\;", ";").strip()
        dt = lambda k: _ical_dt(*f[k]) if k in f else None
        if "DTSTART" not in f:
            continue
        out.append({"name": val("SUMMARY"), "url": val("URL") or site["url"], "start": dt("DTSTART"),
                    "end": dt("DTEND"), "location": val("LOCATION"), "online": False})
    return out


def _ical_dt(key, v):
    tz = re.search(r"TZID=([^;:]+)", key)
    if len(v) == 8:  # all-day
        return f"{v[:4]}-{v[4:6]}-{v[6:8]}T09:00:00"
    iso = f"{v[:4]}-{v[4:6]}-{v[6:8]}T{v[9:11]}:{v[11:13]}:{v[13:15]}"
    return iso + "+00:00" if v.endswith("Z") else iso  # TZID=Europe/London or floating → naive → _london


# ── page (LLM-extracted, then verified) ───────────────────────────────────────
PROMPT = """Below is the text of an events listing web page from {name} ({url}), followed by its links.
Today is {today}. List every UPCOMING event (start date today or later) shown on the page.
Rules: only events actually listed on this page; never invent; skip past events, job ads, newsletters, recordings.
url = the link (from LINKS) that goes to that specific event's page or booking page; if none, use "{url}".
start/end = ISO 8601 local UK time without offset, e.g. 2026-12-03T18:30:00 (time unknown → 09:00:00). end may be null.
location = venue/city text as written, or "" if not shown. online = true if online/virtual/hybrid/livestream.
Reply with ONLY a JSON array (no prose, no code fence) of objects: {{"name","url","start","end","location","online"}}.
Empty page → [].

PAGE TEXT:
{text}

LINKS:
{links}"""


def ask(prompt):
    r = subprocess.run([CLAUDE, "-p", "--model", "haiku", "--output-format", "json"], input=prompt,
                       capture_output=True, text=True, timeout=300)
    out = json.loads(r.stdout or "{}")
    if r.returncode or out.get("is_error"):  # raise → not cached, retried next run
        raise RuntimeError(f"claude: {str(out.get('result') or r.stderr)[:150]}")
    return out["result"]


DETAIL = """Below is the text of the web page for the event "{name}" (listed for {date}).
Give its exact start/end time and venue. Reply with ONLY a JSON object (no prose, no code fence):
{{"start": "YYYY-MM-DDTHH:MM:00" local UK time or null if no time shown, "end": same or null,
  "location": venue/address/city as written or "", "online": true if online/virtual/hybrid/livestream}}

PAGE TEXT:
{text}"""


def refine(e):
    """Listing pages often omit times/venues → read the event's own page (only when time unknown)."""
    if not e["start"].endswith("09:00:00") or "#" in e["url"]:
        return e
    try:
        _, text, _ = page_text(e["url"])
        i = max(text.lower().find(e["name"].lower()[:30]), 0)
        m = re.search(r"\{.*\}", ask(DETAIL.format(name=e["name"], date=e["start"][:10], text=text[max(i - 2000, 0):i + 8000])), re.S)
        d = json.loads(m.group(0)) if m else {}
    except Exception as ex:
        print(f"  ! detail {e['url']}: {str(ex)[:100]}", file=sys.stderr)
        return e
    same_day = lambda v: isinstance(v, str) and v[:10] == e["start"][:10]
    return {**e, **({"start": d["start"]} if same_day(d.get("start")) else {}),
            **({"end": d["end"]} if same_day(d.get("end")) else {}),
            "location": d.get("location") or e.get("location", ""), "online": bool(d.get("online", e.get("online")))}


def page_text(url):
    final, raw = get(url)
    raw = re.sub(r"(?is)<(script|style|noscript|svg|head)\b.*?</\1>", " ", raw)
    links = {}
    for href, label in re.findall(r'(?is)<a\b[^>]*href="([^"#]+)"[^>]*>(.*?)</a>', raw):
        label = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", label))).strip()
        absu = urllib.parse.urljoin(final, html.unescape(href))
        if absu.startswith("http") and label and absu not in links:
            links[absu] = label[:80]
    text = re.sub(r"(?is)<(br|p|div|li|h\d|tr|article|section)\b[^>]*>", "\n", raw)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    text = re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", text)).strip()
    return final, text[:MAX_TEXT], links


def page(site):
    final, text, links = page_text(site["url"])
    linktxt = "\n".join(f"{u} | {l}" for u, l in list(links.items())[:400])
    prompt = PROMPT.format(name=site["name"], url=final, today=datetime.now().date(), text=text, links=linktxt)
    body = ask(prompt)
    m = re.search(r"\[.*\]", body, re.S)
    evs = json.loads(m.group(0)) if m else []
    norm = lambda s: re.sub(r"\W+", " ", s.lower()).strip()
    hay, ok_urls = norm(text), set(links) | {final, site["url"]}
    good = [e for e in evs if isinstance(e, dict) and e.get("name") and e.get("start")
            and e.get("url") in ok_urls and norm(e["name"])[:40] in hay]
    if len(good) < len(evs):
        print(f"  ! {site['name']}: dropped {len(evs) - len(good)} unverifiable", file=sys.stderr)
    for e in good:  # no per-event link → make the URL unique so dedupe works
        if e["url"] in (final, site["url"]):
            e["url"] = f"{final}#{re.sub(r'[^a-z0-9]+', '-', e['name'].lower()).strip('-')[:60]}"
    return [refine(e) for e in good]


KINDS = {"ical": ical, "page": page}


# ── collect ─────────────────────────────────────────────────────────────────
def collect(cfg, fresh=False, only=None):
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    pat, skip = re.compile(cfg.get("site_match", cfg["match"]) + "|" + cfg["match"], re.I), re.compile(cfg.get("exclude", "(?!)"), re.I)
    now, out = datetime.now(timezone.utc), []
    for site in cfg.get("sites", []):
        if only and only.lower() not in site["name"].lower():
            continue
        hit = cache.get(site["url"])
        if fresh or not hit or time.time() - hit["at"] > TTL:
            try:
                hit = {"at": time.time(), "events": KINDS[site["kind"]](site)}
                cache[site["url"]] = hit
            except Exception as e:  # one broken site never blocks the rest
                print(f"  ! {site['name']}: {type(e).__name__} {str(e)[:120]}", file=sys.stderr)
                hit = hit or {"events": []}
        for ev in hit["events"]:
            try:
                x = to_external(ev, site)
            except (ValueError, KeyError, TypeError):
                continue
            if x["start_at"] >= now.strftime("%Y-%m-%dT%H:%M") and not skip.search(x["name"] + " " + x["url"]) \
                    and (site.get("mode") == "all" or pat.search(x["name"])):
                out.append(x)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache))
    return sorted({x["url"]: x for x in out}.values(), key=lambda x: x["start_at"])


if __name__ == "__main__":
    cfg = json.loads(Path(__file__).with_name("sources.json").read_text())
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    xs = collect(cfg, "--fresh" in sys.argv, args[0] if args else None)
    for x in xs:
        print(f"{x['start_at'][:16]}  {'/'.join(x['tags']):15} {x['source'][:22]:22} {x['name'][:60]:60} {x['url']}", file=sys.stderr)
    json.dump(xs, sys.stdout, indent=1)
