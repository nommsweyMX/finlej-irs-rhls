"""Inline SVG graphics for the ECP bite-by-bite deck.

Every graphic is drawn from the helpers below, takes its colours from the page's CSS
variables (so it follows the light and dark themes), and carries its labels as real text.
"""
import html
import textwrap


def esc(s):
    return html.escape(str(s), quote=True)


def T(x, y, s, cls="s-t", size=14, anchor="start"):
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" text-anchor="{anchor}">{esc(s)}</text>'


def para(x, y, s, chars, cls="s-s", size=11.5, lh=None, anchor="start"):
    lh = lh or round(size * 1.32, 1)
    out = []
    for i, line in enumerate(textwrap.wrap(s, chars)):
        out.append(T(x, round(y + i * lh, 1), line, cls, size, anchor))
    return "".join(out), len(textwrap.wrap(s, chars))


def box(x, y, w, h, title=None, sub=None, cls="s-box", dark=False, tsize=14, ssize=11.5,
        center=False, r=8, tag=None, pad=12):
    """A rounded box with an optional mono tag, a title and wrapped sub-text."""
    tcls, scls, mcls = ("s-tw", "s-sw", "s-mw") if dark else ("s-t", "s-s", "s-ma")
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="{cls}"/>']
    ax = x + w / 2 if center else x + pad
    anchor = "middle" if center else "start"
    chars = max(8, int((w - 2 * pad) / (ssize * 0.53)))
    tchars = max(6, int((w - 2 * pad) / (tsize * 0.56)))
    tlines = textwrap.wrap(title, tchars) if title else []
    slines = textwrap.wrap(sub, chars) if sub else []
    th = len(tlines) * tsize * 1.15
    sh = len(slines) * ssize * 1.32
    gh = (14 if tag else 0) + th + (4 if slines and tlines else 0) + sh
    cy = y + (h - gh) / 2
    if tag:
        o.append(T(ax, round(cy + 8, 1), tag, mcls, 9.5, anchor))
        cy += 14
    for i, line in enumerate(tlines):
        o.append(T(ax, round(cy + tsize * 0.86 + i * tsize * 1.15, 1), line, tcls, tsize, anchor))
    cy += th + (4 if slines and tlines else 0)
    for i, line in enumerate(slines):
        o.append(T(ax, round(cy + ssize * 0.9 + i * ssize * 1.32, 1), line, scls, ssize, anchor))
    return "".join(o)


def arrow(x1, y1, x2, y2, hot=False, dash=False):
    cls = "s-ln" + (" hot" if hot else "") + (" dash" if dash else "")
    m = "arr-hot" if hot else "arr"
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}" marker-end="url(#{m})"/>'


def path(d, hot=False, dash=False, head=True):
    cls = "s-ln" + (" hot" if hot else "") + (" dash" if dash else "")
    m = f' marker-end="url(#{"arr-hot" if hot else "arr"})"' if head else ""
    return f'<path d="{d}" class="{cls}"{m}/>'


def svg(w, h, body, label):
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}" '
            f'preserveAspectRatio="xMidYMid meet">{body}</svg>')


DEFS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
        '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M0,0 L10,5 L0,10 z" class="s-arrow"/></marker>'
        '<marker id="arr-hot" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M0,0 L10,5 L0,10 z" class="s-arrow hot"/></marker>'
        '</defs></svg>')


