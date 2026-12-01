#!/usr/bin/env python3
"""Build the Slides version of "ECP, one bite at a time" from the same content.py as the HTML deck.

    python3 build_slides.py                 writes ../build/slides/project/{deck.json,deck.css,slides/*.html}
    python3 build_slides.py --out DIR       writes somewhere else
    python3 build_slides.py --preview FILE [--local-fonts D]   also writes one page that shows every slide
    python3 build_slides.py --index FILE    keep a deck's own index: only new slides are added to its order

The output is the set of content files a Slides deck keeps: an index, one shared stylesheet and one file
per slide. content.py is loaded with slides_parts.py and slides_graphics.py standing in for parts.py and
graphics.py, so the words, the order and the instructor cards are the same in both decks.

What differs from the HTML deck, because a slide is fixed, has no script and keeps text at 24px or more:
an instructor card is a box to type into; "what we know" and the source line are in the speaker notes;
a card that does not fit beside its content gets the next slide to itself; the operators slide is two;
and each lab is two still slides after its bite: the commands with the lines that carry the answer, then the
same steps by mouse as a path of clicks. The pointer that moves from click to click is in the HTML deck.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import clicks           # noqa: E402
import labs             # noqa: E402
import mockui           # noqa: E402
import slides_graphics  # noqa: E402
import slides_parts     # noqa: E402

sys.modules["parts"] = slides_parts
sys.modules["graphics"] = slides_graphics
import content          # noqa: E402

P = slides_parts
DECK_TITLE = "ECP Bite by Bite — Training Deck (Dec 1–3, 2026)"
DEFAULT_OUT = HERE.parent / "build" / "slides"
IC = re.compile(r"<!--icard:(.+?)-->(.*?)<!--/icard-->", re.S)
NOTE = re.compile(r'<p class="note[^"]*">(.*?)</p>', re.S)

INLINE_CARDS = {"One fix, three roads", "Day 3 proof"}      # besides the bite slides
NOTE_TO_NOTES = {"How a login gets its powers"}               # the on-slide note moves to the speaker notes
LEDE_TO_NOTES = {"One fix, three roads"}                      # the line under the title moves to the speaker notes
LEDE = re.compile(r'<p class="lede">(.*?)</p>', re.S)
SECTIONS = [
    ("Start", "Why this training exists, the five rules, and how a bite works."),
    ("Day 1 · Get in the door", "Accounts, portals and where answers live: bites 1 to 8."),
    ("Day 2 · See it run", "Building blocks, then a full deployment in the lab: bites 9 to 14."),
    ("Day 3 · When it breaks", "Troubleshooting, who owns what, and support cases: bites 15 to 19."),
    ("Homework · Make it stick", "Five self-paced bites with a weekly check-in: bites 20 to 24."),
    ("Level up", "From running applications to administering the platform: bites 25 to 28."),
    ("Wrap-up", "The rest of the library, who to ask, and vendor resources."),
]
FACES = {
    "red-hat-display": {"family": "Red Hat Display",
                        "href": "https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@500..900&display=swap"},
    "red-hat-text": {"family": "Red Hat Text",
                     "href": "https://fonts.googleapis.com/css2?family=Red+Hat+Text:wght@400..700&display=swap"},
    "red-hat-mono": {"family": "Red Hat Mono",
                     "href": "https://fonts.googleapis.com/css2?family=Red+Hat+Mono:wght@400..700&display=swap"},
}


def card(cid):
    return next(c for c in P.ICARDS if c["id"] == cid)


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def card_slide(src, c):
    answer = P.ANSWERS.get(c["id"]) or P.ANSWER_HINT
    inner = (f'<div class="head"><p class="eyebrow">{P.e(c["label"])} · {P.e(c["ref"])}</p><h2>{P.md(c["q"])}</h2>'
             f'<p class="who">Who answers: {P.e(c["who"])}</p></div>'
             f'<div class="body"><div class="ians"><p class="ia">{P.md(answer)}</p></div></div>')
    notes = ("What we know: " + c["hint"]) if c.get("hint") else "Nothing is on record for this one: the answer is the instructor’s."
    return dict(nav="For the instructor: " + c["ref"], group=src["group"], inner=inner, notes=notes, cls="cardslide",
                bite=None, kind="card")


def cards_table(cards):
    poll = all(c["label"] != "Instructor to answer" for c in cards)
    if poll:
        return P.table(["Question", "What the room said"], [[c["q"], ""] for c in cards], widths=["58%", "42%"])
    return P.table(["Question", "Who answers", "Answer"], [[c["q"], c["who"], P.ANSWERS.get(c["id"], "")] for c in cards],
                   widths=["46%", "20%", "34%"])


def hints(cards):
    h = [f'{c["q"]} {c["hint"]}' for c in cards if c.get("hint")]
    return (" What we know: " + " ".join(h)) if h else ""


def expand(s):
    """One slide of the shared content becomes one or two Slides slides."""
    if s["nav"] == "The platform’s own playbook":
        i = s["body"].index('<div class="tw">')
        a = P.std(s["nav"], s["group"], s["eyebrow"], s["title"], s["body"][:i] +
                  P.note("An operator is this loop, written as software. On ECP the operators that run the platform belong "
                         "to the platform team: read their status, report what you see, and do not change them."),
                  lede="Every operator does the same three things, for one part of the platform.",
                  notes="DO180 section 2.5: operators automate the tasks that keep a cluster healthy; cluster operators "
                        "are installed by default and managed by the Cluster Version Operator.")
        b = P.std("Six operators", s["group"], s["eyebrow"], "Six operators the platform team runs", s["body"][i:],
                  notes=s["notes"])
        return [a, b]
    inner, notes = s["inner"], s["notes"]
    if s["nav"] in NOTE_TO_NOTES:
        found = NOTE.findall(inner)
        inner = NOTE.sub("", inner)
        notes = (notes + " " + " ".join(strip_tags(f) for f in found)).strip()
    if s["nav"] in LEDE_TO_NOTES:
        found = LEDE.findall(inner)
        inner = LEDE.sub("", inner)
        notes = (" ".join(strip_tags(f) for f in found) + " " + notes).strip()
    cards = [card(m.group(1)) for m in IC.finditer(inner)]
    if s["kind"] == "pair" and len(cards) > 1 and inner.count('class="bpair"') == 1:
        # one bite and its cards: the cards become a table on the same slide
        done = []

        def swap(m):
            if done:
                return ""
            done.append(1)
            return '<p class="tag">Instructor to answer</p>' + cards_table(cards)
        return [{**s, "inner": IC.sub(swap, inner), "notes": (notes + hints(cards)).strip()}]
    if not cards:
        return [{**s, "inner": inner, "notes": notes}]
    if s["kind"] == "bite" or s["nav"] in INLINE_CARDS:
        return [{**s, "inner": IC.sub(lambda m: m.group(2), inner), "notes": (notes + hints(cards)).strip()}]
    inner = IC.sub("", inner)
    if '<div class="body"></div>' in inner:        # the slide was only cards: they become its table
        inner = inner.replace('<div class="body"></div>', f'<div class="body">{cards_table(cards)}</div>')
        return [{**s, "inner": inner, "notes": (notes + hints(cards)).strip()}]
    first = {**s, "inner": inner, "notes": notes}
    if len(cards) == 1:
        return [first, card_slide(s, cards[0])]
    head = (f'<div class="head"><p class="eyebrow">Instructor to answer · {P.e(cards[0]["ref"])}</p>'
            f'<h2>{P.e(cards[0]["ref"])}: for the instructor to answer</h2></div>')
    table = dict(nav="For the instructor: " + cards[0]["ref"], group=s["group"],
                 inner=head + f'<div class="body">{cards_table(cards)}</div>',
                 notes=hints(cards).strip() or "Type the answers into the table.", cls="", bite=None, kind="cards")
    return [first, table]


TERM_COLS = 108     # characters of 24px mono that fit across the terminal box (it holds 111)
FACET_COLS = 43     # characters of 24px text on one line of an answer box, an estimate checked in the preview
WRAP_ROWS = 3       # a long line of output may fold over this many rows before it is cut
ROWS_BACK = {9: 1}  # labs whose answer boxes run a line longer than the estimate: terminal rows to give back


def _line(text):
    """One line of output as (text, rows, folds). A line too long for the box folds, with its runs of spaces closed up."""
    if len(text) <= TERM_COLS - 2:
        return (text, 1, False)
    text = re.sub(r"\s+", " ", text).strip()
    limit = WRAP_ROWS * (TERM_COLS - 6)
    if len(text) > limit:
        text = text[:limit].rstrip() + "…"
    return (text, -(-(len(text) + 2) // (TERM_COLS - 6)), True)


def lab_rows(lab, budget):
    """The terminal of a lab slide: every command, then as much of the output as fits, in this order:
    the answer lines a step keeps together, the other answer lines one step at a time, the headings of
    tables, and last the plain lines around them. Lines stay in the order the command printed them."""
    steps = []
    for s in lab["steps"]:
        mark = "→ " if s["act"] else "$ "
        out = [dict(cls=c, line=_line(t), on=False) for c, t in s["out"]]
        hl = [o for o in out if o["cls"] == "hl"]
        table = bool(hl) and not s["wrap"] and out[0]["cls"] == "" and out[0]["line"][0].strip() and out[0]["line"][0] == out[0]["line"][0].upper()
        steps.append(dict(mark=mark, cmd=s["cmd"], rows=-(-len(mark + s["cmd"]) // TERM_COLS), out=out, hl=hl,
                          head=out[0] if table else None, keep=s.get("keep", 1)))
    used = sum(st["rows"] for st in steps)

    def take(o):
        nonlocal used
        if o["on"] or used + o["line"][1] > budget:
            return False
        o["on"] = True
        used += o["line"][1]
        return True

    for st in steps:
        for o in st["hl"][:st["keep"]]:
            take(o)
    for k in range(max((len(st["hl"]) for st in steps), default=0)):
        for st in steps:
            if k < len(st["hl"]) and all(o["on"] for o in st["hl"][:k]):
                take(st["hl"][k])
    for st in steps:
        if st["head"] and any(o["on"] for o in st["hl"]):
            take(st["head"])
    for st in steps:                                   # room left: the plain lines, while they still fit
        for o in st["out"]:
            if o["cls"] == "" and o["line"][0].strip() and not o["line"][2]:
                if not take(o):
                    break
    rows = []
    for st in steps:
        rows.append(("c", st["mark"], st["cmd"]))
        for o in st["out"]:
            if o["on"]:
                kind = ("hl" if o["cls"] == "hl" else "dim") + ("w" if o["line"][2] else "")
                rows.append((kind, "> " if o["cls"] == "hl" else "  ", o["line"][0]))
    return rows, used


def lab_slide(n, group):
    lab, b = labs.LABS[n], P.BITES[n]
    flines = max(-(-len(lab[k]) // FACET_COLS) for k in ("answer", "why", "rh"))
    budget = int((824 - 85 - 28 - 24 - (77 + flines * 30.3) - 46 - 24) // 31.7)    # 24px kept spare
    budget -= ROWS_BACK.get(n, 0)
    rows, used = lab_rows(lab, budget)
    term = []
    for kind, mark, text in rows:
        if kind == "c":
            term.append(f'<p class="tl c"><span class="ps">{P.e(mark)}</span>{P.e(text)}</p>')
        elif kind.endswith("w"):
            term.append(f'<p class="tl {kind[:-1]} w">{P.e(mark + text)}</p>')
        else:
            term.append(f'<p class="tl {kind}">{P.e(mark + text).replace(" ", chr(160))}</p>')
    facets = "".join(f'<div class="lf {cls}"><p class="tag">{tag}</p><p class="lx">{P.md(lab[key])}</p></div>'
                     for cls, tag, key in (("ans", "The answer", "answer"), ("why", "Why it matters", "why"),
                                           ("rh", "What Red Hat does differently", "rh")))
    inner = (f'<div class="head"><p class="eyebrow">Lab {n:02d} · bite {n} · representative output · {P.e(lab["access"])}</p>'
             f'<h3>{P.md(lab["title"])}</h3></div>'
             f'<div class="body"><div class="lterm">{"".join(term)}</div><div class="lfacets">{facets}</div></div>')
    steps = " ".join(f'{i}. {s["cmd"]} {s["read"]}' for i, s in enumerate(lab["steps"], 1))
    notes = (f'Lab for bite {n}: {b["title"]}. {lab["goal"]} Where: {lab["where"]}. Who can run it: {lab["access"]}. '
             f'Steps and what each shows: {steps} '
             "The commands are real. The output is representative of a lab cluster on OpenShift 4.21 and was not captured "
             "from ECP or any IRS system; the slide shows only the lines that carry the answer, and the Labs view of the HTML "
             f'deck shows every line. On ECP, ask: {b["ask"]} Checked against: {lab["src"]}.')
    return dict(nav=f'Lab {n:02d}: {lab["title"]}', group=group, inner=inner, notes=notes, cls="labslide", bite=None, kind="lab",
                id=f"lab-{n:02d}", rows=used, budget=budget)


CHIP_COLS = 38      # a label on a click-path slide is cut in the middle beyond this many characters
CMD_COLS = 26       # characters of 24px mono that fit in the first column of a click-path slide
SEE_ROWS = 2        # answer lines shown per step


def _short(text, limit=CHIP_COLS):
    return text if len(text) <= limit else text[:limit // 2] + "…" + text[-(limit // 2 - 1):]


def _chip_kind(f):
    """How a move is drawn: in the navigation, a button, typed, or plain for anything else on the page."""
    if f["k"] == "type":
        return "uityped"
    if f["h"].startswith(("nav", "pd:")):
        return "uinav"
    return "uibtn" if f["h"].startswith("btn:") else ""


def ui_slide(n, group):
    """The lab's web-UI track as a still: one row per step, the moves in order, and the line to read."""
    fl, lab, b = clicks.FLOWS[n], labs.LABS[n], P.BITES[n]
    rows, said = [], []
    for k, ph in enumerate(fl.phases):
        fr = [f for f in fl.frames if f["p"] == k]
        moves = [f for f in fr if f["k"] in ("click", "type") and f["chip"]]
        chips = ph.get("b") or [(_short(f["chip"]), _chip_kind(f)) for f in moves]
        chips = [c if isinstance(c, tuple) else (c, "") for c in chips]
        if chips:
            # Slides keeps a pill only as a block of its own, so each label is a <p> in a row that wraps;
            # a label after the first sits in a pair with its arrow, so a line never ends on an arrow
            pills = [f'<p class="uichip{" " + kind if kind else ""}">{P.e(text)}</p>' for text, kind in chips]
            path = pills[0] + "".join(f'<div class="uistep"><p class="uisep">›</p>{x}</div>' for x in pills[1:])
            mid = f'<div class="uichips">{path}</div>'
        else:
            first = next((f for f in fr if f["k"] in ("note", "look")), None)
            mid = f'<p class="uinone">{mockui.md(first["c"]) if first else ""}</p>'
        see = [s[3:] for f in fr for s in f["see"] if s.startswith("!! ")][:SEE_ROWS]
        right = "".join(f'<p class="uisee">{P.e(s)}</p>' for s in see)
        right = f'<div class="uiread">{right}</div>' if right else ""
        cmd = f'<p class="uicmd">{P.e(_short(ph["c"], CMD_COLS)).replace(" ", chr(160))}</p>' if ph["c"] else ""
        rows.append(f'<div class="uirow"><div class="uiwhat"><p class="uit">{k + 1} · {P.e(ph["t"])}</p>{cmd}</div>'
                    f'{mid}{right}</div>')
        steps = " ".join(f'{i}. {mockui.plain(f["c"])}' for i, f in enumerate(fr, 1))
        said.append(f'{ph["t"]}' + (f' (in place of {ph["c"]})' if ph["c"] else "") + f': {steps}')
    key = ('<div class="uikey"><p class="uichip uinav">in the navigation</p><p class="uichip">on the page</p>'
           '<p class="uichip uibtn">a button</p><p class="uichip uityped">you type</p>'
           '<p class="uisee">what you read</p></div>')
    by = "the site’s labels were not checked" if not fl.checked else "names from the product’s source"
    inner = (f'<div class="head"><p class="eyebrow">Lab {n:02d} · bite {n} · the same steps by mouse · {by}</p>'
             f'<h3>{P.md(lab["title"])}</h3></div>'
             f'<div class="body"><div class="uirows">{"".join(rows)}</div>{key}</div>')
    notes = (f'Lab {n} for bite {n}, done with the mouse instead of the terminal. {" ".join(said)} '
             f'What these names rest on: {fl.basis} The pointer that moves from click to click, on a drawing of each screen, '
             "is in the Labs view of the HTML deck: choose Web UI clicks on the lab.")
    return dict(nav=f'Lab {n:02d} by mouse: {lab["title"]}', group=group, inner=inner, notes=notes, cls="uislide", bite=None, kind="labui",
                id=f"lab-{n:02d}-ui", moves=sum(1 for f in fl.frames if f["k"] in ("click", "type")))


