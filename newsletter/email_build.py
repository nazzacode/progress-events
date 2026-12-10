#!/usr/bin/env python3
"""Build the issue email (layout B) with images inlined.

  email_build.py THUMB_DIR ART_DIR LOGO OUT.html
"""
import base64, html, sys
from pathlib import Path

thumbs, art, logo, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
uri = lambda p: f"data:image/{'png' if p.suffix == '.png' else 'jpeg'};base64," + base64.b64encode(p.read_bytes()).decode()
e = html.escape

WEEK = [  # img, when, title, who, summary, url
    ("salon", "Wed 16 Dec · 19:00", "LFG Progress Salon: Christmas Drinks & The Year Ahead", "Looking for Growth · the boat at Tamesis Dock",
     "Pints, mince pies and a book swap, a look back at Season 1, and planning Season 2. Anyone can host a session.", "https://luma.com/uwaykuxb"),
    ("ship", "Sat 12 Dec · 10:00–18:00", "Merry Shipmas", "NERDCONF · Dalston",
     "A Christmas hackathon. Build something with AI and get real users before New Year. $1,500 in prizes.", "https://luma.com/287lbg3w"),
    ("tl", "Tue 15 Dec · 10:00", "Ready for war within 1,000 days?", "ThinkLabs at Labour Together",
     "Al Carns MP and Jack Pannell on defence readiness, chaired by Deborah Haynes.", "https://thinklabour.co.uk/events/readiness-and-resilience"),
    ("noa", "Thu 17 Dec · 18:30", "Christmas Drinks", "Nation of Artisans, UK Dynamism, TxP, Science Works",
     "Craft, science and tech people, with mince pies. Seven places left.", "https://luma.com/nationofartisans?e=evt-huXgTEusUTqdlkQ"),
]
SOON = [  # date, title, summary, url
    ("16 Jan", "Land Talks × Night Cafe House Party", "Two years of land and planning talks, celebrated late. £10.", "https://luma.com/p48k09mw"),
    ("19 Jan", "Fazl Mosque: 100 Years of Civic Life", "London Society tour of London's first purpose-built mosque. Small group, tickets from 4 Jan.", "https://londonsociety.org.uk/event/tour-fazl-mosque-100-years-of-civic-life/"),
    ("28 Jan", "Cities Outlook 2027 launch", "Centre for Cities' annual state of UK cities, this year on AI. Places capped.", "https://www.centreforcities.org/event/cities-outlook-2027-london-evening-launch-reception/"),
    ("30 Jan", "Dare to Draw", "Create Streets' one-day course in drawing buildings. Their other course sold out.", "https://www.tickettailor.com/events/createstreets"),
    ("10 Feb", "Generation Maybe, with Camilla Cavendish", "Adam Smith Institute on why we're having fewer children.", "https://luma.com/86jnpe4i"),
]
week = "\n".join(f'''<a class="ev" href="{u}"><img src="{uri(thumbs / f"{i}.jpg")}" alt=""><div><div class="when">{e(w)}</div>
  <div class="ttl">{e(t)}</div><div class="who">{e(h)}</div><div class="sum">{e(s)}</div></div><span class="go">Book ↗</span></a>''' for i, w, t, h, s, u in WEEK)
soon = "\n".join(f'''<a class="up" href="{u}"><span class="d">{d}</span><div><div class="ttl">{e(t)}</div><div class="sum">{e(s)}</div></div><span class="go">Book ↗</span></a>''' for d, t, s, u in SOON)
page = (Path(__file__).with_name("email.tpl.html").read_text()
        .replace("__WEEK__", week).replace("__SOON__", soon)
        .replace("__LOGO__", uri(logo)).replace("__BANNER__", uri(art / "city.jpg"))
        .replace("__SUBJECT__", "Progress Events No. 1: what's on this week"))
out.write_text(page)
print(out, f"{len(page)//1024} KB")