# --------------------------------------------------------------------------------------
def g_stairs():
    """Title graphic: the five stages as a staircase of bites."""
    steps = [("STAGE 1", "Get in the door", "Bites 1 to 8", "Tue Dec 1"),
             ("STAGE 2", "See it run", "Bites 9 to 14", "Wed Dec 2"),
             ("STAGE 3", "When it breaks", "Bites 15 to 19", "Thu Dec 3"),
             ("STAGE 4", "Make it stick", "Bites 20 to 24", "Dec to mid-Jan"),
             ("STAGE 5", "Level up", "Bites 25 to 28", "After mid-Jan")]
    o, base, w = [], 392, 122
    for i, (tag, name, bites, when) in enumerate(steps):
        h = 112 + i * 62
        x, y = 8 + i * w, base - h
        cls = "s-hot" if i < 3 else "s-box2"
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" class="{cls}"/>')
        o.append(T(x + 11, y + 22, tag, "s-ma", 9.5))
        o.append(T(x + 11, y + 43, name, "s-t", 13.5))
        o.append(T(x + 11, y + 62, bites, "s-s", 11.5))
        o.append(T(x + 11, y + 79, when, "s-m", 9.5))
    o.append(f'<line x1="8" y1="{base}" x2="{8 + 5 * w}" y2="{base}" class="s-ln"/>')
    o.append(T(8, base + 20, "LIVE SESSIONS", "s-ma", 9.5))
    o.append(T(8 + 3 * w + 11, base + 20, "SELF-PACED, THEN ADMINISTRATION", "s-m", 9.5))
    return svg(626, 420, "".join(o), "Five stages drawn as a staircase: three live days in December, "
               "then self-paced homework to mid-January, then the administration level-up")


def g_picture():
    """What the team helps run: the request path and the image supply path."""
    o = []
    o.append('<rect x="566" y="14" width="420" height="196" rx="10" class="s-zone"/>')
    o.append(T(578, 31, "YOUR TEAM’S PROJECTS ON ECP", "s-ma", 9.5))
    o.append(box(14, 40, 150, 84, "People and systems", "ask for a notice service", center=True))
    o.append(box(200, 40, 160, 84, "Load balancer and DNS", "the address the world sees", center=True))
    o.append(box(396, 40, 140, 84, "OpenShift router", "run by the platform", center=True))
    o.append(box(578, 40, 84, 84, "Route", "hostname, TLS", "s-hot", center=True, pad=6))
    o.append(box(676, 40, 84, 84, "Service", "one address", "s-hot", center=True, pad=6))
    o.append(box(774, 40, 104, 84, "Pods", "notice services, Exstream", "s-hot", center=True, pad=6))
    o.append(box(892, 40, 84, 84, "Database", "PostgreSQL", center=True, pad=6))
    for x1, x2 in [(164, 200), (360, 396), (536, 578), (662, 676), (760, 774), (878, 892)]:
        o.append(arrow(x1, 82, x2 - 2, 82))
    o.append(box(14, 146, 150, 52, "Team builds an image", None, "s-box2", center=True, tsize=13))
    o.append(box(200, 146, 160, 52, "Nexus registry", None, "s-box2", center=True, tsize=13))
    o.append(arrow(164, 172, 198, 172))
    o.append(path("M360,172 H826 V127", hot=True))
    o.append(T(396, 164, "ECP PULLS THE IMAGE FROM NEXUS", "s-ma", 9.5))
    o.append('<rect x="14" y="228" width="972" height="58" rx="8" class="s-ink"/>')
    o.append(T(30, 252, "RUN FOR EVERY TENANT BY THE ECP PLATFORM TEAM", "s-mw", 9.5))
    o.append(T(30, 273, "Nodes · storage · quotas · logging · monitoring · backup · updates", "s-tw", 14))
    return svg(1000, 300, "".join(o), "A request travels from people and systems through the load balancer and the "
               "OpenShift router to a route, a service and pods in the team's projects, which use a database. "
               "Images are built by the team, pushed to Nexus and pulled by ECP. The platform team runs nodes, "
               "storage, quotas, logging, monitoring, backup and updates for every tenant.")


