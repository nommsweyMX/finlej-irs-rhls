"""The web-UI track of each lab: the same steps as labs.py, done with the mouse.

One flow per bite. A flow is split into phases, one per step of the lab's terminal track, so the
two can be read side by side. The screens are drawings (see mockui.py). What they rest on:

  * OpenShift web console: navigation, tab, action, button and field names come from the console's
    4.21 source (openshift/console, and the networking and monitoring plugins). What the lists hold is
    the same sample data as the terminal track, so it is representative, not captured.
  * Customer Portal search and the support case form: the steps in the OpenShift 4.21 Support guide.
  * Course lab sign-in: the DO180 text (4.18 edition).
  * Podman Desktop: its current source.
  * Every other site is marked illustrative: its own labels were not checked, so the track goes
    by address where it can and describes the rest.
"""
from mockui import (HL, Flow, T, KV, SEC, P, DD, BOX, TOOLS, LOGV, LOGB, PTERM, EVS, MSG, TOPO, SIDETABS, SCHEMA, RES, COLS,
                    DOCPAGE, Form, ft, fs, fr, fc, fa, fg, fh, fb, fx, menu, modal, head, e, HELP_MENU, PLUS_MENU,
                    POD_TABS, DEP_TABS, DEP_ACTIONS, POD_ACTIONS, API_TABS, SET_TABS, SVC_TABS)

FLOWS = {}

B_CON = "Menu, tab, button and field names are from the OpenShift 4.21 web console source. The data is the lab’s sample data."
B_SITE = "This site’s own labels were not checked. The track goes by address where it can and describes the rest."
B_GUIDE = "The portal steps follow the OpenShift 4.21 Support guide. Console names are from the 4.21 console source."
PORTAL = "Red Hat Customer Portal"
DOCS = "Red Hat Documentation"
CID = "6f1c2a4e-0000-4000-8000-5b1d9e7c3a20"
PARKS = "quay.io/openshiftroadshow/parksmap:latest"
K5, FX, BJ = "parksmap-65c4f8b676-k5gkk", "parksmap-65c4f8b676-fxcrq", "parksmap-65c4f8b676-bjz5g"
BADTAG, BADCFG, LOWMEM = "badtag-5c8d7f9b6-zx2lm", "badconfig-7b6f5d4c9-q8w2n", "lowmem-6d5c4b3a2-m4k7p"


def flow(n, basis=B_CON, checked=True):
    FLOWS[n] = Flow(n, basis, checked)
    return FLOWS[n]


def LINK(text):
    return f'<p class="m-p"><a data-hit="link:{e(text)}">{e(text)} ↗</a></p>'


def BTN(text, cls="pri"):
    return f'<div class="m-bts"><span class="m-btn {cls}" data-hit="btn:{e(text)}">{e(text)}</span></div>'


# ------------------------------------------------------------------ pages of the console
def projects(names, hl=()):
    return ("/k8s/cluster/projects", head("Projects", btn="Create Project"),
            TOOLS(BOX("Search by name...")) + T(["Name", "Display name", "Status", "Requester"],
                                               [[n, "No display name", ("Active", "ok"), "developer"] for n in names],
                                               kebab=True, opt=(1, 3), hl=hl))


PCOLS = ["Name", "Status", "Ready", "Restarts", "Owner", "Memory", "CPU", "Created"]


def pods(ns, rows, hl=(), opt=(3, 4, 5, 6, 7)):
    return (f"/k8s/ns/{ns}/pods", head("Pods", btn="Create Pod"),
            TOOLS(DD("Filter", "flt:Filter"), BOX("Search by name...")) + T(PCOLS, rows, kebab=True, opt=opt, hl=hl))


def pod_head(name, status=("Running", "ok"), tab="Details"):
    return head(name, kind="P", crumbs="Pods › Pod details", status=status, tabs=POD_TABS, tab=tab, actions=True)


def pod_details(name, ns, status, containers, node="worker01", ip="10.128.2.138", hl=()):
    return (KV(("Name", name), ("Namespace", ns), ("Status", status), ("Pod IP", ip), ("Node", node), hl=hl)
            + SEC("Containers") + T(["Name", "Image", "State", "Restarts"], containers, opt=(1,)))


def deps(ns, rows, hl=()):
    return (f"/k8s/ns/{ns}/deployments", head("Deployments", btn="Create Deployment"),
            TOOLS(BOX("Search by name...")) + T(["Name", "Status", "Labels", "Pod selector"], rows, kebab=True, opt=(2, 3), hl=hl))


def dep_head(name, tab="Details"):
    return head(name, kind="D", crumbs="Deployments › Deployment details", tabs=DEP_TABS, tab=tab, actions=True)


def dep_details(name, ns, count, image, cname=None, hl=(), himg=False, extra=()):
    row = [cname or name, image, "-", "8080/TCP"]
    return (P(f"**{count}**", "ring")
            + KV(("Name", name), ("Namespace", ns), ("Update strategy", "RollingUpdate"), ("Status", ("Up to date", "ok")), *extra, hl=hl)
            + SEC("Containers") + T(["Name", "Image", "Resource limits", "Ports"], [[HL] + row if himg else row], link=False, opt=(2, 3)))


def events(ns, items, kind="All types"):
    return (f"/k8s/ns/{ns}/events", head("Events"),
            TOOLS(DD("Resources", "flt:res"), DD(kind, "flt:type")) + P("Streaming events...", "dim") + EVS(*items))


ACOLS = ["Kind", "Group", "Version", "Namespaced", "Description"]


def api(rows, group="All groups", kind="", hl=()):
    return ("/api-explorer", head("API Explorer"),
            TOOLS(DD(group, "flt:group"), DD("All versions", "flt:ver"), DD("All scopes", "flt:scope"), BOX("Filter by kind", kind))
            + T(ACOLS, rows, opt=(3, 4), hl=hl))


def api_head(kind, tab="Details"):
    return head(kind, crumbs="API Explorer › Resource details", tabs=API_TABS, tab=tab)


def api_details(kind, version, text, group="", short="", hl=("Description",)):
    pairs = [("Kind", kind)] + ([("API group", group)] if group else []) + [
        ("API version", version), ("Namespaced", "true"),
        ("Verbs", "create, delete, deletecollection, get, list, patch, update, watch")]
    pairs += ([("Short names", short)] if short else []) + [("Description", text)]
    return KV(*pairs, hl=hl)


def access(verb, plural, ns, rows, hl=()):
    return (TOOLS(DD(verb, "flt:verb", "Verb"))
            + P(f"The following subjects can **{verb}** {plural} in namespace **{ns}**")
            + T(["Subject", "Type"], rows, link=False, hl=hl))


VERBS = ["create", "delete", "deletecollection", "get", "list", "patch", "update", "watch"]


def settings(hl=(), tab="Details"):
    return ("/settings/cluster", head("Cluster Settings", tabs=SET_TABS, tab=tab),
            KV(("Current version", "4.21.5"), ("Update status", "Available updates"), ("Channel", "stable-4.21"), hl=hl)
            + LINK("View release notes") + P("4.21.5 ──── 4.21.7   + More", "path") + BTN("Select a version", "")
            + KV(("Cluster ID", CID)))


def svc_list(ns, rows):
    return (f"/k8s/ns/{ns}/services", head("Services", btn="Create Service"),
            T(["Name", "Labels", "Pod selector", "Location"], rows, kebab=True, opt=(1,)))


def svc_head(name, tab="Details"):
    return head(name, kind="S", crumbs="Services › Service details", tabs=SVC_TABS, tab=tab, actions=True)


def svc_details(name, ns, ip, sel):
    return (KV(("Name", name), ("Namespace", ns), ("Pod selector", sel))
            + SEC("Service routing")
            + KV(("Hostname", f"{name}.{ns}.svc.cluster.local"),
                 (HL, "Service address", f"Cluster IP  {ip}   Accessible within the cluster only"))
            + SEC("Service port mapping")
            + T(["Name", "Port", "Protocol", "Pod port or name"], [["8080-tcp", "8080", "TCP", "8080"]], link=False))


def overview():
    return ("/dashboards", head("Overview", tabs=["Cluster"], tab="Cluster"),
            SEC("Details") + KV(("Cluster API address", "https://api.ocp4.example.com:6443"), ("Cluster ID", CID),
                                ("Infrastructure provider", "None"), ("OpenShift version", "4.21.5"),
                                ("Update channel", "stable-4.21")))


def prow(name, status="Running", ready="1/1", restarts="0", mem="412.3 MiB", cpu="0.004 cores", age="24 minutes ago", owner=None):
    mark = "ok" if status == "Running" else ("warn" if status == "Pending" else "bad")
    return [name, (status, mark), ready, restarts, owner or name.rsplit("-", 1)[0], mem, cpu, age]


def crow(name, image, state, restarts="0"):
    return [name, image, state, restarts]


# ============================================================================== day 1
# ---- 1
f = flow(1, "The addresses are real. " + B_SITE, checked=False)
f.phase("Sign in")
f.site(PORTAL, right=["Search", "Log in"]).show("about:blank", None, "")
f.addr("access.redhat.com")
f.show(bd=P("The front page of the Customer Portal."))
f.click("top:Log in", "Click **Log in**, and sign in with the login from your invitation email.", chip="Log in")
f.site(PORTAL, right=["Search", "Your name"]).show(bd=P("The front page again, with your name at the top right."))
f.look("You are signed in.", ["!! Your name shows at the top right"],
       "A login you made yourself signs in too. Signing in proves nothing yet.", at="top:Your name")
f.phase("Find the account number")
f.click("top:Your name", "Click your name to open its menu.", chip="Your name")
f.over(menu([("Login: the one you registered", "h"), ("Account number: the organization’s number", "h hl"), "-",
             "Account details", "Log out"], "top:Your name"))
f.look("Read the account number.",
       ["Login   the one you registered from the invitation",
        "!! Account number   the same number for everyone under the IRS organization"],
       "Compare it with a teammate’s. A different number means a personal account. If the menu does not show it, "
       "your account details page does.")
f.phase("Open Support Cases")
f.addr("access.redhat.com/support/cases")
f.show(hd=head("Support cases"), bd=MSG("Your organization’s cases are listed here.",
                                        "A login without the case permission reads “Valid credentials, but no direct "
                                        "support from Red Hat” in this place."))
f.look("The case list opens.", ["!! The case list opens, with no “subscription required” message"],
       "If you read “Valid credentials, but no direct support from Red Hat”, your login lacks the case permission. "
       "Ask an Org Admin.")

# ---- 2
f = flow(2, "The addresses are real. " + B_SITE, checked=False)
f.phase("Is this image supported?")
f.site("Red Hat Ecosystem Catalog").show("about:blank", None, "")
f.addr("catalog.redhat.com")
f.use(Form(ft("Search the catalog", ph="Search")))
f.fill("Search the catalog", "ubi9", what="the search box")
f.typed("f:Search the catalog", "Press Enter.", chip="Enter")
f.show(hd=head("Results for “ubi9”"),
       bd=RES(("Red Hat Universal Base Image 9", "Container image · ubi9/ubi", "The base image this deck’s examples build on."),
              ("Red Hat Universal Base Image 9 Minimal", "Container image · ubi9/ubi-minimal", "A smaller variant."),
              ("Red Hat Universal Base Image 9 Micro", "Container image · ubi9/ubi-micro", "The smallest variant.")))
f.row("Red Hat Universal Base Image 9", None, head("Red Hat Universal Base Image 9", sub="ubi9/ubi"),
      KV(("Repository", "registry.access.redhat.com/ubi9/ubi"), (HL, "Health index", "a grade from A to F"),
         ("Tags and architectures", "listed on the page"), ("Last update", "a date")))
f.look("Read the health index.", ["Red Hat Universal Base Image 9", "!! Health index   a grade from A to F"],
       "The grade says how old and how severe the image’s unapplied security fixes are. A is current.")
f.phase("What changed in this release?")
f.site(DOCS)
f.addr("docs.redhat.com")
f.show(hd=head("Products"), bd=T(["Product"], [["Red Hat Enterprise Linux"], ["OpenShift Container Platform"],
                                               ["Red Hat Ansible Automation Platform"]]))
f.row("OpenShift Container Platform", "docs.redhat.com/en/documentation/openshift_container_platform/",
      head("OpenShift Container Platform"), "")
f.use(Form(fs("Version", "Choose a version"), fx(T(["Category"], [["Release notes"], ["Support"], ["Updating clusters"]], link=False))))
f.choose("Version", "4.21", ["4.21", "4.20", "4.19", "4.18"])
f.s["u"] = "docs.redhat.com/en/documentation/openshift_container_platform/4.21/"
f.look("Read the address: the version is part of it.",
       ["!! docs.redhat.com/en/documentation/openshift_container_platform/4.21/", "Release notes · Support · Updating clusters"],
       "Bite 3 is about reading the right one.", at="url")
f.phase("Who can open a case?")
f.site(PORTAL, right=["Search", "Your name"])
f.addr("access.redhat.com/support/cases")
f.show(hd=head("Support cases"), bd=MSG("Your organization’s cases are listed here."))
f.look("The page opens for a login that holds the case permission.",
       ["!! Anyone whose login has the support-case permission under the IRS account"],
       "An IRS Org Admin grants that permission. It is the proof from bite 1.")

# ---- 3
f = flow(3, B_CON + " The two web sites at the end are illustrative.")
f.phase("Ask the cluster its version", "oc get clusterversion · oc version")
f.ocp("admin").show(*overview(), nav=["Home", "Overview"])
f.mast("help", "Click the **?** at the top right: the Help menu.", "About", HELP_MENU, chip="?")
f.over(modal("About", KV(("OpenShift version", "4.21.5"), ("Kubernetes version", "v1.34.2"), ("Channel", "stable-4.21"),
                         ("Cluster ID", CID), ("API server", "https://api.ocp4.example.com:6443"),
                         hl=("OpenShift version", "Kubernetes version"))))
