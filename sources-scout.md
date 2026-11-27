Event-source scout for Progress Events (`cal-k3qM1gNsf1l2SJ1`). 2026-11-20.
Counts = Luma `upcoming_event_count` on 2026-11-20. ✓ = already in `sources.json`.

Method: `api.lu.ma/url?url=<slug>` for slugs, `api.lu.ma/calendar/get?api_id=<cal>` for counts (returns `upcoming_event_count`, `follower_count`, `featured_items`). Event pages found via web search → host calendar. `calendar/get-items` is heavily rate-limited (429 after ~20 calls/IP); `calendar/get` is lighter. Desktop IP got 429'd; homeserver still worked.

## Inclusion rule: "progress-pilled" (Nathan, 2026-11-23)
An org counts only if building, growth, science and technology are *the* main thing for it. Left or right lean doesn't matter. Being generically political, wonky or civic isn't enough. Treat it as a vibe, not a checklist.
- Also counts, per Nathan on 2026-11-24: state capacity and "serious-pilled" work (defence and readiness, a competent state), and pro-building civic orgs. An org whose events are on-theme gets in even if its brand isn't.
- OUT (Nathan): Fabians, Compass, IPPR, Demos, Renewal, Labour Together, Progressive Britain, SMF, TBI, Roots of Progress (out of the directory because it's American).
- Reversed to IN (2026-11-24): London Society (e.g. its council-housing tour at Wingspan Walk), Labour Together (ThinkLabs on readiness).
- IN (Nathan): IEA (the one old think tank allowed), Resolution Foundation (Ending Stagnation), Common Wealth, Labour YIMBY, Labour Growth Group, LCEF, ASI, CPS, Policy Exchange, Onward, plus the core: YIMBY groups, LfG, Britain Remade, WiP, SoTA, Future: UK, TxP, Londonmaxxing, Abundance London, Deep Tech London, London Calling, ARIA, Anglofuturism.
- Applies to `sources.json` and the directory. The tables below predate this rule, so their left/centre-left picks are superseded where they conflict.

## Named by Nathan

| org | lean | events live | api_id | auto? | upcoming | site |
|---|---|---|---|---|---|---|
| **SoTA** (Society for Technological Advancement) | apolitical, sci/eng optimism | Luma `sota-events` | `cal-hc4YzSVVoO1qpxP` | ✅ yes | 2 (London, Manchester) · 118 followers | ilikethefuture.com |
| Centre for British Progress ✓ | centrist growth | Luma | `cal-EgC5GglwjXxbf3D` | ✅ in | see below | britishprogress.org |
| Adam Smith Institute ✓ | classical liberal | Luma | `cal-oOcEhpitmO6aEhC` | ✅ in | see below | adamsmith.org |
| **Abundance London** = Future of London drinks (Mother Kelly's / Camden; Anton Schwarz, Ben Dunn Flores) | apolitical abundance social | Luma `abundance` | `cal-jePkEWbp9h3docL` | ✅ yes | 0 now (dormant? 281 followers) | luma.com/abundance |
| Land Talks ✓ | Georgist/land | Luma | `cal-2iEBWoFAv8aoFKy` | ✅ in | see below | landtalks.org |
| **Anglofuturist book club** | — | WhatsApp only; not found online | — | ❌ | ? | **need link from Nathan** |
| Anglofuturism (newsletter/podcast) pub nights & workshops | Anglofuturist | was Palendr; **Palendr shut 2026-10-10** → no current platform | — | ❌ (Substack posts) | 0 known | newsletter.anglofuturism.co |

## Going wide: pro-growth, building, state capacity

| org | lean | events live | api_id / handle | auto? | upcoming | site |
|---|---|---|---|---|---|---|
| Looking for Growth ✓ | cross-party grassroots | Luma `lookingforgrowth` | `cal-RrzxAKUyNdOjqXi` | ✅ in | 8 (London + 7 cities) | lookingforgrowth.uk |
| **Knowledge Quarter** (Future London series w/ London Society) | civic/urbanist | Luma `knowledgequarter` | `cal-9BC46CcbhZPajam` | ✅ yes (`match`) | 2 London · 225 followers | knowledgequarter.london |
| Britain Remade | centrist building | staff's *personal* Luma (`cal-LGIAgdJ3NA5DRdO`), 0 upcoming; mostly website/press | — | ❌ in practice | 0 | britainremade.co.uk |
| Create Streets | centre-right urbanism | Tickettailor `createstreets` (courses, webinars) | tickettailor.com/events/createstreets | ❌ scraper | few | createstreets.com |
| Centre for Cities | centrist urban econ | own site | — | ❌ manual | — | centreforcities.org |
| London YIMBY | cross-party | none visible | — | ❌ | 0 | londonyimby.org |
| PricedOut | cross-party housing | none visible | — | ❌ | 0 | pricedout.org.uk |
| YIMBY Alliance | cross-party | none visible | — | ❌ | 0 | yimbyalliance.org |
| Works in Progress ✓ | progress studies | Luma (Stripe Press cal in; `worksinprogress` slug = empty dupe `cal-rP7AAcm1NuHtkC2`) | — | ✅ in | — | worksinprogress.co |
| TxP ✓ / Future: UK ✓ / Londonmaxxing ✓ / Greater London Project ✓ | progress community | Luma | in `sources.json` | ✅ in | see below | — |
| Newspeak House ✓ (`match`) | civic tech | Luma (`newspeak` slug = stale 2024/25 cohort cal) | — | ✅ in | — | newspeak.house |
| Onward | centre-right | own site (joint w/ CPS) | — | ❌ manual | — | ukonward.com |
| Policy Exchange | centre-right | own site | — | ❌ manual | — | policyexchange.org.uk |
| Centre for Policy Studies | centre-right | own site | — | ❌ manual | — | cps.org.uk |
| IEA | free-market | own site | — | ❌ manual | — | iea.org.uk |
| Tony Blair Institute | centrist tech/state | own site (mostly invite-only) | — | ❌ manual | — | institute.global |
| Institute for Government | nonpartisan state capacity | own site, many public/online | — | ❌ manual | — | instituteforgovernment.org.uk |
| Social Market Foundation | centrist | own site; ad-hoc personal Luma | — | ❌ manual | — | smf.co.uk |
| Centre for London | civic | own site | — | ❌ manual | — | centreforlondon.org |
| London Society | civic/architecture | own site + KQ Luma | — | via KQ | — | londonsociety.org.uk |
| ARIA | gov research agency | own site (aria.org.uk); co-hosts via SoTA Luma | — | via SoTA | — | aria.org.uk |
| Anglofuturism podcast | Anglofuturist | episodes, no events platform since Palendr died | — | ❌ | — | anglofuturism.co |
| Nuclear Industry Association (Nuclear 2026, 3 Dec, QEII) | industry | own site | — | ❌ manual | 1 | niauk.org |

## Left / centre-left pro-growth

| org | lean | events live | api_id / handle | auto? | upcoming | site |
|---|---|---|---|---|---|---|
| **Labour Growth Group** (MP caucus) | Labour growth | Luma (no slug) | `cal-yBL4gFqKp8Tsmcs` | ✅ yes | 0 · 2 followers (events often on staff personal cals) | labourgrowth.co.uk |
| Labour YIMBY | Labour housing | **Eventbrite** (receptions, rallies, fundraisers); 1× Luma w/ Cambridge YIMBY | eventbrite organiser | ❌ scraper/API | ~0 London now | (no clear site; X @LabourYIMBY) |
| LCEF (Labour Climate & Env. Forum) | Labour energy | Luma `lceflab25` (conference fringe only) | `cal-7Ox3adDI3f3dkBO` | ✅ (`match`) | 0 | lcef.co.uk |
| Fabian Society | Labour left-centre | own site + Eventbrite (member policy groups) | — | ❌ manual | — | fabians.org.uk |
| IPPR | centre-left | own site | — | ❌ manual | — | ippr.org |
| Resolution Foundation | centre-left living standards | own site (online + London) | — | ❌ manual | — | resolutionfoundation.org |
| Common Wealth | left, ownership/green industry | own site | — | ❌ manual | — | common-wealth.org |
| Labour Together | Labour centrist | own site (redirects → thinklabour.co.uk) | — | ❌ manual | — | labourtogether.uk |
| Renewal | Labour revisionist journal | own site | — | ❌ manual | — | renewal.org.uk |
| Progressive Britain / Progress | Labour centrist | own site (`progressonline.org.uk`) | — | ❌ manual | — | progressonline.org.uk |
| Demos | centrist | own site | — | ❌ manual | — | demos.co.uk |
| Lib Dem YIMBYs | — | **no group found**; only conference fringes | — | — | — | — |
| Compass (Change:NOW!) | soft left | own site | — | ❌ | — | compassonline.org.uk |

## Rejected / flagged

| org | why |
|---|---|
| Unruly Capital (`cal-RsZ3crwm3PSBApn`) | VC, businessy |
| The KINN (`cal-KE4ycEhrf9Aw0rP`) | LA club, off-geo |
| All Things Urban (`cal-WJh2INeFFoclHSt`) | urbanist, but events in Milan/Philly; revisit if London ones appear |
| The Entrepreneurs Network ✓ | borderline businessy; Nathan leans keep → keep `all` |
| Effective Accelerationism ✓ | worth a look: may be VC/founder-heavy → consider `match` |
| Young Urbanists (Academy of Urbanism) | own site, career-y; has a London book club (theaou.org/events) |

## Existing sources: health check

| source | slug | upcoming | followers | where |
|---|---|---|---|---|
| LFG | lookingforgrowth | 8 | 106 | Birmingham,Edinburgh,Glasgow,London,Newcastle upon Tyne,Oxford,Reading,Sheffield |
| Adam Smith Institute | adamsmithinstituteevents | 2 | 331 | London |
| The Entrepreneurs Network | entrepreneursnetwork | 2 | 440 | London |
| Land Talks: Reimagining Land for a More Abundant Britain | landtalks | 1 | 116 | London |
| Future: UK | ldn | 1 | 2235 | London |
| Stripe Press / Works in Progress | - | 1 | 316 | Brooklyn |
| Centre for British Progress | britishprogress | 0 | 2 | – |
| TxP | txp_io | 0 | 125 | – |
| Londonmaxxing Events | londonmaxxing | 0 | 172 | – |
| The Greater London Project | - | 0 | 48 | – |
| Roots of Progress Institute | rootsofprogress | 0 | 0 | – |
| Progress Ireland | - | 0 | 2 | – |
| Build Canada | build_canada | 0 | 568 | – |
| Abundance Institute | abundanceinstitute | 0 | 11 | – |
| Effective Accelerationism | eacc | 0 | 20 | – |
| Renaissance Philanthropy | renaissancephilanthropy | 0 | 61 | – |
| Foresight Institute Calendar | foresightinstitute | 7 | 936 | Berlin |
| Newspeak House | newspeak-house | 22 | 404 | London |
| london calling | ldn-calling | 4 | 261 | London |

Dead-ish (0 upcoming, <15 followers): Centre for British Progress, Roots of Progress, Progress Ireland, Abundance Institute. Keep (free), but CBP probably posts elsewhere too: worth a manual check of britishprogress.org.


## Non-Luma sources: options

| route | effort | fits | notes |
|---|---|---|---|
| **A. Ask host to "Submit Event"** to Progress Events | 0 code, 1 DM | Labour YIMBY, Create Streets, Britain Remade, PricedOut, London YIMBY, Anglofuturism | Luma lets anyone submit to a public cal; Nathan approves. Best for small grassroots groups that post 1–4 events/yr. Also nudges them onto Luma. |
| **B. Manual `external` entry** | ~1 min/event | think-tank flagship launches (IfG, Resolution Fdn, IPPR, Policy Exchange, Onward, CfC, Fabians, TBI) | Already supported in `sources.json`. Cherry-pick on-theme ones; skip the 80% that's off-theme. |
| **C. Scraper** (`fetch.py` adapter per site) | 1–3 h/site + upkeep | only if a site posts many on-theme events/month | Candidates: Eventbrite organiser pages (public JSON-LD on each event page; organiser page lists them), Tickettailor (`/events/<org>` has JSON-LD), think-tank WordPress `/events` (often `?ical=1` via The Events Calendar plugin → free iCal). Prefer iCal where it exists. |
| **D. Eventbrite API** | 1 h once | Labour YIMBY, Fabian groups, IPPR, misc | Needs a free personal OAuth token; `GET /v3/organizers/{id}/events/?status=live`. One adapter covers every Eventbrite org. |

Recommendation: **A** for grassroots, **B** for think tanks now; build **D** only if manual entries exceed ~5/month.

## `sources.json` additions: APPLIED 2026-11-23 (Nathan: yes to all)

Also applied: 17 non-Luma `sites` (sites.py; see README). First run added 13 events: London Society 6, Onward 2, Create Streets 2, Resolution Fdn, Centre for Cities, Labour Together, + 1 SoTA. Empty right now (nothing upcoming): Labour YIMBY, Fabians, IPPR, Demos, SMF, TBI, CPS, IEA, Progressive Britain, Compass, Centre for London. Bot-blocked: IfG, Policy Exchange → manual.


| add | id | mode | why |
|---|---|---|---|
| SoTA Events | `cal-hc4YzSVVoO1qpxP` | `all` | Nathan named; science/eng optimism, London; Frontiers Nights w/ ARIA, No.10 |
| Future of London (Abundance London) | `cal-jePkEWbp9h3docL` | `all` | Nathan named; dormant now but free to watch |
| Labour Growth Group | `cal-yBL4gFqKp8Tsmcs` | `all` | only left pro-growth org with a Luma cal |
| Knowledge Quarter | `cal-9BC46CcbhZPajam` | `match` | Future London (built env, transport) series; mixed otherwise |
| LCEF | `cal-7Ox3adDI3f3dkBO` | `match` | Labour energy; conference-only, low yield |

Manual `external` now: Nuclear 2026 (NIA, 3 Dec, QEII Centre) if on-theme enough.

## "Friends of progress": diff vs live list (`directory-v1.txt`, 15 orgs)

Live list has 3 left-leaning (Resolution Fdn, IPPR, Progressive Britain), 3 right (ASI, Onward, Create Streets), and 9 nonpartisan.

| op | line | why |
|---|---|---|
| **+** | Labour Growth Group · labourgrowth.co.uk | MP caucus, clearest left pro-growth voice; has a Luma cal |
| **+** | Fabian Society · fabians.org.uk | Labour's biggest think tank; co-hosts Labour YIMBY events |
| **+** | Anglofuturism · anglofuturism.co | podcast + newsletter (one domain covers both); runs London pub nights |
| **+** | SoTA · ilikethefuture.com | young scientists/engineers; runs London Frontiers Nights |
| **−** | PricedOut · pricedout.org.uk | overlaps London YIMBY; few public events |
| (hold) | Anglofuturist book club | WhatsApp only, no public page. A WhatsApp invite on a public calendar draws spam; add only if it gets a Luma/Substack page |
| (alt) | Labour YIMBY | strongest left housing group, but no website (Eventbrite + X only) → bare domain impossible; revisit if it gets one |

Result: 18 lines; left 5, right 3, nonpartisan 10. The left additions double as event sources (LGG on Luma; Fabians via `external`).
If 18 is too long: drop Onward or Create Streets *and* Progressive Britain together, to keep it balanced.

Proposed final order (groups: movements & housing / ideas & policy / science & culture):
Looking for Growth · lookingforgrowth.uk
Britain Remade · britainremade.co.uk
London YIMBY · londonyimby.org
Create Streets · createstreets.com
Land Talks · landtalks.org
Centre for British Progress · britishprogress.org
Centre for Cities · centreforcities.org
Resolution Foundation · resolutionfoundation.org
IPPR · ippr.org
Fabian Society · fabians.org.uk
Labour Growth Group · labourgrowth.co.uk
Progressive Britain · progressonline.org.uk
Adam Smith Institute · adamsmith.org
Onward · ukonward.com
Works in Progress · worksinprogress.co
ARIA · aria.org.uk
SoTA · ilikethefuture.com
Anglofuturism · anglofuturism.co

## 2026-11-24 additions
- **Future: UK** `cal-eP031AKL1RBuO3j` (luma.com/ldn, 2.2k followers), mode all. Core per Nathan, but it had been missing from sources. It hosts Forest City events (e.g. the CAM Forest City Designathon on 10 Dec 2025, with Shiv Malik).
- **Forest City** (forestcity.uk): proposed new city east of Cambridge, 400k homes. No own Luma calendar and no events page, so its events come via Future: UK. Add manually under `external` if it hosts elsewhere.
