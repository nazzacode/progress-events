#!/usr/bin/env python3
"""Build the issue page: event picker + email (layout B), images inlined.

  email_build.py THUMB_DIR ART_DIR LOGO OUT.html
"""
import base64, json, sys
from pathlib import Path

thumbs, art, logo, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
uri = lambda p: f"data:image/{'png' if p.suffix == '.png' else 'jpeg'};base64," + base64.b64encode(p.read_bytes()).decode()
thumb = lambda i: uri(thumbs / f"{i}.jpg") if (thumbs / f"{i}.jpg").exists() else ""

EVENTS = [  # id, section, on, when, short date, title, who, summary, url
    ("salon", "week", 1, "Wed 16 Dec · 19:00", "16 Dec", "LFG Progress Salon: Christmas Drinks", "Looking for Growth · the boat at Tamesis Dock",
     "Pints, mince pies and a book swap, and planning next year's reading.", "https://luma.com/uwaykuxb"),
    ("tl", "week", 1, "Tue 15 Dec · 10:00", "15 Dec", "Ready for war within 1,000 days?", "ThinkLabs at Labour Together",
     "Al Carns MP and Jack Pannell on defence readiness, chaired by Deborah Haynes.", "https://thinklabour.co.uk/events/readiness-and-resilience"),
    ("noa", "week", 1, "Thu 17 Dec · 18:30", "17 Dec", "Christmas Drinks", "Nation of Artisans, UK Dynamism, TxP, Science Works",
     "Craft, science and tech people, with mince pies. Seven places left.", "https://luma.com/nationofartisans?e=evt-huXgTEusUTqdlkQ"),
    ("ship", "week", 0, "Sat 12 Dec · 10:00–18:00", "12 Dec", "Merry Shipmas", "NERDCONF · Dalston",
     "A Christmas hackathon. Build something with AI and get real users before New Year.", "https://luma.com/287lbg3w"),
    ("cfl", "week", 0, "Thu 17 Dec · 11:00 · online", "17 Dec", "Putting the Temporary back into Temporary Accommodation", "Centre for London",
     "Report launch on London's temporary housing.", "https://centreforlondon.org/event/putting-the-temporary-back-into-temporary-accommodation/"),
    ("land", "soon", 1, "Sat 16 Jan · 19:00", "16 Jan", "Land Talks × Night Cafe House Party", "Land Talks",
     "Two years of land and planning talks, celebrated late. £10.", "https://luma.com/p48k09mw"),
    ("fazl", "soon", 1, "Tue 19 Jan · 15:00", "19 Jan", "Fazl Mosque: 100 Years of Civic Life", "London Society tour",
     "London's first purpose-built mosque. Small group, tickets from 4 Jan.", "https://londonsociety.org.uk/event/tour-fazl-mosque-100-years-of-civic-life/"),
    ("co", "soon", 1, "Thu 28 Jan · 17:00", "28 Jan", "Cities Outlook 2027 launch", "Centre for Cities",
     "The annual state of UK cities, this year on AI. Places capped.", "https://www.centreforcities.org/event/cities-outlook-2027-london-evening-launch-reception/"),
    ("draw", "soon", 1, "Sat 30 Jan · 10:00–16:00", "30 Jan", "Dare to Draw", "Create Streets",
     "A one-day course in drawing buildings. Their other course sold out.", "https://www.tickettailor.com/events/createstreets"),
    ("bool", "soon", 0, "Tue 12 Jan · 18:00", "12 Jan", "The Next Generation, with Sarah Bool MP", "Adam Smith Institute",
     "First young members' drinks of 2027.", "https://luma.com/y1df414p"),
    ("bridges", "soon", 0, "Thu 21 Jan · 18:00", "21 Jan", "London's Bridges: Who Pays When They Fall Apart?", "London Society",
     "Who funds bridge upkeep. £25, tickets from 7 Jan.", "https://londonsociety.org.uk/event/londons-bridges-who-pays-when-they-fall-apart/"),
    ("cav", "soon", 0, "Wed 10 Feb · 18:00", "10 Feb", "Generation Maybe, with Camilla Cavendish", "Adam Smith Institute",
     "Why we're having fewer children.", "https://luma.com/86jnpe4i"),
]
data = [dict(id=i, sec=s, on=o, when=w, short=sh, title=t, who=h, sum=su, url=u, img=thumb(i)) for i, s, o, w, sh, t, h, su, u in EVENTS]
page = (Path(__file__).with_name("email.tpl.html").read_text()
        .replace("__DATA__", json.dumps(data)).replace("__LOGO__", uri(logo)).replace("__BANNER__", uri(art / "city.jpg")))
out.write_text(page)
print(out, f"{len(page)//1024} KB")
