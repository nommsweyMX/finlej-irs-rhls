"""HTML building blocks for the ECP bite-by-bite deck."""
import html
import json
import re

import clicks
import labs
import mockui

ICARDS = []   # every instructor card, in deck order: dict(id, ref, group, q, who, hint, label)
BITES = {}    # bite number -> dict(title, stage, learn, do, cmds, prove, ask, src)
ANSWERS = {}  # instructor card id -> answer baked into the page (filled from content.ANSWERS)
TOTAL_BITES = 28


def e(s):
    return html.escape(str(s), quote=True)


def md(s):
    """Escape, then allow **bold**, `code` and a line break."""
    s = e(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s.replace("\n", "<br>")


def card(title=None, text=None, items=None, cls="", tag=None):
    o = [f'<div class="card {cls}">']
    if tag:
        o.append(f'<span class="tag">{e(tag)}</span>')
    if title:
        o.append(f"<h4>{md(title)}</h4>")
    if text:
        o.append(f"<p>{md(text)}</p>")
    if items:
        o.append("<ul>" + "".join(f"<li>{md(i)}</li>" for i in items) + "</ul>")
    o.append("</div>")
    return "".join(o)


def cols(n, *cards, cls="", style=""):
    st = f' style="{style}"' if style else ""
    return f'<div class="cols c{n} {cls}"{st}>' + "".join(cards) + "</div>"


def note(text, cls=""):
    return f'<p class="note {cls}">{md(text)}</p>'


def table(headers, rows, cls="", widths=None):
    o = [f'<div class="tablewrap"><table class="grid {cls}">']
    if widths:
        o.append("<colgroup>" + "".join(f'<col style="width:{w}">' for w in widths) + "</colgroup>")
    o.append("<thead><tr>" + "".join(f"<th>{e(h)}</th>" for h in headers) + "</tr></thead><tbody>")
    for r in rows:
        o.append("<tr>" + "".join(f"<td>{c if c.startswith('<span') else md(c)}</td>" for c in r) + "</tr>")
    o.append("</tbody></table></div>")
    return "".join(o)


def chip(text, kind=""):
    return f'<span class="chip {kind}">{e(text)}</span>'


def pillars(rows):
    o = []
    for i, (t, p) in enumerate(rows, 1):
        o.append(f'<div class="pillar"><span class="idx">{i}</span><h4>{md(t)}</h4><p>{md(p)}</p></div>')
    return "<div>" + "".join(o) + "</div>"


def ladder(rows):
    o = []
    for i, (t, p) in enumerate(rows, 1):
        o.append(f'<div class="step"><span class="idx">{i}</span><h4>{md(t)}</h4><p>{md(p)}</p></div>')
    return '<div class="ladder">' + "".join(o) + "</div>"


def gfx(svg, fill=True):
    """A diagram. The svg carries role="img" and an aria-label that states what it shows."""
    return f'<figure class="gfx{" fill" if fill else ""}">{svg}</figure>'


def term(title, lines):
    o = [f'<div class="term"><div class="term-bar"><span class="dots"><i></i><i></i><i></i></span>'
         f'<span class="who">{e(title)}</span></div><div class="screen">']
    for c, d in lines:
        o.append(f'<div class="ln"><span class="c">{e(c)}</span><span class="d">{e(d)}</span></div>')
    o.append("</div></div>")
    return "".join(o)


def links(items):
    o = ['<div class="links">']
    for title, url, shown, desc in items:
        o.append(f'<a href="{e(url)}" target="_blank" rel="noopener"><b>{e(title)}</b>'
                 f"<span>{e(shown)}</span><i>{e(desc)}</i></a>")
    o.append("</div>")
    return "".join(o)


def stats(items):
    return '<div class="stats">' + "".join(f"<div class=\"stat\"><b>{e(n)}</b><span>{e(t)}</span></div>" for n, t in items) + "</div>"


def srcline(text):
    return f'<p class="srcline tell">Source: {e(text)}</p>'


def icard_html(c, page=False):
    """One instructor card. The answer field is shared, by data-ans, between the slide and the Instructor view."""
    hint = (f'<p class="hint{"" if page else " tell"}"><b>What we know</b>{md(c["hint"])}</p>' if c.get("hint") else "")
    ref = f' data-ref="{e(c["ref"])}"' if page else ""
    fid = f'ans-{c["id"]}-{"p" if page else "s"}'
    return (f'<div class="icard"{ref}><div class="ihead"><span class="tag">{e(c["label"])}</span>'
            f'<span class="who">{e(c["ref"]) + " · " if page else ""}{e(c["who"])}</span></div>'
            f'<p class="q">{md(c["q"])}</p>'
            f'<textarea id="{e(fid)}" data-ans="{e(c["id"])}" rows="2" aria-label="{e(c["label"])}: {e(c["q"])}" '
            f'placeholder="Type the answer for this room. It stays in this browser.">{e(ANSWERS.get(c["id"], ""))}</textarea>'
            f'{hint}</div>')


def icard(cid, q, who, hint=None, ref="", group="", label="Instructor to answer"):
    c = dict(id=cid, q=q, who=who, hint=hint, ref=ref, group=group, label=label)
    if not any(x["id"] == cid for x in ICARDS):
        ICARDS.append(c)
    return icard_html(c)


def checks(items):
    o = ['<div class="checks">']
    for n, text in items:
        o.append(f'<label class="check"><input type="checkbox" id="chk-b{n:02d}" data-bite="{n:02d}"><b>B{n:02d}</b>'
                 f"<span>{md(text)}</span></label>")
    o.append("</div>")
    return "".join(o)


def bite4(learn, do, prove, ask, cmds=None, labels=("Learn", "Do", "Prove", "Ask")):
    c = "".join(f'<code class="cmd">{e(x)}</code>' for x in (cmds or []))
    return ('<div class="bite4">'
            f'<div class="bcell"><span class="tag">{labels[0]}</span><p>{md(learn)}</p></div>'
            f'<div class="bcell"><span class="tag">{labels[1]}</span><p>{md(do)}</p>{c}</div>'
            f'<div class="bcell prove"><span class="tag">{labels[2]}</span><p>{md(prove)}</p></div>'
            f'<div class="bcell"><span class="tag">{labels[3]}</span><p>{md(ask)}</p></div>'
            "</div>")


def icards(*cards):
    """Several instructor cards side by side."""
    return '<div class="icards">' + "".join(cards) + "</div>"


def phases(rows):
    """The path: one column per stage. rows = (name, when, bites, what, status)."""
    o = ['<div class="phases">']
    for name, when, bites, what, status in rows:
        o.append(f'<div class="phase"><header><b>{e(name)}</b><span>{e(when)}</span></header><div class="pbody">'
                 f'<span class="big">{e(bites)}</span><p>{md(what)}</p>'
                 f'<span class="status">{chip(status, "s" if status == "Agreed" else "")}</span></div></div>')
    o.append("</div>")
    return "".join(o)


# ---------------------------------------------------------------------------------- labs
def labpill(n):
    """The link from a bite to its lab."""
    if n not in labs.LABS:
        return ""
    return (f'<a class="labpill" href="#lab{n:02d}" title="Open the lab for bite {n}: {e(labs.LABS[n]["title"])}">'
            f'Lab {n:02d}<span aria-hidden="true"> ›</span></a>')


def _lab_step(s):
    act = ' data-act="1"' if s["act"] else ""
    ps = "→ " if s["act"] else "$ "
    rows = "".join(f'<span class="l{" " + c if c else ""}" style="--i:{i}">{e(x)}</span>' for i, (c, x) in enumerate(s["out"]))
    out = f'<div class="lout{" wrap" if s.get("wrap") else ""}">{rows}</div>' if rows else ""
    read = f'<p class="lread">{md(s["read"])}</p>' if s["read"] else ""
    return (f'<div class="lstep{" act" if s["act"] else ""}" data-cmd="{e(s["cmd"])}"{act}>'
            f'<div class="lcmd"><span class="ps1" aria-hidden="true">{ps}</span><span class="cmdtext">{e(s["cmd"])}</span></div>'
            f"{out}{read}</div>")


KIND = {"click": "Mouse", "type": "Keys", "look": "Look", "note": "No click"}


def click_list(n):
    """The web-UI track as text: every click in order, under the step of the lab it stands in for.
    It is the transcript of the drawn screens, and all there is when the script is off."""
    fl = clicks.FLOWS[n]
    o, cur = ['<ol class="clist">'], None
    for k, f in enumerate(fl.frames):
        if f["p"] != cur:
            if cur is not None:
                o.append("</ol></li>")
            cur = f["p"]
            ph = fl.phases[cur]
            cmd = f'<code>{e(ph["c"])}</code>' if ph["c"] else ""
            o.append(f'<li class="cph"><span class="cpt">{e(ph["t"])}</span>{cmd}<ol>')
        see = ""
        if f["see"]:
            see = '<ul class="see">' + "".join(f'<li class="hl">{e(s[3:])}</li>' if s.startswith("!! ") else f"<li>{e(s)}</li>"
                                               for s in f["see"]) + "</ul>"
        note = f'<span class="cn">{mockui.md(f["n"])}</span>' if f["n"] else ""
        o.append(f'<li data-f="{k}" class="k-{f["k"]}"><span class="ck">{KIND[f["k"]]}</span>'
                 f'<span class="ct">{mockui.md(f["c"])}</span>{see}{note}</li>')
    o.append("</ol></li></ol>")
    return "".join(o)


def click_track(n):
    """The second track of a lab: the same steps in the web UI, as drawn screens with a pointer, and as a list."""
    fl = clicks.FLOWS[n]
    k = len(fl.frames)
    blob = json.dumps(fl.data(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return (
        f'<section class="ctrack" aria-label="Lab {n} in the web UI">'
        '<div class="cstage"><div class="chead"><div class="cbar"><span class="cphase"></span>'
        f'<span class="cprog">1 / {k}</span>'
        '<button type="button" class="tbtn" data-c="prev">← Back</button>'
        '<button type="button" class="tbtn primary" data-c="next">Next →</button>'
        '<button type="button" class="tbtn" data-c="play" aria-pressed="false">Play</button>'
        '<button type="button" class="tbtn" data-c="reset">Restart</button></div>'
        '<p class="ccap" aria-live="polite"></p></div>'
        '<div class="mock" aria-hidden="true"><div class="m-bar"><span class="dots"><i></i><i></i><i></i></span>'
        '<span class="m-url" data-hit="url"></span><span class="m-tag"></span></div>'
        '<div class="m-win"></div><span class="m-ptr off"></span></div></div>'
        f'<h5 class="clist-h">The clicks, in order · {k} moves</h5>{click_list(n)}'
        f'<p class="cbasis">A drawing of the screen, not a screenshot. {e(fl.basis)}</p>'
        f'<script type="application/json" class="cdata">{blob}</script>'
        "</section>")


def lab_html(n):
    """One lab, two tracks. A terminal that reveals its steps, or the same steps as clicks in the web UI;
    then the card with the answer, why it matters and the Red Hat difference."""
    lab, b = labs.LABS[n], BITES[n]
    k = len(lab["steps"])
    chips = (chip(lab["where"], "s") + chip(lab["access"]) + chip(f'about {lab["minutes"]} min')
             + chip(f'{k} steps'))
    steps = "".join(_lab_step(s) for s in lab["steps"])
    ui = n in clicks.FLOWS
    tracks = (f'<div class="tracks" role="group" aria-label="Lab {n}: how to do it">'
              '<button type="button" class="trk" data-track="term" aria-pressed="true">Terminal</button>'
              '<button type="button" class="trk" data-track="ui" aria-pressed="false">Web UI clicks</button></div>') if ui else ""
    return (
        f'<article class="lab" id="lab-{n:02d}" data-lab="{n:02d}" data-kind="{lab["kind"]}" data-track="term">'
        f'<header class="lab-head"><span class="badge" aria-hidden="true">{n:02d}</span><div>'
        f'<span class="eyebrow">Lab {n} · for bite {n}: {e(b["title"])}</span>'
        f'<h4>{md(lab["title"])}</h4><div class="meta">{chips}</div>'
        f'<p class="goal">{md(lab["goal"])}</p></div></header>{tracks}'
        '<div class="term labterm"><div class="term-bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>'
        f'<span class="who">{e(lab["host"])}</span><span class="prog">{k} steps</span>'
        '<button type="button" class="tbtn" data-act="copy">Copy commands</button>'
        '<button type="button" class="tbtn" data-act="reset">Reset</button></div>'
        f'<div class="lscreen" tabindex="0" role="log" aria-label="Lab {n}: steps and output">{steps}'
        f'<p class="lmsg" hidden></p><p class="ldone">Lab {n:02d} complete.</p></div>'
        '<div class="entry"><span class="ps1" aria-hidden="true">$</span>'
        f'<input type="text" id="lab-in-{n:02d}" spellcheck="false" autocomplete="off" autocapitalize="off" autocorrect="off" '
        f'aria-label="Lab {n}: type the next command" placeholder="type the command, or press Run">'
        '<span class="nextact" hidden></span>'
        '<button type="button" class="tbtn" data-act="show">Show</button>'
        '<button type="button" class="tbtn primary" data-act="run">Run</button>'
        '<button type="button" class="tbtn" data-act="all">Run all</button></div></div>'
        + (click_track(n) if ui else "") +
        '<div class="stepcard"><div class="sc-head"><span class="sc-step">Lab complete · now prove it</span>'
        f'<span class="sc-cmd">{md(b["prove"])}</span></div><div class="sc-body">'
        f'<div class="facet f-what"><h5>The answer</h5><p>{md(lab["answer"])}</p></div>'
        f'<div class="facet f-why"><h5>Why it matters</h5><p>{md(lab["why"])}</p></div>'
        f'<div class="facet f-value"><h5>What Red Hat does differently</h5><p>{md(lab["rh"])}</p></div>'
        "</div></div>"
        f'<p class="lab-foot"><span><b>On ECP, ask</b>{md(b["ask"])}</span>'
        f'<a href="#b{n:02d}">Back to the bite {n} slide</a>'
        f'<span class="src">Checked against: {e(lab["src"])}</span></p>'
        "</article>")


# ---------------------------------------------------------------------------------- slides
def _slide(nav, group, inner, notes="", cls="", bite=None, bites=None):
    return dict(nav=nav, group=group, inner=inner, notes=notes, cls=cls, bite=bite, bites=bites or ([bite] if bite else []))


def std(nav, group, eyebrow, title, body, lede=None, notes="", cls=""):
    head = f'<header class="slide-head"><span class="eyebrow">{e(eyebrow)}</span><h2>{md(title)}</h2>'
    if lede:
        head += f'<p class="lede">{md(lede)}</p>'
    head += "</header>"
    return _slide(nav, group, head + f'<div class="slide-body">{body}</div>', notes, cls)


def title_slide(nav, group, eyebrow, title, kicker, hosts, graphic, notes=""):
    inner = ('<div class="title-grid"><div>'
             f'<span class="eyebrow">{e(eyebrow)}</span><h2>{md(title)}</h2>'
             f'<p class="kicker">{md(kicker)}</p>'
             '<div class="hosts">' + "".join(f'<span class="host">{e(h)}</span>' for h in hosts) + "</div></div>"
             f'<figure class="gfx">{graphic}</figure></div>')
    return _slide(nav, group, inner, notes, "title-slide")


def statement(nav, group, eyebrow, title, lede, variant="red", notes=""):
    inner = f'<span class="eyebrow">{e(eyebrow)}</span><h2>{md(title)}</h2><p class="lede">{md(lede)}</p>'
    return _slide(nav, group, inner, notes, f"statement {variant}")


def divider(nav, group, eyebrow, title, lede, bite_numbers, notes=""):
    lst = "".join(f"<div><b>B{n:02d}</b><span>{e(BITES[n]['title'])}</span></div>" for n in bite_numbers)
    inner = (f'<span class="eyebrow">{e(eyebrow)}</span><h2>{md(title)}</h2><p class="lede">{md(lede)}</p>'
             f'<div class="bitelist">{lst}</div>')
    return _slide(nav, group, inner, notes, "divider")


def bite(n, group, card=None, notes=""):
    b = BITES[n]
    head = ('<header class="slide-head">'
            f'<span class="eyebrow">{e(b["stage"])} · bite {n} of {TOTAL_BITES}</span>'
            f'<div class="bitehead"><span class="bnum">{n:02d}</span><h2>{md(b["title"])}</h2>{labpill(n)}</div></header>')
    body = bite4(b["learn"], b["do"], b["prove"], b["ask"], b.get("cmds"))
    if card:
        body += icard(f"b{n:02d}", card["q"], card["who"], card.get("hint"), ref=f"Bite {n}", group=group)
    body += srcline(b["src"])
    return _slide(b["title"], group, head + f'<div class="slide-body">{body}</div>', notes, "", f"{n:02d}")


def bite_pair(nav, group, eyebrow, numbers, extra="", notes=""):
    o = []
    for n in numbers:
        b = BITES[n]
        o.append('<div class="bitepair">'
                 f'<div class="bitehead"><span class="bnum">{n:02d}</span><h3>{md(b["title"])}</h3>{labpill(n)}</div>'
                 + bite4(b["learn"], b["do"], b["prove"], b["ask"], b.get("cmds")) + "</div>")
    head = (f'<header class="slide-head"><span class="eyebrow">{e(eyebrow)}</span>'
            f"<h2>{md(nav)}</h2></header>")
    body = '<div class="bite2">' + "".join(o) + "</div>" + extra
    return _slide(nav, group, head + f'<div class="slide-body">{body}</div>', notes, "", bites=[f"{n:02d}" for n in numbers])
