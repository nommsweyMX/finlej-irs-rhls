#!/usr/bin/env python3
"""Build the Slides version of "ECP, one bite at a time" from the same content.py as the HTML deck.

    python3 build_slides.py                 writes ../build/slides/project/{deck.json,deck.css,slides/*.html}
    python3 build_slides.py --out DIR       writes somewhere else
    python3 build_slides.py --preview FILE [--local-fonts D]   also writes one page that shows every slide

The output is the set of content files a Slides deck keeps: an index, one shared stylesheet and one file
per slide. content.py is loaded with slides_parts.py and slides_graphics.py standing in for parts.py and
graphics.py, so the words, the order and the instructor cards are the same in both decks.

What differs from the HTML deck, because a slide is fixed, has no script and keeps text at 24px or more:
an instructor card is a box to type into; "what we know" and the source line are in the speaker notes;
a card that does not fit beside its content gets the next slide to itself; the operators slide is two.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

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
    slides.append(prep_slide())
    used = set()
    for s in slides:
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
    a = ap.parse_args()
    slides = build()
    out = pathlib.Path(a.out)
    (out / "project" / "slides").mkdir(parents=True, exist_ok=True)
    for old in (out / "project" / "slides").glob("*.html"):
        old.unlink()
    css = (HERE / "slides.css").read_text(encoding="utf-8")
    (out / "project" / "deck.css").write_text(css, encoding="utf-8")
    (out / "project" / "deck.json").write_text(json.dumps(index(slides), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for s in slides:
        (out / "project" / "slides" / f'{s["id"]}.html').write_text(section_html(s), encoding="utf-8")
    (out / "order.json").write_text(json.dumps([{"id": s["id"], "nav": s["nav"], "kind": s["kind"]} for s in slides], indent=1), encoding="utf-8")
    if a.preview:
        pathlib.Path(a.preview).write_text(preview(slides, css, a.local_fonts), encoding="utf-8")
    kinds = {}
    for s in slides:
        kinds[s["kind"]] = kinds.get(s["kind"], 0) + 1
    print(f"{out}  {len(slides)} slides  {len(P.ICARDS)} instructor cards  {kinds}")


if __name__ == "__main__":
    main()