f.look("Read the two versions.", ["!! OpenShift version   4.21.5", "!! Kubernetes version   v1.34.2"],
       "4.21 is the minor version, and it picks your documentation. The 5 is the patch level. "
       "This box shows the OpenShift version only to a login that may read it.")
f.over(None)
f.go("Administration", "Cluster Settings", *settings(hl=("Current version",)))
f.look("The same number, where the platform team reads it.", ["!! Current version   4.21.5", "Channel   stable-4.21"])
f.phase("Open the documentation for that version")
f.site(DOCS)
f.addr("docs.redhat.com")
f.show(hd=head("Products"), bd=T(["Product"], [["Red Hat Enterprise Linux"], ["OpenShift Container Platform"],
                                               ["Red Hat Ansible Automation Platform"]]))
f.row("OpenShift Container Platform", "docs.redhat.com/en/documentation/openshift_container_platform/",
      head("OpenShift Container Platform"), "")
f.use(Form(fs("Version", "Choose a version"), fx(T(["Category", "Inside"],
                                       [["Release notes", "“uses Kubernetes 1.34 with CRI-O runtime”"],
                                        ["Support", "Getting support · Gathering data about your cluster"]], link=False))))
f.choose("Version", "4.21", ["4.21", "4.20", "4.19", "4.18"])
f.s["u"] = "docs.redhat.com/en/documentation/openshift_container_platform/4.21/"
f.look("Check the address before you read.", ["!! docs.redhat.com/en/documentation/openshift_container_platform/4.21/"],
       "Every page under this address is written for 4.21. A page for another version can be wrong for your cluster.", at="url")
f.phase("Find the support dates")
f.site(PORTAL, right=["Search", "Your name"])
f.addr("access.redhat.com/support/policy/updates/openshift")
f.show(hd=head("Red Hat OpenShift Container Platform Life Cycle Policy"),
       bd=T(["Version", "General availability", "Full support ends", "Maintenance support ends"],
            [[HL, "4.21", "a date", "a date", "a date"]], link=False))
f.look("Find the row for 4.21.", ["!! 4.21   general availability · full support ends · maintenance support ends"],
       "Today’s date against those two end dates gives the phase. Read the dates from the page: they are not copied here.")

# ---- 4
WEBEV = ("W", "P web-5c8d7f9b6-zx2lm", "Generated from kubelet on worker01 · 2 minutes ago",
         "Failed to pull image \"registry.example.com/team/web:1.9\": reading manifest 1.9 in registry.example.com/team/web: manifest unknown")
f = flow(4, B_GUIDE + " The solution’s title is an example.")
f.phase("Collect the exact error", "oc get events --field-selector type=Warning")
f.ocp("developer").show(*projects(["web-lab"]), nav=["Home", "Projects"])
f.go("Home", "Events", *events("web-lab", [
    ("P web-5c8d7f9b6-zx2lm", "Generated from default-scheduler · 3 minutes ago", "Successfully assigned web-lab/web-5c8d7f9b6-zx2lm to worker01"),
    WEBEV, ("W", "P web-5c8d7f9b6-zx2lm", "Generated from kubelet on worker01 · 2 minutes ago", "Error: ErrImagePull")]))
f.click("flt:type", "Open the **All types** list.", chip="All types")
f.over(menu(["All types", "Normal", "Warning"], "flt:type", on="All types"))
f.click("mi:Warning", "Choose **Warning**.", chip="Warning")
f.show(bd=events("web-lab", [[HL] + list(WEBEV), ("W", "P web-5c8d7f9b6-zx2lm", "Generated from kubelet on worker01 · 2 minutes ago",
                                                  "Error: ErrImagePull")], kind="Warning")[2])
f.look("Copy the exact error.", ["!! Failed to pull image … manifest unknown", "Error: ErrImagePull"],
       "Copy “manifest unknown”. Leave your own names and addresses out of the search box.")
f.phase("Search the Knowledgebase")
f.site(PORTAL, right=["Search", "Your name"], ill=False).show("access.redhat.com", None, P("The front page of the Customer Portal, signed in."))
f.click("top:Search", "On access.redhat.com, click **Search**.", chip="Search")
f.use(Form(ft("Search", ph="Search the Customer Portal", wide=True)))
f.fill("Search", "openshift ImagePullBackOff \"manifest unknown\"", what="the search box")
f.typed("f:Search", "Press Enter.", chip="Enter")
SOL = "Pods stay in ImagePullBackOff with “manifest unknown”"
RESULTS = RES((SOL, "Solution", "An example title. Yours will differ."),
              ("Troubleshooting image pulls", "Article", "Background reading."),
              ("Images · OpenShift Container Platform 4.21", "Documentation", "The product documentation."))
f.show(hd=head("Search results"), bd=COLS(Form(fg("Product"), fc("OpenShift Container Platform"),
                                               fc("Red Hat Enterprise Linux"), fg("Content type"), fc("Documentation")).html(), RESULTS))
f.click("chk:OpenShift Container Platform", "Under **Product**, tick **OpenShift Container Platform**.",
        chip="OpenShift Container Platform")
f.show(bd=COLS(Form(fg("Product"), fc("OpenShift Container Platform", True), fc("Red Hat Enterprise Linux"),
                    fg("Content type"), fc("Documentation")).html(), RESULTS))
f.look("Results of several kinds, now for one product.",
       ["Results of several kinds: Solutions, Articles, Documentation", "!! Filter by Product: OpenShift Container Platform"],
       "The component, what you were doing, and the exact error. Then narrow by product.")
f.phase("Read a Solution")
f.row(SOL, "access.redhat.com/solutions/…", head(SOL, sub="Solution"),
      KV((HL, "Environment", "the product and versions it applies to"), ("Issue", "what people saw"),
         ("Resolution", "the fix"), ("Root Cause", "why it happened"),
         ("Diagnostic Steps", "how to confirm you have the same problem")), cap="Click a result marked **Solution**.", chip="a Solution")
f.look("Read its five parts, Environment first.",
       ["!! Environment   the product and versions it applies to", "Issue · Resolution · Root Cause · Diagnostic Steps"],
       "Does it name your version? Does the fix assume a cluster that can reach the internet?")

# ---- 5
f = flow(5, B_CON + " The release notes and the advisory page are illustrative.")
f.phase("Find the advisory behind this version", "oc get clusterversion version -o jsonpath=…")
f.ocp("admin").show(*overview(), nav=["Home", "Overview"])
f.go("Administration", "Cluster Settings", *settings(hl=("Current version",)))
f.look("The version this cluster runs.", ["!! Current version   4.21.5"])
f.link("View release notes", note="It opens the release notes for 4.21, at the entry for 4.21.5, in a new browser tab.")
ADV = "RHSA-2026:NNNNN"
f.site(DOCS).show("docs.redhat.com/…/openshift_container_platform/4.21/html/release_notes", head("OpenShift Container Platform 4.21 release notes"),
                  SEC("4.21.5") + P("Issued: a date. OpenShift Container Platform release 4.21.5 is now available.")
                  + f'<p class="m-p">The list of bug fixes is in the <a data-hit="link:{ADV}">{ADV}</a> advisory.</p>')
f.link(ADV, "In the entry for **4.21.5**, click the advisory number.", "NNNNN stands in for a real advisory number.")
f.phase("Read the advisory")
f.site(PORTAL, right=["Search", "Your name"]).show(
    "access.redhat.com/errata/" + ADV, head(ADV + " - Security Advisory"),
    KV(("Synopsis", "Important: OpenShift Container Platform 4.21.5 bug fix and security update"),
       ("Type/Severity", "Security Advisory: Important"),
       (HL, "CVEs", "the vulnerabilities this update closes"),
       (HL, "Solution", "which version to update to, and where the instructions are")))
f.look("Read four fields.", ["Synopsis · Type/Severity", "!! CVEs   the vulnerabilities this update closes",
                             "!! Solution   which version to update to"],
       "RHSA is security, RHBA is bug fixes, RHEA is enhancements. Severity is Red Hat’s own rating: Low, Moderate, "
       "Important or Critical.")
f.phase("Compare with what is available", "oc adm upgrade")
f.ocp("admin").show(*settings(hl=("Update status", "Channel")), nav=["Administration", "Cluster Settings"])
f.look("Back in the console: Cluster Settings again.",
       ["Channel   stable-4.21", "!! Update status   Available updates, up to 4.21.7"],
       "4.21.5 runs and 4.21.7 exists, so this lab cluster is exposed until it updates. Leave **Select a version** "
       "alone: starting an update is the platform team’s decision. A cluster that cannot reach Red Hat’s update "
       "service shows no available updates here.")

# ---- 6
f = flow(6, "The sign-in to the course cluster follows the DO180 text. The learning site’s own labels were not checked.", checked=False)
RHLS = "Red Hat Learning Subscription"
f.phase("Sign in to your seat")
f.site(RHLS, right=["Your name"]).show("about:blank", None, "")
f.addr("rol.redhat.com", "The address of the learning site. Use the login your seat is tied to: the same one as bite 1.")
f.show(hd=head("Catalog"), bd=T(["Course", "Title"], [["DO180", "Red Hat OpenShift Administration I: Operating a Production Cluster"],
                                                     ["DO280", "Red Hat OpenShift Administration II: Configuring a Production Cluster"]]))
f.look("Your subscription’s course catalog opens.", ["!! The course catalog opens"],
       "No courses? The seat may sit on a different login: ask Ron.")
f.phase("Take the skills assessment")
f.addr("skills.ole.redhat.com")
f.show(hd=head("Skills assessment"), bd=MSG("Choose OpenShift administration and start.", "The buttons on this site are not drawn here."))
f.look("Take the assessment for OpenShift administration.", ["Your result, with a suggested course to start from"],
       "It suggests a starting point. It is not an exam.")
f.phase("Start the course lab")
f.site(RHLS, right=["Your name"]).show("rol.redhat.com", head("Catalog"),
                                       T(["Course", "Title"], [["DO180", "Red Hat OpenShift Administration I: Operating a Production Cluster"],
                                                               ["DO280", "Red Hat OpenShift Administration II: Configuring a Production Cluster"]]))
f.row("DO180", None, head("DO180", sub="Red Hat OpenShift Administration I"),
      MSG("The course’s lab controls are on this page.", "Create or start the lab environment, wait until it is ready, "
          "then open the workstation’s console."), cap="Click **DO180**.")
f.look("Start the lab environment, then open the workstation.",
       ["A workstation machine and a private OpenShift cluster, yours for the session"],
       "The names of these buttons differ between versions of the site, so they are not drawn. Nothing here is shared with "
       "ECP or with your teammates.")
f.say("`lab start intro-navigate` has no click path.", "Every exercise begins with a `lab start` command, typed in the "
      "workstation’s terminal. It prepares the cluster for the exercise.")
f.phase("Log in to the cluster", "oc login -u developer -p developer …")
f.site(None, ill=False).show(CON := "console-openshift-console.apps.ocp4.example.com", None, "")
f.addr(CON, "In the workstation’s browser. `oc whoami --show-console` prints this address.")
f.show(hd=head("Log in with…"), bd=T(["Identity provider"], [["Red Hat Identity Management"]]))
f.row("Red Hat Identity Management", None, head("Log in to your account"), "")
f.use(Form(ft("Username"), ft("Password"), fb(("Log in", "pri"))))
f.fill("Username", "developer")
f.fill("Password", "developer", "The password is on the screen because this cluster exists only for you, for this exercise. "
       "Never do that with a real one.")
f.press("Log in")
f.ocp("developer").show(*projects([]), nav=["Home", "Projects"])
f.look("The console opens, with your user name at the top right.", ["!! Logged in as developer"],
       "This is the browser’s “Login successful”. The first exercise of DO180 carries on from here.", at="mast:user")

# ---- 7
POD_TEXT = "Pod is a collection of containers that can run on a host. This resource is created by clients and scheduled onto hosts."
ROUTE_TEXT = ("A route allows developers to expose services through an HTTP(S) aware load balancing and proxy layer via a "
              "public DNS entry. …")
f = flow(7)
f.phase("Look up Pod", "oc explain pod")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
ALL = [["ConfigMap", "-", "v1", "true", "ConfigMap holds configuration data for pods to consume."],
       ["Deployment", "apps", "v1", "true", "Deployment enables declarative updates for Pods and ReplicaSets."],
       ["Pod", "-", "v1", "true", POD_TEXT], ["Route", "route.openshift.io", "v1", "true", ROUTE_TEXT],
       ["Service", "-", "v1", "true", "Service is a named abstraction of software service …"]]
f.go("Home", "API Explorer", *api(ALL))
f.show(bd=api([r for r in ALL if "Pod" in r[0]], kind="Pod")[2])
f.typed("f:Filter by kind", "In **Filter by kind**, type `Pod`.", chip="Pod")
f.row("Pod", "/api-resource/all-namespaces/core~v1~Pod", api_head("Pod"), api_details("Pod", "v1", POD_TEXT, short="po"))
f.look("Read the description.", ["Kind   Pod", "!! Description   Pod is a collection of containers that can run on a host …"],
       "The definition comes from the cluster you are logged in to, for the version it runs.")
f.phase("Look up Route", "oc explain route")
f.back("Home", "API Explorer", *api([r for r in ALL if r[0] == "Route"], kind="Route"),
       cap="Click **API Explorer** again, then filter by kind for `Route`.", chip="API Explorer · Route")
f.row("Route", "/api-resource/all-namespaces/route.openshift.io~v1~Route", api_head("Route"),
      api_details("Route", "v1", ROUTE_TEXT, group="route.openshift.io", hl=("Description", "API group")))
f.look("Read the group and the description.",
       ["!! API group   route.openshift.io", "!! Description   A route allows developers to expose services …"],
       "Route is one of the terms in the overview. The group name shows it is OpenShift’s own.")
