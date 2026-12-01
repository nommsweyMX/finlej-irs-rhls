"""Drawing blocks for the web-UI track of the labs.

A flow is a list of frames. A frame is one screen with, at most, one place the pointer goes:
a click, something to type, or something to read. Python writes all the markup here;
deck.js only swaps the parts in and moves the pointer.

The screens are drawings in the deck's own style, not screenshots. Menu, tab, button and field
names of the OpenShift web console were checked against the console's 4.21 source (see ../README.md).
"""
import html
import re

HL = "!!"   # first item of a row or of a pair that carries the answer
CONSOLE = "console-openshift-console.apps.ocp4.example.com"


def e(s):
    return html.escape(str(s), quote=True)


def md(s):
    """Escape, then allow **bold** and `code`."""
    s = e(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)


def plain(s):
    """A caption without its marks, for alt text and speaker notes."""
    return re.sub(r"\*\*(.+?)\*\*|`(.+?)`", lambda m: m.group(1) or m.group(2), s)


# ------------------------------------------------------------------ the console's navigation
# (section, items). The second list is what a login without cluster rights sees: the console
# hides what you may not list, so Compute and Cluster Settings are not there.
NAV = {
    "admin": [
        ("Home", ["Overview", "Projects", "Search", "API Explorer", "Events"]),
        ("Ecosystem", ["Installed Operators", "Software Catalog", "Helm"]),
        ("Workloads", ["Topology", "Pods", "Deployments", "DeploymentConfigs", "StatefulSets", "Secrets", "ConfigMaps",
                       "CronJobs", "Jobs", "DaemonSets", "ReplicaSets", "ReplicationControllers",
                       "HorizontalPodAutoscalers", "PodDisruptionBudgets"]),
        ("Networking", ["Services", "Routes", "Ingresses", "NetworkPolicies"]),
        ("Storage", ["PersistentVolumes", "PersistentVolumeClaims", "StorageClasses", "VolumeSnapshots",
                     "VolumeSnapshotClasses", "VolumeSnapshotContents"]),
        ("Builds", []),
        ("Observe", ["Alerting", "Metrics", "Dashboards", "Targets"]),
        ("Compute", []),
        ("User Management", ["Users", "Groups", "ServiceAccounts", "Roles", "RoleBindings"]),
        ("Administration", ["Cluster Settings", "Namespaces", "ResourceQuotas", "LimitRanges",
                            "CustomResourceDefinitions", "Dynamic Plugins"]),
    ],
    "dev": [
        ("Home", ["Projects", "Search", "API Explorer", "Events"]),
        ("Ecosystem", ["Installed Operators", "Software Catalog", "Helm"]),
        ("Workloads", ["Topology", "Pods", "Deployments", "DeploymentConfigs", "StatefulSets", "Secrets", "ConfigMaps",
                       "CronJobs", "Jobs", "DaemonSets", "ReplicaSets", "ReplicationControllers",
                       "HorizontalPodAutoscalers", "PodDisruptionBudgets"]),
        ("Networking", ["Services", "Routes", "Ingresses", "NetworkPolicies"]),
        ("Storage", ["PersistentVolumeClaims", "StorageClasses", "VolumeSnapshots", "VolumeSnapshotClasses"]),
        ("Builds", []),
        ("Observe", []),
        ("User Management", ["ServiceAccounts", "Roles", "RoleBindings"]),
        ("Administration", ["ResourceQuotas", "LimitRanges"]),
    ],
}

BELL = ('<svg viewBox="0 0 16 16" width="13" height="13" aria-hidden="true"><path fill="currentColor" d="M8 1.5a4 4 0 0 0-4 4v2.6L2.6 '
        '11h10.8L12 8.1V5.5a4 4 0 0 0-4-4zM6.3 12.3a1.7 1.7 0 0 0 3.4 0z"/></svg>')


def nav_html(role):
    o = []
    for sec, items in NAV[role]:
        o.append(f'<div class="m-ns" data-sec="{e(sec)}"><span class="m-nh" data-hit="nav:{e(sec)}">{e(sec)}<i></i></span>')
        if items:
            o.append("<div>" + "".join(f'<span data-hit="navi:{e(i)}">{e(i)}</span>' for i in items) + "</div>")
        o.append("</div>")
    return "".join(o)