def g_layers():
    o = []
    o.append('<rect x="10" y="10" width="980" height="380" rx="12" class="s-box2"/>')
    o.append('<rect x="30" y="70" width="660" height="300" rx="10" class="s-box"/>')
    o.append('<rect x="50" y="130" width="406" height="220" rx="10" class="s-steel"/>')
    o.append('<rect x="70" y="186" width="190" height="144" rx="8" class="s-hot"/>')
    o.append(T(86, 214, "1  CONTAINER", "s-ma", 12))
    p, _ = para(86, 240, "The application and everything it needs, packed once and never edited in place.", 20, size=13.5)
    o.append(p)
    o.append(T(68, 160, "2  POD", "s-ma", 12))
    p, _ = para(276, 204, "One or more containers that share an address and a lifetime. Replaced, not repaired.", 20, size=14)
    o.append(p)
    o.append(T(48, 100, "3  KUBERNETES", "s-ma", 12))
    p, _ = para(476, 150, "Keeps the number of pods you declared running, places them on nodes, and replaces the ones "
                "that fail.", 24, size=14)
    o.append(p)
    o.append(T(28, 42, "4  OPENSHIFT", "s-ma", 12))
    p, _ = para(712, 96, "Kubernetes plus what a production team needs around it: routes, a web console, sign-in, "
                "monitoring, logging, and operators that run the platform itself.", 31, size=14.5)
    o.append(p)
    return svg(1000, 400, "".join(o), "Four nested layers: a container inside a pod, pods managed by Kubernetes, "
               "and OpenShift around Kubernetes")


def g_request():
    o = []
    o.append('<rect x="206" y="12" width="782" height="286" rx="10" class="s-zone"/>')
    o.append(T(220, 32, "PROJECT: YOUR TEAM’S FENCED SPACE ON THE CLUSTER", "s-ma", 9.5))
    o.append(box(14, 70, 150, 78, "Browser", "asks for a hostname", center=True))
    o.append(box(226, 70, 160, 78, "Route", "hostname and TLS at the edge", "s-hot", center=True))
    o.append(box(432, 70, 160, 78, "Service", "one stable name and address", "s-hot", center=True))
    o.append('<rect x="640" y="46" width="334" height="126" rx="10" class="s-box2"/>')
    o.append(T(654, 66, "DEPLOYMENT: KEEPS THE COPIES YOU DECLARED", "s-ma", 9.5))
    for i in range(3):
        o.append(box(654 + i * 104, 80, 96, 78, "Pod", "a running copy", center=True, pad=6, tsize=13.5, ssize=10.5))
    o.append(arrow(164, 109, 224, 109))
    o.append(arrow(386, 109, 430, 109))
    o.append(arrow(592, 109, 638, 109))
    o.append(box(640, 214, 160, 66, "ConfigMap, Secret", "settings and credentials", "s-steel", center=True, tsize=14, ssize=12))
    o.append(box(814, 214, 160, 66, "Storage claim", "data that outlives a pod", "s-steel", center=True, tsize=14, ssize=12))
    o.append(arrow(720, 214, 720, 174))
    o.append(arrow(894, 214, 894, 174))
    p, _ = para(226, 212, "A pod’s address changes every time it is replaced. The Service keeps one address in front of "
                "them, and the Route gives that Service a hostname outside the cluster.", 52, size=13.5)
    o.append(p)
    return svg(1000, 310, "".join(o), "A request goes from a browser to a route, then a service, then one of several pods "
               "kept running by a deployment. A ConfigMap, a Secret and a storage claim feed the pods. Everything "
               "except the browser sits inside a project.")


def g_doors():
    rows = [("access.redhat.com", "Customer Portal", "Support cases, Knowledgebase, security advisories, downloads"),
            ("docs.redhat.com", "Documentation", "Product documentation, split by version"),
            ("console.redhat.com", "Hybrid Cloud Console", "Subscriptions, cluster manager, Red Hat Lightspeed (formerly Insights)"),
            ("catalog.redhat.com", "Ecosystem Catalog", "Certified container images and operators, with a health grade"),
            ("developers.redhat.com", "Developer program", "Sandbox, learning paths, cheat sheets")]
    o = [box(14, 118, 210, 92, "Your Red Hat login", "under the IRS organization account", "s-ink", dark=True, center=True)]
    for i, (site, name, job) in enumerate(rows):
        y = 12 + i * 61
        o.append(f'<rect x="300" y="{y}" width="686" height="51" rx="8" class="{"s-hot" if i == 0 else "s-box"}"/>')
        o.append(T(316, y + 22, site, "s-t", 14))
        o.append(T(316, y + 40, name.upper(), "s-m", 9.5))
        o.append(T(540, y + 31, job, "s-s", 12.5))
        o.append(path(f"M224,164 H262 V{y + 25} H298"))
    return svg(1000, 320, "".join(o), "One Red Hat login under the IRS account opens five sites: the Customer Portal, "
               "the documentation, the Hybrid Cloud Console, the Ecosystem Catalog and the developer program")