f.phase("Look up one field", "oc explain pod.spec.containers.image")
f.back("Home", "API Explorer", *api([r for r in ALL if "Pod" in r[0]], kind="Pod"),
       cap="Click **API Explorer** again, then filter by kind for `Pod`.", chip="API Explorer · Pod")
f.row("Pod", "/api-resource/all-namespaces/core~v1~Pod", api_head("Pod"), api_details("Pod", "v1", POD_TEXT, short="po"))
f.tab("Schema", SCHEMA(["Pod"], [("apiVersion", "string", "APIVersion defines the versioned schema of this representation of an object."),
                                 ("kind", "string", "Kind is a string value representing the REST resource this object represents."),
                                 ("metadata", "object", "Standard object’s metadata.", "more"),
                                 ("spec", "object", "Specification of the desired behavior of the pod.", "more"),
                                 ("status", "object", "Most recently observed status of the pod.", "more")]))
f.click("vd:spec", "Beside **spec**, click **View details**.", chip="spec")
f.show(bd=SCHEMA(["Pod", "spec"], [("containers", "array", "List of containers belonging to the pod.", "more"),
                                   ("nodeName", "string", "NodeName indicates in which node this pod is scheduled."),
                                   ("volumes", "array", "List of volumes that can be mounted by containers belonging to the pod.", "more")]))
f.click("vd:containers", "Beside **containers**, click **View details**.", chip="containers")
f.show(bd=SCHEMA(["Pod", "spec", "containers"], [(HL, "image", "string", "Container image name. More info: "
                                                  "https://kubernetes.io/docs/concepts/containers/images This field is optional …"),
                                                 ("name", "string", "Name of the container specified as a DNS_LABEL."),
                                                 ("ports", "array", "List of ports to expose from the container.", "more")]))
f.look("Read what **image** means.", ["!! image   Container image name. More info: …"],
       "Any field at any depth: keep clicking **View details**. This is where “what does this setting mean?” gets answered.")

# ---- 8
f = flow(8, B_CON + " The interactive-labs site is illustrative, and not every lab there gives you a web console.")
f.phase("Open a lab")
f.site("Red Hat interactive labs").show("about:blank", None, "")
f.addr("redhat.com/en/interactive-labs/openshift")
f.show(hd=head("OpenShift interactive labs"), bd=MSG("A list of labs.", "Choose one and start it. The buttons on this site are not drawn here."))
f.look("Choose a lab and start it.", ["A browser tab with the instructions and a terminal, ready in minutes"],
       "No install, and no cost with a Red Hat account. If the site is blocked from your laptop, that is Kevin’s card on this bite.")
f.phase("Check where you are", "oc whoami --show-server · oc whoami")
SANDBOX = "console-openshift-console.apps.sandbox.example.com"
f.ocp("developer", host=SANDBOX).show(*projects([]), nav=["Home", "Projects"])
f.look("If the lab gives you a web console, read its address first.", ["!! The address is the lab’s, not a cluster you know"],
       "The first look of every session, anywhere: which cluster is this? If the answer is not the lab, stop.", at="url")
f.mast("help", "Click the **?** at the top right.", "About", HELP_MENU, chip="?")
f.over(modal("About", KV(("Kubernetes version", "v1.34.2"), (HL, "API server", "https://api.sandbox.example.com:6443"))))
f.look("Read the API server, then your name at the top right.",
       ["!! API server   https://api.sandbox.example.com:6443", "Your user name: developer"],
       "The same address `oc whoami --show-server` prints, and the name `oc whoami` prints.")
f.over(None)
f.phase("Make a project with a made-up name", "oc new-project first-bite")
f.press("Create Project")
f.use(Form(ft("Name"), ft("Display name"), ft("Description")), "Create Project", ["Cancel", ("Create", "pri")])
f.fill("Name", "first-bite", "A made-up name. Nothing from the IRS goes into a sandbox: no hostnames, no project names, no data.")
f.press("Create")
f.show("/k8s/cluster/projects/first-bite", head("first-bite", kind="PR", crumbs="Projects › Project details", status=("Active", "ok"),
                                                tabs=["Overview", "Details", "YAML", "Workloads", "RoleBindings"], tab="Overview", actions=True),
       KV(("Name", "first-bite"), ("Requester", "developer")))
f.look("The project exists and you are in it.", ["!! Project first-bite   Active"])

# ============================================================================== day 2
# ---- 9
APPS = [["ControllerRevision", "apps", "v1", "true", "ControllerRevision implements an immutable snapshot of state data."],
        ["DaemonSet", "apps", "v1", "true", "DaemonSet represents the configuration of a daemon set."],
        ["Deployment", "apps", "v1", "true", "Deployment enables declarative updates for Pods and ReplicaSets."],
        ["ReplicaSet", "apps", "v1", "true", "ReplicaSet ensures that a specified number of pod replicas are running at any given time."],
        ["StatefulSet", "apps", "v1", "true", "StatefulSet represents a set of pods with consistent identities."]]
GROUPS = ["All groups", "apps", "batch", "networking.k8s.io", "route.openshift.io", "storage.k8s.io"]
f = flow(9)
f.phase("Which objects are Kubernetes?", "oc api-resources --api-group=apps")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Home", "API Explorer", *api(ALL))
f.click("flt:group", "Open the **All groups** list.", chip="All groups")
f.over(menu(GROUPS, "flt:group", on="All groups"))
f.click("mi:apps", "Choose **apps**.", chip="apps")
f.show(bd=api(APPS, group="apps", hl=("Deployment",))[2])
f.look("Deployment is in the apps group.", ["!! Deployment   apps   v1", "ReplicaSet · StatefulSet · DaemonSet"],
       "Deployment is a Kubernetes object. Pod and Service are Kubernetes too, in the core group, which this list shows as a dash.")
f.phase("Which did OpenShift add?", "oc api-resources --api-group=route.openshift.io")
f.click("flt:group", "Open the group list again.", chip="apps")
f.over(menu(GROUPS, "flt:group", on="apps"))
f.click("mi:route.openshift.io", "Choose **route.openshift.io**.", chip="route.openshift.io")
f.show(bd=api([r for r in ALL if r[0] == "Route"], group="route.openshift.io", hl=("Route",))[2])
f.look("Route carries openshift.io.", ["!! Route   route.openshift.io   v1"],
       "OpenShift added it. Project is the other one of the five that it added.")
f.phase("How a Service finds its pods", "oc explain service.spec.selector")
f.back("Home", "API Explorer", *api([r for r in ALL if r[0] == "Service"], kind="Service"),
       cap="Click **API Explorer** again to clear the group, then filter by kind for `Service`.", chip="API Explorer · Service")
f.row("Service", "/api-resource/all-namespaces/core~v1~Service", api_head("Service"),
      api_details("Service", "v1", "Service is a named abstraction of software service …", short="svc", hl=()))
f.tab("Schema", SCHEMA(["Service"], [("metadata", "object", "Standard object’s metadata.", "more"),
                                     ("spec", "object", "Spec defines the behavior of a service.", "more"),
                                     ("status", "object", "Most recently observed status of the service.", "more")]))
f.click("vd:spec", "Beside **spec**, click **View details**.", chip="spec")
f.show(bd=SCHEMA(["Service", "spec"], [("ports", "array", "The list of ports that are exposed by this service.", "more"),
                                       (HL, "selector", "object", "Route service traffic to pods with label keys and values matching "
                                        "this selector. If empty or not present, the service is assumed to have an …"),
                                       ("type", "string", "type determines how the Service is exposed.")]))
f.look("Read **selector**.", ["!! selector   Route service traffic to pods with label keys and values matching this selector"],
       "A Service finds its pods by label, not by address. Pods can come and go.")
f.phase("Where a Route points", "oc explain route.spec.to")
f.back("Home", "API Explorer", *api([r for r in ALL if r[0] == "Route"], kind="Route"),
       cap="Click **API Explorer** again, then filter by kind for `Route`.", chip="API Explorer · Route")
f.row("Route", "/api-resource/all-namespaces/route.openshift.io~v1~Route", api_head("Route"),
      api_details("Route", "v1", ROUTE_TEXT, group="route.openshift.io", hl=()))
f.tab("Schema", SCHEMA(["Route"], [("metadata", "object", "Standard object’s metadata.", "more"),
                                   ("spec", "object", "spec is the desired state of the route.", "more"),
                                   ("status", "object", "status is the current state of the route.", "more")]))
f.click("vd:spec", "Beside **spec**, click **View details**.", chip="spec")
f.show(bd=SCHEMA(["Route", "spec"], [("host", "string", "host is an alias/DNS that points to the service."),
                                     (HL, "to", "object", "to is an object the route should use as the primary backend. Only the "
                                      "Service kind is allowed, and it will be defaulted to Service. …", "more"),
                                     ("tls", "object", "The tls field provides the ability to configure certificates and termination for the route.", "more")]))
f.look("Read **to**.", ["!! to   the object the route should use as the primary backend. Only the Service kind is allowed"],
       "A Route points at a Service. That is the last link of your sketch.")

# ---- 10
ROUTE = "https://parksmap-parks-lab.apps.ocp4.example.com"
f = flow(10)
f.phase("Make a project", "oc new-project parks-lab")
f.ocp("developer").show(*projects([]), nav=["Home", "Projects"])
f.press("Create Project")
f.use(Form(ft("Name"), ft("Display name"), ft("Description")), "Create Project", ["Cancel", ("Create", "pri")])
f.fill("Name", "parks-lab", "A project of your own, with a made-up name. Everything below lands in it.")
f.press("Create")
PRJ = ("/k8s/cluster/projects/parks-lab", head("parks-lab", kind="PR", crumbs="Projects › Project details", status=("Active", "ok"),
                                              tabs=["Overview", "Details", "YAML", "Workloads", "RoleBindings"], tab="Overview", actions=True),
       KV(("Name", "parks-lab"), ("Requester", "developer")))
f.show(*PRJ)
f.phase("Deploy the image", "oc new-app " + PARKS + " --name=parksmap")
f.mast("plus", "Click the **+** at the top right: Quick create.", "Container images", PLUS_MENU, chip="+")
DI = Form(fg("Image"), ft("Image name from external registry", mono=True, wide=True),
          fg("General"), ft("Application name"), ft("Name"),
          fg("Deploy"), fs("Resource type", "Deployment"),
          fg("Advanced options"), ft("Target port", "8080"), fc("Create a route", True, "Exposes your component at a public URL"),
          fa("Show advanced Routing options"), fb(("Create", "pri"), "Cancel"))
f.show("/deploy-image/ns/parks-lab", head("Deploy Image"), "")
f.use(DI)
f.fill("Image name from external registry", PARKS, "The console looks the image up and fills in the names below.")
DI.set("Application name", "parksmap-app")
DI.set("Name", "parksmap")
f._paint()
f.look("Check the names it suggests.", ["Name   parksmap", "Resource type   Deployment"],
       "From one image name: a Deployment to run it and a Service to reach it.", at="f:Name")
f.phase("Give it a hostname with TLS", "oc create route edge parksmap --service=parksmap")
f.link("Show advanced Routing options", note="**Create a route** is already ticked. On its own it makes a plain HTTP route.")
DI.swap("Show advanced Routing options", fa("Hide advanced Routing options"), fc("Secure Route"),
        fs("TLS termination", "Select termination type"), fs("Insecure traffic", "None"))
f._paint()
f.tick("Secure Route")
f.choose("TLS termination", "Edge", ["Edge", "Passthrough", "Re-encrypt"],
         "Edge means the router handles TLS: HTTPS outside, plain HTTP on to the pod.")
f.press("Create")
SIDE = (SIDETABS(["Details", "Resources", "Observe"], "Resources") + SEC("Pods") + T(["Name", "Status"], [[K5, ("Running", "ok")]], link=False)
        + SEC("Services") + KV(("parksmap", "Service port: 8080-tcp → Pod port: 8080"))
        + SEC("Routes") + KV((HL, "parksmap", "Location: " + ROUTE)))
f.show("/topology/ns/parks-lab", head("Topology"), TOPO("parksmap"), nav=["Workloads", "Topology"])
f.phase("Find the address", "oc get route parksmap")
f.click("node:parksmap", "The console lands on **Topology**. Click the **parksmap** ring.", chip="parksmap")
f.show(bd=TOPO("parksmap", SIDETABS(["Details", "Resources", "Observe"], "Details") + KV(("Name", "parksmap"), ("Namespace", "parks-lab"))))
f.click("tab:Resources", "In the panel that opens, choose **Resources**.", chip="Resources")
f.show(bd=TOPO("parksmap", SIDE))
f.look("Under **Routes**, read the location.", ["!! Location   " + ROUTE, "Pods   1 Running"],
       "Click it, or the small arrow on the ring, and the map loads. The Deployment ran the image, the Service gave it one "
       "address, and the Route gave it a hostname with TLS.")

# ---- 11
PODEV = [("P " + K5, "Generated from default-scheduler · 24 minutes ago", "Successfully assigned parks-lab/" + K5 + " to worker01"),
         ("P " + K5, "Generated from multus · 24 minutes ago", "Add eth0 [10.128.2.138/23] from ovn-kubernetes"),
         ("P " + K5, "Generated from kubelet on worker01 · 24 minutes ago", "Pulling image \"" + PARKS + "\""),
         (HL, "P " + K5, "Generated from kubelet on worker01 · 24 minutes ago", "Started container parksmap")]
PLOG = ["… Tomcat started on port(s): 8080 (http) with context path ''",
        "!! … c.o.evg.roadshow.ParksMapApplication : Started ParksMapApplication in 9.4 seconds (JVM running for 10.2)"]
f = flow(11)
f.phase("State", "oc get pods")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Workloads", "Pods", *pods("parks-lab", [prow(K5)], hl=(K5,)))
f.look("Read the row.", ["!! " + K5 + "   Running   1/1   0 restarts"],
       "State. Ready 1/1 means one container of one is ready. Restarts should stay at 0.")