MAST = ('<span class="m-burger" data-hit="mast:nav">☰</span><b class="m-brand">Red Hat OpenShift</b><i class="sp"></i>'
        '<span class="m-ic x" title="Application launcher">▦</span>'
        f'<span class="m-ic x" title="Notification drawer">{BELL}</span>'
        '<span class="m-ic" data-hit="mast:plus" title="Quick create">+</span>'
        '<span class="m-ic" data-hit="mast:help" title="Help menu">?</span>'
        '<span class="m-user" data-hit="mast:user"><u></u><i>▾</i></span>')

SHARED = dict(nav={k: nav_html(k) for k in NAV}, mast=MAST)

HELP_MENU = ["Quick Starts", "Documentation", "Command Line Tools", "About"]
PLUS_MENU = ["Import YAML", "Import from Git", "Container images"]

POD_TABS = ["Details", "Metrics", "YAML", "Environment", "Logs", "Events", "Terminal"]
DEP_TABS = ["Details", "Metrics", "YAML", "ReplicaSets", "Pods", "Environment", "Events"]
DEP_ACTIONS = ["Edit Pod count", "Add HorizontalPodAutoscaler", "Add PodDisruptionBudget", "Pause rollouts", "Restart rollout",
               "Add Health Checks", "Add storage", "Edit update strategy", "Edit resource limits", "Edit labels",
               "Edit annotations", "Edit Deployment", "Delete Deployment"]
POD_ACTIONS = ["Edit labels", "Edit annotations", "Edit Pod", "Delete Pod"]
API_TABS = ["Details", "Schema", "Instances", "Access review"]
SET_TABS = ["Details", "ClusterOperators", "Configuration"]
SVC_TABS = ["Details", "YAML", "Pods"]


# ------------------------------------------------------------------ pieces of a page
def _cell(c):
    return c if isinstance(c, tuple) else (c, "")


def _status(text):
    """A status word, allowed to fold between its parts on a narrow screen: ImagePull, BackOff."""
    return '<span class="st"><i class="dot"></i><span>' + re.sub(r"(?<=[a-z])(?=[A-Z])", "<wbr>", e(text)) + "</span></span>"


def T(cols, rows, kebab=False, opt=(), link=True, hl=()):
    """A list as the console shows it. A row is a list of cells; a cell is text or (text, mark).
    Marks: ok, bad, warn (a status), dim, mono. A row that starts with HL, or whose first cell is named in hl,
    carries the answer. opt lists the columns a narrow screen leaves out."""
    o = ['<table class="m-t"><thead><tr>']
    for i, c in enumerate(cols):
        o.append(f'<th class="o">{e(c)}</th>' if i in opt else f"<th>{e(c)}</th>")
    if kebab:
        o.append("<th></th>")
    o.append("</tr></thead><tbody>")
    for r in rows:
        r = list(r)
        mark_row = bool(r) and r[0] == HL
        if mark_row:
            r = r[1:]
        first = _cell(r[0])[0]
        o.append('<tr class="hl">' if mark_row or first in hl else "<tr>")
        for i, c in enumerate(r):
            text, mark = _cell(c)
            cls = " ".join(x for x in ("o" if i in opt else "", mark) if x)
            inner = e(text)
            if mark in ("ok", "bad", "warn"):
                inner = _status(text)
            if i == 0 and link:
                inner = f'<a data-hit="row:{e(text)}">{inner}</a>'
            o.append(f'<td class="{cls}">{inner}</td>' if cls else f"<td>{inner}</td>")
        if kebab:
            o.append(f'<td class="kb"><span data-hit="keb:{e(first)}">⋮</span></td>')
        o.append("</tr>")
    o.append("</tbody></table>")
    return "".join(o)


def KV(*pairs, hl=()):
    """Label and value pairs, as on a details page. A pair that starts with HL, or whose label is named in hl,
    carries the answer."""
    o = ['<dl class="m-kv">']
    for p in pairs:
        p = list(p)
        mark_pair = p[0] == HL
        if mark_pair:
            p = p[1:]
        mark_pair = mark_pair or p[0] in hl
        text, mark = _cell(p[1])
        val = e(text)
        if mark in ("ok", "bad", "warn"):
            val = _status(text)
        elif mark == "link":
            val = f'<a data-hit="link:{e(text)}">{val}</a>'
        o.append(f'<div{" class=\"hl\"" if mark_pair else ""}><dt>{e(p[0])}</dt><dd{f" class=\"{mark}\"" if mark else ""}>{val}</dd></div>')
    o.append("</dl>")
    return "".join(o)


