"""Thin client for Luma's internal web API, authed by the browser session cookie.

Session key: ~/.config/luma-progress/session (0600). Unofficial API → may change.
"""
import json, urllib.error, urllib.parse, urllib.request
from pathlib import Path

API = "https://api2.luma.com"
SESSION = Path.home() / ".config/luma-progress/session"


def call(path, body=None, **params):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, headers={
        "User-Agent": "Mozilla/5.0", "Content-Type": "application/json", "Origin": "https://luma.com",
        "Cookie": f"luma.auth-session-key={SESSION.read_text().strip()}"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{path} → {e.code} {e.read().decode()[:300]}")


my_calendars = lambda: [i["calendar"] for i in call("/calendar/admin/list")["infos"]]
create_calendar = lambda name, slug, desc: call("/calendar/create", {
    "name": name, "description_short": desc, "cover_image_url": None, "location": None,
    "avatar_url": "https://cdn.lu.ma/avatars-default/community_avatar_7.png",  # required, else 400
    "coordinate": None, "tint_color": None, "slug": slug, "organization_api_id": None})
update_calendar = lambda cal, **fields: call("/calendar/admin/update", {"api_id": cal, **fields})  # key is api_id, not calendar_api_id
create_tag = lambda cal, name, color: call("/tag/create", {
    "entity_type": "calendar_event", "owner_api_id": cal, "owner_type": "calendar",
    "name": name, "color": color, "entity_api_ids": []})
add_events = lambda cal, event_ids, tag_ids: call("/calendar/submit-event", {
    "platform": "luma", "calendar_api_id": cal, "tag_api_ids": tag_ids, "event_api_ids": event_ids,
    "grant_manage_access": False})
tag = lambda tag_id, entry_ids: call("/tag/apply", {"tag_api_id": tag_id, "entity_api_ids": entry_ids})  # entry ids = calev-…
remove_event = lambda cal, entry_id: call("/calendar/admin/remove-event", {  # entry id = calev-…
    "calendar_api_id": cal, "calendar_event_api_id": entry_id, "message": None, "notify_submitter": False})
add_external = lambda cal, x, tag_ids: call("/calendar/submit-event", {  # non-Luma or members-only events
    "platform": "external", "calendar_api_id": cal, "name": x["name"], "url": x["url"], "host": x["host"],
    "start_at": x["start_at"], "duration_interval": x["duration"], "timezone": x["timezone"],
    "tag_api_ids": tag_ids, "geo_address_json": None, "coordinate": None})


def listed(cal, period="future", cursor=None):
    d = call("/calendar/admin/get-events", calendar_api_id=cal, period=period, pagination_limit=50,
             **({"pagination_cursor": cursor} if cursor else {}))
    more = listed(cal, period, d["next_cursor"]) if d.get("has_more") and d.get("next_cursor") else []
    return d["entries"] + more