f.phase("Reasons", "oc describe pod " + K5)
f.row(K5, f"/k8s/ns/parks-lab/pods/{K5}", pod_head(K5),
      pod_details(K5, "parks-lab", ("Running", "ok"), [crow("parksmap", PARKS, "Running")]), chip="the pod")
f.tab("Events", EVS(*PODEV))
f.look("Read the events, oldest first.", ["Scheduled · AddedInterface · Pulling", "!! Started container parksmap"],
       "Reasons. This tab is where a broken pod explains itself.")
f.phase("The application’s own words", "oc logs " + K5 + " --tail=2")
f.tab("Logs", LOGV(PLOG, container="parksmap"))
f.look("Read the last lines.", ["!! Started ParksMapApplication in 9.4 seconds"],
       "What it prints is up to its developers, not the platform.")
f.phase("The timeline", "oc get events --sort-by=.lastTimestamp")
f.go("Home", "Events", *events("parks-lab", [
    PODEV[3], PODEV[0],
    ("RS parksmap-65c4f8b676", "Generated from replicaset-controller · 24 minutes ago", "Created pod: " + K5),
    ("D parksmap", "Generated from deployment-controller · 24 minutes ago", "Scaled up replica set parksmap-65c4f8b676 from 0 to 1")]))
f.look("The whole project’s events, newest at the top.",
       ["Deployment scaled up · ReplicaSet created the pod · pod scheduled", "!! Started container parksmap"],
       "Who created what, and in which order. The terminal prints it oldest first. Nothing changed in any of these four looks.")

# ---- 12
f = flow(12)
f.phase("Change one number", "oc scale deployment/parksmap --replicas=2")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Workloads", "Deployments", *deps("parks-lab", [["parksmap", "1 of 1 pods", "app=parksmap", "deployment=parksmap"]]))
f.row("parksmap", "/k8s/ns/parks-lab/deployments/parksmap", dep_head("parksmap"), dep_details("parksmap", "parks-lab", "1 Pod", PARKS))
f.actions("Edit Pod count")
f.use(Form(fh("Deployments maintain the desired number of healthy pods."), ft("Pod count", "1")), "Edit Pod count", ["Cancel", ("Save", "pri")])
f.fill("Pod count", "2", "You changed one number: the count you want. The Deployment does the rest.", what="the count")
f.press("Save")
f.show(bd=dep_details("parksmap", "parks-lab", "2 Pods", PARKS))
f.phase("One address, two pods", "oc describe service parksmap")
f.go("Networking", "Services", *svc_list("parks-lab", [["parksmap", "app=parksmap", "deployment=parksmap", "172.30.136.210:8080"]]))
f.row("parksmap", "/k8s/ns/parks-lab/services/parksmap", svc_head("parksmap"),
      svc_details("parksmap", "parks-lab", "172.30.136.210", "deployment=parksmap"))
f.look("Read the service address.", ["!! Service address   Cluster IP 172.30.136.210"], "Remember the IP.")
f.tab("Pods", T(PCOLS, [prow(K5), prow(FX, age="4 minutes ago")], kebab=True, opt=(3, 4, 5, 6, 7)))
f.look("Two pods behind the one address.", ["!! " + K5, "!! " + FX])
f.phase("Remove one pod", "oc delete pod " + K5)
f.go("Workloads", "Pods", *pods("parks-lab", [prow(K5), prow(FX, age="4 minutes ago")]))
f.kebab(K5, "Delete Pod", POD_ACTIONS)
f.over(modal("Delete Pod?", P(f"Are you sure you want to delete **{K5}** in namespace **parks-lab**?"), ["Cancel", ("Delete", "danger")]))
f.press("Delete", "In a lab, go ahead. On ECP this is a change: rule 1.")
f.phase("Look again", "oc get pods")
f.show(bd=pods("parks-lab", [prow(BJ, age="13 seconds ago", mem="-", cpu="-"), prow(FX, age="4 minutes ago")], hl=(BJ,))[2])
f.look("A new name, seconds old.", ["!! " + BJ + "   Running   13 seconds ago", FX + "   Running"],
       "Nobody asked for it: the Deployment saw one pod where it wanted two.")
f.phase("The address did not move", "oc describe service parksmap | grep -E '^(IP|Endpoints):'")
f.back("Networking", "Services", "/k8s/ns/parks-lab/services/parksmap", svc_head("parksmap"),
       svc_details("parksmap", "parks-lab", "172.30.136.210", "deployment=parksmap"),
       cap="Go back to **Networking**, **Services**, **parksmap**.", chip="Services · parksmap")
f.look("The same service address, with one new pod behind it.", ["!! Service address   Cluster IP 172.30.136.210"],
       "That is why nobody using the map noticed.")

# ---- 13
FORB = ("!! … Forbidden!Configured service account doesn't have access. … services is forbidden: User "
        "\"system:serviceaccount:parks-lab:default\" cannot list resource \"services\" in API group \"\" in the namespace \"parks-lab\".")
f = flow(13)
f.phase("Read who was refused", "oc logs deployment/parksmap | grep -m1 -i forbidden")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Workloads", "Pods", *pods("parks-lab", [prow(BJ)]))
f.row(BJ, f"/k8s/ns/parks-lab/pods/{BJ}", pod_head(BJ), pod_details(BJ, "parks-lab", ("Running", "ok"), [crow("parksmap", PARKS, "Running")]),
      chip="the pod")
f.tab("Logs", LOGV(["… Started ParksMapApplication in 9.4 seconds", FORB], container="parksmap"))
f.look("Find the line that says Forbidden.", ["!! services is forbidden: User system:serviceaccount:parks-lab:default cannot list …"],
       "The application asked the cluster a question and was refused. The message names who asked: this project’s default service account.")
f.phase("Grant the smallest role", "oc policy add-role-to-user view -z default")
RB = ("/k8s/ns/parks-lab/rolebindings", head("RoleBindings", btn="Create binding"),
      T(["Name", "Role ref", "Subject kind", "Subject name"], [["admin", "admin", "User", "developer"]], kebab=True, opt=(2,)))
f.go("User Management", "RoleBindings", *RB)
f.press("Create binding")
BF = Form(fr("Binding type", ["Namespace role binding (RoleBinding)", "Cluster-wide role binding (ClusterRoleBinding)"],
             "Namespace role binding (RoleBinding)"),
          fg("RoleBinding"), ft("Name"), fs("Namespace", "parks-lab"),
          fg("Role"), fs("Role name", "Select role name"),
          fg("Subject"), fr("", ["User", "Group", "ServiceAccount"], "User"), ft("Subject name"),
          fb(("Create", "pri"), "Cancel"))
f.show("/k8s/ns/parks-lab/rolebindings/~new", head("Create RoleBinding"), "")
f.use(BF)
f.fill("Name", "view-default")
f.choose("Role name", "view", ["admin", "basic-user", "edit", "view"], "View reads. It changes nothing, and it does not read Secrets.")
f.pick("", "ServiceAccount")
BF.swap("Subject name", fs("Subject namespace", "parks-lab"), ft("Subject name"))
f._paint()
f.fill("Subject name", "default", "The account the log named. The grant applies in this project only.")
f.press("Create")
f.show("/k8s/ns/parks-lab/rolebindings/view-default", head("view-default", kind="RB", crumbs="RoleBindings › RoleBinding details", actions=True),
       KV(("Name", "view-default"), ("Namespace", "parks-lab"), ("Role ref", "view"), ("Subject", "ServiceAccount default")))
f.phase("Check the grant", "oc auth can-i list services --as=system:serviceaccount:parks-lab:default")
f.go("Home", "API Explorer", *api([r for r in ALL if r[0] == "Service"], kind="Service"))
f.typed("f:Filter by kind", "In **Filter by kind**, type `Service`.", chip="Service")
f.row("Service", "/api-resource/ns/parks-lab/core~v1~Service", api_head("Service"),
      api_details("Service", "v1", "Service is a named abstraction of software service …", short="svc", hl=()))
SUBJ = [["default", "ServiceAccount"], ["developer", "User"], ["system:admin", "User"], ["system:cluster-admins", "Group"], ["system:masters", "Group"]]
f.tab("Access review", access("get", "services", "parks-lab", SUBJ))
f.click("flt:verb", "Open the **Verb** list.", chip="Verb")
f.over(menu(VERBS, "flt:verb", on="get"))
f.click("mi:list", "Choose **list**.", chip="list")
f.show(bd=access("list", "services", "parks-lab", SUBJ, hl=("default",)))
f.look("Find the service account in the list.", ["!! default   ServiceAccount"], "Check a grant, do not assume it.")
f.phase("And what it cannot do", "oc auth can-i delete services --as=system:serviceaccount:parks-lab:default")
f.click("flt:verb", "Open the **Verb** list again.", chip="Verb")
f.over(menu(VERBS, "flt:verb", on="list"))
f.click("mi:delete", "Choose **delete**.", chip="delete")
f.show(bd=access("delete", "services", "parks-lab", SUBJ[1:]))
f.look("The service account is gone from the list.", ["!! default is not in this list", "developer · system:admin · the cluster-admin groups"],
       "View reads. It cannot delete.")

# ---- 14
COS = [[n, ("Available", "ok"), "4.21.5", "-"] for n in
       ("authentication", "console", "dns", "etcd", "ingress", "kube-apiserver", "machine-config", "monitoring")]
f = flow(14)
f.phase("Read the operators that run the platform", "oc get clusteroperators")
f.ocp("admin").show(*overview(), nav=["Home", "Overview"])
f.go("Administration", "Cluster Settings", *settings())
f.tab("ClusterOperators", T(["Name", "Status", "Version", "Message"], COS, opt=(3,)))
f.look("Read the Status column.", ["!! Status   Available on every row", "Version   4.21.5 on every row"],
       "The console folds the terminal’s three columns into one. Available: it works. Progressing: it is applying a change. "
       "Degraded: something is wrong, even if it still works. If a row is not Available, copy the row and its message and tell "
       "the platform team.")
f.phase("One version for the whole platform", "oc get clusterversion")
f.tab("Details", settings(hl=("Current version",))[2])
f.look("Read the current version.", ["!! Current version   4.21.5"],
       "Every operator on the other tab is at 4.21.5 because this object says so.")

# ============================================================================== day 3
# ---- 15
BROKEN = [prow(BADTAG, "ImagePullBackOff", "0/1", "0", "-", "-", "4 minutes ago"),
          prow(BADCFG, "CrashLoopBackOff", "0/1", "5", "-", "-", "4 minutes ago"),
          prow(LOWMEM, "CrashLoopBackOff", "0/1", "5", "-", "-", "4 minutes ago")]
BADTAG_EV = [(HL, "W", "P " + BADTAG, "Generated from kubelet on worker01 · 4 times in the last 4 minutes",
              "Failed to pull image \"quay.io/openshiftroadshow/parksmap:1.9.9\": reading manifest 1.9.9 in "
              "quay.io/openshiftroadshow/parksmap: manifest unknown"),
             ("W", "P " + BADTAG, "Generated from kubelet on worker01 · 4 times in the last 4 minutes", "Error: ErrImagePull"),
             ("P " + BADTAG, "Generated from kubelet on worker01 · 6 times in the last 4 minutes",
              "Back-off pulling image \"quay.io/openshiftroadshow/parksmap:1.9.9\"")]
CFGLOG = ["!! ERROR: LOG_LEVEL=\"verbosee\" is not one of debug, info, warn, error", "exiting with status 1"]
LOGSEL = ["Current log", "Previous log"]


def container_page(pod, name, pairs, hl=()):
    return (None, head(name, kind="C", crumbs=f"Pods › {pod} › Container details", status=("Waiting", "warn")), KV(*pairs, hl=hl))


f = flow(15)
f.phase("Read the status words", "oc get pods")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Workloads", "Pods", *pods("parks-lab", BROKEN, hl=(BADTAG, BADCFG, LOWMEM)))
f.look("Read the Status column.", ["!! badtag   ImagePullBackOff", "!! badconfig   CrashLoopBackOff", "!! lowmem   CrashLoopBackOff"],
       "The status word says where to look. Image trouble: the events. Crashing: the previous log, then the last state.")
f.phase("badtag: the events", "oc describe pod " + BADTAG)
f.row(BADTAG, f"/k8s/ns/parks-lab/pods/{BADTAG}", pod_head(BADTAG, ("ImagePullBackOff", "bad")),
      pod_details(BADTAG, "parks-lab", ("ImagePullBackOff", "bad"), [crow("badtag", "quay.io/openshiftroadshow/parksmap:1.9.9", "Waiting")]),
      chip="badtag")
f.tab("Events", EVS(*BADTAG_EV))
f.look("Find the warning that names the cause.", ["!! Failed to pull image … parksmap:1.9.9 … manifest unknown"],
       "Cause: the tag 1.9.9 does not exist. “manifest unknown” is the registry saying so. Owner: the tenant.")
f.phase("badconfig: the previous log", "oc logs " + BADCFG + " --previous")
f.back("Workloads", "Pods", f"/k8s/ns/parks-lab/pods/{BADCFG}", pod_head(BADCFG, ("CrashLoopBackOff", "bad")),
       pod_details(BADCFG, "parks-lab", ("CrashLoopBackOff", "bad"), [crow("badconfig", PARKS, "Waiting", "5")]),
       cap="Go back to **Pods** and click the **badconfig** pod.", chip="Pods · badconfig")
f.tab("Logs", LOGV(["The container is starting again, so the current log is short or empty."], container="badconfig"))
f.click("f:log", "Open the **Current log** list.", chip="Current log")
f.over(menu(LOGSEL, "f:log", on="Current log"))
f.click("mi:Previous log", "Choose **Previous log**.", chip="Previous log")
f.show(bd=LOGV(CFGLOG, which="Previous log", container="badconfig"))
f.look("Read what the crashed container said.", ["!! ERROR: LOG_LEVEL=\"verbosee\" is not one of debug, info, warn, error"],
       "The previous log is the container that crashed, not the one starting now. Cause: a mistyped setting. Owner: the tenant.")