def SEC(title):
    return f'<h6 class="m-sec">{e(title)}</h6>'


def P(text, cls=""):
    return f'<p class="m-p{" " + cls if cls else ""}">{md(text)}</p>'


def DD(label, hit, name=""):
    """A dropdown in a toolbar, with the name the console prints beside it, if any."""
    lab = f'<span class="m-lbl">{e(name)}</span>' if name else ""
    return f'{lab}<span class="m-in sel" data-hit="{e(hit)}">{e(label)}<i>▾</i></span>'


def BOX(ph, v="", hit=None):
    """A search or filter box."""
    return f'<span class="m-in box{"" if v else " ph"}" data-hit="{e(hit or "f:" + ph)}">{e(v or ph)}</span>'


def TOOLS(*items):
    """The row above a list: filters and a search box."""
    return '<div class="m-tools">' + "".join(items) + "</div>"


def LOGV(lines, which="Current log", container=""):
    """The Logs tab of a pod."""
    rows = "".join(f'<span class="{c}">{e(x)}</span>' if c else f"<span>{e(x)}</span>" for c, x in _marked(lines))
    return (f'<div class="m-tools"><span class="m-in sel">{e(container)}<i>▾</i></span>'
            f'<span class="m-in sel" data-hit="f:log">{e(which)}<i>▾</i></span>'
            '<span class="m-c on"><i></i>Wrap lines</span><span class="m-lk">Raw</span><span class="m-lk">Download</span></div>'
            f'<div class="m-log">{rows}</div>')


def LOGB(lines):
    """Plain output: a build log, a list of instructions."""
    rows = "".join(f'<span class="{c}">{e(x)}</span>' if c else f"<span>{e(x)}</span>" for c, x in _marked(lines))
    return f'<div class="m-log">{rows}</div>'


def PTERM(lines):
    """The Terminal tab of a pod: a shell inside the container. The pointer goes to the line being typed: the first command."""
    rows, aimed = [], False
    for c, x in _marked(lines):
        aim = ""
        if c == "tcmd" and not aimed:
            aim, aimed = ' data-hit="f:terminal"', True
        rows.append(f'<span class="{c}"{aim}>{e(x)}</span>' if c else f"<span>{e(x)}</span>")
    return '<div class="m-log sh">' + "".join(rows) + "</div>"


def _marked(lines):
    out = []
    for x in lines:
        if x.startswith("!! "):
            out.append(("hl", x[3:]))
        elif x.startswith("$ "):
            out.append(("tcmd", x))
        else:
            out.append(("", x))
    return out


def EVS(*items):
    """The events stream. An item is (object, source and age, message), with "W" in front for a warning and HL for the answer."""
    o = ['<div class="m-evs">']
    for it in items:
        it = list(it)
        cls = []
        while it[0] in (HL, "W"):
            cls.append("hl" if it[0] == HL else "w")
            it = it[1:]
        o.append(f'<div class="m-ev {" ".join(cls)}"><b>{e(it[0])}</b><small>{e(it[1])}</small><p>{e(it[2])}</p></div>')
    o.append("</div>")
    return "".join(o)


def MSG(title, text=""):
    return f'<div class="m-msg"><b>{e(title)}</b>{f"<p>{md(text)}</p>" if text else ""}</div>'


def TOPO(name, panel=""):
    """The Topology view: one workload drawn as a ring, and the side panel when it is open."""
    return ('<div class="m-topo"><div class="m-canvas"><span class="m-node" data-hit="node:' + e(name) + '"><i></i><b>'
            + e(name) + "</b></span></div>" + (f'<div class="m-side">{panel}</div>' if panel else "") + "</div>")


def SIDETABS(tabs, on):
    return ('<div class="m-tabs">' + "".join(f'<span{" class=\"on\"" if t == on else ""} data-hit="tab:{e(t)}">{e(t)}</span>' for t in tabs)
            + "</div>")


def SCHEMA(path, fields):
    """The Schema tab of the API Explorer: where you are, then one row per field. A field is (name, type, text[, "more"])."""
    o = [f'<div class="m-cr">{e(" › ".join(path))}</div><div class="m-sch">']
    for f in fields:
        f = list(f)
        hl = f[0] == HL
        if hl:
            f = f[1:]
        more = f'<a data-hit="vd:{e(f[0])}">View details</a>' if len(f) > 3 else ""
        o.append(f'<div{" class=\"hl\"" if hl else ""}><b>{e(f[0])}</b><small>{e(f[1])}</small><p>{e(f[2])}</p>{more}</div>')
    o.append("</div>")
    return "".join(o)


