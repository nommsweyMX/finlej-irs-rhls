"""The diagrams, drawn for the Slides deck: boxes pinned in one host, then connectors, then labels.

Same function names as graphics.py, so content.py builds either deck. Everything is real text at 24px or
larger and every connector runs between box edge midpoints, so each part stays editable in Slides.
A host holds at most 24 pinned children, connectors included.
"""
import html

DEFS = ""


def e(s):
    return html.escape(str(s), quote=True)


def host(w, h, *children):
    return f'<div class="dg" style="width:{w}px;height:{h}px">' + "".join(children) + "</div>"


def node(x, y, w, h, title=None, sub=None, cls="", tag=None, center=True, lines=None, top=False):
    """A pinned box. Its text flows inside it."""
    inner = ""
    if tag:
        inner += f'<p class="ng">{e(tag)}</p>'
    if title:
        inner += f'<p class="nt">{e(title)}</p>'
    if sub:
        inner += f'<p class="ns">{e(sub)}</p>'
    for line in lines or []:
        inner += f'<p class="ns">{e(line)}</p>'
    c = (" c" if center else "") + (" top" if top else "")
    return f'<div class="n {cls}{c}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>'


def fnode(title, sub=None, cls=""):
    """A box in a flow row."""
    inner = f'<p class="nt">{e(title)}</p>' + (f'<p class="ns">{e(sub)}</p>' if sub else "")
    return f'<div class="fn {cls}">{inner}</div>'


def zone(x, y, w, h, label, cls=""):
    return (f'<div class="zone" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<p class="tag {cls}">{e(label)}</p></div>')


def lane(x, y, w, h, title, owner, text, cls=""):
    left = f'<p class="nt">{e(title)}</p>' + (f'<p class="ng">{e(owner)}</p>' if owner else "")
    return (f'<div class="lane {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="lh">{left}</div><p class="ns">{e(text)}</p></div>')


def lab(x, y, w, text, cls=""):
    return f'<p class="lab {cls}" style="left:{x}px;top:{y}px;width:{w}px">{e(text)}</p>'


def txt(x, y, w, text):
    return f'<p class="txt" style="left:{x}px;top:{y}px;width:{w}px">{e(text)}</p>'


def conn(x1, y1, x2, y2, route=None, head=None, hot=False, dash=False):
    cls = "cn" + (" hot" if hot else "") + (" dash" if dash else "")
    r = f' route="{route}"' if route else ""
    hd = f' head="{head}"' if head else ""
    return f'<x-connector class="{cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{r}{hd}></x-connector>'


COLS5 = [0, 341, 682, 1023, 1364]   # five 300px columns, 41px apart
COLS7 = [0, 244, 488, 732, 976, 1220, 1464]   # seven 200px columns, 44px apart


# --------------------------------------------------------------------------------------
def g_stairs():
    """Title slide: the five stages as a staircase."""
    steps = [("Stage 1", "Get in the door", "Bites 1–8", "Tue Dec 1"),
             ("Stage 2", "See it run", "Bites 9–14", "Wed Dec 2"),
             ("Stage 3", "When it breaks", "Bites 15–19", "Thu Dec 3"),
             ("Stage 4", "Make it stick", "Bites 20–24", "Dec to mid-Jan"),
             ("Stage 5", "Level up", "Bites 25–28", "After mid-Jan")]
    o = []
    for i, (tag, name, bites, when) in enumerate(steps):
        h = 230 + i * 78
        o.append(node(i * 178, 542 - h, 168, h, name, None, "hot" if i < 3 else "soft", tag=tag, center=False,
                      lines=[bites, when], top=True))
    o.append(lab(0, 556, 524, "Live sessions", "hot"))
    o.append(lab(534, 556, 346, "Then self-paced"))
    return host(880, 590, *o)


def g_picture():
    """What the team helps run: the request path, the image path, and the platform under both."""
    c = COLS7
    names = ["People and systems", "Load balancer, DNS", "OpenShift router", "Route", "Service", "Pods", "Database"]
    o = [zone(716, 0, 720, 190, "Your team’s projects on ECP", "hot")]
    for i, n in enumerate(names):
        o.append(node(c[i], 56, 200, 120, n, None, "hot" if 3 <= i <= 5 else ""))
    o.append(node(c[0], 250, 200, 100, "Team builds an image", None, "soft"))
    o.append(node(c[1], 250, 200, 100, "Nexus registry", None, "soft"))
    o.append(node(0, 370, 1664, 100, "Nodes · storage · quotas · logging · monitoring · backup · updates", None, "ink",
                  tag="Run for every tenant by the ECP platform team", center=False))
    for i in range(6):
        o.append(conn(c[i] + 200, 116, c[i + 1], 116))
    o.append(conn(200, 300, 244, 300))
    o.append(conn(444, 300, 1320, 176, route="hv", hot=True))
    o.append(lab(480, 258, 700, "ECP pulls the image from Nexus", "hot"))
    return host(1664, 470, *o)