f.phase("lowmem: the last state", "oc describe pod " + LOWMEM)
f.back("Workloads", "Pods", f"/k8s/ns/parks-lab/pods/{LOWMEM}", pod_head(LOWMEM, ("CrashLoopBackOff", "bad")),
       pod_details(LOWMEM, "parks-lab", ("CrashLoopBackOff", "bad"), [crow("lowmem", PARKS, "Waiting", "5")]),
       cap="Go back to **Pods** and click the **lowmem** pod.", chip="Pods · lowmem")
f.row("lowmem", *container_page(LOWMEM, "lowmem", [("State", "Waiting (CrashLoopBackOff)"), ("Last State", "Terminated (OOMKilled)"),
                                                  ("Exit code", "137"), ("Resource requests", "-"),
                                                  ("Resource limits", "memory: 64Mi")],
                                hl=("Last State", "Exit code", "Resource limits")),
      cap="Under **Containers**, click **lowmem**.")
f.look("Read the last state and the limit.", ["!! Last State   Terminated (OOMKilled)", "!! Exit code   137", "!! Resource limits   memory: 64Mi"],
       "Cause: the container needed more than its 64Mi limit and was killed. Look for a leak before asking for more memory.")

# ---- 16
f = flow(16)
f.phase("Yours", "oc auth can-i create deployments -n parks-lab")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Home", "API Explorer", *api([r for r in ALL if r[0] == "Deployment"], kind="Deployment"))
f.typed("f:Filter by kind", "In **Filter by kind**, type `Deployment`.", chip="Deployment")
f.row("Deployment", "/api-resource/ns/parks-lab/apps~v1~Deployment", api_head("Deployment"),
      api_details("Deployment", "v1", "Deployment enables declarative updates for Pods and ReplicaSets.", group="apps", short="deploy", hl=()))
WHO = [["developer", "User"], ["system:admin", "User"], ["system:cluster-admins", "Group"], ["system:masters", "Group"]]
f.tab("Access review", access("get", "deployments", "parks-lab", WHO))
f.click("flt:verb", "Open the **Verb** list.", chip="Verb")
f.over(menu(VERBS, "flt:verb", on="get"))
f.click("mi:create", "Choose **create**.", chip="create")
f.show(bd=access("create", "deployments", "parks-lab", WHO, hl=("developer",)))
f.look("Your user name is in the list.", ["!! developer   User"], "Yours. In your own project you run and change your applications.")
f.phase("Theirs", "oc get nodes")
f.look("Look down the navigation: there is no **Compute** section.", ["!! No Compute section, so no Nodes, for this login"],
       "The console hides what you may not list. An administrator sees Compute, with Nodes in it, between Observe and User "
       "Management. It is the platform telling you who owns this.", at="navbox")
f.phase("The middle", "oc describe quota -n parks-lab")
f.go("Administration", "ResourceQuotas", "/k8s/ns/parks-lab/resourcequotas", head("ResourceQuotas", btn="Create ResourceQuota"),
     T(["Name", "Namespace", "Created"], [["team-quota", "parks-lab", "3 days ago"]], kebab=True, opt=(2,)))
f.row("team-quota", "/k8s/ns/parks-lab/resourcequotas/team-quota",
      head("team-quota", kind="RQ", crumbs="ResourceQuotas › ResourceQuota details", actions=True),
      T(["Resource type", "Used", "Max"], [[HL, "limits.memory", "3Gi", "4Gi"], ["pods", "4", "10"]], link=False))
f.look("Read the limit and how close you are.", ["!! limits.memory   3Gi used of 4Gi", "pods   4 of 10"],
       "The middle. You can read the limit and see how close you are to it.")
f.phase("Can you raise it?", "oc auth can-i update resourcequotas -n parks-lab")
f.back("Home", "API Explorer", "/api-resource/ns/parks-lab/core~v1~ResourceQuota", api_head("ResourceQuota", "Access review"),
       access("update", "resourcequotas", "parks-lab", WHO[1:]),
       cap="In **API Explorer**, open **ResourceQuota**, then **Access review**, and set the verb to **update**.",
       chip="API Explorer · ResourceQuota · update")
f.look("Your user name is not in this list.", ["!! developer is not in this list", "system:admin · the cluster-admin groups"],
       "You cannot raise it. The platform team can. That makes it a conversation, with your evidence in hand.")

# ---- 17
HUNGRY = "hungry-6d5c4b3a2-m4k7p"
f = flow(17)
f.phase("Pending, with no node", "oc get pod " + HUNGRY + " -o wide")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Workloads", "Pods", *pods("parks-lab", [prow(HUNGRY, "Pending", "0/1", "0", "-", "-", "11 minutes ago")], hl=(HUNGRY,)))
f.look("Read the status.", ["!! " + HUNGRY + "   Pending   0/1"], "Pending: the scheduler could not place it. The question is why.")
f.phase("The scheduler’s own words", "oc get events --field-selector involvedObject.name=" + HUNGRY)
f.row(HUNGRY, f"/k8s/ns/parks-lab/pods/{HUNGRY}", pod_head(HUNGRY, ("Pending", "warn")),
      pod_details(HUNGRY, "parks-lab", ("Pending", "warn"), [crow("hungry", PARKS, "Waiting")], node="-", ip="-"), chip="the pod")
f.tab("Events", EVS((HL, "W", "P " + HUNGRY, "Generated from default-scheduler · 2 minutes ago",
                     "0/6 nodes are available: 3 Insufficient memory, 3 node(s) had untolerated taint "
                     "{node-role.kubernetes.io/master: }. preemption: 0/6 nodes are available: 3 No preemption victims found "
                     "for incoming pod, 3 Preemption is not helpful for scheduling.")))
f.look("Copy this event into your ticket.", ["!! FailedScheduling: 0/6 nodes are available: 3 Insufficient memory …"],
       "No worker has enough free memory, and the other three nodes are reserved for the control plane.")
f.phase("What the pod asks for", "oc get pod " + HUNGRY + " -o jsonpath='{…requests.memory}'")
f.tab("Details", pod_details(HUNGRY, "parks-lab", ("Pending", "warn"), [crow("hungry", PARKS, "Waiting")], node="-", ip="-"))
f.row("hungry", *container_page(HUNGRY, "hungry", [("State", "Waiting"), ("Resource requests", "memory: 6Gi"), ("Resource limits", "memory: 6Gi")],
                                hl=("Resource requests",)), cap="Under **Containers**, click **hungry**.")
f.look("Read the request.", ["!! Resource requests   memory: 6Gi"],
       "If 6Gi is what the application needs, the missing piece is capacity, and that is the platform team’s to provide.")
f.phase("Write the handoff", "cat handoff.txt")
f.say("The handoff has no click path: you write it.", "Five parts, in your team’s ticket tool: a title with your diagnosis, "
      "the severity, the symptom with the event you just copied, what you ruled out, and one specific ask.")

# ---- 18
f = flow(18, B_GUIDE)
f.phase("Find the cluster ID", "oc get clusterversion -o jsonpath='{.items[].spec.clusterID}'")
f.ocp("admin").show("/k8s/cluster/projects", head("Projects", btn="Create Project"),
                    T(["Name", "Status"], [["parks-lab", ("Active", "ok")]], kebab=True), nav=["Home", "Projects"])
f.click("navi:Overview", "In **Home**, click **Overview**.", chip="Overview")
ov = overview()
f.show(ov[0], ov[1], SEC("Details") + KV(("Cluster API address", "https://api.ocp4.example.com:6443"), (HL, "Cluster ID", CID),
                                         ("OpenShift version", "4.21.5"), ("Update channel", "stable-4.21")), nav=["Home", "Overview"])
f.look("In the **Details** card, read the cluster ID.", ["!! Cluster ID   " + CID, "OpenShift version   4.21.5"],
       "The case form asks for it. This one is made up.")
f.phase("Gather the data", "oc adm must-gather")
f.say("`oc adm must-gather` has no button in the web console.", "The platform team runs it from a terminal: it needs "
      "cluster-admin. The result is one file to attach, and it contains hostnames and addresses, so IRS data-handling "
      "rules apply before it leaves the building.")
f.phase("Walk the case form")
f.site(PORTAL, right=["Search", "Your name"], ill=False).show("access.redhat.com/support", head("Customer support"),
                                                              BTN("Get support"))
f.press("Get support", cap="On the Customer Support page, click **Get support**.")
CASE = head("Get support", tabs=["Cases"], tab=None)
f.show("access.redhat.com/support/cases/#/case/new", CASE, P("The page’s other tabs are not drawn."))
f.tab("Cases", "")
CF = Form(fr("What can we help you with?", ["Bug or Defect", "Account or customer service", "Other"], None), fb(("Continue", "pri")))
f.use(CF)
f.pick("What can we help you with?", "Bug or Defect", "The guide’s wording: a category such as Bug or Defect.")
f.press("Continue")
CF2 = Form(ft("Summary", wide=True), fs("Product", "Select a product"), fs("Version", "Select a version"), fb(("Continue", "pri")))
f.use(CF2)
f.fill("Summary", "Pods in one project stay Pending: 3 Insufficient memory", "A title with your diagnosis in it.")
f.choose("Product", "OpenShift Container Platform", ["OpenShift Container Platform", "Red Hat Enterprise Linux"])
f.choose("Version", "4.21", ["4.21", "4.20", "4.19"])
f.look("Read the solutions the form suggests.", ["Suggested Knowledgebase solutions appear as you fill it in"],
       "If one of them fits, you may not need the case.", at="f:Summary")
f.press("Continue", cap="Click **Continue** until the form asks for the cluster ID and your description.")
f.show(bd=KV(("Cluster ID", CID),
             (HL, "What are you experiencing?", "Pods in one project stay Pending since 14:10. Event: “3 Insufficient memory”"),
             (HL, "What are you expecting to happen?", "Pods placed on a worker, as they were before 14:00"),
             (HL, "Where are you experiencing this behavior?", "OpenShift 4.21.5, the cluster ID above"),
             (HL, "When does this behavior occur?", "Since one worker was drained for maintenance at 13:55"))
       + BTN("Continue"))
f.look("Five lines a stranger could act on.",
       ["!! What I see · what I expected · the version · what changed", "Files: must-gather.tar.gz, gathered by the platform team"],
       "The form then asks for files, then shows a preview.")
f.press("Continue", cap="Click **Continue** to attach files, and again to reach the preview. Stop before **Submit**.")
f.show(bd=MSG("Preview", "Everything you entered, on one page. **Submit** is the last button: in this lab, stop here."))
f.look("Stop at the preview.", ["!! Do not press Submit in the lab"],
       "A case is ready when a stranger could act on it. The same guide names the console’s Help menu as another way in, "
       "which fills in the cluster ID for you.")

# ---- 19
f = flow(19)
f.phase("Write the three lines", "cat runbook-entry.txt")
f.say("The runbook entry has no click path: you write it.", "Three lines where your team keeps its runbook: cause, evidence, "
      "fix. If a Red Hat solution helped, its number goes on the third line.")
f.phase("Leave the note on what changed", "oc annotate deployment/badtag kubernetes.io/change-cause=…")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Workloads", "Deployments", *deps("parks-lab", [["badtag", "1 of 1 pods", "app=badtag", "app=badtag"]]))
f.row("badtag", "/k8s/ns/parks-lab/deployments/badtag", dep_head("badtag"),
      dep_details("badtag", "parks-lab", "1 Pod", "quay.io/openshiftroadshow/parksmap:1.0.9", extra=[("Annotations", "1 annotation")]))
f.actions("Edit annotations")
AF = Form(fx(T(["Key", "Value"], [["deployment.kubernetes.io/revision", "2"]], link=False)), fa("Add more"))
f.use(AF, "Edit annotations", ["Cancel", ("Save", "pri")])
f.link("Add more")
AF.swap("Add more", ft("Key", mono=True, wide=True), ft("Value", wide=True))
f._paint()
f.fill("Key", "kubernetes.io/change-cause")
f.fill("Value", "fix image tag 1.9.9 to 1.0.9, lab incident Dec 3", "The same note, attached to the thing that changed. "
       "Fine in the lab. On ECP an annotation is a change like any other.")
f.press("Save")
f.show(bd=dep_details("badtag", "parks-lab", "1 Pod", "quay.io/openshiftroadshow/parksmap:1.0.9",
                      extra=[("Annotations", "2 annotations")], hl=("Annotations",)))
f.phase("Read it back", "oc rollout history deployment/badtag")
f.look("The Deployment now carries two annotations.", ["!! Annotations   2 annotations"],
       "Click the count to read them. The console has no change-cause column, so `oc rollout history` is where the note reads "
       "best: whoever looks next sees why revision 2 exists.")

# ============================================================================== homework
# ---- 20
f = flow(20, "Button, tab and field names are from Podman Desktop’s current source. Older versions word some of them differently.")
f.phase("Read the two lines", "cat Containerfile")
f.say("The Containerfile is a text file: open it in any editor.", "Two lines: start from a Red Hat base image, then add one file of your own.")
f.phase("Build", "podman build -t hello-web:1.0 .")
IMGS = T(["Name", "Tag", "Size"], [["registry.access.redhat.com/ubi9/httpd-24", "latest", "389.4 MB"]], opt=())
f.pd("Dashboard").show(None, head("Dashboard"), P("Podman is running."))
f.click("pd:Images", "In the left rail, click **Images**.", chip="Images")
f.pd("Images").show(None, head("Images", btn="Build"), IMGS)
f.press("Build")
BLD = Form(ft("Containerfile path", ph="Containerfile to build", wide=True), ft("Build context directory", ph="Directory to build in", wide=True),
           ft("Image name", ph="Image name (e.g. quay.io/namespace/my-custom-image)", wide=True), fb(("Build", "pri"), "Cancel"))