def RES(*items):
    """Search results on a web site. An item is (title, kind, text); HL in front marks the one to read."""
    o = ['<div class="m-res">']
    for it in items:
        it = list(it)
        hl = it[0] == HL
        if hl:
            it = it[1:]
        o.append(f'<div{" class=\"hl\"" if hl else ""}><small>{e(it[1])}</small><a data-hit="row:{e(it[0])}">{e(it[0])}</a>'
                 f"<p>{e(it[2])}</p></div>")
    o.append("</div>")
    return "".join(o)


def COLS(side, main):
    return f'<div class="m-two"><div class="m-aside">{side}</div><div>{main}</div></div>'


def DOCPAGE(text):
    """What a browser shows when the page is somebody's application."""
    return f'<div class="m-doc">{text}</div>'


# ------------------------------------------------------------------ forms
def ft(label, v="", ph="", mono=False, wide=False):
    return dict(k="t", l=label, v=v, ph=ph, mono=mono, wide=wide)


def fs(label, v):
    return dict(k="s", l=label, v=v)


def fr(label, opts, v=None):
    return dict(k="r", l=label, opts=list(opts), v=v)


def fc(label, v=False, note=""):
    return dict(k="c", l=label, v=v, note=note)


def fa(label, note=""):
    return dict(k="a", l=label, note=note)


def fg(label):
    return dict(k="g", l=label)


def fh(label):
    return dict(k="h", l=label)


def fb(*btns):
    return dict(k="b", l="", btns=[b if isinstance(b, tuple) else (b, "") for b in btns])


def fx(markup):
    return dict(k="x", l="", html=markup)


class Form:
    """A form whose fields change as the flow fills it in."""

    def __init__(self, *items):
        self.items = [dict(i) for i in items]

    def item(self, label, kind=None):
        for i in self.items:
            if i["l"] == label and (kind is None or i["k"] == kind):
                return i
        raise KeyError(f"no field {label!r} in this form")

    def set(self, label, v, kind=None):
        self.item(label, kind)["v"] = v

    def swap(self, label, *items):
        """Replace one item with others: a link that turns into the fields it adds."""
        k = self.items.index(self.item(label))
        self.items[k:k + 1] = [dict(i) for i in items]

    def html(self):
        o = ['<div class="m-form">']
        for i in self.items:
            k, l = i["k"], e(i["l"])
            if k == "t":
                empty = not i["v"]
                cls = "m-in" + (" mono" if i["mono"] else "") + (" ph" if empty else "") + (" wide" if i["wide"] else "")
                o.append(f'<div class="m-f"><label>{l}</label><span class="{cls}" data-hit="f:{l}">{e(i["v"] or i["ph"])}</span></div>')
            elif k == "s":
                o.append(f'<div class="m-f"><label>{l}</label><span class="m-in sel" data-hit="f:{l}">{e(i["v"])}<i>▾</i></span></div>')
            elif k == "r":
                opts = "".join(f'<span class="m-r{" on" if x == i["v"] else ""}" data-hit="opt:{e(x)}"><i></i>{e(x)}</span>' for x in i["opts"])
                o.append(f'<div class="m-f"><label>{l}</label><span class="m-ro">{opts}</span></div>')
            elif k == "c":
                note = f'<small>{e(i["note"])}</small>' if i["note"] else ""
                o.append(f'<div class="m-f c"><span class="m-c{" on" if i["v"] else ""}" data-hit="chk:{l}"><i></i>{l}</span>{note}</div>')
            elif k == "a":
                note = f'<small>{e(i["note"])}</small>' if i["note"] else ""
                o.append(f'<div class="m-f c"><a data-hit="link:{l}">{l}</a>{note}</div>')
            elif k == "g":
                o.append(f'<h6 class="m-sec">{l}</h6>')
            elif k == "h":
                o.append(f'<p class="m-p dim">{md(i["l"])}</p>')
            elif k == "b":
                o.append('<div class="m-bts">' + "".join(f'<span class="m-btn{" " + c if c else ""}" data-hit="btn:{e(t)}">{e(t)}</span>'
                                                         for t, c in i["btns"]) + "</div>")
            elif k == "x":
                o.append(i["html"])
        o.append("</div>")
        return "".join(o)