def prep_slide():
    rows = "".join(f'<div class="check wide"><div class="cbox"></div><p class="cx">{P.md(t)}</p></div>' for t in content.PREP)
    inner = ('<div class="head"><p class="eyebrow">For the instructor · hidden when presenting</p>'
             '<h2>Before December 1</h2></div>'
             f'<div class="body"><div class="checks">{rows}</div></div>')
    return dict(nav="Before December 1", group="Wrap-up", inner=inner, cls="", bite=None, kind="prep", hidden=True,
                notes="The prep checklist from the Instructor view of the HTML deck. This slide is hidden: it shows in the "
                      "editor and is skipped when presenting.")


def slug(text, used):
    base = re.sub(r"[^a-z0-9]+", "-", text.lower().replace("’", "")).strip("-")[:48] or "slide"
    s, n = base, 2
    while s in used:
        s, n = f"{base}-{n}", n + 1
    used.add(s)
    return s


def build():
    P.ANSWERS.update(content.ANSWERS)
    slides = []
    for s in content.slides():
        slides.extend(expand(s))
        # a lab slide follows its bite; a slide that carries two bites is followed by both labs
        numbers = [int(s["bite"])] if s["kind"] == "bite" else s.get("numbers", []) if s["kind"] == "pair" else []
        for n in numbers:
            if n in labs.LABS:
                slides.append(lab_slide(n, s["group"]))
                if n in clicks.FLOWS:
                    slides.append(ui_slide(n, s["group"]))
    slides.append(prep_slide())
    used = {s["id"] for s in slides if s.get("id")}
    for s in slides:
        if not s.get("id"):
            s["id"] = slug("title" if s["kind"] == "title" else (f'bite-{s["bite"]}' if s["bite"] else s["nav"]), used)
    return slides


