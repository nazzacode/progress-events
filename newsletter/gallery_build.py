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

ART = [  # name, title, what it shows. A name with no fresh JPG falls back to v1/<name>.jpg and is marked as awaiting its redo.
    ("heathrow", "Heathrow's third runway", "A supersonic airliner lifts off past a colonnaded glass terminal."),
    ("forth_a", "Forth hyperloop bridge, option A", "Granite towers and a web of cables carrying a glass tube, beside the 1890 bridge."),
    ("forth_b", "Forth hyperloop bridge, option B", "Branching organic arches carrying the same tube."),
    ("reservoir", "A new Welsh reservoir, being built", "Half-finished dam with cranes and driverless plant."),
    ("smr_castle2", "A nuclear castle", "Small modular reactors at Wylfa, Anglesey: containment domes, turbine hall, classical ornament."),
    ("crystal_palace", "The Crystal Palace rebuilt in Hyde Park", "Across the Serpentine, modern London behind."),
    ("cambridge_labs", "New labs on the Backs, Cambridge", "A classical college front with glass between the columns."),
    ("marischal", "Marischal College extension, Aberdeen", "Granite piers and glass continuing the old front."),
    ("car_factory", "A dark factory at Goodwood", "Robots build grand tourers; the cars drive themselves away."),
    ("datacentre", "A data centre on the Thames", "Stone arcade in Docklands with server racks behind the glass."),
    ("mansion_blocks", "Ten-storey mansion blocks", "A new London avenue, stone frame and glass bays."),
    ("sky_edinburgh", "Edinburgh skyline", "From Calton Hill, the National Monument completed, new towers beyond."),
    ("leeds_tram", "A tram for Leeds", "Driverless, past Leeds Town Hall, taller new buildings along the street."),
    ("shipyard", "Belfast shipyard", "Samson and Goliath, Titanic Belfast, City Hall and Cave Hill."),
    ("gibraltar", "Techno Gibraltar", "A new city of towers round the foot of the Rock."),
    ("leader", "Statesman and engineer over the plans", "Present day, in a stone and glass room, a shipyard beyond."),
    ("sky_liverpool", "Liverpool skyline", "The Three Graces, with Lutyens's cathedral built at last."),
    ("sky_newcastle", "Newcastle skyline", "The Tyne Bridge from the quayside."),
    ("sky_glasgow", "Glasgow skyline", "The Finnieston Crane and the Clyde."),
    ("sky_manchester", "Manchester skyline", "From Castlefield basin."),
    ("sky_birmingham", "Birmingham skyline", "From Gas Street Basin."),
    ("spaceport", "SaxaVord Spaceport, Shetland", "A rocket on the cliffs of Unst. First batch."),
    ("hs2_euston", "Euston, with HS2 finished", "The Euston Arch rebuilt in front of a new train hall. First batch."),
    ("pylons", "Pylons across the Fens", "Sculptural pylons running to Ely Cathedral. First batch."),
    ("lower_thames", "Lower Thames Crossing", "The Essex tunnel portal. First batch."),
    ("new_town", "A new town", "Bird's-eye prospect, with an electric train at the station."),
    ("townhouses", "New Georgian street, London", "First batch. Rejected: nothing modern in it."),
    ("forth", "A fourth Forth bridge", "First batch. Rejected: the bridge is not pretty."),
    ("smr_castle", "A reactor built like a castle", "First batch. Rejected: does not read as nuclear."),
]
GROUPS = [  # manifest group, code letter, anchor, heading, one line
    ("Pinterest", "P", "pinterest", "Your Pinterest board", "British picks from your Architecture & urban design board."),
    ("Create Streets", "C", "create-streets", "Create Streets", "Watercolours and sketches from their projects and reports. Several are by Francis Terry."),
    ("Forest City", "F", "forest-city", "Forest City", "Elevations from the We Can Build a City report. The site has no street scenes, only buildings among trees."),
    ("Classical and new traditional", "N", "new-traditional", "New traditional architects", "Francis Terry, Léon Krier, ADAM Architecture, John Simpson, Ben Pentreath: presentation drawings for Poundbury, Nansledan and other new towns."),
    ("Infrastructure", "I", "infrastructure", "Infrastructure, drawn", "HS2's Colne Valley Viaduct concept sketches, and two imagined structures."),
    ("Watercolour and sketch technique", "W", "technique", "Wash and line technique", "For how the line and wash are handled, more than for the subject."),
    ("Historical drawings", "H", "historical", "Historical drawings", "The tradition the style borrows from: railway lithographs, competition perspectives, visionary schemes. From Wikimedia Commons."),
]

def pick(n):  # fresh image, else the first version awaiting its redo
    return (art / f"{n}.jpg", "") if (art / f"{n}.jpg").exists() else (art / "v1" / f"{n}.jpg", "First version shown. The redo is queued.")
have = [(n, t, c, *pick(n)) for n, t, c in ART if pick(n)[0].exists()]
arts = "\n".join(
    f'<figure><img src="{uri(p)}" alt="{esc(t)}"><figcaption><i>S{i}</i><b>{esc(t)}</b><span>{esc(c)}'
    f'{f" <span class=flag>{esc(f)}</span>" if f else ""}</span></figcaption></figure>'
    for i, (n, t, c, p, f) in enumerate(have, 1))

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
