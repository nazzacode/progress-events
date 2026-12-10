#!/usr/bin/env python3
"""Build the issue mockup page (picker + live email preview) with images inlined.

  mockup_build.py IMGDIR OUT.html
IMGDIR holds <id>.jpg per event plus cover.jpg, salon.jpg, avatar.png.
"""
import base64, json, sys
from pathlib import Path

img_dir, out = Path(sys.argv[1]), Path(sys.argv[2])
uri = lambda f: f"data:image/{'png' if f.endswith('png') else 'jpeg'};base64," + base64.b64encode((img_dir / f).read_bytes()).decode()

EVENTS = [  # id, section, on, date, title, host, line, url
    ("ship", "week", 1, "Sat 12 Dec · 10:00–18:00", "Merry Shipmas", "NERDCONF · Nebius · Fetch.ai",
     "Christmas hackathon. Build something with AI and get real users before New Year. $1,500 in prizes.", "https://luma.com/287lbg3w"),
    ("tl", "soon", 1, "Tue 15 Dec · 10:00", "Ready for war within 1,000 days?", "ThinkLabs · Labour Together",
     "Al Carns MP and Jack Pannell, chaired by Deborah Haynes.", "https://thinklabour.co.uk/events/readiness-and-resilience"),
    ("noa", "soon", 1, "Thu 17 Dec · 18:30", "Christmas Drinks", "Nation of Artisans · UK Dynamism · TxP",
     "Craft, science and tech people, with mince pies. Seven places left.", "https://luma.com/nationofartisans?e=evt-huXgTEusUTqdlkQ"),
    ("bool", "soon", 0, "Tue 12 Jan · 18:00", "The Next Generation, with Sarah Bool MP", "Adam Smith Institute",
     "First ASI young members' drinks of 2027.", "https://luma.com/y1df414p"),
    ("land", "soon", 1, "Sat 16 Jan · 19:00", "Land Talks House Party", "Land Talks × London Night Cafe",
     "Two years of land and planning talks, celebrated late. £10.", "https://luma.com/p48k09mw"),
    ("co", "soon", 1, "Thu 28 Jan · 17:00", "Cities Outlook 2027 launch", "Centre for Cities",
     "The annual state of UK cities, this year on AI. Places capped.", "https://www.centreforcities.org/event/cities-outlook-2027-london-evening-launch-reception/"),
    ("draw", "soon", 1, "Sat 30 Jan · 10:00–16:00", "Dare to Draw", "Create Streets",
     "One-day course in drawing buildings. Their other course sold out.", "https://www.tickettailor.com/events/createstreets"),
    ("cav", "soon", 1, "Wed 10 Feb · 18:00", "Generation Maybe, with Camilla Cavendish", "Adam Smith Institute",
     "Why we're having fewer children and what it means.", "https://luma.com/86jnpe4i"),
]
data = [dict(id=i, sec=s, on=o, date=d, title=t, host=h, line=l, url=u, img=uri(f"{i}.jpg"))
        for i, s, o, d, t, h, l, u in EVENTS]
tpl = Path(__file__).with_name("mockup.tpl.html").read_text()
html = (tpl.replace("__DATA__", json.dumps(data))
           .replace("__COVER__", uri("cover.jpg")).replace("__SALON__", uri("salon.jpg"))
           .replace("__AVATAR__", uri("avatar.png")))
out.write_text(html)
print(out, f"{len(html)//1024} KB")