def section_html(s):
    notes = P.e(s["notes"])[:3990]
    cls = f' class="{s["cls"]}"' if s["cls"] else ""
    hidden = " hidden" if s.get("hidden") else ""
    return f'<section id="{s["id"]}"{cls}{hidden}>\n{s["inner"]}\n<aside>{notes}</aside>\n</section>\n'


def index(slides):
    sections, seen = {}, []
    for s in slides:
        if s["group"] not in seen:
            seen.append(s["group"])
            sections[f"s{len(seen)}"] = {"description": dict(SECTIONS)[s["group"]], "start": s["id"]}
    return {"v": 5, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
            "lists": "css", "format": {"v": 1, "shared": ["project/deck.css"]}, "title": DECK_TITLE, "cover": slides[0]["id"],
            "order": [s["id"] for s in slides], "sections": sections, "faces": FACES, "designSystems": []}


def merge_index(live, slides):
    """A deck's own index with the slides it does not list yet placed after the slide they follow in the build.
    Everything else in the index, and the order people gave its slides, stays as it is."""
    order, anchor = list(live.get("order", [])), None
    for s in slides:
        if s["id"] in order:
            anchor = s["id"]
            continue
        order.insert(order.index(anchor) + 1 if anchor in order else len(order), s["id"])
        anchor = s["id"]
    return {**live, "order": order}


