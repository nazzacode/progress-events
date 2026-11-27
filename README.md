Every progress, growth and abundance event in London and the UK, in one Luma calendar that updates itself.

- **Calendar:** [luma.com/progressevents](https://luma.com/progressevents) · London only: [`?tag=London`](https://luma.com/progressevents?tag=London) · UK: [`?tag=UK`](https://luma.com/progressevents?tag=UK)
- **Who's who:** [Friends of Progress](https://nazzacode.github.io/friends-of-progress/), a directory of the orgs behind the events ([repo](https://github.com/nazzacode/friends-of-progress), checked out here as `directory/`)

## What gets in

An org is a source only if it is *progress-pilled*: building, growth, science and technology are its main thing, whatever its politics. State capacity and pro-building civic groups count. Generic policy or civic orgs don't. An org whose events are on-theme gets in even if its brand isn't. Scouting notes and the full in/out list: [`sources-scout.md`](sources-scout.md).

Missing an org or an event? Hit **Submit Event** on the calendar, or open an issue.

## How it works

```
Luma calendars ──┐
org websites ────┼─▶ fetch.py / sites.py ─▶ filter + geo-tag ─▶ sync.py ─▶ Luma calendar
hand-added ──────┘                          (London · UK · International · Online)
```

Every 6 hours a timer runs `sync.py`, which:

1. pulls upcoming events from 24 Luma calendars (public feeds, no auth);
2. reads 11 org websites, Eventbrite and Tickettailor pages (iCal where there is one, otherwise an LLM extracts events and each one is checked against the page);
3. keeps what is on-theme, tags it by place, and adds anything the calendar doesn't have yet.

It only adds. Nothing is ever removed, and running it twice changes nothing.

## Add a source

Edit [`sources.json`](sources.json):

| Key | For | Entry |
|---|---|---|
| `calendars` | an org with a Luma calendar | `{"id": "cal-…", "name": "…", "mode": "all"}` |
| `sites` | an org with its own events page | `{"name": "…", "kind": "page" or "ical", "url": "…", "mode": "all"}` |
| `external` | a one-off event | name, host, url, start, duration, timezone, tags |

`mode: all` takes everything; `mode: match` takes only titles that hit the `match` regex (for orgs that are only partly on-theme). `uk_only: true` keeps just the UK events of a global org.

## Run it

```bash
python3 fetch.py        # list what the Luma sources have (no auth)
python3 sync.py --dry   # show what would be added
python3 sync.py         # add it
```

Python 3 standard library only. Writing to the calendar needs a Luma session cookie in `~/.config/luma-progress/session`; `sites.py` needs a logged-in `claude` CLI.

## Files and operations

- `sources.json` — source calendars (`mode: all` = take everything, `match` = title must hit the `match` regex; `uk_only: true` = global org, keep only UK-located events, e.g. CNL → London New Liberals), tag colours, and `external` (non-Luma or members-only events, added by hand).
- `fetch.py` — public feeds → on-theme upcoming events, geo-tagged London / UK / International / Online. No auth.
- `luma.py` — Luma's internal web API, authed by the browser session cookie in `~/.config/luma-progress/session` (0600). Unofficial; no Luma Plus needed.
- `sites.py [--fresh] [name]` — non-Luma sources (`sites` in `sources.json`): org websites, Eventbrite, Tickettailor → `external` events. `kind: ical` parsed directly; `kind: page` = page text → `claude -p --model haiku` extracts events → each verified against the page (URL must be a page link, title must be in the text) → event page re-read for time/venue if the listing has none. Cached 24h in `~/.cache/luma-progress/sites.json` (≈1 Haiku call/site/day). Filters: `site_match` ∪ `match` for `mode: match`, `exclude` (members-only, private roundtables, podcasts…) for all. Needs a logged-in `claude` CLI (homeserver has one; desktop's login expired 2026-11-23).
- `sync.py [--dry]` — adds whatever is missing (Luma events + hand-added `external` + `sites`). Idempotent: dedupes by URL, and by name+date as a backstop. It also geo-tags any approved upcoming event that has no tags (events people submit themselves arrive untagged and would be missing from the `?tag=London` view), using `luma.tag` → `/tag/apply {tag_api_id, entity_api_ids:[calev-…]}`. Skips `exclude` titles (e.g. interest forms) and anything more than 400 days out.

Runs on `homeserver`: user timer `luma-progress.timer` (every 6h), code read from this folder (`~/Documents/projects/progress-events`, Syncthing). Config, cache and unit keep the old `luma-progress` name.
`journalctl --user -u luma-progress` for logs. A 401/403 there = session expired → re-copy the cookie from Zen.

Luma throttles per IP (429/403 on `get-items` after ~20 rapid calls); `fetch.py` backs off and skips a throttled calendar for that run.
Not scrapeable (bot-blocked): IfG (403), Policy Exchange (500) → hand-add flagship events under `external`. Scouting notes: `sources-scout.md`.

Limits: unlisted/members-only Luma events never show in feeds → add under `external`. Luma caps a submit at 10 events.

Calendar fields (desc = option D + contact email as "[at]/[dot]", set 2026-11-23): `luma.update_calendar(cal, description_short=..., website=...)` (body key `api_id`; run on homeserver, which has the session). Description + website link the org directory https://nazzacode.github.io/friends-of-progress/ (2026-11-23). Branding (set 2026-11-20 via `/calendar/admin/update`): `branding/` — avatar (SVG source), cover = Turner, *Rain, Steam and Speed* (1844, public domain), 3.5:1 crop. Images upload via `/cdn/create-presigned-url` → PUT → `file_url`.
Slug `progressevents` (2026-11-20; old /anglofuturism dead, /progress held by someone else).
