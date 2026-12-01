#!/usr/bin/env python3
"""Build "ECP, one bite at a time" into one self-contained HTML file.

    python3 build_deck.py                  writes ../../../artifacts/ECP_Bite_by_Bite_Training_Deck.html
    python3 build_deck.py --out FILE       writes somewhere else
    python3 build_deck.py --cards          lists the instructor cards and their ids
    python3 build_deck.py --local-fonts D  test builds only: load the Red Hat fonts from files under D

Standard library only. Text lives in content.py, the labs in labs.py, their web-UI track in clicks.py (drawn with
mockui.py), pictures in graphics.py, markup helpers in parts.py, look and behaviour in deck.css and deck.js.
"""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import clicks    # noqa: E402
import content   # noqa: E402
import graphics  # noqa: E402
import labs      # noqa: E402
import mockui    # noqa: E402
import parts     # noqa: E402
from parts import e, md  # noqa: E402

TITLE = "ECP, One Bite at a Time"
SUBTITLE = "IRS new-hire OpenShift enablement · December 1 to 3, 2026"
DEFAULT_OUT = HERE.parents[2] / "artifacts" / "ECP_Bite_by_Bite_Training_Deck.html"

# Colour tokens, written once and substituted into deck.css at the @LIGHT and @DARK marks.
LIGHT = """--ground:#FBF9F8; --surface:#FFFFFF; --surface-2:#F4EFED; --border:#E6DDDA; --border-strong:#CFC2BE;
  --ink:#1B1211; --ink-2:#54423E; --ink-3:#75615B;
  --accent:#CC0000; --accent-ink:#A30000; --accent-wash:#FBEAE8;
  --steel:#286C88; --steel-wash:#E7F1F5; --amber:#8A5A08; --amber-wash:#F8EFDC; --good:#1E7A55; --good-wash:#E3F2EB;
  --night:#1B1211; --night-edge:#1B1211; --night-line:#4A3A36; --on-night:#FBF9F8; --on-night-2:#D9CBC6; --night-accent:#FF8A7A;
  --red-ground:#CC0000; --on-red:#FFFFFF; --on-red-2:#FFE3DE;
  --shadow:0 1px 2px rgba(27,18,17,.06), 0 8px 28px -14px rgba(27,18,17,.28);
  --shadow-lift:0 2px 4px rgba(27,18,17,.08), 0 22px 48px -22px rgba(27,18,17,.42);"""