def g_layers():
    """Four nested layers, as real nested boxes in the flow."""
    def t(s):
        return f'<p class="tag">{e(s)}</p>'

    def x(s):
        return f'<p class="lx">{e(s)}</p>'
    l1 = ('<div class="layer l1">' + t("1 Container") +
          x("The application and everything it needs, packed once and never edited in place.") + "</div>")
    l2 = ('<div class="layer l2"><div class="lcol">' + t("2 Pod") + l1 + "</div>" +
          x("One or more containers that share an address and a lifetime. Replaced, not repaired.") + "</div>")
    l3 = ('<div class="layer l3"><div class="lcol">' + t("3 Kubernetes") + l2 + "</div>" +
          x("Keeps the number of pods you declared running, places them on nodes, and replaces the ones that fail.") + "</div>")
    l4 = ('<div class="layer l4"><div class="lcol">' + t("4 OpenShift") + l3 + "</div>" +
          x("Kubernetes plus what a production team needs around it: routes, a web console, sign-in, monitoring, "
            "logging, and operators that run the platform itself.") + "</div>")
    return l4


def g_request():
    pods = '<div class="nrow">' + "".join(fnode("Pod", "a running copy") for _ in range(3)) + "</div>"
    group = ('<div class="n soft" style="left:940px;top:60px;width:690px;height:190px">'
             '<p class="ng">Deployment keeps your copies</p>' + pods + "</div>")
    o = [zone(300, 0, 1364, 500, "Project: your team’s fenced space on the cluster", "hot"),
         node(0, 90, 240, 130, "Browser", "asks for a hostname"),
         node(340, 90, 250, 130, "Route", "hostname and TLS at the edge", "hot"),
         node(640, 90, 250, 130, "Service", "one stable name and address", "hot"),
         group,
         node(940, 330, 330, 120, "ConfigMap, Secret", "settings and credentials", "steel"),
         node(1300, 330, 330, 120, "Storage claim", "data that outlives a pod", "steel"),
         conn(240, 155, 340, 155), conn(590, 155, 640, 155), conn(890, 155, 940, 155),
         conn(1105, 330, 1105, 250), conn(1465, 330, 1465, 250),
         txt(340, 290, 550, "A pod’s address changes every time it is replaced. The Service keeps one address in front "
             "of them, and the Route gives that Service a hostname outside the cluster.")]
    return host(1664, 500, *o)


def g_doors():
    rows = [("access.redhat.com", "Customer Portal: support cases, Knowledgebase, security advisories, downloads"),
            ("docs.redhat.com", "Documentation: product documentation, split by version"),
            ("console.redhat.com", "Hybrid Cloud Console: subscriptions, cluster manager, Red Hat Lightspeed (formerly Insights)"),
            ("catalog.redhat.com", "Ecosystem Catalog: certified container images and operators, with a health grade"),
            ("developers.redhat.com", "Developer program: sandbox, learning paths, cheat sheets")]
    o = [node(0, 185, 300, 150, "Your Red Hat login", "under the IRS organization account", "ink")]
    mids = []
    for i, (site, job) in enumerate(rows):
        y = i * 108
        o.append(lane(420, y, 1244, 88, site, None, job, "hot" if i == 0 else ""))
        mids.append(y + 44)
    o.append(conn(300, 260, 360, 260, head="none"))
    o.append(conn(360, mids[0], 360, mids[-1], head="none"))
    for m in mids:
        o.append(conn(360, m, 420, m))
    return host(1664, 520, *o)


def g_patch():
    """One advisory, three ways the fix arrives."""
    lanes = [("Cluster nodes", "Platform team",
              "Updated by the cluster itself during an OpenShift update. Nobody patches a node by hand.", ""),
             ("RHEL servers and virtual machines", "Linux teams",
              "Packages arrive through Satellite, and automation applies them in batches.", ""),
             ("Your container images", "Your team",
              "A container is never patched in place. Rebuild the image on the fixed base image, push it to Nexus, "
              "and roll the Deployment.", "hot")]
    o = [node(0, 130, 320, 160, "Red Hat ships a fix", "the advisory names the fixed version", "ink")]
    mids = []
    for i, (name, who, how, cls) in enumerate(lanes):
        y = i * 150
        o.append(lane(440, y, 1224, 120, name, who, how, cls))
        mids.append(y + 60)
    o.append(conn(320, 210, 380, 210, head="none"))
    o.append(conn(380, mids[0], 380, mids[-1], head="none"))
    for i, m in enumerate(mids):
        o.append(conn(380, m, 440, m, hot=i == 2))
    return host(1664, 420, *o)


