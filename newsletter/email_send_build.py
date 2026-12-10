#!/usr/bin/env python3
"""Build the email-safe HTML (tables, inline styles, cid images) for the picked events.

  email_send_build.py OUT.html [id ...]     ids default to the events marked on in email_build.EVENTS
Prints the inline attachments in cid order (att0, att1, ...) as "sha256:<hex>:<path>".
"""
import hashlib, html, sys
from pathlib import Path
sys.argv, argv = sys.argv[:1] + ["x", "x", "x", "/dev/null"], sys.argv  # email_build wants args; reuse its EVENTS only
HERE = Path(__file__).parent
src = (HERE / "email_build.py").read_text().split("data = [")[0].split("EVENTS = ", 1)[1]
EVENTS = eval(src)
out, ids = Path(argv[1]), argv[2:]
pick = [e for e in EVENTS if (e[0] in ids if ids else e[2])]
e_ = html.escape
atts = []
def cid(path):
    if path not in atts: atts.append(path)
    return f"cid:att{atts.index(path)}"
INK, GREY, SOFT, RULE, BLUE, PAPER = "#1e1f21", "#6e6f73", "#a3a29d", "#e7e4de", "#2f4a6d", "#fbfaf7"
SERIF, SANS = "Georgia,'Times New Roman',serif", "Helvetica,Arial,sans-serif"
sh = lambda l, r="": f'<tr><td style="padding:30px 0 8px;border-bottom:1px solid {RULE};font:11px {SANS};letter-spacing:2px;text-transform:uppercase;color:{GREY}"><table width="100%" cellpadding="0" cellspacing="0"><tr><td style="font:11px {SANS};letter-spacing:2px;color:{GREY}">{l}</td><td align="right" style="font:11px {SANS};letter-spacing:2px;color:{GREY}">{r}</td></tr></table></td></tr>'
def week(e):
    i, _, _, when, _, t, who, su, u = e
    im = HERE / "img" / f"{i}.jpg"
    pic = f'<td width="76" valign="top" style="padding-right:16px"><a href="{u}"><img src="{cid(im)}" width="76" height="76" alt="" style="display:block;border:0"></a></td>' if im.exists() else ""
    return f'''<tr><td style="padding:16px 0;border-bottom:1px solid {RULE}"><table width="100%" cellpadding="0" cellspacing="0"><tr>{pic}
<td valign="top"><div style="font:12px {SANS};color:{GREY}">{e_(when)}</div>
<div style="font:19px/1.25 {SERIF};color:{INK};margin:2px 0 3px"><a href="{u}" style="color:{INK};text-decoration:none">{e_(t)}</a></div>
<div style="font:12.5px {SANS};color:{GREY}">{e_(who)}</div>
<div style="font:13.5px/1.45 {SANS};color:#33353a;margin-top:5px">{e_(su)}</div></td>
<td valign="top" align="right" style="white-space:nowrap;padding-left:10px"><a href="{u}" style="font:11px {SANS};letter-spacing:1px;text-transform:uppercase;color:{BLUE};text-decoration:none">Book &#8599;</a></td></tr></table></td></tr>'''
def soon(e):
    i, _, _, _, short, t, who, su, u = e
    return f'''<tr><td style="padding:12px 0;border-bottom:1px solid {RULE}"><table width="100%" cellpadding="0" cellspacing="0"><tr>
<td width="62" valign="top" style="font:12px {SANS};color:{GREY};padding-top:3px">{short}</td>
<td valign="top"><div style="font:16px/1.25 {SERIF}"><a href="{u}" style="color:{INK};text-decoration:none">{e_(t)}</a></div>
<div style="font:12.5px/1.45 {SANS};color:{GREY};margin-top:2px">{e_(who)}. {e_(su)}</div></td>
<td valign="top" align="right" style="white-space:nowrap;padding-left:10px"><a href="{u}" style="font:11px {SANS};letter-spacing:1px;text-transform:uppercase;color:{BLUE};text-decoration:none">Book &#8599;</a></td></tr></table></td></tr>'''
wk, sn = [e for e in pick if e[1] == "week"], [e for e in pick if e[1] == "soon"]
A = f'style="color:{GREY}"'
body = f'''<div style="background:#efede8;padding:24px 8px"><table align="center" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:{PAPER}"><tr><td style="padding:32px 36px 26px">
<table width="100%" cellpadding="0" cellspacing="0">
<tr><td style="padding-bottom:12px;border-bottom:1px solid {INK}"><table width="100%" cellpadding="0" cellspacing="0"><tr>
<td width="40" valign="middle" style="padding-right:10px"><img src="{cid(HERE / "img/logo.png")}" height="54" alt="" style="display:block;border:0;height:54px;width:auto"></td>
<td valign="middle" style="font:30px/1 {SERIF};color:{INK};padding-top:14px">Progress Events</td>
<td valign="bottom" align="right" style="font:10.5px {SANS};letter-spacing:1.5px;text-transform:uppercase;color:{GREY};padding-bottom:3px">No. 1 &middot; 10 December 2026</td></tr></table></td></tr>
<tr><td style="padding:22px 0 0"><img src="{cid(HERE / "img/banner.jpg")}" width="528" alt="Sketch of the London skyline with cranes" style="display:block;width:100%;height:auto;border:0"></td></tr>
<tr><td style="padding:18px 0 0;font:15px/1.6 {SANS};color:#33353a">Welcome to the first issue of the Progress Events email. Each week I hand-pick a few of the most interesting progress and growth events from the <a href="https://luma.com/progressevents" style="color:{BLUE}">Progress Events calendar</a>, mainly in London, and highlight anything to book early. We've got a good set this week, starting with our very own Christmas drinks on a boat.</td></tr>
{sh("This week", "12&ndash;18 December") + "".join(map(week, wk)) if wk else ""}
{sh("Coming up", "Book early") + "".join(map(soon, sn)) if sn else ""}
<tr><td style="padding:28px 0 0;font:16px/1.5 {SERIF};color:{INK}">The first one, the LFG Progress Salon, is one I run myself, so come and say hello.<br><br>Nathan</td></tr>
<tr><td style="padding:28px 0 0"><div style="border-top:1px solid {RULE};padding-top:12px;font:11.5px/1.7 {SANS};color:{SOFT}">You're getting this because you follow the Progress Events calendar on Luma: one calendar for every progress, growth and abundance event in London and the UK, drawn from about 40 organisations. Missing one? Let us know.<br>
<a href="https://luma.com/progressevents" {A}>Full calendar</a> &middot; <a href="https://nazzacode.github.io/friends-of-progress/" {A}>Friends of Progress</a> &middot; To unsubscribe, reply "unsubscribe".</div></td></tr>
</table></td></tr></table></div>'''
out.write_text(body)
for p in atts: print(f"sha256:{hashlib.sha256(p.read_bytes()).hexdigest()}:{p.resolve()}")