def g_boundary():
    o = []
    o.append('<rect x="14" y="14" width="322" height="282" rx="10" class="s-zone"/>')
    o.append(T(28, 34, "RED HAT, ON THE INTERNET", "s-m", 9.5))
    o.append(box(34, 50, 282, 62, "Image registries", "registry.redhat.io and quay.io", center=True))
    o.append(box(34, 132, 282, 62, "Customer Portal and docs", "cases, Knowledgebase, documentation", center=True))
    o.append(box(34, 214, 282, 62, "Hybrid Cloud Console", "expects clusters that report in", center=True))
    o.append('<rect x="392" y="20" width="26" height="276" rx="4" class="s-ink"/>')
    o.append(T(405, 12, "THE BOUNDARY", "s-ma", 9.5, "middle"))
    o.append('<rect x="560" y="14" width="426" height="282" rx="10" class="s-zone"/>')
    o.append(T(574, 34, "INSIDE THE IRS", "s-ma", 9.5))
    o.append(box(580, 50, 180, 62, "Registries inside", "Nexus, and a mirror of Red Hat images", "s-hot", center=True))
    o.append(box(796, 50, 170, 62, "ECP clusters", "pull only from inside", "s-hot", center=True))
    o.append(box(580, 132, 180, 62, "You", "on an IRS workstation", center=True))
    o.append(arrow(316, 81, 578, 81, hot=True))
    o.append(arrow(760, 81, 794, 81, hot=True))
    o.append(T(428, 64, "images, copied in", "s-ma", 9.5))
    o.append(T(428, 100, "on a schedule", "s-ma", 9.5))
    o.append(arrow(580, 163, 318, 163))
    o.append(T(428, 146, "you read, search", "s-m", 9.5))
    o.append(T(428, 182, "and open cases", "s-m", 9.5))
    o.append(path("M881,112 V245 H424", dash=True, head=False))
    o.append('<line x1="424" y1="232" x2="424" y2="258" class="s-ln"/>')
    o.append(T(580, 236, "CLUSTER HEALTH DATA STOPS AT THE BOUNDARY", "s-m", 9.5))
    o.append(T(580, 270, "so the Hybrid Cloud Console cannot see ECP", "s-s", 12.5))
    return svg(1000, 310, "".join(o), "Red Hat's registries, Customer Portal and Hybrid Cloud Console sit on the internet. "
               "Images are copied through the boundary into a mirror registry on a schedule and ECP pulls only from "
               "inside. You read documentation and open cases from a workstation. Cluster health data does not leave, "
               "so the console cannot see ECP.")


def g_patch():
    """One advisory, three ways the fix arrives."""
    lanes = [("Cluster nodes", "PLATFORM TEAM",
              "Updated by the cluster itself during an OpenShift update. Nobody patches a node by hand.", "s-box"),
             ("RHEL servers and virtual machines", "LINUX TEAMS",
              "Packages arrive through Satellite, and automation applies them in batches.", "s-box"),
             ("Your container images", "YOUR TEAM",
              "A container is never patched in place. Rebuild the image on the fixed base image, push it to Nexus, "
              "and roll the Deployment.", "s-hot")]
    o = [box(14, 76, 184, 96, "Red Hat ships a fix", "the advisory names the fixed version", "s-ink", dark=True,
             center=True, tsize=15)]
    for i, (name, who, how, cls) in enumerate(lanes):
        y = 12 + i * 78
        o.append(f'<rect x="262" y="{y}" width="724" height="66" rx="8" class="{cls}"/>')
        o.append(T(278, y + 28, name, "s-t", 14.5))
        o.append(T(278, y + 48, who, "s-ma" if cls == "s-hot" else "s-m", 9.5))
        p, n = para(566, y + (30 if len(how) < 96 else 23), how, 62, size=12)
        o.append(p)
        o.append(path(f"M198,124 H230 V{y + 33} H260", hot=cls == "s-hot"))
    return svg(1000, 248, "".join(o), "One fix from Red Hat arrives three ways. Cluster nodes are updated by the cluster "
               "during an OpenShift update, by the platform team. RHEL servers and virtual machines get packages "
               "through Satellite, applied by automation. Container images are rebuilt on the fixed base image, "
               "pushed to Nexus and rolled out by your team.")


