#!/usr/bin/env python3
"""Sync: source calendars → target Luma calendar. Idempotent; adds only what's missing.

  sync.py [--dry]   cron-friendly: one summary line, non-zero exit on API failure
"""
import json, re, sys
from itertools import groupby
from pathlib import Path
import fetch, luma, sites

CFG = json.loads(Path(__file__).with_name("sources.json").read_text())
CAL = CFG["target"]


def tag_ids():
    have = {t["name"]: t["api_id"] for t in luma.call("/calendar/get", api_id=CAL)["tags"]}
    made = {n: luma.create_tag(CAL, n, c)["tag_api_id"] for n, c in CFG["tags"].items() if n not in have}
    return {**have, **made}


def labels(row):  # fetch.py geo tags → calendar tags
    known = [t for t in row["tags"] if t in CFG["tags"]]
    return tuple(known) if known or row["tags"] == ["TBA"] else ("International",)


def main(dry):
    rows = fetch.collect(CFG)
    entries = {p: luma.listed(CAL, p) for p in ("future", "past")}
    listed = [e["event"] for es in entries.values() for e in es]
    bare = [e for e in entries["future"] if not e.get("tags") and e.get("status") == "approved"]  # submitted by others → untagged
    have = {e.get("api_id") or e["url"] for e in listed}
    key = lambda name, start: (re.sub(r"\W+", "", name.lower())[:40], start[:10])  # backstop if a scraped URL drifts
    have_k = {key(e["name"], e["start_at"]) for e in listed} | {key(r["name"], r["start"]) for r in rows}
    new = sorted((r for r in rows if r["id"] not in have), key=labels)
    found = {x["url"]: x for x in CFG.get("external", []) + sites.collect(CFG)}  # hand-added + scraped
    ext = [x for x in found.values() if x["url"] not in have and key(x["name"], x["start_at"]) not in have_k]
    if not dry and (new or ext):
        ids = tag_ids()
        for x in ext:  # one bad event (e.g. Luma refusing a private one) mustn't sink the run
            try: luma.add_external(CAL, x, [ids[t] for t in x["tags"]])
            except SystemExit as err: print(f"  ! {x['name'][:50]}: {err}")
        for ls, grp in groupby(new, key=labels):
            evs = [r["id"] for r in grp]
            for i in range(0, len(evs), 10):  # Luma caps a submit at 10 events
                luma.add_events(CAL, evs[i:i + 10], [ids[l] for l in ls])
    if not dry and bare:
        ids = tag_ids()
        for e in bare:
            for t in labels({"tags": fetch.geo_tags(e["event"])}):
                luma.tag(ids[t], [e["api_id"]])
    for e in bare:
        print(f"  # tag {e['event']['start_at'][:10]} {'/'.join(labels({'tags': fetch.geo_tags(e['event'])}))} {e['event']['name'][:70]}")
    print(f"{len(rows)} on-theme upcoming, {len(have)} already listed, {len(new) + len(ext)} {'to add' if dry else 'added'}")
    for x in ext:
        print(f"  + {x['start_at'][:10]} {'/'.join(x['tags']):10} {x['name'][:70]} ({x.get('source', 'external')})")
    for r in new:
        print(f"  + {r['start'][:10]} {'/'.join(labels(r)):10} {r['name'][:70]}")


if __name__ == "__main__":
    main("--dry" in sys.argv)