DARK = """--ground:#141010; --surface:#1E1817; --surface-2:#271F1D; --border:#382B28; --border-strong:#4E3C38;
  --ink:#F1E9E7; --ink-2:#C4B1AC; --ink-3:#A9968F;
  --accent:#FF5747; --accent-ink:#FF8A7A; --accent-wash:#3A1613;
  --steel:#6FBCD8; --steel-wash:#132A34; --amber:#E5AB4B; --amber-wash:#33260F; --good:#4FC1A0; --good-wash:#12352A;
  --night:#0C0908; --night-edge:#4E3C38; --night-line:#4A3A36; --on-night:#F1E9E7; --on-night-2:#C4B1AC; --night-accent:#FF8A7A;
  --red-ground:#B01C12; --on-red:#FFFFFF; --on-red-2:#FFE3DE;
  --shadow:0 1px 2px rgba(0,0,0,.5), 0 8px 28px -14px rgba(0,0,0,.8);
  --shadow-lift:0 2px 4px rgba(0,0,0,.55), 0 22px 48px -22px rgba(0,0,0,.95);"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@500..900'
         '&amp;family=Red+Hat+Mono:wght@400..700&amp;family=Red+Hat+Text:wght@400..700&amp;display=swap">')
ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' "
        "rx='6' fill='%23CC0000'/%3E%3Crect x='7' y='9' width='18' height='4' fill='%23fff'/%3E%3Crect x='7' y='15' "
        "width='12' height='4' fill='%23fff' opacity='.75'/%3E%3Crect x='7' y='21' width='7' height='4' fill='%23fff' "
        "opacity='.5'/%3E%3C/svg%3E")


def css(local_fonts=None):
    text = (HERE / "deck.css").read_text(encoding="utf-8")
    text = text.replace("/*@LIGHT*/", LIGHT).replace("/*@DARK*/", DARK)
    if local_fonts:
        d = pathlib.Path(local_fonts).resolve()
        faces = []
        for fam, pkg, rng in (("Red Hat Display", "red-hat-display", "300 900"), ("Red Hat Text", "red-hat-text", "300 700"),
                              ("Red Hat Mono", "red-hat-mono", "300 700")):
            f = d / pkg / "files" / f"{pkg}-latin-wght-normal.woff2"
            faces.append(f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:{rng};src:url("{f.as_uri()}") format("woff2")}}')
        text = "\n".join(faces) + "\n" + text
    return text


def slide_html(s, i, n):
    bite = f' data-bite="{s["bite"]}"' if s["bite"] else ""
    if s.get("bites"):
        bite += f' data-bites="{" ".join(s["bites"])}"'
    notes = f'<aside class="snotes"><b>Speaker notes</b>{e(s["notes"])}</aside>' if s["notes"] else ""
    return (f'<article class="slide {s["cls"]}" data-title="{e(s["nav"])}" data-group="{e(s["group"])}" '
            f'data-notes="{e(s["notes"])}"{bite} data-active="{"true" if i == 1 else "false"}" '
            f'aria-roledescription="slide" aria-label="Slide {i} of {n}: {e(s["nav"])}">'
            f'<div class="rule"></div>{s["inner"]}{notes}<span class="slidenum">{i:02d} / {n:02d}</span></article>')


def lablink(n):
    if n not in labs.LABS:
        return ""
    return (f'<a class="lablink" href="#lab{n:02d}">Lab {n:02d}: {e(labs.LABS[n]["title"])}'
            '<span aria-hidden="true"> ›</span></a>')


def labs_page():
    n = len(labs.LABS)
    moves = sum(len(f.frames) for f in clicks.FLOWS.values())
    o = ['<div class="page-intro"><span class="eyebrow">Hands-on track</span><h2>A lab for every bite</h2>'
         f"<p>{n} short labs, one for each bite, each with two tracks. <b>Terminal</b> shows what to type, what comes back, and "
         "the line that carries the answer: press <b>Show</b> to see the next command and type it yourself, or <b>Run</b> to run "
         "it for you. <b>Web UI clicks</b> does the same steps with the mouse: a drawing of the screen with the pointer on each "
         "click, one press of <b>Next</b> at a time, or <b>Play</b> to watch. After the last step a card gives the answer, why "
         "it matters, and what Red Hat does differently.</p>"
         '<p class="note amber"><b>The commands are real. The output is representative.</b> It shows a lab cluster on OpenShift 4.21 '
         "and was written from Red Hat’s course text, the ParksMap workshop and the <code>oc</code> source. Nothing was captured "
         "from ECP or any IRS system, so names, addresses, ages and versions will differ in yours.</p>"
         f'<p class="note amber"><b>The screens are drawings, not screenshots.</b> {moves} moves across the {n} labs. The web '
         "console’s menu, tab, button and field names come from the console’s 4.21 source, so they should match a 4.21 cluster; "
         "ECP may run another version. Screens of other sites are marked illustrative where their labels were not checked.</p>"
         '<p class="note">Run these in a lab or training cluster only. Never put IRS data, hostnames or configuration into '
         "a public sandbox or an AI tool.</p>"
         '<div class="tools"><div class="viewseg" role="group" aria-label="Track for every lab">'
         '<button type="button" id="labs-term" aria-pressed="true">All in the terminal</button>'
         '<button type="button" id="labs-ui" aria-pressed="false">All as web UI clicks</button></div>'
         '<button type="button" class="ghost" id="labs-open" aria-pressed="false">Show every step and answer</button>'
         "</div></div>"]
    for name, when, nums in content.STAGES:
        mine = [k for k in nums if k in labs.LABS]
        if not mine:
            continue
        o.append(f'<div class="pgroup"><header><h3>{e(name)}</h3><span class="eyebrow">{e(when)}</span></header>')
        o.extend(parts.lab_html(k) for k in mine)
        o.append("</div>")
    return "".join(o)


def bites_page():
    o = ['<div class="page-intro"><span class="eyebrow">The take-away</span><h2>All 28 bites</h2>'
         "<p>Tick a bite when you can prove it, not when you have read it. Ticks are kept in this browser only.</p>"
         '<p class="note">Practice in labs and training environments only. Never put IRS data, hostnames or configuration into '
         "a public sandbox or an AI tool.</p></div>"
         '<div class="progress"><span id="count">0 of 28 proved</span><div class="bar"><i id="fill"></i></div></div>']
    for name, when, nums in content.STAGES:
        o.append(f'<div class="pgroup"><header><h3>{e(name)}</h3><span class="eyebrow">{e(when)}</span></header>')
        for n in nums:
            b = parts.BITES[n]
            cmds = "".join(f" <code>{e(c)}</code>" for c in b["cmds"])
            o.append(f'<div class="pbite"><div class="top"><input type="checkbox" id="tick-b{n:02d}" data-bite="{n:02d}">'
                     f'<label for="tick-b{n:02d}"><span class="eyebrow">Bite {n}</span><h4>{md(b["title"])}</h4></label></div>'
                     f'<dl><dt>Learn</dt><dd>{md(b["learn"])}</dd><dt>Do</dt><dd>{md(b["do"])}{cmds}</dd>'
                     f'<dt>Prove</dt><dd>{md(b["prove"])}</dd><dt>Ask</dt><dd>{md(b["ask"])}</dd></dl>{lablink(n)}</div>')
        o.append("</div>")
    return "".join(o)


def instructor_page():
    cards = parts.ICARDS
    o = ['<div class="page-intro"><span class="eyebrow">For the instructor</span><h2>Cards for the instructor to answer</h2>'
         f"<p>{len(cards)} questions that only someone who knows this environment can answer. Each one also sits on its slide, "
         "and the two share one answer field. What you type stays in this browser: it is not sent anywhere and other viewers "
         "do not see it. Copy it out to share it.</p>"
         '<p class="note amber">Keep hostnames, addresses and anything sensitive out of these fields. Name the team or the queue, '
         "not the server.</p>"
         '<div class="tools"><button type="button" class="ghost" id="ans-copy">Copy all answers</button>'
         '<button type="button" class="ghost" id="ans-show" aria-pressed="false">Show as text</button>'
         '<button type="button" class="ghost" id="ans-clear">Clear answers</button></div>'
         '<textarea class="ansout" id="ans-out" readonly hidden aria-label="All answers as text"></textarea></div>']
    o.append('<div class="pgroup"><header><h3>Before December 1</h3><span class="eyebrow">Prep checklist</span></header>'
             '<div class="prep">')
    for i, text in enumerate(content.PREP, 1):
        o.append(f'<label class="check"><input type="checkbox" id="prep-{i:02d}" data-prep="p{i:02d}"><span>{md(text)}</span></label>')
    o.append("</div></div>")
    groups = []
    for c in cards:
        if c["group"] not in groups:
            groups.append(c["group"])
    for g in groups:
        mine = [c for c in cards if c["group"] == g]
        o.append(f'<div class="pgroup"><header><h3>{e(g)}</h3><span class="eyebrow">{len(mine)} cards</span></header>')
        o.extend(parts.icard_html(c, page=True) for c in mine)
        o.append("</div>")
    return "".join(o)


def build(local_fonts=None):
    parts.ANSWERS.update(content.ANSWERS)
    slides = content.slides()
    n = len(slides)
    missing = [k for k in range(1, parts.TOTAL_BITES + 1) if k not in parts.BITES]
    if missing:
        raise SystemExit(f"bites missing from content.py: {missing}")
    js = (HERE / "deck.js").read_text(encoding="utf-8")
    if "</script" in js.lower():
        raise SystemExit("deck.js must not contain a closing script tag")
    body = "".join(slide_html(s, i, n) for i, s in enumerate(slides, 1))
    shared = json.dumps(mockui.SHARED, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    fonts = "" if local_fonts else FONTS
    page = f"""<!DOCTYPE html>