def g_triage():
    o = []
    o.append(box(14, 24, 360, 96, "Are other pods or projects failing too?", None, "s-hot", tag="QUESTION 1", tsize=17))
    o.append(box(14, 204, 360, 96, "Is the pod failing on a platform resource: storage, quota, a node?", None, "s-hot",
                 tag="QUESTION 2", tsize=16))
    o.append(box(540, 24, 446, 96, "Platform incident", "Tell the ECP platform team. Do not dig.", "s-ink", dark=True,
                 tag="YES", tsize=18, ssize=14))
    o.append(box(540, 156, 446, 92, "Shared", "You diagnose, raise a ticket with evidence, and stay engaged while the "
                 "platform team provides.", "s-steel", tag="YES", tsize=18, ssize=13.5))
    o.append(box(540, 258, 446, 66, "Yours", "Fix the application, its settings or its manifest.", tag="NO", tsize=18,
                 ssize=13.5))
    o.append(arrow(374, 72, 538, 72))
    o.append(arrow(194, 120, 194, 202))
    o.append(T(206, 166, "NO", "s-m", 10.5))
    o.append(path("M374,236 H456 V202 H538"))
    o.append(path("M374,268 H456 V291 H538"))
    return svg(1000, 334, "".join(o), "Two questions. If other pods or projects are failing too, it is a platform incident. "
               "If not, and the pod is failing on a platform resource, it is shared. Otherwise it is yours.")


def g_nexus():
    cols = [14, 211, 408, 605, 802]
    w, h = 184, 58
    o = [T(14, 22, "IN THE LAB: PARKSMAP", "s-m", 9.5)]
    lab = [None, "Image in a public registry", "OpenShift pulls it", "Deployment, Service, Route", "Running application"]
    for i, t in enumerate(lab):
        if t:
            o.append(box(cols[i], 32, w, h, t, None, "s-box", center=True, tsize=13))
    for i in (1, 2, 3):
        o.append(arrow(cols[i] + w, 61, cols[i + 1] - 2, 61))
    o.append(T(14, 122, "AT EPCNL", "s-ma", 9.5))
    job = ["Team builds the image", "Push to Nexus", "ECP pulls from Nexus", "Deployment, Service, Route", "Running application"]
    sub = ["outside the cluster", "the team’s registry", "needs a pull secret", None, None]
    for i, t in enumerate(job):
        o.append(box(cols[i], 132, w, h, t, sub[i], "s-hot" if i < 3 else "s-box", center=True, tsize=13, ssize=10.5))
    for i in range(4):
        o.append(arrow(cols[i] + w, 161, cols[i + 1] - 2, 161, hot=i < 2))
    o.append(path(f"M{cols[3] - 6},24 V200", dash=True, head=False))
    o.append(T(cols[3] + 2, 212, "THE SAME FROM HERE ON", "s-m", 9.5))
    o.append(T(14, 248, "SIX MANIFESTS TRAVEL WITH EVERY MICROSERVICE", "s-ma", 9.5))
    names = ["ServiceAccount", "Deployment", "Service", "Route", "ConfigMap", "Secret"]
    for i, n in enumerate(names):
        o.append(box(14 + i * 163, 258, 153, 36, n, None, "s-steel", center=True, tsize=12.5))
    return svg(1000, 300, "".join(o), "In the lab an image comes from a public registry. At EPCNL the team builds the "
               "image, pushes it to Nexus and ECP pulls it from Nexus with a pull secret. From the Deployment, Service "
               "and Route onward the two are the same. Six manifests travel with every microservice: ServiceAccount, "
               "Deployment, Service, Route, ConfigMap and Secret.")