f.show(None, head("Build image from Containerfile"), "")
f.use(BLD)
f.fill("Containerfile path", "~/hello-web/Containerfile")
BLD.set("Build context directory", "~/hello-web")
f.fill("Image name", "hello-web:1.0")
f.press("Build", "Step 1 pulls layers that Red Hat built. Step 2 adds yours on top.")
f.show(bd=LOGB(["STEP 1/2: FROM registry.access.redhat.com/ubi9/httpd-24", "STEP 2/2: COPY index.html /var/www/html/",
                "COMMIT hello-web:1.0", "!! Successfully tagged localhost/hello-web:1.0"]) + BTN("Done"))
f.look("Read the last line.", ["!! Successfully tagged localhost/hello-web:1.0"])
f.press("Done")
f.pd("Images").show(None, head("Images", btn="Build"),
                    T(["Name", "Tag", "Size"], [["localhost/hello-web", "1.0", "389.4 MB"],
                                                ["registry.access.redhat.com/ubi9/httpd-24", "latest", "389.4 MB"]], hl=("localhost/hello-web",)))
f.phase("Read its layers", "podman image tree hello-web:1.0")
f.row("localhost/hello-web", None, head("hello-web", sub="localhost/hello-web:1.0", tabs=["Summary", "History", "Inspect"], tab="Summary",
                                        btn="Run Image"),
      KV(("Name", "localhost/hello-web"), ("Tag", "1.0"), ("Size", "389.4 MB")))
f.tab("History", LOGB(["… the instructions that built the base image, one line per layer", "… CMD [\"/usr/bin/run-httpd\"]",
                       "!! COPY index.html /var/www/html/"]))
f.look("Find your own line among Red Hat’s.", ["The base image’s instructions", "!! COPY index.html /var/www/html/   your layer"],
       "History lists the instruction behind each layer. The size of each layer is what `podman image tree` adds.")
f.phase("Run it", "podman run -d --rm -p 8080:8080 hello-web:1.0 && curl -s localhost:8080")
f.press("Run Image", cap="Click **Run Image**: the ▶ button.")
RUN = Form(ft("Container name:", ph=""), fg("Port mapping:"), ft("Local port for 8080/tcp:", "8080"), fb(("Create and start", "pri")))
f.show(None, head("Create a container from image hello-web:1.0", tabs=["Basic", "Advanced", "Networking", "Security"], tab="Basic"), "")
f.use(RUN)
f.look("Check the port mapping.", ["Local port for 8080/tcp   8080"], "The same as `-p 8080:8080`.", at="f:Local port for 8080/tcp:")
f.press("Create and start")
f.pd("Containers").show(None, head("hello-web", status=("Running", "ok"), tabs=["Summary", "Logs", "Inspect", "Kube", "TTY"], tab="Logs",
                                   btn="Open Browser"),
                        LOGB(["AH00558: httpd: Could not reliably determine the server's fully qualified domain name",
                              "… resuming normal operations"]))
f.press("Open Browser")
f.site(None, ill=False).show("localhost:8080", None, DOCPAGE("<h1>Hello from my first image</h1>"))
f.look("Your page, served from your image.", ["!! Hello from my first image"],
       "The same image would run the same way on a cluster. Getting it there, through Nexus, is bite 24.")

# ---- 21
NOTES1, NOTES2 = "notes-7d9c8b5f64-p2x8v", "notes-5b7f9c6d48-k9m3t"
NIMG = "registry.access.redhat.com/ubi9/httpd-24:latest"
f = flow(21)
f.phase("Add a storage claim", "oc set volumes deployment/notes --add … --claim-size 1Gi --mount-path /data")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Workloads", "Deployments", *deps("parks-lab", [["notes", "1 of 1 pods", "app=notes", "app=notes"]]))
f.row("notes", "/k8s/ns/parks-lab/deployments/notes", dep_head("notes"), dep_details("notes", "parks-lab", "1 Pod", NIMG))
f.actions("Add storage")
ST = Form(fg("PersistentVolumeClaim"), fr("", ["Use existing claim", "Create new claim"], "Use existing claim"),
          fs("Claim", "Select claim"), ft("Mount path", mono=True), fb(("Save", "pri"), "Cancel"))
f.show("/k8s/ns/parks-lab/deployments/notes/attach-storage", head("Add storage", sub="to Deployment **notes**"), "")
f.use(ST)
f.pick("", "Create new claim")
ST.swap("Claim", fs("StorageClass", "lab-storage"), ft("PersistentVolumeClaim name", mono=True),
        fs("Access mode", "Single user (RWO)"), ft("Size", ph="GiB"))
f._paint()
f.fill("PersistentVolumeClaim name", "notes-data")
f.fill("Size", "1", "One GiB. The storage class is the lab’s. ECP’s classes differ.")
f.fill("Mount path", "/data")
f.press("Save", "The Deployment replaces its pod to pick the volume up.")
f.show("/k8s/ns/parks-lab/deployments/notes", dep_head("notes"), dep_details("notes", "parks-lab", "1 Pod", NIMG))
f.phase("Check the claim", "oc get pvc notes-data")
f.go("Storage", "PersistentVolumeClaims", "/k8s/ns/parks-lab/persistentvolumeclaims", head("PersistentVolumeClaims", btn="Create PersistentVolumeClaim"),
     T(["Name", "Status", "Capacity", "Used", "StorageClass"], [["notes-data", ("Bound", "ok"), "1 GiB", "-", "lab-storage"]],
       kebab=True, opt=(3, 4), hl=("notes-data",)))
f.look("Read the status.", ["!! notes-data   Bound   1 GiB   lab-storage"], "Bound: the platform made a volume for the claim.")
f.phase("Write a file", "oc exec deployment/notes -- sh -c 'echo … > /data/proof.txt'")
f.go("Workloads", "Pods", *pods("parks-lab", [prow(NOTES1, age="1 minute ago", mem="18.4 MiB", cpu="0.001 cores")]))
f.row(NOTES1, f"/k8s/ns/parks-lab/pods/{NOTES1}", pod_head(NOTES1), pod_details(NOTES1, "parks-lab", ("Running", "ok"), [crow("notes", NIMG, "Running")]),
      chip="the pod")
f.tab("Terminal", PTERM(["$ echo written before the restart > /data/proof.txt", "$ "]))
f.typed("f:terminal", "In the terminal, type `echo written before the restart > /data/proof.txt` and press Enter.",
        "No output. A file now exists on the claimed volume.", chip="echo … > /data/proof.txt")
f.phase("Replace the pod", "oc rollout restart deployment/notes")
f.back("Workloads", "Deployments", "/k8s/ns/parks-lab/deployments/notes", dep_head("notes"), dep_details("notes", "parks-lab", "1 Pod", NIMG),
       cap="Go back to **Deployments** and click **notes**.", chip="Deployments · notes")
f.actions("Restart rollout")
f.look("A new pod replaces the old one.", ["The pod count dips, then returns to 1"],
       "Anything written inside the old container itself is gone. Give it a moment to start.")
f.phase("Look for the file", "oc exec deployment/notes -- cat /data/proof.txt")
f.back("Workloads", "Pods", f"/k8s/ns/parks-lab/pods/{NOTES2}", pod_head(NOTES2, tab="Terminal"),
       PTERM(["$ cat /data/proof.txt", "!! written before the restart", "$ "]),
       cap="Open **Pods**, click the new **notes** pod, and open its **Terminal** tab.", chip="Pods · new pod · Terminal")
f.typed("f:terminal", "Type `cat /data/proof.txt` and press Enter.", chip="cat /data/proof.txt")
f.look("Still there.", ["!! written before the restart"], "The pod is new and the data is not. The file lives in the claim, not in the pod.")

# ---- 22
NP1, NP2 = "nationalparks-5f7c9d8b6c-2xkqp", "nationalparks-84d6b7f5c9-j8v2n"
NPIMG = "quay.io/openshiftroadshow/nationalparks:latest"
f = flow(22)
f.phase("Add a readiness probe", "oc set probe deployment/nationalparks --readiness --get-url=http://:8080/ws/healthz/")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Workloads", "Deployments", *deps("parks-lab", [["nationalparks", "1 of 1 pods", "app=nationalparks", "deployment=nationalparks"],
                                                    ["parksmap", "2 of 2 pods", "app=parksmap", "deployment=parksmap"]]))
NPD = dep_details("nationalparks", "parks-lab", "1 Pod", NPIMG)
f.row("nationalparks", "/k8s/ns/parks-lab/deployments/nationalparks", dep_head("nationalparks"), NPD)
f.actions("Add Health Checks")
HC = Form(fh("Health checks for **nationalparks** · Container **nationalparks**"), fa("Add Readiness probe"), fa("Add Liveness probe"),
          fa("Add Startup probe"), fb(("Add", "pri"), "Cancel"))
f.show("/k8s/ns/parks-lab/deployments/nationalparks/containers/nationalparks/health-checks", head("Add health checks"), "")
f.use(HC)
f.link("Add Readiness probe")
PROBE = [fg("Readiness probe"), fs("Type", "HTTP GET"), ft("Path", "/", mono=True), ft("Port", "8080"),
         fx('<div class="m-bts"><span class="m-btn pri" data-hit="btn:✓">✓</span><span class="m-btn">✕</span></div>')]
HC.swap("Add Readiness probe", *PROBE)
f._paint()
f.fill("Path", "/ws/healthz/", "The platform asks the application “are you ready?” before it sends any traffic. Mind the trailing slash.")
f.press("✓", cap="Click the **✓** under the probe’s fields.")
for lab in ("Readiness probe", "Type", "Path", "Port"):
    HC.items.remove(HC.item(lab))
HC.items[1:2] = [dict(fh("**Readiness probe added**")), dict(fa("Edit Probe"))]
f._paint()
f.press("Add")
f.show("/k8s/ns/parks-lab/deployments/nationalparks", dep_head("nationalparks"), NPD)
f.phase("Break it on purpose", "oc set probe deployment/nationalparks --readiness --get-url=http://:8080/ws/nope/")
ACTS2 = [("Edit Health Checks" if a == "Add Health Checks" else a) for a in DEP_ACTIONS]
f.actions("Edit Health Checks", ACTS2)
HC2 = Form(fh("Health checks for **nationalparks** · Container **nationalparks**"), fh("**Readiness probe added**"), fa("Edit Probe"),
           fa("Add Liveness probe"), fa("Add Startup probe"), fb(("Save", "pri"), "Cancel"))
f.show("/k8s/ns/parks-lab/deployments/nationalparks/containers/nationalparks/health-checks", head("Edit health checks"), "")
f.use(HC2)
f.link("Edit Probe")
HC2.swap("Edit Probe", fg("Readiness probe"), fs("Type", "HTTP GET"), ft("Path", "/ws/healthz/", mono=True), ft("Port", "8080"),
         fx('<div class="m-bts"><span class="m-btn pri" data-hit="btn:✓">✓</span><span class="m-btn">✕</span></div>'))
f._paint()
f.fill("Path", "/ws/nope/", "A path that does not exist.")
f.press("✓", cap="Click the **✓**.")
f.press("Save")
f.show("/k8s/ns/parks-lab/deployments/nationalparks", dep_head("nationalparks"), NPD)
f.phase("Running, and not ready", "oc get pods -l deployment=nationalparks")
f.tab("Pods", T(PCOLS, [prow(NP1, age="6 minutes ago"), prow(NP2, ready="0/1", age="48 seconds ago")], kebab=True, opt=(3, 4, 5, 6, 7), hl=(NP2,)))
f.look("Read the Ready column.", ["!! " + NP2 + "   Running   0/1", NP1 + "   Running   1/1"],
       "Running, and 0 of 1 ready. The old pod is still there and still serving.")
f.phase("The evidence", "oc describe pod " + NP2 + " | grep Unhealthy")
f.row(NP2, f"/k8s/ns/parks-lab/pods/{NP2}", pod_head(NP2), pod_details(NP2, "parks-lab", ("Running", "ok"), [crow("nationalparks", NPIMG, "Running")]),
      chip="the new pod")
f.tab("Events", EVS((HL, "W", "P " + NP2, "Generated from kubelet on worker01 · 5 times in the last minute",
                     "Readiness probe failed: HTTP probe failed with statuscode: 404")))
f.look("Read the warning.", ["!! Readiness probe failed: HTTP probe failed with statuscode: 404"],
       "The probe gets a 404, so the pod never becomes ready and never receives traffic.")
f.phase("The way back", "oc rollout undo deployment/nationalparks",
        brief=[("Deployments · nationalparks", "uinav"), "Actions", "Edit Health Checks", "Edit Probe", ("/ws/healthz/", "uityped"),
               ("✓", "uibtn"), ("Save", "uibtn")])
f.back("Workloads", "Deployments", "/k8s/ns/parks-lab/deployments/nationalparks", dep_head("nationalparks"), NPD,
       cap="Go back to **Deployments** and click **nationalparks**.", chip="Deployments · nationalparks")
f.actions("Edit Health Checks", ACTS2)
HC3 = Form(fh("Health checks for **nationalparks** · Container **nationalparks**"), fh("**Readiness probe added**"), fa("Edit Probe"),
           fa("Add Liveness probe"), fa("Add Startup probe"), fb(("Save", "pri"), "Cancel"))
f.show("/k8s/ns/parks-lab/deployments/nationalparks/containers/nationalparks/health-checks", head("Edit health checks"), "")
f.use(HC3)
f.link("Edit Probe")
HC3.swap("Edit Probe", fg("Readiness probe"), fs("Type", "HTTP GET"), ft("Path", "/ws/nope/", mono=True), ft("Port", "8080"),
         fx('<div class="m-bts"><span class="m-btn pri" data-hit="btn:✓">✓</span><span class="m-btn">✕</span></div>'))
f._paint()
f.fill("Path", "/ws/healthz/", "By mouse the way back is to put the path right. The console offers **Rollback** only on a "
       "ReplicaSet that has no pods, and the good one is still running its pod.")
