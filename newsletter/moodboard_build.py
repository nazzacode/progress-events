#!/usr/bin/env python3
"""Build the mood board page with all images inlined.

  moodboard_build.py GALLERY_DIR ART_DIR THUMB_DIR OUT.html
GALLERY_DIR: <id>.jpg reference screenshots. ART_DIR: <name>.jpg generated art. THUMB_DIR: event covers (<id>.jpg, salon.jpg).
"""
import base64, html, sys
from pathlib import Path

gal, art, thumbs, out = map(Path, sys.argv[1:5])
uri = lambda p: "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode() if p.exists() else ""

REFS = [  # id, name, sender, why, steal, tag
    ("brief", "The Brief", "Eames Institute", "Paper ground, one serif, numbered sections, dense one-line items with a small square marker.", "Steal: the whole structure.", "Closest"),
    ("sota", "SoTA Letters", "Society for Technological Advancement", "Plain Substack template carried by one striking artwork and a confident title.", "Steal: one big image per issue, letter-style voice.", "Closest"),
    ("luma", "What's happening in London", "Luma weekly digest", "Days as headings, small square thumbnails, time, title, venue, one link.", "Steal: the event rows.", "Closest"),
    ("soft", "Soft Services", "via Really Good Emails", "Centered serif, a botanical sketch at the top, lots of air.", "Steal: the sketch-as-masthead feel.", ""),
    ("eames", "The Art of the Company Picnic", "Eames Institute", "Big serif headline, one art block, short paragraph, outline button.", "Steal: the restraint, not the yellow.", ""),
    ("sotaev", "SoTA Frontiers Night", "SoTA event email", "A single-event email: art, one paragraph, speakers, sign up.", "Steal: for one-off event announcements.", ""),
    ("lcall", "London Calling #007", "Lachlan", "Quote, intro, numbered notices, big link cards per event.", "Avoid: cards eat the page.", "Contrast"),
    ("roden", "Roden", "Craig Mod", "Archive page: tiny type, numbers, nothing else.", "Steal: how little is needed.", ""),
]
ART = [("city", "London skyline with cranes and towers going up"), ("industry", "A power station or reactor hall under construction"),
       ("bridge", "A railway viaduct, half blueprint and half built"), ("salon", "People round a drafting table, cranes through the window"),
       ("station", "A new railway terminus going up"), ("homes", "New terraces and mansion blocks"), ("lab", "Scientists and engineers at work"),
       ("energy", "Offshore wind, nuclear and pylons"), ("leader", "Statesman and engineer over the plans"), ("westminster", "Westminster at sunrise, skyline rising behind")]

refs = "\n".join(f'''<div class="ref"><div class="shot"><img src="{uri(gal / f"{i}.jpg")}" alt="{html.escape(n)}" loading="lazy"></div>
  {f'<span class="tag">{t}</span>' if t else ''}<b>{html.escape(n)}</b><span>{html.escape(s)}. {html.escape(w)}</span><em>{html.escape(st)}</em></div>'''
    for i, n, s, w, st, t in REFS)
arts = "\n".join(f'<figure><img src="{uri(art / f"{n}.jpg")}" alt="{c}"><figcaption>{c}</figcaption></figure>' if (art / f"{n}.jpg").exists()
                 else f'<figure><div class="pending">{c}: still generating</div></figure>' for n, c in ART)

# ---- layouts (same content) ----
WEEK = [("Wed", "16", "LFG Progress Salon: Christmas Drinks", "Looking for Growth · Tamesis Dock · 19:00", "Pints on a boat, a book swap, and planning Season 2.", "salon"),
        ("Sat", "12", "Merry Shipmas", "NERDCONF · Dalston · 10:00", "Christmas hackathon: build with AI, find real users.", "ship"),
        ("Tue", "15", "Ready for war within 1,000 days?", "Labour Together · 10:00", "Al Carns MP on defence readiness.", "tl"),
        ("Thu", "17", "Christmas Drinks", "Nation of Artisans, UK Dynamism, TxP · 18:30", "Craft, science and tech. Seven places left.", "noa")]
SOON = [("16 Jan", "Land Talks × Night Cafe House Party", "£10"), ("19 Jan", "Tour: Fazl Mosque, 100 years of civic life", "London Society"),
        ("28 Jan", "Cities Outlook 2027 launch", "Centre for Cities"), ("10 Feb", "Camilla Cavendish: Generation Maybe", "Adam Smith Institute")]
banner = uri(art / "city.jpg")
head = lambda: f'''<div class="mh"><b>Progress Events</b><small>No. 1 · 10 December 2026</small></div>
  {f'<img class="banner" src="{banner}" alt="">' if banner else ''}
  <p class="intro">This is the first Progress Events email. Each week: what's on in London for people who want Britain to build, and what to book early. Reply to suggest an event.</p>'''