# ------------------------------------------------------------------ things that open over a page
def menu(items, at, on=None):
    """A dropdown under the thing with hit key `at`. "-" draws a line; (text, "h") is a heading."""
    lis = []
    for x in items:
        if x == "-":
            lis.append('<li class="sep"></li>')
        elif isinstance(x, tuple):
            lis.append(f'<li class="{e(x[1])}">{e(x[0])}</li>')
        else:
            lis.append(f'<li{" class=\"on\"" if x == on else ""} data-hit="mi:{e(x)}">{e(x)}</li>')
    return dict(k="menu", at=at, html='<ul class="m-menu">' + "".join(lis) + "</ul>")


def modal(title, inner, btns=()):
    b = "".join(f'<span class="m-btn{" " + c if c else ""}" data-hit="btn:{e(t)}">{e(t)}</span>'
                for t, c in [x if isinstance(x, tuple) else (x, "") for x in btns])
    return dict(k="modal", at="", html=f'<div class="m-modal"><h5>{e(title)}</h5>{inner}'
                                       + (f'<div class="m-bts">{b}</div>' if b else "") + "</div>")


# ------------------------------------------------------------------ a page head
def head(title, kind="", crumbs="", status=None, tabs=None, tab=None, actions=False, btn="", sub=""):
    return dict(title=title, kind=kind, crumbs=crumbs, status=status, tabs=tabs, tab=tab, actions=actions, btn=btn, sub=sub)


def head_html(h):
    if not h:
        return ""
    o = []
    if h["crumbs"]:
        o.append(f'<div class="m-cr">{e(h["crumbs"])}</div>')
    t = ['<div class="m-ttl">']
    if h["kind"]:
        t.append(f'<i class="m-k">{e(h["kind"])}</i>')
    t.append(f'<b>{e(h["title"])}</b>')
    if h["status"]:
        t.append(f'<span class="m-st {h["status"][1]}"><i class="dot"></i>{e(h["status"][0])}</span>')
    t.append('<i class="sp"></i>')
    if h["btn"]:
        t.append(f'<span class="m-btn pri" data-hit="btn:{e(h["btn"])}">{e(h["btn"])}</span>')
    if h["actions"]:
        t.append('<span class="m-btn" data-hit="act">Actions<i>▾</i></span>')
    t.append("</div>")
    o.append("".join(t))
    if h["sub"]:
        o.append(f'<p class="m-p dim">{md(h["sub"])}</p>')
    if h["tabs"]:
        o.append(SIDETABS(h["tabs"], h["tab"]))
    return "".join(o)


# ------------------------------------------------------------------ other windows
def site_bar(name, right=(), links=()):
    """The top of a web site: its name, a few links, and what sits at the right."""
    return (f'<div class="m-site"><b>{e(name)}</b>'
            + "".join(f'<span data-hit="top:{e(x)}">{e(x)}</span>' for x in links) + '<i class="sp"></i>'
            + "".join(f'<span class="r" data-hit="top:{e(x)}">{e(x)}</span>' for x in right) + "</div>")


PD_NAV = ["Dashboard", "Containers", "Pods", "Images", "Volumes", "Networks", "Kubernetes", "Extensions"]


def pd_bar(on=""):
    """Podman Desktop: its left rail."""
    return ('<div class="m-pd">' + "".join(f'<span{" class=\"on\"" if x == on else ""} data-hit="pd:{e(x)}">{e(x)}</span>' for x in PD_NAV)
            + "</div>")