f.press("✓", cap="Click the **✓**.")
f.press("Save", "The failing pod is removed. No user ever reached it.")

# ---- 23
W1, W2, W3 = "web-6b8d9c7f5d-4hx7z", "web-6b8d9c7f5d-tq9wl", "web-7c5f8d9b64-zr2mk"
HTTPD = "registry.access.redhat.com/ubi9/httpd-24"
f = flow(23)
f.phase("Something to update", "oc create deployment web --image=" + HTTPD + ":latest --replicas=2")
f.ocp("developer").show(*projects(["parks-lab"]), nav=["Home", "Projects"])
f.go("Workloads", "Deployments", *deps("parks-lab", [["parksmap", "2 of 2 pods", "app=parksmap", "deployment=parksmap"]]))
f.press("Create Deployment")
DF = Form(ft("Name", "example"), fg("Images"), fh("Container: **container**"),
          ft("Image name", "image-registry.openshift-image-registry.svc:5000/openshift/httpd:latest", mono=True, wide=True),
          fg("Advanced options"), ft("Replicas", "3"), fb(("Create", "pri"), "Cancel"))
f.show("/k8s/ns/parks-lab/deployments/~new/form", head("Create Deployment"), "")
f.use(DF)
f.fill("Name", "web")
f.fill("Image name", HTTPD + ":latest")
f.fill("Replicas", "2", "Two copies of a web server, so there is something to update.")
f.press("Create")
WD = dep_details("web", "parks-lab", "2 Pods", HTTPD + ":latest", cname="container")
f.show("/k8s/ns/parks-lab/deployments/web", dep_head("web"), WD)
f.phase("The classic mistake", "oc set image deployment/web httpd-24=" + HTTPD + ":no-such-tag")
f.actions("Edit Deployment")
DE = Form(ft("Name", "web"), fg("Images"), fh("Container: **container**"), ft("Image name", HTTPD + ":latest", mono=True, wide=True),
          fb(("Save", "pri"), "Cancel"))
f.show("/k8s/ns/parks-lab/deployments/web/form", head("Edit Deployment"), "")
f.use(DE)
f.fill("Image name", HTTPD + ":no-such-tag", "A new version with a tag that does not exist.")
f.press("Save")
f.show("/k8s/ns/parks-lab/deployments/web", dep_head("web"), dep_details("web", "parks-lab", "3 Pods", HTTPD + ":no-such-tag", cname="container"))
f.phase("The application stays up", "oc get pods -l app=web")
f.tab("Pods", T(PCOLS, [prow(W1, age="3 minutes ago", mem="21.0 MiB"), prow(W2, age="3 minutes ago", mem="21.2 MiB"),
                        prow(W3, "ImagePullBackOff", "0/1", "0", "-", "-", "50 seconds ago")], kebab=True, opt=(3, 4, 5, 6, 7), hl=(W3,)))
f.look("Two Running, one that cannot pull.", ["!! " + W3 + "   ImagePullBackOff   0/1", "Both old pods   Running   1/1"],
       "The Deployment does not remove a good pod until a new one is ready.")
f.phase("The way back", "oc rollout undo deployment/web")
f.actions("Edit Deployment")
DE2 = Form(ft("Name", "web"), fg("Images"), fh("Container: **container**"), ft("Image name", HTTPD + ":no-such-tag", mono=True, wide=True),
           fb(("Save", "pri"), "Cancel"))
f.show("/k8s/ns/parks-lab/deployments/web/form", head("Edit Deployment"), "")
f.use(DE2)
f.fill("Image name", HTTPD + ":latest", "By mouse the way back is to put the tag right. The console offers **Rollback** only on a "
       "ReplicaSet that has no pods, and the good one is still running both of its pods.")
f.press("Save")
f.show("/k8s/ns/parks-lab/deployments/web", dep_head("web"), WD)
f.phase("The record", "oc rollout history deployment/web")
f.tab("ReplicaSets", T(["Name", "Status", "Labels", "Owner"], [[HL, "web-6b8d9c7f5d", "2 of 2 pods", "app=web", "web"],
                                                              ["web-7c5f8d9b64", "0 of 0 pods", "app=web", "web"]], kebab=True, opt=(2, 3)))
f.look("One ReplicaSet for each version of the Deployment.", ["!! web-6b8d9c7f5d   2 of 2 pods", "web-7c5f8d9b64   0 of 0 pods   the bad one"],
       "The bad one is kept, empty, as a record. Now that it is empty, its ⋮ menu offers Rollback: to the bad version. "
       "Say your way back aloud before you ever need it.")

# ---- 24
HAPI = "registry.example.com/team/hello-api:1.4.2"
HPOD = "hello-api-7d9f8c6b5-x4k2p"
f = flow(24)
f.phase("Where the image comes from", "oc get deployment hello-api -o jsonpath='{…image}'")
f.ocp("developer").show(*projects(["team-app"]), nav=["Home", "Projects"])
f.go("Workloads", "Deployments", *deps("team-app", [["hello-api", "2 of 2 pods", "app=hello-api", "app=hello-api"]]))
HD = dep_details("hello-api", "team-app", "2 Pods", HAPI, himg=True)
f.row("hello-api", "/k8s/ns/team-app/deployments/hello-api", dep_head("hello-api"), HD)
f.look("Under **Containers**, read the image.", ["!! Image   " + HAPI],
       "In the lab it is a made-up registry. At work your teammate will show you Nexus in this place.")
f.phase("What one application is made of", "oc get deployment,service,route,configmap,secret,pvc -l app=hello-api -o name")
f.go("Home", "Search", "/search/ns/team-app", head("Search"),
     TOOLS(DD("Resources", "flt:res"), DD("Label", "flt:by"), BOX("Search by label...")) + MSG("No resources selected", "Select one or more resources from the dropdown."))
f.click("flt:res", "Open the **Resources** list.", chip="Resources")
f.over(menu(["ConfigMap", "Deployment", "PersistentVolumeClaim", "Route", "Secret", "Service"], "flt:res"))
f.click("mi:Deployment", "Tick **Deployment**, **Service**, **Route**, **ConfigMap**, **Secret** and **PersistentVolumeClaim**.",
        chip="six kinds")
FOUND = (SEC("Deployments") + T(["Name"], [["hello-api"]], link=False) + SEC("Services") + T(["Name"], [["hello-api"]], link=False)
         + SEC("Routes") + T(["Name"], [["hello-api"]], link=False) + SEC("ConfigMaps") + T(["Name"], [["hello-api-config"]], link=False)
         + SEC("Secrets") + T(["Name"], [["hello-api-db"]], link=False)
         + SEC("PersistentVolumeClaims") + T(["Name"], [["hello-api-data"]], link=False))
f.show(bd=TOOLS(DD("Resources 6", "flt:res"), DD("Label", "flt:by"), BOX("Search by label...", "app=hello-api")) + FOUND)
f.typed("f:Search by label...", "In the **Label** box, type `app=hello-api` and press Enter.", chip="app=hello-api")
f.look("Six objects carry the label.", ["Deployment · Service · Route   hello-api", "ConfigMap hello-api-config · Secret hello-api-db · claim hello-api-data"],
       "Each one was a manifest somebody applied. Ask why each one exists.")
f.phase("Watch the rollout", "oc rollout status deployment/hello-api")
f.back("Workloads", "Deployments", "/k8s/ns/team-app/deployments/hello-api", dep_head("hello-api"),
       dep_details("hello-api", "team-app", "2 Pods", HAPI, hl=("Status",)),
       cap="Go back to **Deployments** and click **hello-api**.", chip="Deployments · hello-api")
f.look("Watch the pod count and the status.", ["!! Status   Up to date", "2 Pods"],
       "A read-only seat at the rollout. You watch. Your teammate drives.")
f.phase("The pull and the start", "oc get events --sort-by=.lastTimestamp | grep -E 'Pulling|Started'")
f.tab("Events", EVS(("P " + HPOD, "Generated from kubelet on worker02 · 28 seconds ago", "Started container hello-api"),
                    (HL, "P " + HPOD, "Generated from kubelet on worker02 · 40 seconds ago", "Pulling image \"" + HAPI + "\"")))
f.look("Find the pull, then the start.", ["!! Pulling image " + HAPI, "Started container hello-api"],
       "From here on it is the ParksMap lab.")

# ============================================================================== level up
# ---- 25
f = flow(25)
f.phase("Grant read access", "oc adm policy add-role-to-user view dana -n team-a")
f.ocp("admin").show(*overview(), nav=["Home", "Overview"])
f.go("User Management", "RoleBindings", "/k8s/all-namespaces/rolebindings", head("RoleBindings", btn="Create binding"),
     T(["Name", "Role ref", "Subject kind", "Subject name", "Namespace"],
       [["admin", "admin", "User", "developer", "team-a"], ["admin-0", "admin", "User", "developer", "team-b"]], kebab=True, opt=(2,)))
f.press("Create binding")
BF2 = Form(fr("Binding type", ["Namespace role binding (RoleBinding)", "Cluster-wide role binding (ClusterRoleBinding)"],
              "Namespace role binding (RoleBinding)"),
           fg("RoleBinding"), ft("Name"), fs("Namespace", "Select namespace"), fg("Role"), fs("Role name", "Select role name"),
           fg("Subject"), fr("", ["User", "Group", "ServiceAccount"], "User"), ft("Subject name"), fb(("Create", "pri"), "Cancel"))
f.show("/k8s/all-namespaces/rolebindings/~new", head("Create RoleBinding"), "")
f.use(BF2)
f.fill("Name", "dana-view")
f.choose("Namespace", "team-a", ["team-a", "team-b"], "One project. Not the whole cluster.")
f.choose("Role name", "view", ["admin", "basic-user", "edit", "view"])
f.fill("Subject name", "dana", "The view role, for one user, in one project.")
f.press("Create")
f.show("/k8s/ns/team-a/rolebindings/dana-view", head("dana-view", kind="RB", crumbs="RoleBindings › RoleBinding details", actions=True),
       KV(("Name", "dana-view"), ("Namespace", "team-a"), ("Role ref", "view"), ("Subject", "User dana")))
f.phase("Dana can look", "oc auth can-i get pods -n team-a --as=dana")
f.go("Home", "API Explorer", *api([r for r in ALL if r[0] == "Pod"], kind="Pod"))
f.typed("f:Filter by kind", "In **Filter by kind**, type `Pod`.", chip="Pod")
f.row("Pod", "/api-resource/ns/team-a/core~v1~Pod", api_head("Pod"), api_details("Pod", "v1", POD_TEXT, short="po", hl=()))
ADM = [["admin", "User"], ["system:admin", "User"], ["system:cluster-admins", "Group"], ["system:masters", "Group"]]
f.tab("Access review", access("get", "pods", "team-a", [["dana", "User"]] + ADM, hl=("dana",)))
f.look("With the verb at **get**, find dana.", ["!! dana   User"], "Dana can look.")
f.phase("Dana cannot change anything", "oc auth can-i delete pods -n team-a --as=dana")
f.click("flt:verb", "Open the **Verb** list.", chip="Verb")
f.over(menu(VERBS, "flt:verb", on="get"))
f.click("mi:delete", "Choose **delete**.", chip="delete")
f.show(bd=access("delete", "pods", "team-a", ADM))
f.look("Dana is not in the list.", ["!! dana is not in this list", "admin · system:admin · system:cluster-admins · system:masters"])
f.phase("The project next door stays closed", "oc auth can-i get pods -n team-b --as=dana")
f.project("team-b", ["team-a", "team-b"])
f.show("/api-resource/ns/team-b/core~v1~Pod", bd=access("get", "pods", "team-b", ADM))
f.look("With the project at **team-b** and the verb at **get**: no dana.", ["!! dana is not in this list"],
       "Set the verb back to **get** after you switch.")
f.phase("The same question in reverse", "oc adm policy who-can delete pods -n team-a")
f.say("You have already read it.", "The Access review tab is `who-can`: with the project at team-a and the verb at delete, the list "
      "you read two steps ago is the answer. Useful before an audit, and before an incident.")

# ---- 26
CLIENT = "client-6c9d8f7b5-h2w4q"
CURL = "curl -s -m 5 -o /dev/null -w '%{http_code}\\n' hello.team-a:8080"
CIMG = "registry.access.redhat.com/ubi9/ubi:latest"


def client_term(*lines):
    return (f"/k8s/ns/team-b/pods/{CLIENT}", pod_head(CLIENT, tab="Terminal"), PTERM(["$ " + CURL] + list(lines) + ["$ "]))


NPL = ("/k8s/ns/team-a/networkpolicies", head("NetworkPolicies", btn="Create NetworkPolicy"))
f = flow(26, B_CON.replace("web console source", "web console and networking plugin source"))
f.phase("Before: everything can talk", "oc exec -n team-b deploy/client -- curl … hello.team-a:8080")
f.ocp("developer").show(*projects(["team-a", "team-b"]), nav=["Home", "Projects"])
f.go("Workloads", "Pods", *pods("team-b", [prow(CLIENT, mem="6.1 MiB", cpu="0.000 cores")]))
f.row(CLIENT, f"/k8s/ns/team-b/pods/{CLIENT}", pod_head(CLIENT), pod_details(CLIENT, "team-b", ("Running", "ok"), [crow("client", CIMG, "Running")]),
      chip="the client pod")
f.tab("Terminal", client_term("!! 200")[2])
f.typed("f:terminal", "In the terminal, type `" + CURL + "` and press Enter.", chip="curl … hello.team-a:8080")
f.look("Read the answer.", ["!! 200"], "By default every pod can reach every pod, in any project. hello.team-a is the Service named "
       "hello in the project team-a.")