PREVIEW_CSS = """* { margin: 0 }
body { font: 32px/1.2 sans-serif; background: #777 }
body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate; margin-bottom: 20px }
aside, noscript { display: none !important }
h1 { font-size: 96px; font-weight: 600 }
h2 { font-size: 64px; font-weight: 600 }
h3 { font-size: 44px; font-weight: 600 }
p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty }
table { width: 100%; border-collapse: separate; border-spacing: 0; border: solid #0003; border-width: 2px 0 0 2px }
th, td { padding: .35em .6em; text-align: left; border: solid #0003; border-width: 0 2px 2px 0 }
x-shape, x-icon, x-embed { display: block }
x-connector { display: none }
"""
# Preview only: Slides draws connectors itself. This draws them the way its reference describes, to check geometry.
PREVIEW_JS = """
document.querySelectorAll('x-connector').forEach(function(c){
  var g = function(k){ return parseFloat(c.getAttribute(k)); };
  var x1 = g('x1'), y1 = g('y1'), x2 = g('x2'), y2 = g('y2'), r = c.getAttribute('route') || 'straight';
  var pts = [[x1, y1]];
  if(r === 'hv') pts.push([x2, y1]);
  else if(r === 'vh') pts.push([x1, y2]);
  else if(r === 'elbow'){ if(Math.abs(x2 - x1) >= Math.abs(y2 - y1)){ var xm = (x1 + x2) / 2; pts.push([xm, y1], [xm, y2]); } else { var ym = (y1 + y2) / 2; pts.push([x1, ym], [x2, ym]); } }
  pts.push([x2, y2]);
  var cs = getComputedStyle(c), col = cs.color, w = parseFloat(cs.borderTopWidth) || 2, dash = cs.borderTopStyle === 'dashed';
  var head = c.getAttribute('head') || 'end';
  var a = pts[pts.length - 2], b = pts[pts.length - 1], ang = Math.atan2(b[1] - a[1], b[0] - a[0]), L = w * 4;
  var end = head === 'none' ? b : [b[0] - Math.cos(ang) * L * 0.8, b[1] - Math.sin(ang) * L * 0.8];
  var line = pts.slice(0, -1).concat([end]).map(function(p){ return p.join(','); }).join(' ');
  var tri = [[b[0], b[1]], [b[0] - Math.cos(ang - 0.45) * L * 1.3, b[1] - Math.sin(ang - 0.45) * L * 1.3], [b[0] - Math.cos(ang + 0.45) * L * 1.3, b[1] - Math.sin(ang + 0.45) * L * 1.3]].map(function(p){ return p.join(','); }).join(' ');
  var s = '<svg style="position:absolute;left:0;top:0;overflow:visible;pointer-events:none" width="1" height="1"><polyline points="' + line + '" fill="none" stroke="' + col + '" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round"' + (dash ? ' stroke-dasharray="12 10"' : '') + '/>' + (head === 'none' ? '' : '<polygon points="' + tri + '" fill="' + col + '"/>') + '</svg>';
  c.insertAdjacentHTML('afterend', s);
});
document.documentElement.setAttribute('data-ready', '1');
"""