def g_case():
    xs = [14, 213, 412, 611, 810]
    w, h = 176, 112
    steps = [("1  EVIDENCE", "Read, do not change", "describe, logs, events"),
             ("2  DECIDE", "Your team agrees", "a case is needed, and at what severity"),
             ("3  OPEN", "Case in the portal", "summary, version, impact, cluster ID, files"),
             ("4  WORK IT", "Red Hat Support", "reply in the case, one issue per case"),
             ("5  CLOSE", "Write it down", "cause, fix and solution number")]
    o = []
    for i, (tag, t, sub) in enumerate(steps):
        o.append(box(xs[i], 14, w, h, t, sub, "s-hot" if i == 2 else "s-box", tag=tag, tsize=15.5, ssize=12.5))
        if i < 4:
            o.append(arrow(xs[i] + w, 70, xs[i + 1] - 2, 70))
    o.append(box(14, 150, 476, 104, "A tenant gathers", "The output of describe, logs and events for your own project, "
                 "saved to files.", "s-steel", tsize=16.5, ssize=14))
    o.append(box(510, 150, 476, 104, "The platform team gathers", "A must-gather of the cluster. It needs the "
                 "cluster-admin role, and on a disconnected cluster the image comes from the mirror.", "s-ink",
                 dark=True, tsize=16.5, ssize=14))
    return svg(1000, 268, "".join(o), "Five steps: gather evidence without changing anything, agree with your team that a "
               "case is needed, open the case in the Customer Portal, work it with Red Hat Support, and write down "
               "the cause and fix. A tenant gathers output for its own project. The platform team gathers a must-gather.")


def g_path():
    o = []
    o.append(box(14, 34, 150, 84, "DO080", "Technical overview. No cost.", tag="START", center=True, tsize=17))
    o.append(box(196, 34, 176, 84, "DO180", "Administration I: operating a cluster", "s-hot", tag="BITES 9 TO 23", center=True, tsize=17))
    o.append(box(404, 34, 176, 84, "DO280", "Administration II: configuring a cluster", "s-hot", tag="BITES 25 TO 27", center=True, tsize=17))
    o.append(box(612, 34, 130, 84, "EX280", "Administration exam", "s-ink", dark=True, tag="CREDENTIAL", center=True, tsize=17))
    for a, b in [(164, 196), (372, 404), (580, 612)]:
        o.append(arrow(a, 76, b - 2, 76))
    opts = [("DO380", "scaling and day two"), ("DO370", "storage"), ("DO316", "virtual machines")]
    for i, (c, s) in enumerate(opts):
        y = 8 + i * 48
        o.append(f'<rect x="800" y="{y}" width="186" height="40" rx="8" class="s-box"/>')
        o.append(T(812, y + 25, c, "s-t", 14))
        o.append(T(872, y + 25, s, "s-s", 11.5))
        o.append(path(f"M742,76 H770 V{y + 20} H798"))
    o.append(T(800, 164, "THEN, BY DUTY", "s-m", 9.5))
    tiers = [("Foundation", "terms, assisted tasks", 14, 358, "s-box2"),
             ("Practitioner", "routine work on your own: the default team target", 380, 362, "s-good"),
             ("Advanced and specialist", "troubleshooting, design", 750, 236, "s-box2")]
    for name, s, x, w, cls in tiers:
        o.append(f'<rect x="{x}" y="186" width="{w}" height="46" rx="6" class="{cls}"/>')
        o.append(T(x + 12, 206, name, "s-t", 13))
        o.append(T(x + 12, 223, s, "s-s", 11))
    return svg(1000, 242, "".join(o), "The course path: DO080 overview, then DO180, then DO280, then the EX280 exam, "
               "then DO380, DO370 or DO316 by duty. Practitioner level, routine work on your own, is the default "
               "team target.")