# ------------------------------------------------------------------ the flow builder
class Flow:
    """Builds the frames of one lab's web-UI track.

    Set the screen (ocp / site / pd, then show), then record what the hand does: click, type, look.
    A click frame shows the screen as it is before the click, with the pointer on its target."""

    def __init__(self, n, basis, checked=True):
        self.n = n
        self.basis = basis          # one sentence: what the names on these screens rest on
        self.checked = checked      # False when most of the track is a site whose labels were not checked
        self.frames = []
        self.phases = []
        self.form = None
        self.form_modal = None      # (title, buttons) when the form sits in a modal
        self.s = dict(a="site", u="", ch="", nv=["", ""], pj=None, us="", ro="dev", hd=None, bd="", ov=None, ill=False)

    # ---- which window
    def ocp(self, user="developer", role=None, host=CONSOLE):
        """The web console. Which project the bar at the top names follows from the address of each page."""
        self.s.update(a="ocp", us=user, ro=role or ("admin" if user == "admin" else "dev"), pj=None, ill=False, host=host, ov=None)
        return self

    def site(self, name, right=(), links=(), ill=True):
        """A web site. Without a name there is no bar of its own at the top: a bare page."""
        self.s.update(a="site", ch=site_bar(name, right, links) if name else "", ill=ill, ov=None, hd=None, bd="")
        return self

    def pd(self, on=""):
        self.s.update(a="pd", ch=pd_bar(on), ill=False, ov=None, u="Podman Desktop")
        return self

    # ---- what the screen shows
    def show(self, url=None, hd=False, bd=None, nav=None):
        s = self.s
        if url is not None:
            s["u"] = (s.get("host", "") + url) if s["a"] == "ocp" else url
            if s["a"] == "ocp":
                m = re.search(r"/ns/([^/]+)", url)
                s["pj"] = m.group(1) if m else ("All Projects" if "/all-namespaces" in url else None)
        if hd is not False:
            s["hd"] = hd
        if bd is not None:
            s["bd"] = bd
            self.form = None
        if nav is not None:
            s["nv"] = list(nav)
        s["ov"] = None
        return self

    def use(self, form, modal_title=None, btns=()):
        """Put a form on the page, or in a modal over it."""
        self.form = form
        self.form_modal = (modal_title, btns) if modal_title else None
        self._paint()
        return self

    def _paint(self):
        if self.form_modal:
            self.s["ov"] = modal(self.form_modal[0], self.form.html(), self.form_modal[1])
        else:
            self.s["bd"] = self.form.html()

    def over(self, ov):
        self.s["ov"] = ov
        return self

    # ---- frames
    def phase(self, title, cmd="", brief=None):
        """A step of the lab. cmd is the command it stands in for. brief, where a still slide has no room for
        every move, is the shorter path it shows instead: a list of labels, or (label, kind) pairs."""
        self.phases.append(dict(t=title, c=cmd, b=brief))
        return self

    def _emit(self, kind, hit, cap, note="", see=(), chip=""):
        s = self.s
        f = dict(a=s["a"], u=s["u"], k=kind, h=hit or "", c=cap, n=note, p=len(self.phases) - 1, hd=head_html(s["hd"]),
                 bd=s["bd"], ov=s["ov"], see=list(see), ill=s["ill"], chip=chip)
        if s["a"] == "ocp":
            f.update(nv=list(s["nv"]), pj=s["pj"], us=s["us"], ro=s["ro"])
        else:
            f.update(ch=s["ch"])
        self.frames.append(f)
        return self

    def click(self, hit, cap, note="", chip=""):
        return self._emit("click", hit, cap, note, chip=chip)

    def typed(self, hit, cap, note="", chip=""):
        return self._emit("type", hit, cap, note, chip=chip)

    def look(self, cap, see=(), note="", at=""):
        """Nothing to click: read. `see` is what is on screen, as text, with "!! " in front of the answer."""
        return self._emit("look", at, cap, note, see)

    def say(self, cap, note=""):
        """A step with no click path at all."""
        s = self.s
        keep = (s["a"], s["hd"], s["bd"], s["ov"], s["ch"])
        s.update(a="note", hd=None, bd="", ov=None, ch="")
        self._emit("note", "", cap, note)
        s["a"], s["hd"], s["bd"], s["ov"], s["ch"] = keep
        return self

    # ---- the console's habits
    def go(self, sec, item, url, hd, bd):
        """Open a section of the navigation if it is shut, then click an item in it."""
        if self.s["nv"][0] != sec:
            self.click(f"nav:{sec}", f"In the navigation, open **{sec}**.", chip=sec)
            self.s["nv"] = [sec, ""]
        self.click(f"navi:{item}", f"Click **{item}**.", chip=item)
        return self.show(url, hd, bd, nav=[sec, item])

    def back(self, sec, item, url, hd, bd, cap, chip=""):
        """One frame for a path already walked: the pointer goes to the item, the caption names the whole way."""
        self.s["nv"] = [sec, self.s["nv"][1] if self.s["nv"][0] == sec else ""]
        self.click(f"navi:{item}", cap, chip=chip or item)
        return self.show(url, hd, bd, nav=[sec, item])

    def row(self, name, url, hd, bd, cap=None, chip=""):
        self.click(f"row:{name}", cap or f"Click **{name}**.", chip=chip or name)
        return self.show(url, hd, bd)

    def tab(self, name, bd, note=""):
        self.click(f"tab:{name}", f"Open the **{name}** tab.", note, chip=name)
        self.s["hd"] = dict(self.s["hd"], tab=name)
        return self.show(bd=bd)

    def actions(self, item, items=None):
        self.click("act", "Open **Actions**.", chip="Actions")
        self.s["ov"] = menu(items or DEP_ACTIONS, "act")
        self.click(f"mi:{item}", f"Choose **{item}**.", chip=item)
        self.s["ov"] = None
        return self

    def kebab(self, row, item, items):
        self.click(f"keb:{row}", f"Click the **⋮** at the end of the row for **{row}**.", chip="⋮")
        self.s["ov"] = menu(items, f"keb:{row}")
        self.click(f"mi:{item}", f"Choose **{item}**.", chip=item)
        self.s["ov"] = None
        return self

    def mast(self, key, cap, item, items, chip):
        self.click(f"mast:{key}", cap, chip=chip)
        self.s["ov"] = menu(items, f"mast:{key}")
        self.click(f"mi:{item}", f"Choose **{item}**.", chip=item)
        self.s["ov"] = None
        return self

    def project(self, name, names):
        self.click("proj", "Open the **Project** list at the top of the page.", chip="Project")
        self.s["ov"] = menu(names, "proj", on=self.s["pj"])
        self.click(f"mi:{name}", f"Choose **{name}**.", chip=name)
        self.s["ov"] = None
        self.s["pj"] = name
        return self

    def addr(self, url, note=""):
        self.s["u"] = url
        self.s["ov"] = None
        return self.typed("url", f"In the browser’s address bar, type `{url}` and press Enter.", note, chip=url)

    # ---- filling in a form
    def fill(self, label, v, note="", what=None):
        self.form.set(label, v, "t")
        self._paint()
        return self.typed(f"f:{label}", f"In **{what or label}**, type `{v}`.", note, chip=v)

    def choose(self, label, v, options, note=""):
        self.click(f"f:{label}", f"Open the **{label}** list.", chip=label)
        base = self.s["ov"]
        self.s["ov"] = menu(options, f"f:{label}", on=self.form.item(label)["v"]) if not self.form_modal else dict(
            menu(options, f"f:{label}", on=self.form.item(label)["v"]), under=base["html"])
        self.click(f"mi:{v}", f"Choose **{v}**.", note, chip=v)
        self.form.set(label, v, "s")
        self.s["ov"] = None
        self._paint()
        return self

    def pick(self, label, v, note=""):
        """A radio button."""
        self.click(f"opt:{v}", f"Select **{v}**.", note, chip=v)
        self.form.set(label, v, "r")
        self._paint()
        return self

    def tick(self, label, note=""):
        self.click(f"chk:{label}", f"Tick **{label}**.", note, chip=label)
        self.form.set(label, True, "c")
        self._paint()
        return self

    def link(self, label, cap=None, note=""):
        return self.click(f"link:{label}", cap or f"Click **{label}**.", note, chip=label)

    def press(self, label, note="", cap=None):
        self.click(f"btn:{label}", cap or f"Click **{label}**.", note, chip=label)
        self.s["ov"] = None
        return self

    # ---- what the page gets
    def data(self):
        """The frames as the page reads them: every piece of markup once, and the frames pointing at the pieces."""
        parts, where = [], {}

        def ref(s):
            if not s:
                return -1
            if s not in where:
                where[s] = len(parts)
                parts.append(s)
            return where[s]

        frames = []
        for f in self.frames:
            d = dict(a=f["a"], u=f["u"], k=f["k"], h=f["h"], hd=ref(f["hd"]), bd=ref(f["bd"]))
            if f["ill"]:
                d["ill"] = 1
            ov = f["ov"]
            if ov:
                d["ov"] = dict(k=ov["k"], at=ov.get("at", ""), p=ref(ov["html"]))
                if ov.get("under"):
                    d["ov"]["un"] = ref(ov["under"])
            if f["a"] == "ocp":
                d.update(nv=f["nv"], pj=f["pj"], us=f["us"], ro=f["ro"])
            elif f["a"] != "note":
                d["ch"] = ref(f["ch"])
            frames.append(d)
        return dict(parts=parts, frames=frames)