<html lang="en" data-view="tell">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(SUBTITLE)}. {n} slides, 28 bites, {len(labs.LABS)} labs in the terminal and in the web UI, {len(parts.ICARDS)} cards for the instructor to answer.">
<link rel="icon" href="{ICON}">
{fonts}
<style>
{css(local_fonts)}
</style>
<noscript><style>.stage{{aspect-ratio:auto;overflow:visible}}.canvas{{position:static;width:auto;height:auto}}.slide{{display:flex!important;position:relative;inset:auto;margin-bottom:14px}}</style></noscript>
</head>
<body>
{graphics.DEFS}
<script type="application/json" id="click-shared">{shared}</script>
<div class="shell">
<aside class="rail">
<div class="brandmark"><div class="bars" aria-hidden="true"><i></i><i></i><i></i></div><h1>ECP, one bite at a time</h1><p class="sub">{e(SUBTITLE)}</p></div>
<div class="modes" role="group" aria-label="View"><button type="button" id="mode-deck" aria-pressed="true">Deck</button><button type="button" id="mode-bites" aria-pressed="false">Bites</button><button type="button" id="mode-labs" aria-pressed="false">Labs</button><button type="button" id="mode-inst" aria-pressed="false">Instructor</button></div>
<div class="railscroll"><nav id="railnav" aria-label="Slides"></nav></div>
<div class="railfoot"><span class="eyebrow" id="clock">01 / {n:02d}</span><div class="foottools"><button type="button" class="ghost" id="notesToggle" aria-pressed="false">Notes</button><button type="button" class="ghost" id="themeToggle">Dark</button></div></div>
</aside>
<main class="main">
<section id="deck" class="deckwrap" aria-label="Deck">
<div class="deckbar">
<span class="hint"><kbd>←</kbd> <kbd>→</kbd> move · <kbd>S</kbd> show or tell · <kbd>N</kbd> notes · <kbd>G</kbd> graphic · <kbd>L</kbd> lab · <kbd>F</kbd> present</span>
<div class="grp"><div class="viewseg" role="group" aria-label="How much each slide shows"><button type="button" id="view-show" aria-pressed="false" title="Slides only">Show</button><button type="button" id="view-tell" aria-pressed="true" title="Slides with sources and what we know">Tell</button></div>
<button type="button" class="ghost" id="gfxbtn" hidden>Graphic ⤢</button><button type="button" class="ghost" id="prev">← Prev</button><button type="button" class="ghost" id="next">Next →</button><button type="button" class="ghost" id="fs">Present</button></div>
</div>
<div class="stage" id="stage"><div class="canvas" id="canvas">{body}</div></div>
<div class="notes" id="notes" hidden><b>Speaker notes</b><span id="notesText"></span></div>
</section>
<section id="bites" class="page" aria-label="All bites" hidden>{bites_page()}</section>
<section id="labs" class="page labspage" aria-label="Labs" hidden>{labs_page()}</section>
<section id="inst" class="page" aria-label="Instructor cards" hidden>{instructor_page()}</section>
</main>
</div>
<div class="popout" id="popout" role="dialog" aria-modal="true" aria-labelledby="popout-title" hidden><div class="po-backdrop" data-close="1"></div><div class="po-panel"><div class="po-head"><h3 id="popout-title">Graphic</h3><button type="button" class="ghost" id="popout-close">Close</button></div><div class="po-body" id="popout-figure"></div></div></div>
<script>
{js}
</script>
</body>
</html>
"""
    return page, slides


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--local-fonts", default=None)
    ap.add_argument("--cards", action="store_true")
    a = ap.parse_args()
    page, slides = build(a.local_fonts)
    if a.cards:
        for c in parts.ICARDS:
            print(f'{c["id"]:16} {c["ref"]:16} {c["who"]:44} {c["q"]}')
        return
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    bites = sum(1 for s in slides if s["bite"])
    pictures = sum(1 for s in slides if "<figure" in s["inner"])
    print(f"{out}  {len(page.encode('utf-8')) / 1024:.0f} KB  {len(slides)} slides  {bites} bite slides  "
          f"{len(labs.LABS)} labs  {sum(len(f.frames) for f in clicks.FLOWS.values())} web-UI moves  "
          f"{len(parts.ICARDS)} instructor cards  {pictures} graphics")


if __name__ == "__main__":
    main()