def preview(slides, css, local_fonts=None):
    faces = ""
    if local_fonts:
        d = pathlib.Path(local_fonts).resolve()
        for fam, pkg, rng in (("Red Hat Display", "red-hat-display", "300 900"), ("Red Hat Text", "red-hat-text", "300 700"),
                              ("Red Hat Mono", "red-hat-mono", "300 700")):
            f = d / pkg / "files" / f"{pkg}-latin-wght-normal.woff2"
            faces += f'@font-face{{font-family:"{fam}";font-weight:{rng};src:url("{f.as_uri()}") format("woff2")}}\n'
    body = "".join(section_html(s).replace(" hidden>", ">") for s in slides)
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Slides preview</title>'
            f"<style>{faces}{PREVIEW_CSS}\n{css}</style></head><body>{body}<script>{PREVIEW_JS}</script></body></html>")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--preview", default=None)
    ap.add_argument("--local-fonts", default=None)
    ap.add_argument("--index", default=None)
    a = ap.parse_args()
    slides = build()
    out = pathlib.Path(a.out)
    (out / "project" / "slides").mkdir(parents=True, exist_ok=True)
    for old in (out / "project" / "slides").glob("*.html"):
        old.unlink()
    css = (HERE / "slides.css").read_text(encoding="utf-8")
    (out / "project" / "deck.css").write_text(css, encoding="utf-8")
    idx = merge_index(json.loads(pathlib.Path(a.index).read_text(encoding="utf-8")), slides) if a.index else index(slides)
    (out / "project" / "deck.json").write_text(json.dumps(idx, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for s in slides:
        (out / "project" / "slides" / f'{s["id"]}.html').write_text(section_html(s), encoding="utf-8")
    (out / "order.json").write_text(json.dumps([{"id": s["id"], "nav": s["nav"], "kind": s["kind"]} for s in slides], indent=1), encoding="utf-8")
    if a.preview:
        pathlib.Path(a.preview).write_text(preview(slides, css, a.local_fonts), encoding="utf-8")
    kinds = {}
    for s in slides:
        kinds[s["kind"]] = kinds.get(s["kind"], 0) + 1
    print(f"{out}  {len(slides)} slides  {len(P.ICARDS)} instructor cards  {kinds}")
    tight = [f'{s["id"]} {s["rows"]}/{s["budget"]}' for s in slides if s["kind"] == "lab" and s["rows"] > s["budget"]]
    if tight:
        print("lab slides with more terminal rows than the estimate allows:", ", ".join(tight))


if __name__ == "__main__":
    main()