def g_boundary():
    o = [zone(0, 0, 520, 480, "Red Hat, on the internet"),
         zone(900, 0, 764, 480, "Inside the IRS", "hot"),
         node(30, 70, 460, 130, "Image registries", "registry.redhat.io and quay.io"),
         node(30, 220, 460, 110, "Customer Portal and docs", "cases, Knowledgebase, documentation"),
         node(30, 350, 460, 110, "Hybrid Cloud Console", "expects clusters that report in"),
         node(600, 0, 40, 480, cls="ink"),
         node(930, 70, 340, 130, "Registries inside", "Nexus, and a mirror of Red Hat images", "hot"),
         node(1310, 70, 324, 130, "ECP clusters", "pull only from inside", "hot"),
         node(930, 220, 340, 110, "You", "on an IRS workstation"),
         conn(490, 135, 930, 135, hot=True),
         conn(1270, 135, 1310, 135, hot=True),
         conn(930, 275, 490, 275),
         conn(1472, 200, 640, 400, route="vh", head="none", dash=True),
         txt(656, 62, 236, "images, copied in on a schedule"),
         txt(656, 286, 236, "you read, search and open cases"),
         txt(930, 352, 700, "Cluster health data stops at the boundary"),
         lab(470, 492, 300, "The boundary", "hot c")]
    return host(1664, 530, *o)


def g_triage():
    o = [node(0, 0, 560, 170, "Are other pods or projects failing too?", None, "hot", tag="Question 1", center=False),
         node(0, 300, 560, 170, "Is the pod failing on a platform resource: storage, quota, a node?", None, "hot",
              tag="Question 2", center=False),
         node(900, 0, 764, 170, "Platform incident", "Tell the ECP platform team. Do not dig.", "ink", tag="Yes",
              center=False),
         node(900, 220, 764, 160, "Shared", "You diagnose, raise a ticket with evidence, and stay engaged while the "
              "platform team provides.", "steel", tag="Yes", center=False),
         node(900, 410, 764, 126, "Yours", "Fix the application, its settings or its manifest.", tag="No", center=False),
         conn(560, 85, 900, 85),
         conn(280, 170, 280, 300),
         conn(560, 360, 900, 300, route="elbow"),
         conn(560, 420, 900, 473, route="elbow"),
         lab(296, 218, 100, "No")]
    return host(1664, 536, *o)


def g_nexus():
    c, w = COLS5, 300
    o = []
    lab_row = ["Image in a public registry", "OpenShift pulls it", "Deployment, Service, Route", "Running application"]
    for i, t in enumerate(lab_row):
        o.append(node(c[i + 1], 44, w, 104, t))
    job = [("Team builds the image", "outside the cluster"), ("Push to Nexus", "the team’s registry"),
           ("ECP pulls from Nexus", "needs a pull secret"), ("Deployment, Service, Route", None),
           ("Running application", None)]
    for i, (t, s) in enumerate(job):
        o.append(node(c[i], 234, w, 140, t, s, "hot" if i < 3 else ""))
    manifests = ["ServiceAccount", "Deployment", "Service", "Route", "ConfigMap", "Secret"]
    o.append('<div class="nrow" style="position:absolute;left:0px;top:478px;width:1664px;height:62px">'
             + "".join(fnode(m, None, "steel") for m in manifests) + "</div>")
    for i in (1, 2, 3):
        o.append(conn(c[i] + w, 96, c[i + 1], 96))
    for i in range(4):
        o.append(conn(c[i] + w, 304, c[i + 1], 304, hot=i < 2))
    o.append(conn(1002, 30, 1002, 386, head="none", dash=True))
    o.append(lab(0, 4, 700, "In the lab: ParksMap"))
    o.append(lab(0, 194, 700, "At EPCNL", "hot"))
    o.append(lab(1023, 388, 640, "The same from here on"))
    o.append(lab(0, 438, 1200, "Six manifests travel with every microservice", "hot"))
    return host(1664, 540, *o)


