#!/usr/bin/env python3
"""Build the illustration gallery page (round-two sketches + reference wall), images inlined.

  gallery_build.py REFS_DIR ART_DIR OUT.html
REFS_DIR: refs.json [{file,title,credit,source,group}] + the JPGs it names (third-party, kept out of the repo).
ART_DIR: round-two <name>.jpg sketches.
"""
import base64, html, json, sys
from pathlib import Path

refs_dir, art, out = map(Path, sys.argv[1:4])
uri = lambda p: "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode()
esc = html.escape

ART = [  # name, title, what it shows, flag (known flaw or "")
    ("forth", "A fourth Forth bridge", "South Queensferry. A new arch rail bridge beside the 1890 cantilevers.", ""),
    ("hs2_euston", "Euston, with HS2 finished", "The Euston Arch rebuilt in front of a new train hall.", ""),
    ("reservoir", "A new Welsh reservoir", "A masonry dam in the Elan Valley manner, copper-domed valve tower.", ""),
    ("pylons", "Pylons across the Fens", "A line of sculptural pylons running to Ely Cathedral.", ""),
    ("shipyard", "Belfast shipyard", "Samson and Goliath over a new hull at Harland and Wolff.", ""),
    ("townhouses", "New Georgian street, London", "Modern townhouses closing on the dome of St Paul's.", ""),
    ("datacentre", "A data centre on the Thames", "Brick arcade and water garden in Docklands, Canary Wharf behind.", ""),
    ("leeds_tram", "A tram for Leeds", "On grassed track past Leeds Town Hall.", ""),
    ("heathrow", "Heathrow's third runway", "Take-off over a new terminal, Windsor Castle on the horizon.", ""),
    ("spaceport", "SaxaVord Spaceport, Shetland", "A rocket on the cliffs of Unst, Muckle Flugga lighthouse offshore.", ""),
    ("lower_thames", "Lower Thames Crossing", "The Essex tunnel portal, Tilbury and the Dartford bridge beyond.", ""),
    ("smr_castle", "A reactor built like a castle", "Small modular reactor at Wylfa, Anglesey, Snowdonia behind.", "Too medieval. A plainer, modern version is queued."),
    ("new_town", "A new town", "Bird's-eye prospect: station, avenue, market square, crescent.", "The train came out as a steam engine. A redo is queued."),
    ("cambridge_labs", "New labs on the Backs, Cambridge", "A laboratory court along the Cam, King's College Chapel behind.", "Edges came out ragged on the left. A redo is queued."),
    ("smr_castle2", "A reactor built like a castle, ornamented", "Same site. Classical ornament carried out in stone, steel and glass.", ""),
    ("mansion_blocks", "Ten-storey mansion blocks", "A new London avenue in the St John's Wood and Upper West Side manner.", ""),
    ("leader", "Statesman and engineer over the plans", "Present day, in a glass and steel room, a shipyard beyond.", ""),
    ("gibraltar", "Techno Gibraltar", "A new city of towers round the foot of the Rock.", ""),
    ("sky_edinburgh", "Edinburgh skyline", "From Calton Hill, new towers beyond the castle.", ""),
    ("sky_liverpool", "Liverpool skyline", "The Three Graces from the Mersey, new towers along the docks.", ""),
    ("sky_newcastle", "Newcastle skyline", "The Tyne Bridge from the quayside.", ""),
    ("sky_manchester", "Manchester skyline", "From Castlefield basin.", ""),
    ("sky_glasgow", "Glasgow skyline", "The Finnieston Crane and the Clyde.", ""),
    ("sky_birmingham", "Birmingham skyline", "From Gas Street Basin.", ""),
]
GROUPS = [  # manifest group, code letter, anchor, heading, one line
    ("Create Streets", "C", "create-streets", "Create Streets", "Watercolours and sketches from their projects and reports. Several are by Francis Terry."),
    ("Forest City", "F", "forest-city", "Forest City", "Elevations from the We Can Build a City report. The site has no street scenes, only buildings among trees."),
    ("Classical and new traditional", "N", "new-traditional", "New traditional architects", "Francis Terry, Léon Krier, ADAM Architecture, John Simpson, Ben Pentreath: presentation drawings for Poundbury, Nansledan and other new towns."),
    ("Infrastructure", "I", "infrastructure", "Infrastructure, drawn", "HS2's Colne Valley Viaduct concept sketches, and two imagined structures."),
    ("Watercolour and sketch technique", "W", "technique", "Wash and line technique", "For how the line and wash are handled, more than for the subject."),
    ("Historical drawings", "H", "historical", "Historical drawings", "The tradition the style borrows from: railway lithographs, competition perspectives, visionary schemes. From Wikimedia Commons."),
]

have = [a for a in ART if (art / f"{a[0]}.jpg").exists()]
arts = "\n".join(
    f'<figure><img src="{uri(art / f"{n}.jpg")}" alt="{esc(t)}"><figcaption><i>S{i}</i><b>{esc(t)}</b><span>{esc(c)}'
    f'{f" <span class=flag>{esc(f)}</span>" if f else ""}</span></figcaption></figure>'
    for i, (n, t, c, f) in enumerate(have, 1))

refs = json.loads((refs_dir / "refs.json").read_text())
sections, nav, n_ref = [], [], 0
for g, letter, anchor, head, line in GROUPS:
    items = [r for r in refs if r["group"] == g and (refs_dir / r["file"]).exists()]
    if not items:
        continue
    n_ref += len(items)
    nav.append(f'<a href="#{anchor}">{esc(head)}</a>')
    figs = "\n".join(
        f'<figure><a href="{esc(r["source"])}"><img src="{uri(refs_dir / r["file"])}" alt="{esc(r["title"])}" loading="lazy"></a>'
        f'<figcaption><i>{letter}{i}</i><b>{esc(r["title"])}</b><span>{esc(r["credit"])} · <a href="{esc(r["source"])}">source</a></span></figcaption></figure>'
        for i, r in enumerate(items, 1))
    sections.append(f'<div class="group" id="{anchor}"><h3>{esc(head)}</h3><p>{esc(line)}</p><div class="refs">{figs}</div></div>')

note = lambda name, default: (refs_dir / name).read_text().strip() if (refs_dir / name).exists() else default
page = (Path(__file__).with_name("gallery.tpl.html").read_text()
        .replace("__N_ART__", str(len(have))).replace("__N_REF__", str(n_ref))
        .replace("__NAV__", "".join(nav)).replace("__ART__", arts).replace("__REFS__", "\n".join(sections))
        .replace("__ART_NOTE__", note("art_note.txt", "Only one image model was available, so there is no second generator to compare."))
        .replace("__REF_NOTE__", note("ref_note.txt", "")))
out.write_text(page)
print(out, f"{len(page)//1024} KB", len(have), "sketches", n_ref, "refs")
