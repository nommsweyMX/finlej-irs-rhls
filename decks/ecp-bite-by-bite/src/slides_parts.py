"""Building blocks for the Slides deck: the same calls as parts.py, written in the Slides slide format.

build_slides.py loads this module under the name `parts`, so content.py builds either deck unchanged.
The Slides format is plain HTML on a fixed 1920 x 1080 slide: no script, no form fields, text at 24px
or larger, tables with plain-text cells. So an instructor card here is a box the instructor types into
in the Slides editor, and "what we know" and the source line move to the speaker notes.
"""
import html
import re

ICARDS = []   # every instructor card, in deck order
BITES = {}    # bite number -> dict(title, stage, learn, do, cmds, prove, ask, src)
ANSWERS = {}  # instructor card id -> answer to show in the card
TOTAL_BITES = 28

AMBER, STEEL, INK, RED = "#8A5A08", "#286C88", "#1B1211", "#A30000"
ANSWER_HINT = "Type the answer for this room here."


def e(s):
    return html.escape(str(s), quote=True)


def md(s):
    """Escape, then allow **bold**; `code` becomes bold, since a phrase inside a line keeps one typeface."""
    s = e(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`(.+?)`", r"<b>\1</b>", s)
    return s.replace("\n", "<br>")


def plain(s):
    """Table cells hold plain text."""
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", str(s))
    s = re.sub(r"`(.+?)`", r"\1", s)
    return e(s)


def tag(text, cls="tag"):
    return f'<p class="{cls}">{e(text)}</p>'


def card(title=None, text=None, items=None, cls="", tag=None):
    o = [f'<div class="card {cls}">']
    if tag:
        o.append(f'<p class="tag">{e(tag)}</p>')
    if title:
        o.append(f"<h3>{md(title)}</h3>")
    if text:
        o.append(f'<p class="ct">{md(text)}</p>')
    if items:
        o.append("<ul>" + "".join(f"<li>{md(i)}</li>" for i in items) + "</ul>")
    o.append("</div>")
    return "".join(o)


def cols(n, *cards, cls="", style=""):
    if style:   # the HTML deck's 1.75fr 1fr split; a little wider here so the longest command fits on one line
        style = "grid-template-columns:2fr 1fr"
    st = f' style="{style}"' if style else ""
    return f'<div class="cols c{n} {cls}"{st}>' + "".join(cards) + "</div>"


def note(text, cls=""):
    return f'<p class="note {cls}">{md(text)}</p>'


CHIP = "\x00chip:"


def chip(text, kind=""):
    """In a table cell a chip is coloured text: a cell cannot hold a pill."""
    return f"{CHIP}{kind}:{text}"


def table(headers, rows, cls="", widths=None):
    colour = {"t": INK, "s": STEEL, "p": INK, "e": AMBER}
    o = ['<div class="tw"><table><tr>']
    for i, h in enumerate(headers):
        w = f' style="width:{widths[i]}"' if widths else ""
        o.append(f"<th{w}>{e(h)}</th>")
    o.append("</tr>")
    for r in rows:
        o.append("<tr>")
        for c in r:
            if c.startswith(CHIP):
                kind, text = c[len(CHIP):].split(":", 1)
                o.append(f'<td style="color:{colour.get(kind, INK)}">{e(text)}</td>')
            else:
                o.append(f"<td>{plain(c)}</td>")
        o.append("</tr>")
    o.append("</table></div>")
    return "".join(o)


def pillars(rows):
    o = ['<div class="pillars">']
    for i, (t, p) in enumerate(rows, 1):
        last = " last" if i == len(rows) else ""
        o.append(f'<div class="pillar{last}"><p class="idx">{i}</p><h3>{md(t)}</h3><p class="px">{md(p)}</p></div>')
    o.append("</div>")
    return "".join(o)


ladder = pillars


def gfx(diagram, fill=True):
    return diagram


def term(title, lines):
    o = [f'<div class="term"><p class="ttl">{e(title)}</p>']
    for c, d in lines:
        o.append(f'<div class="ln"><p class="tc">$ {e(c)}</p><p class="td">{e(d)}</p></div>')
    o.append("</div>")
    return "".join(o)


def links(items):
    o = ['<div class="links">']
    for title, url, shown, desc in items:
        o.append(f'<div class="lk"><p class="lt"><a href="{e(url)}">{e(title)}</a></p>'
                 f'<p class="lu">{e(shown)}</p><p class="ld">{e(desc)}</p></div>')
    o.append("</div>")
    return "".join(o)


def stats(items):
    return ('<div class="stats">' + "".join(f'<div class="stat"><p class="sn">{e(n)}</p><p class="sc">{e(t)}</p></div>'
                                             for n, t in items) + "</div>")


def phases(rows):
    o = ['<div class="phases">']
    for name, when, bites, what, status in rows:
        o.append(f'<div class="phase"><div class="phead"><h3>{e(name)}</h3><p class="pw">{e(when)}</p></div>'
                 f'<div class="pbody"><p class="big">{e(bites)}</p><p class="pt">{md(what)}</p>'
                 f'<p class="pill{" s" if status == "Agreed" else ""}">{e(status)}</p></div></div>')
    o.append("</div>")
    return "".join(o)


def srcline(text):
    return ""


# ------------------------------------------------------------------------------ instructor cards
IC_OPEN, IC_CLOSE = "<!--icard:{}-->", "<!--/icard-->"


def icard_html(c):
    answer = ANSWERS.get(c["id"]) or ANSWER_HINT
    return (f'<div class="icard"><p class="tag">{e(c["label"])} · {e(c["who"])}</p>'
            f'<div class="irow"><h3>{md(c["q"])}</h3>'
            f'<div class="ians"><p class="ia">{md(answer)}</p></div></div></div>')


def icard(cid, q, who, hint=None, ref="", group="", label="Instructor to answer"):
    c = dict(id=cid, q=q, who=who, hint=hint, ref=ref, group=group, label=label)
    if not any(x["id"] == cid for x in ICARDS):
        ICARDS.append(c)
    # marked so build_slides.py can keep the card on its slide or give it a slide of its own
    return IC_OPEN.format(cid) + icard_html(c) + IC_CLOSE


def icards(*cards):
    return "".join(cards)


def checks(items):
    o = ['<div class="checks">']
    for n, text in items:
        o.append(f'<div class="check"><div class="cbox"></div><p class="cn">B{n:02d}</p><p class="cx">{md(text)}</p></div>')
    o.append("</div>")
    return "".join(o)


def bite4(learn, do, prove, ask, cmds=None, labels=("Learn", "Do", "Prove", "Ask")):
    c = "".join(f'<p class="cmd">{e(x)}</p>' for x in (cmds or []))
    return ('<div class="bite4">'
            f'<div class="bcell b1"><p class="tag">{labels[0]}</p><p class="bt">{md(learn)}</p></div>'
            f'<div class="bcell"><p class="tag">{labels[1]}</p><p class="bt">{md(do)}</p>{c}</div>'
            f'<div class="bcell prove"><p class="tag">{labels[2]}</p><p class="bt">{md(prove)}</p></div>'
            f'<div class="bcell"><p class="tag">{labels[3]}</p><p class="bt">{md(ask)}</p></div>'
            "</div>")


# ---------------------------------------------------------------------------------- slides
def _slide(nav, group, inner, notes="", cls="", bite=None, kind="content"):
    return dict(nav=nav, group=group, inner=inner, notes=notes, cls=cls, bite=bite, kind=kind)


def _head(eyebrow, title, lede=None):
    h = f'<div class="head"><p class="eyebrow">{e(eyebrow)}</p><h2>{md(title)}</h2>'
    if lede:
        h += f'<p class="lede">{md(lede)}</p>'
    return h + "</div>"


def std(nav, group, eyebrow, title, body, lede=None, notes="", cls=""):
    s = _slide(nav, group, _head(eyebrow, title, lede) + f'<div class="body">{body}</div>', notes)
    s.update(eyebrow=eyebrow, title=title, lede=lede, body=body)
    return s


def title_slide(nav, group, eyebrow, title, kicker, hosts, graphic, notes=""):
    pills = "".join(f'<p class="host{" first" if i == 0 else ""}">{e(h)}</p>' for i, h in enumerate(hosts))
    inner = ('<div class="tgrid"><div class="tleft">'
             f'<p class="eyebrow">{e(eyebrow)}</p><h1>{md(title)}</h1>'
             f'<p class="kicker">{md(kicker)}</p><div class="hosts">{pills}</div></div>'
             f"{graphic}</div>")
    return _slide(nav, group, inner, notes, "title", kind="title")


def statement(nav, group, eyebrow, title, lede, variant="red", notes=""):
    inner = f'<p class="eyebrow">{e(eyebrow)}</p><h1>{md(title)}</h1><p class="lede">{md(lede)}</p>'
    return _slide(nav, group, inner, notes, f"statement {variant}", kind="statement")


def divider(nav, group, eyebrow, title, lede, bite_numbers, notes=""):
    lst = "".join(f'<div class="bl"><p class="bn">B{n:02d}</p><p class="bt">{e(BITES[n]["title"])}</p></div>'
                  for n in bite_numbers)
    inner = (f'<p class="eyebrow">{e(eyebrow)}</p><h1>{md(title)}</h1><p class="lede">{md(lede)}</p>'
             f'<div class="blist">{lst}</div>')
    return _slide(nav, group, inner, notes, "divider", kind="divider")


def bite(n, group, card=None, notes=""):
    b = BITES[n]
    head = (f'<div class="head"><p class="eyebrow">{e(b["stage"])} · bite {n} of {TOTAL_BITES}</p>'
            f'<div class="bh"><p class="bnum">{n:02d}</p><h2>{md(b["title"])}</h2></div></div>')
    body = bite4(b["learn"], b["do"], b["prove"], b["ask"], b.get("cmds"))
    if card:
        body += icard(f"b{n:02d}", card["q"], card["who"], card.get("hint"), ref=f"Bite {n}", group=group)
    extra = f" Source: {b['src']}." if b.get("src") else ""
    return _slide(b["title"], group, head + f'<div class="body">{body}</div>', (notes + extra).strip(), "", f"{n:02d}", "bite")


def bite_pair(nav, group, eyebrow, numbers, extra="", notes=""):
    o, src = [], []
    for n in numbers:
        b = BITES[n]
        o.append(f'<div class="bpair"><div class="bh"><p class="bnum">{n:02d}</p><h3>{md(b["title"])}</h3></div>'
                 + bite4(b["learn"], b["do"], b["prove"], b["ask"], b.get("cmds")) + "</div>")
        if b.get("src"):
            src.append(f"bite {n}: {b['src']}")
    head = _head(eyebrow, nav)
    body = '<div class="bite2">' + "".join(o) + "</div>" + extra
    s = _slide(nav, group, head + f'<div class="body">{body}</div>',
               (notes + (" Sources: " + "; ".join(src) + "." if src else "")).strip(), "", None, "pair")
    s.update(eyebrow=eyebrow, title=nav, numbers=list(numbers))
    return s