def g_case():
    c, w = COLS5, 300
    steps = [("1 Evidence", "Read, do not change", "describe, logs, events"),
             ("2 Decide", "Your team agrees", "a case is needed, and at what severity"),
             ("3 Open", "Case in the portal", "summary, version, impact, cluster ID, files"),
             ("4 Work it", "Red Hat Support", "reply in the case, one issue per case"),
             ("5 Close", "Write it down", "cause, fix and solution number")]
    o = [node(c[i], 0, w, 200, t, s, "hot" if i == 2 else "", tag=tag, center=False)
         for i, (tag, t, s) in enumerate(steps)]
    o.append(node(0, 250, 812, 140, "A tenant gathers", "The output of describe, logs and events for your own project, "
                  "saved to files.", "steel", center=False))
    o.append(node(852, 250, 812, 140, "The platform team gathers", "A must-gather of the cluster. It needs the "
                  "cluster-admin role, and on a disconnected cluster the image comes from the mirror.", "ink",
                  center=False))
    for i in range(4):
        o.append(conn(c[i] + w, 100, c[i + 1], 100))
    return host(1664, 390, *o)


def g_path():
    c, w = COLS5, 300
    o = [node(c[0], 0, w, 190, "DO080", "Technical overview. No cost.", tag="Start"),
         node(c[1], 0, w, 190, "DO180", "Administration I: operating a cluster", "hot", tag="Bites 9 to 23"),
         node(c[2], 0, w, 190, "DO280", "Administration II: configuring a cluster", "hot", tag="Bites 25 to 27"),
         node(c[3], 0, w, 190, "EX280", "Administration exam", "ink", tag="Credential"),
         node(c[4], 0, w, 190, None, None, "", tag="Then, by duty",
              lines=["DO380 scaling", "DO370 storage", "DO316 virtualization"]),
         node(0, 250, 480, 140, "Foundation", "terms, assisted tasks", "soft", center=False),
         node(520, 250, 624, 140, "Practitioner", "routine work on your own: the default team target", "good",
              center=False),
         node(1184, 250, 480, 140, "Advanced and specialist", "troubleshooting, design", "soft", center=False)]
    for i in range(4):
        o.append(conn(c[i] + w, 95, c[i + 1], 95))
    return host(1664, 390, *o)


def g_heal():
    o = [node(0, 120, 420, 200, "Deployment", "declares two copies and keeps counting", "hot", tag="Wants 2",
              center=False),
         node(622, 0, 420, 120, "Pod A", "running", "good"),
         node(622, 160, 420, 120, "Pod B", "deleted", "ghost"),
         node(622, 320, 420, 120, "Pod C", "started to replace B", "good"),
         node(1244, 120, 420, 200, "Service", "one address; sends traffic only to pods that are ready", "ink",
              tag="Never changes", center=False),
         conn(420, 190, 622, 60), conn(420, 250, 622, 380),
         conn(1244, 190, 1042, 60), conn(1244, 250, 1042, 380)]
    return host(1664, 440, *o)


def g_loop():
    o = [node(0, 20, 480, 150, "What is actually running", None, "", tag="Observe"),
         node(592, 20, 480, 150, "With what was declared", None, "", tag="Compare"),
         node(1184, 20, 480, 150, "Change it until they match", None, "hot", tag="Act"),
         conn(480, 95, 592, 95), conn(1072, 95, 1184, 95),
         conn(1424, 170, 1424, 250, head="none"), conn(1424, 250, 240, 250, head="none"), conn(240, 250, 240, 170),
         lab(432, 270, 800, "And again, for as long as the cluster runs", "c")]
    return host(1664, 310, *o)


def g_account():
    o = [node(0, 32, 360, 160, "IRS Org Admin", "sends the invitation", tag="Step 1"),
         node(430, 32, 360, 160, "Your Red Hat login", "registered from that email, with your IRS address", "hot",
              tag="Step 2"),
         node(860, 32, 360, 160, "IRS organization account", "holds the subscriptions", "ink", tag="Step 3"),
         node(1300, 0, 364, 64, "Support cases", None, "good"),
         node(1300, 80, 364, 64, "Docs and downloads", None, "good"),
         node(1300, 160, 364, 64, "Learning seat", None, "good"),
         node(430, 270, 360, 120, "A login you made yourself", None, "amber"),
         node(860, 270, 804, 120, "Lands in a personal account",
              "No IRS entitlements, and it cannot be moved into the IRS account.", "amber", center=False),
         conn(360, 112, 430, 112), conn(790, 112, 860, 112),
         conn(1220, 112, 1260, 112, head="none"), conn(1260, 32, 1260, 192, head="none"),
         conn(1260, 32, 1300, 32), conn(1260, 112, 1300, 112), conn(1260, 192, 1300, 192),
         conn(790, 330, 860, 330),
         lab(0, 314, 400, "The detour")]
    return host(1664, 390, *o)