foot = '<div class="ft">Full calendar · Submit an event · Who runs these · Unsubscribe</div>'
soon_rows = "".join(f'<div class="one"><span>{d}</span><span>{t} · <span style="color:var(--grey)">{h}</span></span></div>' for d, t, h in SOON)

A = f'''<div class="lay"><b>A · The Brief</b><span>Date blocks, serif titles, one line each. No thumbnails, one illustration up top.</span>
<div class="mail">{head()}<div class="sh">01 · This week</div>{"".join(f'<div class="it"><div class="dt"><small>{a}</small><span>{d}</span></div><div><div class="tt">{t}</div><div class="mt">{m}</div><div class="sm">{s}</div><div class="lk">Book →</div></div></div>' for a, d, t, m, s, _ in WEEK)}
<div class="sh">02 · Coming up</div>{soon_rows}{foot}</div></div>'''

B = f'''<div class="lay"><b>B · Luma digest</b><span>Rows with small square covers, like Luma's weekly email. Most visual of the three.</span>
<div class="mail">{head()}<div class="sh">This week</div>{"".join(f'<div class="row"><img src="{uri(thumbs / f"{img}.jpg")}" alt=""><div><div class="mt">{a} {d} Dec</div><div class="tt" style="font-size:14px">{t}</div><div class="mt">{m.split(" · ")[0]}</div></div><span class="lk">Book ↗</span></div>' for a, d, t, m, s, img in WEEK)}
<div class="sh">Coming up</div>{soon_rows}{foot}</div></div>'''

days = [("Sat", "12", 1), ("Sun", "13", 0), ("Mon", "14", 0), ("Tue", "15", 1), ("Wed", "16", 1), ("Thu", "17", 1), ("Fri", "18", 0)]
C = f'''<div class="lay"><b>C · Week strip</b><span>A small calendar strip shows the shape of the week, then a tight list.</span>
<div class="mail">{head()}<div class="strip">{"".join(f'<div class="{"on" if o else ""}">{a}<b>{d}</b><i></i></div>' for a, d, o in days)}</div>
{"".join(f'<div><div class="day">{a} {d}</div><div class="one" style="grid-template-columns:1fr"><span style="color:var(--ink)"><span class="tt" style="font-size:14px">{t}</span> · <span style="color:var(--grey)">{m.split(" · ")[0]}</span></span></div></div>' for a, d, t, m, s, _ in sorted(WEEK, key=lambda w: int(w[1])))}
<div class="sh">Coming up</div>{soon_rows}{foot}</div></div>'''

GROUPS = [("Stairs", [("stair", "The original stone spiral"), ("ladder1", "Stair to the sun, with banister"), ("sun2", "Stair to the sun, simplified"), ("sun3", "Stair rising from a city"), ("ladder3", "Stair becomes a tower"),
                     ("s1", "Stone spiral, star-sun"), ("s2", "Escher-like stair"), ("s3", "Stair into a starry sky"), ("f1", "Flat tech-logo stair")]),
          ("Arch", [("gate2", "Steps through an arch to the sun"), ("gate1", "Spiral stair through an arch"), ("ladder4", "Stair in a gothic arch, with compasses"),
                    ("arch", "Bridge arch with the sun inside"), ("arch2", "Bridge arch, like a seal"), ("arch3", "Modern steel arch and sun"), ("a1", "Stone arch, star-sun"), ("a2", "Arch with the stone spiral"), ("f2", "Flat tech-logo arch")]),
          ("With people", [("ladder2", "Climbers and a star"), ("p1", "Blake's figures on the stone spiral"), ("p2", "One figure at the arch")]),
          ("Other", [("crane", "Tower crane and rising sun")])]
fig = lambda n, c: f'<figure><img src="{uri(art / f"logo_{n}.jpg")}" alt=""><div class="sm"><img src="{uri(art / f"logo_{n}.jpg")}" alt="">Progress Events</div><figcaption>{c}</figcaption></figure>'
logos = "".join(f'<div class="lab" style="margin-top:18px">{g}</div><div class="logos">' + "".join(fig(n, c) for n, c in items if (art / f"logo_{n}.jpg").exists()) + '</div>' for g, items in GROUPS)
page = (Path(__file__).with_name("moodboard.tpl.html").read_text()
        .replace("__REFS__", refs).replace("__ART__", arts).replace("__LAYOUTS__", A + B + C).replace("__LOGOS__", logos))
out.write_text(page)
print(out, f"{len(page)//1024} KB")