f.phase("Close the project", "cat deny-all.yaml · oc apply -n team-a -f deny-all.yaml",
        brief=[("team-a · NetworkPolicies", "uinav"), ("Create NetworkPolicy", "uibtn"), ("deny-all", "uityped"),
               "Deny all ingress traffic", ("Create", "uibtn")])
f.project("team-a", ["team-a", "team-b"])
f.show(f"/k8s/ns/team-a/pods", head("Pods", btn="Create Pod"), T(PCOLS, [prow("hello-5d8c7b9f6-r7t2n", mem="18.0 MiB")], kebab=True, opt=(3, 4, 5, 6, 7)))
f.go("Networking", "NetworkPolicies", *NPL, MSG("No NetworkPolicies found"))
f.press("Create NetworkPolicy")
NF = Form(ft("Policy name", mono=True), fg("Pod selector"), fh("No selector: the policy applies to every pod in the project."),
          fg("Policy type"), fc("Deny all ingress traffic"), fc("Deny all egress traffic"), fg("Ingress"), fa("Add ingress rule"),
          fb(("Create", "pri"), "Cancel"))
f.show("/k8s/ns/team-a/networkpolicies/~new/form", head("Create NetworkPolicy"), "")
f.use(NF)
f.fill("Policy name", "deny-all")
f.tick("Deny all ingress traffic", "An empty pod selector means every pod in the project. This box means nothing may come in.")
f.press("Create")
f.show(NPL[0], NPL[1], T(["Name", "Pod selector"], [["deny-all", "All pods within team-a"]], kebab=True))
f.phase("Try again", "oc exec -n team-b deploy/client -- curl … hello.team-a:8080")
f.back("Workloads", "Pods", *client_term("000", "!! command terminated with exit code 28"),
       cap="Switch the project to **team-b**, open **Pods**, the client pod, then its **Terminal** tab, and run the same command.",
       chip="team-b · client · Terminal")
f.look("No answer within five seconds.", ["000", "!! command terminated with exit code 28"], "Exit code 28 is curl’s timeout. "
       "team-a is closed to all incoming traffic.")
f.phase("Open exactly one way in", "cat allow-team-b.yaml; oc apply -n team-a -f allow-team-b.yaml",
        brief=[("team-a · NetworkPolicies", "uinav"), ("Create NetworkPolicy", "uibtn"), ("allow-from-team-b", "uityped"),
               "Add ingress rule", "Add allowed source", "Allow pods from inside the cluster", "Add namespace selector",
               ("kubernetes.io/metadata.name = team-b", "uityped"), ("Create", "uibtn")])
f.back("Networking", "NetworkPolicies", NPL[0], NPL[1], T(["Name", "Pod selector"], [["deny-all", "All pods within team-a"]], kebab=True),
       cap="Switch the project to **team-a** and open **Networking**, **NetworkPolicies** again.",
       chip="team-a · NetworkPolicies")
f.press("Create NetworkPolicy")
NF2 = Form(ft("Policy name", mono=True), fg("Policy type"), fc("Deny all ingress traffic"), fg("Ingress"), fa("Add ingress rule"),
           fb(("Create", "pri"), "Cancel"))
f.show("/k8s/ns/team-a/networkpolicies/~new/form", head("Create NetworkPolicy"), "")
f.use(NF2)
f.fill("Policy name", "allow-from-team-b")
f.link("Add ingress rule")
NF2.swap("Add ingress rule", fh("**Ingress rule**"), fs("Add allowed source", "Add allowed source"))
f._paint()
f.choose("Add allowed source", "Allow pods from inside the cluster",
         ["Allow pods from the same namespace", "Allow pods from inside the cluster", "Allow peers by IP block"])
NF2.swap("Add allowed source", fh("Allow traffic from pods inside the cluster"), fa("Add namespace selector"), fa("Add pod selector"))
f._paint()
f.link("Add namespace selector")
NF2.swap("Add namespace selector", fh("Namespace selector"), ft("Key", mono=True, wide=True), ft("Value", mono=True))
f._paint()
f.fill("Key", "kubernetes.io/metadata.name", "Every project carries this label, with its own name as the value.")
f.fill("Value", "team-b")
f.press("Create", "One path: pods in team-b may come in. Nobody else.")
f.show(NPL[0], NPL[1], T(["Name", "Pod selector"], [["allow-from-team-b", "All pods within team-a"], ["deny-all", "All pods within team-a"]], kebab=True))
f.phase("And once more", "oc exec -n team-b deploy/client -- curl … hello.team-a:8080")
f.back("Workloads", "Pods", *client_term("!! 200"),
       cap="Back to **team-b**, the client pod, its **Terminal** tab, and the same command.", chip="team-b · client · Terminal")
f.look("team-b is back in.", ["!! 200"], "Now open hello’s route in a browser: on most clusters it fails, because deny-all also shut out "
       "the platform’s routers. One more policy lets them in.")

# ---- 27
LOGOP = "Red Hat OpenShift Logging"
OPTABS = ["Details", "YAML", "Subscription", "Events", "All instances"]
f = flow(27, B_CON.replace("web console source", "web console source, with the Operator Lifecycle Manager’s pages"))
f.phase("Which add-on, from where", "oc get subscriptions.operators.coreos.com -A")
f.ocp("admin").show(*overview(), nav=["Home", "Overview"])
f.go("Ecosystem", "Installed Operators", "/k8s/all-namespaces/operators.coreos.com~v1alpha1~ClusterServiceVersion",
     head("Installed Operators"),
     T(["Name", "Managed Namespaces", "Status", "Last updated", "Provided APIs"],
       [[LOGOP, "openshift-logging", ("Succeeded · Upgrade available", "ok"), "12 days ago", "ClusterLogForwarder"]],
       kebab=True, opt=(1, 3, 4), hl=(LOGOP,)))
f.look("Read the row.", ["!! " + LOGOP + "   Succeeded · Upgrade available"],
       "An installed add-on operator. Its catalog and channel are one click further in.")
f.phase("Which version runs", "oc get csv -n openshift-logging")
f.row(LOGOP, "/k8s/ns/openshift-logging/operators.coreos.com~v1alpha1~ClusterServiceVersion/cluster-logging.v6.2.3", head(LOGOP, kind="CSV", crumbs="Installed Operators › Operator details", sub="6.2.3 provided by Red Hat",
                        tabs=OPTABS + ["ClusterLogForwarder"], tab="Details", actions=True),
      KV(("Name", "cluster-logging.v6.2.3"), ("Namespace", "openshift-logging"), ("Status", ("Succeeded", "ok"))), chip="the operator")
SUBKV = [("Update channel", "stable-6.2"), ("Update approval", "Manual"), ("Upgrade status", "Upgrade available · 1 requires approval"),
         ("Installed version", "cluster-logging.v6.2.3"), ("Starting version", "cluster-logging.v6.2.2"),
         ("CatalogSource", "redhat-operators"), ("InstallPlan", "install-q9d4z")]
f.tab("Subscription", KV(*SUBKV, hl=("Update channel", "Installed version", "CatalogSource")))
f.look("Read the channel, the installed version and the catalog.",
       ["!! Update channel   stable-6.2", "!! Installed version   cluster-logging.v6.2.3", "!! CatalogSource   redhat-operators"],
       "The version running now, the catalog it came from, and the channel it follows for updates.")
f.phase("Is an update waiting?", "oc get installplans -n openshift-logging")
f.show(bd=KV(*SUBKV, hl=("Update approval", "Upgrade status")))
f.look("On the same tab, read the approval and the upgrade status.", ["!! Update approval   Manual", "!! Upgrade status   1 requires approval"],
       "An update exists and is waiting. Manual approval means a person decides when. Following that link leads to **Preview "
       "InstallPlan** and **Approve**: those belong to the platform team. Read, do not press.")
f.phase("The platform follows a channel too", "oc get clusterversion -o jsonpath='{.items[0].spec.channel}'")
f.go("Administration", "Cluster Settings", *settings(hl=("Channel",)))
f.look("Read the channel.", ["!! Channel   stable-4.21"], "Stable is the one for production.")

# ---- 28
f = flow(28, B_CON.replace("web console source", "web console and monitoring plugin source"))
f.phase("A symptom: alerts", "Observe · Alerting · Firing")
f.ocp("admin").show(*overview(), nav=["Home", "Overview"])
ALERTS = [["Watchdog", "None", "Firing", "Platform"], ["AlertmanagerReceiversNotConfigured", "Warning", "Firing", "Platform"]]
f.go("Observe", "Alerting", "/monitoring/alerts", head("Alerting", tabs=["Alerts", "Silences", "Alerting rules"], tab="Alerts"),
     TOOLS(DD("Filter", "flt:Filter"), BOX("Search by name...")) + T(["Name", "Severity", "State", "Source"],
                                                                    ALERTS + [["KubeJobFailed", "Warning", "Pending", "Platform"]], opt=(3,)))
f.click("flt:Filter", "Open **Filter**.", chip="Filter")
f.over(menu([("Alert State", "h"), "Firing", "Pending", "Silenced", ("Severity", "h"), "Critical", "Warning", "Info", "None"], "flt:Filter"))
f.click("mi:Firing", "Under **Alert State**, tick **Firing**.", "The console may open with this filter already set.", chip="Firing")
f.show(bd=TOOLS(DD("Filter 1", "flt:Filter"), BOX("Search by name...")) + T(["Name", "Severity", "State", "Source"], ALERTS, opt=(3,), hl=("Watchdog",)))
f.look("Read what is firing.", ["!! Watchdog   None   Firing", "AlertmanagerReceiversNotConfigured   Warning   Firing"],
       "Watchdog always fires: it proves the alerting path works, and its silence would be the alarm. The second says nobody has "
       "told this lab cluster where to send alerts.")
f.phase("A number behind a symptom", "oc adm top pods -n parks-lab")
f.go("Workloads", "Pods", "/k8s/all-namespaces/pods", head("Pods", btn="Create Pod"),
     T(PCOLS, [prow("velero-7f6b9d5c48-n2k8x", mem="96.2 MiB", age="12 days ago"),
               prow(LOWMEM, "CrashLoopBackOff", "0/1", "5", "63.0 MiB", "0.003 cores", "3 hours ago")], kebab=True, opt=(2, 3, 4, 6, 7)))
f.project("parks-lab", ["All Projects", "openshift-adp", "parks-lab"])
f.show(*pods("parks-lab", [prow(LOWMEM, "CrashLoopBackOff", "0/1", "5", "63.0 MiB", "0.003 cores", "3 hours ago"),
                                             prow(BJ, mem="412.0 MiB", age="1 day ago")], hl=(LOWMEM,), opt=(2, 3, 4, 6, 7)))
f.look("Read the Memory column.", ["!! lowmem   63.0 MiB", "parksmap   412.0 MiB"],
       "63Mi in use against a 64Mi limit. These metrics come with the platform. A pod’s **Metrics** tab draws the same number over time.")
f.phase("From a symptom to a log line", "oc logs " + BADCFG + " --previous --tail=1")
f.show(bd=pods("parks-lab", [prow(BADCFG, "CrashLoopBackOff", "0/1", "5", "-", "-", "3 hours ago"),
                             prow(LOWMEM, "CrashLoopBackOff", "0/1", "5", "63.0 MiB", "0.003 cores", "3 hours ago")])[2])
f.row(BADCFG, f"/k8s/ns/parks-lab/pods/{BADCFG}", pod_head(BADCFG, ("CrashLoopBackOff", "bad")),
      pod_details(BADCFG, "parks-lab", ("CrashLoopBackOff", "bad"), [crow("badconfig", PARKS, "Waiting", "5")]), chip="badconfig")
f.tab("Logs", LOGV(["The container is starting again, so the current log is short or empty."], container="badconfig"))
f.click("f:log", "Open the **Current log** list.", chip="Current log")
f.over(menu(LOGSEL, "f:log", on="Current log"))
f.click("mi:Previous log", "Choose **Previous log**.", chip="Previous log")
f.show(bd=LOGV(CFGLOG[:1], which="Previous log", container="badconfig"))
f.look("Read the line.", ["!! ERROR: LOG_LEVEL=\"verbosee\" is not one of debug, info, warn, error"],
       "For logs kept after a pod is gone, the platform’s logging stack is the place to look.")
f.phase("The safety net", "oc -n openshift-adp exec deployment/velero -c velero -- ./velero get backup")
f.project("openshift-adp", ["All Projects", "openshift-adp", "parks-lab"])
f.go("Ecosystem", "Installed Operators", "/k8s/ns/openshift-adp/operators.coreos.com~v1alpha1~ClusterServiceVersion", head("Installed Operators"),
     T(["Name", "Managed Namespaces", "Status", "Provided APIs"], [["OADP Operator", "openshift-adp", ("Succeeded · Up to date", "ok"),
                                                                    "Backup, Restore, Schedule, …"]], kebab=True, opt=(1, 3)))
OADP = head("OADP Operator", kind="CSV", crumbs="Installed Operators › Operator details", sub="provided by Red Hat",
            tabs=OPTABS + ["Backup", "Restore", "Schedule"], tab="Details", actions=True)
f.row("OADP Operator", "/k8s/ns/openshift-adp/operators.coreos.com~v1alpha1~ClusterServiceVersion/oadp-operator", OADP, KV(("Namespace", "openshift-adp"), ("Status", ("Succeeded", "ok"))), chip="OADP Operator")
f.tab("Backup", T(["Name", "Kind", "Status", "Last updated"], [[HL, "parks-lab-20261203020005", "Backup", "Phase: Completed", "Dec 3, 2026, 2:00 AM"],
                                                              ["parks-lab-20261202020005", "Backup", "Phase: Completed", "Dec 2, 2026, 2:00 AM"]],
                  kebab=True, opt=(1, 3)))
f.look("Read the newest backup and its phase.", ["!! parks-lab-20261203020005   Phase: Completed", "parks-lab-20261202020005   Phase: Completed"],
       "The last completed backup and when it ran. A backup that nobody has restored is not yet a backup: ask when the last "
       "restore test was.")