def g_heal():
    o = []
    o.append(box(14, 80, 250, 110, "Deployment", "declares two copies and keeps counting", "s-hot", tag="WANTS 2",
                 tsize=19, ssize=13.5))
    o.append(box(370, 10, 230, 68, "Pod A", "running", "s-good", center=True, tsize=16, ssize=13))
    o.append('<rect x="370" y="101" width="230" height="68" rx="8" class="s-zone"/>')
    o.append(T(485, 131, "Pod B", "s-t", 16, "middle"))
    o.append(T(485, 152, "deleted", "s-s", 13, "middle"))
    o.append(box(370, 192, 230, 68, "Pod C", "started to replace B", "s-good", center=True, tsize=16, ssize=13))
    o.append(arrow(264, 115, 368, 46))
    o.append(arrow(264, 155, 368, 224))
    o.append(box(716, 80, 270, 110, "Service", "one address; sends traffic only to pods that are ready", "s-ink",
                 dark=True, tag="NEVER CHANGES", tsize=19, ssize=13.5))
    o.append(arrow(716, 115, 602, 46))
    o.append(arrow(716, 155, 602, 224))
    return svg(1000, 270, "".join(o), "A deployment wants two copies. Pod B is deleted, so the deployment starts pod C. "
               "The service keeps one address and sends traffic only to pods that are ready.")


def g_loop():
    o = []
    xs = [14, 352, 690]
    items = [("OBSERVE", "What is actually running"), ("COMPARE", "With what was declared"), ("ACT", "Change it until they match")]
    for i, (tag, t) in enumerate(items):
        o.append(box(xs[i], 14, 296, 74, t, None, "s-hot" if i == 2 else "s-box", tag=tag, center=True, tsize=16))
    o.append(arrow(310, 51, 350, 51))
    o.append(arrow(648, 51, 688, 51))
    o.append(path("M838,88 V122 H162 V90"))
    o.append(T(500, 142, "AND AGAIN, FOR AS LONG AS THE CLUSTER RUNS", "s-m", 9.5, "middle"))
    return svg(1000, 150, "".join(o), "An operator observes what is running, compares it with what was declared, acts "
               "until they match, and repeats for as long as the cluster runs")


def g_account():
    o = []
    o.append(box(14, 14, 176, 84, "IRS Org Admin", "sends the invitation", tag="STEP 1", center=True, tsize=14.5))
    o.append(box(232, 14, 196, 84, "Your Red Hat login", "registered from that email, with your IRS address", "s-hot", tag="STEP 2", center=True, tsize=14.5, ssize=11))
    o.append(box(470, 14, 206, 84, "IRS organization account", "holds the subscriptions", "s-ink", dark=True, tag="STEP 3", center=True, tsize=14.5, ssize=11))
    for i, t in enumerate(["Support cases", "Docs and downloads", "Learning seat"]):
        y = 8 + i * 33
        o.append(box(740, y, 246, 27, t, None, "s-good", center=True, tsize=12.5, r=6))
        o.append(path(f"M676,56 H708 V{y + 13.5} H738"))
    o.append(arrow(190, 56, 230, 56))
    o.append(arrow(428, 56, 468, 56))
    o.append(box(232, 124, 196, 60, "A login you made yourself", None, "s-amber", center=True, tsize=13.5))
    o.append(box(470, 124, 516, 60, "Lands in a personal account", "No IRS entitlements, and Red Hat cannot move an existing login into another account.", "s-amber", tsize=13.5, ssize=11.5))
    o.append(arrow(428, 154, 468, 154))
    o.append(T(14, 158, "THE DETOUR", "s-m", 9.5))
    return svg(1000, 194, "".join(o), "An IRS organization administrator invites you; you register a Red Hat login from "
               "that invitation; the login sits under the IRS organization account, which unlocks support cases, "
               "documentation and downloads, and a learning seat. A login you create yourself lands in a personal "
               "account with no IRS entitlements and cannot be moved in.")
