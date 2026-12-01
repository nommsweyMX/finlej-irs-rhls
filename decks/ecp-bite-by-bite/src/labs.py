"""The labs of the ECP bite-by-bite deck: one worked example per bite.

Each lab shows what to type or click, what comes back, the answer, why it matters,
and what Red Hat does differently. Commands are real. Output is representative of a lab
cluster on OpenShift 4.21: it was written from Red Hat's course text, the ParksMap workshop
and the oc 4.21 and kubectl 1.34 source, not captured from ECP or any IRS system.
See ../README.md for what each lab was checked against.

In an output block, a line that starts with "!! " carries the answer and is highlighted,
"~~ " is dimmed. Everything else prints as is.
"""

LABS = {}   # bite number -> dict(title, kind, where, access, minutes, host, goal, steps, answer, why, rh, src)

MARKS = (("!! ", "hl"), ("~~ ", "dim"))


def _lines(text):
    rows = []
    text = (text or "").strip("\n")
    if not text:
        return rows
    for raw in text.split("\n"):
        cls = ""
        for mark, c in MARKS:
            if raw.startswith(mark):
                cls, raw = c, raw[len(mark):]
                break
        rows.append((cls, raw))
    return rows


def S(cmd, out="", read="", act=False, wrap=None):
    """One step. act=True means a click or a browser action instead of a command.
    wrap=True lets long lines of prose-like output fold instead of scrolling sideways; it is the default for actions."""
    return dict(cmd=cmd, out=_lines(out), read=read, act=act, wrap=act if wrap is None else wrap)


def L(n, title, kind, where, access, minutes, host, goal, steps, answer, why, rh, src):
    LABS[n] = dict(title=title, kind=kind, where=where, access=access, minutes=minutes, host=host, goal=goal,
                   steps=steps, answer=answer, why=why, rh=rh, src=src)


PORTAL, SITES, CLUSTER = "Customer Portal", "Red Hat sites", "Lab cluster"
OWN, ANY, PROJ = "Your Red Hat login", "Any lab login", "A login with its own project"
READER = "Needs cluster reader, or the instructor runs it"
ADMIN = "Cluster admin, lab only"
TERM = "student@workstation · lab cluster api.ocp4.example.com"

# ------------------------------------------------------------------------------ day 1
L(1, "Check that your login sits under the IRS account", "web", PORTAL, OWN, 5, "access.redhat.com",
  "Sign in, then let the portal show you which account your login belongs to.",
  [S("Open access.redhat.com and log in with the login from your invitation email", r"""
You are signed in. Your name shows at the top right of the Customer Portal.
""", "A login you made yourself signs in too. Signing in proves nothing yet.", act=True),
   S("Open the menu under your name and find the account number", r"""
Login            the one you registered from the invitation
!! Account number   the same number for everyone under the IRS organization
""", "Compare it with a teammate’s. A different number means a personal account. If the menu does not show it, your account details page does.", act=True),
   S("Open Support Cases: access.redhat.com/support/cases", r"""
!! The case list opens, with no “subscription required” message.
""", "If you read “Valid credentials, but no direct support from Red Hat”, your login lacks the case permission. Ask an Org Admin.", act=True)],
  "Your login is under the IRS organization when its account number matches your teammates’ and Support Cases opens with no subscription message.",
  "Cases, downloads, the Knowledgebase and your learning seat all hang from the organization account. Per Red Hat, an existing login cannot be moved into another account, so a self-made login is a dead end.",
  "One login reaches every Red Hat site in this deck. What each person may do, such as opening cases or seeing subscriptions, is granted by the IRS’s own Org Admins. The IRS decides who can do what, not Red Hat.",
  "Red Hat Customer Portal, Common User Management Questions (read Nov 2026)")

L(2, "Three questions, three doors", "web", SITES, OWN, 8, "catalog · docs · access",
  "Take the three questions from the bite and answer each one on the site whose job it is.",
  [S("“Is this image supported?” Open catalog.redhat.com and search for ubi9", r"""
Red Hat Universal Base Image 9
!! Health index   a grade from A to F
Tags, architectures and the date of the last update
""", "The grade says how old and how severe the image’s unapplied security fixes are. A is current.", act=True),
   S("“What changed in this release?” Open docs.redhat.com, choose OpenShift Container Platform, then the version", r"""
!! docs.redhat.com/en/documentation/openshift_container_platform/4.21/
Release notes · Support · Updating clusters · ...
""", "The version is part of the address. Bite 3 is about reading the right one.", act=True),
   S("“Who can open a case?” Open access.redhat.com/support/cases", r"""
!! Anyone whose login has the support-case permission under the IRS account.
""", "An IRS Org Admin grants that permission. It is the proof from bite 1.", act=True)],
  "Images: the Ecosystem Catalog. What changed: the documentation for your version. Cases: the Customer Portal. The other two doors are console.redhat.com for subscriptions and developers.redhat.com for the sandbox and learning paths.",
  "Each site has one job. Asking the wrong one costs time. Asking a forum instead costs accuracy.",
  "Every Red Hat image in the catalog carries a published health grade, so “is this safe to build on today?” has an answer you can point to. ECP itself is disconnected, so cluster pages on console.redhat.com will not show it.",
  "Red Hat Portal Guide for EPCNL (May 2026)")

L(3, "Find the version, then its documentation", "cli", CLUSTER + ", then a browser", READER, 8, TERM,
  "Ask a cluster which version it runs, then open the documentation and the support calendar for exactly that version.",
  [S("oc get clusterversion", r"""
NAME      VERSION   AVAILABLE   PROGRESSING   SINCE   STATUS
!! version   4.21.5    True        False         12d     Cluster version is 4.21.5
""", "4.21 is the minor version, and it picks your documentation. The 5 is the patch level."),
   S("oc version", r"""
Client Version: 4.21.5
Kustomize Version: v5.7.1
Server Version: 4.21.5
!! Kubernetes Version: v1.34.2
""", "OpenShift 4.21 is built on Kubernetes 1.34. Keep your oc client at the server’s version, or close to it."),
   S("Open docs.redhat.com and choose OpenShift Container Platform 4.21", r"""
!! docs.redhat.com/en/documentation/openshift_container_platform/4.21/
Release notes   “uses Kubernetes 1.34 with CRI-O runtime”
Support         Getting support · Gathering data about your cluster
""", "Every page under this address is written for 4.21. A page for another version can be wrong for your cluster.", act=True),
   S("Open the OpenShift life cycle page and find the row for 4.21", r"""
Version   General availability   Full support ends   Maintenance support ends
!! 4.21      a date                 a date              a date
""", "Today’s date against those two end dates gives the phase. Read the dates from the page: they are not copied here.", act=True)],
  "The cluster states its version, the version picks the documentation, and the life cycle page gives the support phase and the day it ends. For ECP, the version is the instructor card on bite 3.",
  "A procedure written for another version can be wrong for yours. Version first, then read.",
  "Each minor version has its own documentation set and a published support calendar. “Is this still supported, and until when?” is a lookup with a date, not a guess.",
  "DO280 chapter 9 (4.18 edition) for the command output; oc 4.21 source; OpenShift 4.21 release notes")

L(4, "From an error to a Knowledgebase solution", "cli", CLUSTER + ", then the Customer Portal", PROJ, 8, TERM,
  "Collect the exact error text, search with it, and read a solution the way it is meant to be read.",
  [S("oc get events --field-selector type=Warning", r"""
LAST SEEN   TYPE      REASON   OBJECT                    MESSAGE
!! 2m14s       Warning   Failed   pod/web-5c8d7f9b6-zx2lm   Failed to pull image "registry.example.com/team/web:1.9": reading manifest 1.9 in registry.example.com/team/web: manifest unknown
2m14s       Warning   Failed   pod/web-5c8d7f9b6-zx2lm   Error: ErrImagePull
""", "Copy the exact error: “manifest unknown”. Leave your own names and addresses out of the search box."),
   S("Sign in at access.redhat.com and search for: openshift ImagePullBackOff \"manifest unknown\"", r"""
Results of several kinds: Solutions, Articles, Documentation
!! Filter by Product: OpenShift Container Platform
""", "The component, what you were doing, and the exact error. Then narrow by product.", act=True),
   S("Open a Solution and read its five parts", r"""
!! Environment        the product and versions it applies to
Issue              what people saw
Resolution         the fix
Root Cause         why it happened
Diagnostic Steps   how to confirm you have the same problem
""", "Read Environment first. Does it name your version? Does the fix assume a cluster that can reach the internet?", act=True)],
  "A Solution names a known problem, its cause and its fix, and says which versions it covers. Bring one, and say whether it fits ECP’s version and a disconnected cluster.",
  "The same error on a forum comes with no version, no environment and no owner. Rule 5: ask the people who know.",
  "Solutions are written and kept current by Red Hat’s support organization from real cases, and each states the product versions it applies to. Reading them in full needs a login under a subscribed account: the one from bite 1.",
  "OpenShift 4.21 Support guide, Getting support; DO180 guided exercise 3.6 (4.18 edition)")

L(5, "Is this cluster exposed? Compare two version numbers", "cli", CLUSTER + ", then a browser", READER, 8, TERM,
  "Find the advisory behind the version a cluster runs, read it, and compare what runs with what is fixed.",
  [S("oc get clusterversion version -o jsonpath='{.status.desired.version}{\"  \"}{.status.desired.url}{\"\\n\"}'", r"""
!! 4.21.5  https://access.redhat.com/errata/RHSA-2026:NNNNN
""", "The cluster knows the advisory that shipped its own version. NNNNN stands in for a real advisory number."),
   S("Open that advisory in a browser and read four fields", r"""
Synopsis        Important: OpenShift Container Platform 4.21.5 bug fix and security update
Type/Severity   Security Advisory: Important
!! CVEs            the vulnerabilities this update closes
!! Solution        which version to update to, and where the instructions are
""", "RHSA is security, RHBA is bug fixes, RHEA is enhancements. Severity is Red Hat’s own rating: Low, Moderate, Important or Critical.", act=True),
   S("oc adm upgrade", r"""
Cluster version is 4.21.5

Upstream is unset, so the cluster will use an appropriate default.
Channel: stable-4.21 (available channels: candidate-4.21, candidate-4.22, eus-4.22, fast-4.21, fast-4.22, stable-4.21, stable-4.22)

Recommended updates:

  VERSION     IMAGE
!!   4.21.7      quay.io/openshift-release-dev/ocp-release@sha256:9f2c...
  4.21.6      quay.io/openshift-release-dev/ocp-release@sha256:41ab...
""", "With no arguments this command only reads. A cluster that cannot reach Red Hat’s update service prints “Cannot display available updates” here instead.")],
  "Exposure is a comparison: the version that runs against the fixed version the advisory names. Here 4.21.5 runs and a fix shipped in 4.21.7, so this lab cluster is exposed until it updates.",
  "When a CVE makes the news, this is the first question you will be asked. The answer is two numbers and where you read them. You report it. The platform and security teams decide.",
  "Red Hat backports security fixes into each supported version, so the fix arrives as a patch release of the version you already run, not as a jump to a new one. The advisory lists the CVEs it closes, with Red Hat’s severity rating.",
  "DO280 chapter 9 (4.18 edition); oc 4.21 source, oc adm upgrade; openshift/api ClusterVersion")

L(6, "Start your first course lab", "web", "Learning subscription", "Your learning seat", 15, "Red Hat Learning Subscription · DO180",
  "Sign in to your seat, find where to start, and get a first “Login successful” from a cluster that is yours alone.",
  [S("Sign in to the Red Hat Learning Subscription with the login your seat is tied to", r"""
!! Your subscription’s course catalog opens.
""", "The same login as bite 1. No courses? The seat may sit on a different login: ask Ron.", act=True),
   S("Take the free skills assessment at skills.ole.redhat.com for OpenShift administration", r"""
Your result, with a suggested course to start from.
""", "It suggests a starting point. It is not an exam.", act=True),
   S("Open DO180, start its lab environment, and open the workstation", r"""
A workstation machine and a private OpenShift cluster, yours for the session.
""", "Nothing here is shared with ECP or with your teammates. Break it freely.", act=True),
   S("lab start intro-navigate", r"""
~~ ...output omitted...
""", "Every exercise begins with a lab start command that prepares the cluster for it."),
   S("oc login -u developer -p developer https://api.ocp4.example.com:6443", r"""
!! Login successful.
~~ ...output omitted...
""", "The password is on the screen because this cluster exists only for you, for this exercise. Never do that with a real one."),
   S("oc whoami --show-console", r"""
!! https://console-openshift-console.apps.ocp4.example.com
""", "The address of the web console. The first exercise of DO180 carries on from here.")],
  "The seat works when the course lab starts and the cluster answers “Login successful”. That is the first hands-on lab the program asks for within 14 days.",
  "Seats are counted. Per the program’s tracking guide, a seat with no login for 60 days gets a nudge, and one idle for 90 days goes back to the wait list.",
  "Each course comes with its own disposable cluster, so administration can be practiced, and things broken, where nothing of the IRS can be harmed. The same path, DO180 then DO280, leads to the administration exam.",
  "DO180 guided exercise 1.6 (4.18 edition); Red Hat Learning Subscription FAQ")

L(7, "Look up a term without leaving the cluster", "cli", "Any lab cluster", ANY, 5, TERM,
  "Take a term you did not understand in the overview and ask the cluster to define it.",
  [S("oc explain pod", r"""
KIND:       Pod
VERSION:    v1

DESCRIPTION:
!!     Pod is a collection of containers that can run on a host. This resource is
!!     created by clients and scheduled onto hosts.

FIELDS:
  apiVersion    <string>
~~   ...
""", "The definition comes from the cluster you are logged in to, for the version it runs."),
   S("oc explain route", r"""
GROUP:      route.openshift.io
KIND:       Route
VERSION:    v1

DESCRIPTION:
!!     A route allows developers to expose services through an HTTP(S) aware load
!!     balancing and proxy layer via a public DNS entry. The route may further
~~     ...
""", "Route is one of the terms in the overview. The group name shows it is OpenShift’s own."),
   S("oc explain pod.spec.containers.image", r"""
KIND:       Pod
VERSION:    v1

FIELD: image <string>

DESCRIPTION:
!!     Container image name. More info:
!!     https://kubernetes.io/docs/concepts/containers/images This field is optional
~~     ...
""", "Any field at any depth: add dots. This is where “what does this setting mean?” gets answered.")],
  "Every term you wrote down has a definition one command away, written by the people who built the thing. Bring your three terms and what `oc explain` said about each.",
  "This is rule 5 without a network. ECP is disconnected, and `oc explain` still works there, because a cluster carries its own reference.",
  "`oc explain` covers OpenShift’s own objects, such as Route, Project and ClusterOperator, exactly as it covers Kubernetes’ ones: one tool and one vocabulary for the whole platform. The command itself comes from Kubernetes.",
  "kubernetes 1.34 and openshift/api 4.21 source for the definitions; DO180 chapter 2 (4.18 edition)")

L(8, "Prove you are in a sandbox before you type", "cli", "Red Hat interactive lab", OWN, 10, "interactive lab · browser terminal",
  "Open a no-cost lab, and make the first command the one that tells you where you are.",
  [S("Open redhat.com/en/interactive-labs/openshift, choose a lab and start it", r"""
A browser tab with the instructions and a terminal, ready in minutes.
""", "No install, and no cost with a Red Hat account. If the site is blocked from your laptop, that is Kevin’s card on this bite.", act=True),
   S("oc whoami --show-server", r"""
!! https://api.sandbox.example.com:6443
""", "The first command of every session, anywhere: which cluster am I talking to? If the answer is not the lab, stop."),
   S("oc whoami", r"""
developer
""", "And who the cluster thinks you are."),
   S("oc new-project first-bite", r"""
!! Now using project "first-bite" on server "https://api.sandbox.example.com:6443".

You can add applications to this project with the 'new-app' command. For example, try:

    oc new-app rails-postgresql-example
~~ ...
""", "A made-up name. Nothing from the IRS goes into a sandbox: no hostnames, no project names, no data.")],
  "You are in a sandbox when the server address is the lab’s and everything you typed is made up. Then show a teammate the lab you finished and one thing it taught you.",
  "Checking where you are is the habit that keeps a practice command out of production. Rule 1 starts with `oc whoami --show-server`.",
  "Red Hat provides browser labs at no cost with a Red Hat account, ready in minutes. Nobody needs production, or a cluster of their own, to practice.",
  "Red Hat interactive labs (read Nov 2026); oc 4.21 source, oc new-project")

# ------------------------------------------------------------------------------ day 2
L(9, "Ask the cluster what the five objects are", "cli", CLUSTER, ANY, 6, TERM,
  "Check your sketch against the cluster: which objects are Kubernetes, which are OpenShift, and how they point at each other.",
  [S("oc api-resources --api-group=apps", r"""
NAME                  SHORTNAMES   APIVERSION   NAMESPACED   KIND
controllerrevisions                apps/v1      true         ControllerRevision
daemonsets            ds           apps/v1      true         DaemonSet
!! deployments           deploy       apps/v1      true         Deployment
replicasets           rs           apps/v1      true         ReplicaSet
statefulsets          sts          apps/v1      true         StatefulSet
""", "Deployment is a Kubernetes object, in the apps group. Pod and Service are Kubernetes too, in the core group."),
   S("oc api-resources --api-group=route.openshift.io", r"""
NAME     SHORTNAMES   APIVERSION              NAMESPACED   KIND
!! routes                route.openshift.io/v1   true         Route
""", "Route carries openshift.io: OpenShift added it. Project is the other one of the five that it added."),
   S("oc explain service.spec.selector", r"""
KIND:       Service
VERSION:    v1

FIELD: selector <map[string]string>

DESCRIPTION:
!!     Route service traffic to pods with label keys and values matching this
!!     selector. If empty or not present, the service is assumed to have an
~~     ...
""", "A Service finds its pods by label, not by address. Pods can come and go."),
   S("oc explain route.spec.to", r"""
GROUP:      route.openshift.io
KIND:       Route
VERSION:    v1

FIELD: to <RouteTargetReference>

DESCRIPTION:
!!     to is an object the route should use as the primary backend. Only the
!!     Service kind is allowed, and it will be defaulted to Service. If the
~~     ...
""", "A Route points at a Service. That is the last link of your sketch.")],
  "Browser, then Route (a hostname), then Service (one stable address that picks pods by label), then Pod. A Deployment keeps the pods there. A Project holds all of it.",
  "Every troubleshooting session walks this chain from one end to the other. Bite 15 depends on it.",
  "Route and Project are OpenShift’s additions to Kubernetes. A Route publishes a Service under a hostname through routers the platform already runs. A Project is a namespace with access rules and quotas attached.",
  "DO180 lab 2.7 (4.18 edition) for the table layout; kubernetes 1.34 and openshift/api 4.21 source")

L(10, "ParksMap from the command line", "cli", CLUSTER, PROJ, 10, TERM,
  "The workshop does this in the web console. Here are the same four moves from a terminal, so you can see what each one makes.",
  [S("oc new-project parks-lab", r"""
Now using project "parks-lab" on server "https://api.ocp4.example.com:6443".
~~ ...
""", "A project of your own, with a made-up name. Everything below lands in it."),
   S("oc new-app quay.io/openshiftroadshow/parksmap:latest --name=parksmap", r"""
--> Found container image 0c2f55f (4 years old) from quay.io for "quay.io/openshiftroadshow/parksmap:latest"

    * An image stream tag will be created as "parksmap:latest" that will track this image

--> Creating resources ...
    imagestream.image.openshift.io "parksmap" created
!!     deployment.apps "parksmap" created
!!     service "parksmap" created
--> Success
    Application is not exposed. You can expose services to the outside world by executing one or more of the commands below:
     'oc expose service/parksmap'
    Run 'oc status' to view your app.
""", "From one image name: a Deployment to run it and a Service to reach it. Nobody outside the cluster can reach it yet.", wrap=True),
   S("oc create route edge parksmap --service=parksmap", r"""
route.route.openshift.io/parksmap created
""", "Edge means the router handles TLS: HTTPS outside, plain HTTP on to the pod."),
   S("oc get route parksmap", r"""
NAME       HOST/PORT                                  PATH   SERVICES   PORT       TERMINATION   WILDCARD
!! parksmap   parksmap-parks-lab.apps.ocp4.example.com          parksmap   8080-tcp   edge          None
""", "Open https:// and that host name in a browser. The map loads.")],
  "The Deployment ran the image, the Service gave it one address, and the Route gave it a hostname with TLS. Your route opens, and you can say which object did what.",
  "This is the EPCNL job with one difference: their images come from Nexus, not from a public registry. Everything after the pull is what you just did.",
  "`oc new-app` reads the image and writes the Deployment and Service for you. The Route gets its hostname and TLS from routers the platform already runs. On plain Kubernetes you write those manifests yourself, and install and look after an ingress controller.",
  "ParksMap workshop (starter-guides); oc 4.21 source, oc new-app")

L(11, "Four commands that change nothing", "cli", CLUSTER, PROJ, 6, TERM,
  "Read the state, the reasons, the application’s own words and the timeline, without changing anything.",
  [S("oc get pods", r"""
NAME                        READY   STATUS    RESTARTS   AGE
!! parksmap-65c4f8b676-k5gkk   1/1     Running   0          24m
""", "State. READY 1/1 means one container of one is ready. RESTARTS should stay at 0."),
   S("oc describe pod parksmap-65c4f8b676-k5gkk", r"""
Name:             parksmap-65c4f8b676-k5gkk
Namespace:        parks-lab
Node:             worker01/192.168.50.13
Status:           Running
~~ ...
Events:
  Type    Reason          Age   From               Message
  ----    ------          ----  ----               -------
  Normal  Scheduled       24m   default-scheduler  Successfully assigned parks-lab/parksmap-65c4f8b676-k5gkk to worker01
  Normal  AddedInterface  24m   multus             Add eth0 [10.128.2.138/23] from ovn-kubernetes
  Normal  Pulling         24m   kubelet            Pulling image "quay.io/openshiftroadshow/parksmap:latest"
!!   Normal  Started         24m   kubelet            Started container parksmap
""", "Reasons. The Events at the bottom are where a broken pod explains itself."),
   S("oc logs parksmap-65c4f8b676-k5gkk --tail=2", r"""
2026-12-02 15:04:11.412  INFO 1 --- [           main] o.s.b.w.embedded.tomcat.TomcatWebServer  : Tomcat started on port(s): 8080 (http) with context path ''
!! 2026-12-02 15:04:11.431  INFO 1 --- [           main] c.o.evg.roadshow.ParksMapApplication     : Started ParksMapApplication in 9.4 seconds (JVM running for 10.2)
""", "The application’s own words. What it prints is up to its developers, not the platform.", wrap=True),
   S("oc get events --sort-by=.lastTimestamp", r"""
LAST SEEN   TYPE     REASON              OBJECT                           MESSAGE
24m         Normal   ScalingReplicaSet   deployment/parksmap              Scaled up replica set parksmap-65c4f8b676 from 0 to 1
24m         Normal   SuccessfulCreate    replicaset/parksmap-65c4f8b676   Created pod: parksmap-65c4f8b676-k5gkk
24m         Normal   Scheduled           pod/parksmap-65c4f8b676-k5gkk    Successfully assigned parks-lab/parksmap-65c4f8b676-k5gkk to worker01
!! 24m         Normal   Started             pod/parksmap-65c4f8b676-k5gkk    Started container parksmap
""", "The timeline for the whole project, oldest first: who created what, and in which order.")],
  "State, reasons, the application’s words, the timeline: four commands, and nothing changed. Given a broken pod, these are enough to say what is wrong.",
  "Rule 1. Reading is free. On a shared platform every change can touch another program, and a hasty one competes with what the platform is already doing.",
  "Nothing here is special to Red Hat, and that is useful: `oc` does everything `kubectl` does, so these four work on any Kubernetes. Red Hat’s part is that the platform’s own components answer to the same commands, and the web console shows the same events and logs on each pod’s page.",
  "ParksMap workshop; DO180 chapters 2 and 3 (4.18 edition)")

L(12, "Scale to two, delete one, look again", "cli", CLUSTER, PROJ, 6, TERM,
  "Change one number, remove one pod, and watch what the Deployment and the Service each do about it.",
  [S("oc scale deployment/parksmap --replicas=2", r"""
deployment.apps/parksmap scaled
""", "You changed one number: the count you want. The Deployment does the rest."),
   S("oc describe service parksmap", r"""
Name:                     parksmap
Namespace:                parks-lab
Selector:                 deployment=parksmap
Type:                     ClusterIP
!! IP:                       172.30.136.210
Port:                     8080-tcp  8080/TCP
TargetPort:               8080/TCP
!! Endpoints:                10.128.2.138:8080,10.131.0.93:8080
~~ ...
""", "One Service address, two pods behind it. Remember the IP."),
   S("oc delete pod parksmap-65c4f8b676-k5gkk", r"""
pod "parksmap-65c4f8b676-k5gkk" deleted from parks-lab namespace
""", "In a lab, go ahead. On ECP this is a change: rule 1."),
   S("oc get pods", r"""
NAME                        READY   STATUS    RESTARTS   AGE
!! parksmap-65c4f8b676-bjz5g   1/1     Running   0          13s
parksmap-65c4f8b676-fxcrq   1/1     Running   0          4m48s
""", "A new name, 13 seconds old. Nobody asked for it: the Deployment saw one pod where it wanted two."),
   S("oc describe service parksmap | grep -E '^(IP|Endpoints):'", r"""
!! IP:                       172.30.136.210
Endpoints:                10.131.0.93:8080,10.128.2.151:8080
""", "The same Service address, with one new endpoint behind it.")],
  "The Deployment keeps the count you declared. The Service keeps one address and sends traffic only to pods that are ready. That is why nobody using the map noticed.",
  "When something fails, the platform is already acting. That is why the first move in troubleshooting is to read, not to restart things.",
  "Self-healing is Kubernetes itself and works the same anywhere. Red Hat’s part sits in front of it: the platform’s routers send traffic only to ready pods, and the console’s Topology view lets you watch the replacement arrive.",
  "ParksMap workshop, scaling and self-healing; kubectl 1.34 source for the delete message")

L(13, "Find the Forbidden, grant view, then check", "cli", CLUSTER, PROJ, 6, TERM,
  "Read who was refused, grant the smallest role that fixes it, and prove what that role can and cannot do.",
  [S("oc logs deployment/parksmap | grep -m1 -i forbidden", r"""
!! ... Forbidden!Configured service account doesn't have access. Service account may have been revoked. services is forbidden: User "system:serviceaccount:parks-lab:default" cannot list resource "services" in API group "" in the namespace "parks-lab".
""", "The application asked the cluster a question and was refused. The message names who asked: this project’s default service account.", wrap=True),
   S("oc policy add-role-to-user view -z default", r"""
!! clusterrole.rbac.authorization.k8s.io/view added: "default"
""", "-z means a service account in this project. The grant applies in this project only."),
   S("oc auth can-i list services --as=system:serviceaccount:parks-lab:default", r"""
!! yes
""", "Check a grant, do not assume it. This asks the cluster on the account’s behalf."),
   S("oc auth can-i delete services --as=system:serviceaccount:parks-lab:default", r"""
!! no
""", "View reads. It changes nothing, and it does not read Secrets.")],
  "The view role lets the map’s account read what is in its own project, which is all it needs to find its backends. It cannot change anything and cannot read Secrets.",
  "Least privilege in one line: one role, one account, one project. How access is granted on ECP, and who approves it, is the instructor card.",
  "Roles and bindings are Kubernetes’. Red Hat adds a second guard that needed no setup: every pod runs under a security context constraint, and the default one refuses root and privileged containers.",
  "ParksMap workshop, permissions; oc 4.21 source, oc policy add-role-to-user; DO280 chapter 3")

L(14, "Read the platform’s own health", "cli", CLUSTER, READER, 5, TERM,
  "List the operators that run the platform and read the three columns that say how each is doing.",
  [S("oc get clusteroperators", r"""
!! NAME             VERSION   AVAILABLE   PROGRESSING   DEGRADED   SINCE   MESSAGE
authentication   4.21.5    True        False         False      3d1h
console          4.21.5    True        False         False      38d
dns              4.21.5    True        False         False      38d
etcd             4.21.5    True        False         False      38d
ingress          4.21.5    True        False         False      38d
kube-apiserver   4.21.5    True        False         False      38d
machine-config   4.21.5    True        False         False      38d
monitoring       4.21.5    True        False         False      12d
~~ ...output omitted...
""", "Healthy reads True, False, False on every row. Available: it works. Progressing: it is applying a change, which is normal during an update. Degraded: something is wrong, even if it still works."),
   S("oc get clusterversion", r"""
NAME      VERSION   AVAILABLE   PROGRESSING   SINCE   STATUS
!! version   4.21.5    True        False         12d     Cluster version is 4.21.5
""", "One version for the whole platform. Every operator above is at 4.21.5 because this object says so.")],
  "Available: working. Progressing: changing. Degraded: something is wrong. If a row is not True, False, False, copy the row and its message and tell the platform team. You do not fix it.",
  "Many problems in a project start one layer down. Knowing how to look, and that looking is all you do here, is what makes your report useful.",
  "This part is OpenShift’s own. Every platform component, from DNS to monitoring, is run by an operator that reports the same three columns, and the Cluster Version Operator keeps them all at one version. On plain Kubernetes each of those parts is installed, watched and updated on its own.",
  "DO180 section 2.5 (4.18 edition)")

# ------------------------------------------------------------------------------ day 3
L(15, "Three broken pods, three pieces of evidence", "cli", CLUSTER, PROJ, 10, TERM,
  "For each broken pod, find the one line of output that names the cause. Change nothing.",
  [S("oc get pods", r"""
NAME                        READY   STATUS             RESTARTS      AGE
!! badtag-5c8d7f9b6-zx2lm      0/1     ImagePullBackOff   0             4m
!! badconfig-7b6f5d4c9-q8w2n   0/1     CrashLoopBackOff   5 (41s ago)   4m
!! lowmem-6d5c4b3a2-m4k7p      0/1     CrashLoopBackOff   5 (38s ago)   4m
""", "The status word says where to look. Image trouble: the events. Crashing: the previous log, then the last state."),
   S("oc describe pod badtag-5c8d7f9b6-zx2lm", r"""
~~ ...
Events:
  Type     Reason   Age               From     Message
  ----     ------   ----              ----     -------
!!   Warning  Failed   3m (x4 over 4m)   kubelet  Failed to pull image "quay.io/openshiftroadshow/parksmap:1.9.9": reading manifest 1.9.9 in quay.io/openshiftroadshow/parksmap: manifest unknown
  Warning  Failed   3m (x4 over 4m)   kubelet  Error: ErrImagePull
  Normal   BackOff  2m (x6 over 4m)   kubelet  Back-off pulling image "quay.io/openshiftroadshow/parksmap:1.9.9"
""", "Cause: the tag 1.9.9 does not exist. “manifest unknown” is the registry saying so. Owner: the tenant."),
   S("oc logs badconfig-7b6f5d4c9-q8w2n --previous", r"""
!! ERROR: LOG_LEVEL="verbosee" is not one of debug, info, warn, error
exiting with status 1
""", "--previous shows the container that crashed, not the one starting now. Cause: a mistyped setting. Owner: the tenant."),
   S("oc describe pod lowmem-6d5c4b3a2-m4k7p", r"""
~~ ...
    State:          Waiting
      Reason:       CrashLoopBackOff
    Last State:     Terminated
!!       Reason:       OOMKilled
!!       Exit Code:    137
    Limits:
!!       memory:  64Mi
~~ ...
""", "Cause: the container needed more than its 64Mi limit and was killed. Look for a leak before asking for more memory.")],
  "badtag: a tag that does not exist (“manifest unknown”). badconfig: a mistyped setting (the previous log). lowmem: a memory limit set too low (OOMKilled, exit code 137). One sentence each, with the line that proves it.",
  "Evidence first, and nothing changed yet. The evidence also names the owner: the first two are yours, and the third becomes a conversation if the project’s quota is what holds the limit down.",
  "The status words and the events are Kubernetes’. One Red Hat addition helps exactly here: `oc debug` starts a throwaway copy of a failing pod with a shell, so you can look inside without touching the original. It creates a pod, so use it in the lab, or with your team’s say-so.",
  "Level-Up guide, appendix A; DO180 guided exercise 3.6 (4.18 edition)")

L(16, "Let the cluster show you where your zone ends", "cli", CLUSTER, PROJ, 5, TERM,
  "Ask the cluster three questions about what you may do. The answers draw the same three zones as the slide.",
  [S("oc auth can-i create deployments -n parks-lab", r"""
!! yes
""", "Yours. In your own project you run and change your applications."),
   S("oc get nodes", r"""
!! Error from server (Forbidden): nodes is forbidden: User "developer" cannot list resource "nodes" in API group "" at the cluster scope
""", "Theirs. Forbidden is not a fault to fix. It is the platform telling you who owns this."),
   S("oc describe quota -n parks-lab", r"""
Name:            team-quota
Namespace:       parks-lab
Resource         Used  Hard
--------         ----  ----
!! limits.memory    3Gi   4Gi
pods             4     10
""", "The middle. You can read the limit and see how close you are to it."),
   S("oc auth can-i update resourcequotas -n parks-lab", r"""
!! no
""", "You cannot raise it. The platform team can. That makes it a conversation, with your evidence in hand.")],
  "Yes means yours. Forbidden means theirs. Readable but not changeable, such as a quota or storage, is the shared middle: you diagnose, they provide. Databases and commercial products go to the EDB team.",
  "Paging the wrong team is slow for everyone. Thirty seconds of `oc auth can-i` tells you whose problem it is before you write to anyone.",
  "A Project is OpenShift’s wrapper around a Kubernetes namespace. The platform team can attach access rules, quotas and defaults to every new project from one template, so the boundary is enforced by the platform and not by a memo. How ECP sets this up is Kevin’s card.",
  "Delineation of duties deck (May 2026); kubectl 1.34 source for the messages")

L(17, "Gather the evidence, then write the handoff", "cli", CLUSTER, PROJ, 10, TERM,
  "Turn “my pod will not start” into a ticket that the platform team can act on without asking you anything.",
  [S("oc get pod hungry-6d5c4b3a2-m4k7p -o wide", r"""
NAME                     READY   STATUS    RESTARTS   AGE   IP       NODE     NOMINATED NODE   READINESS GATES
!! hungry-6d5c4b3a2-m4k7p   0/1     Pending   0          11m   <none>   <none>   <none>           <none>
""", "Pending, with no node: the scheduler could not place it. The question is why."),
   S("oc get events --field-selector involvedObject.name=hungry-6d5c4b3a2-m4k7p", r"""
LAST SEEN   TYPE      REASON             OBJECT                       MESSAGE
!! 2m3s        Warning   FailedScheduling   pod/hungry-6d5c4b3a2-m4k7p   0/6 nodes are available: 3 Insufficient memory, 3 node(s) had untolerated taint {node-role.kubernetes.io/master: }. preemption: 0/6 nodes are available: 3 No preemption victims found for incoming pod, 3 Preemption is not helpful for scheduling.
""", "The scheduler’s own words: no worker has enough free memory, and the other three nodes are reserved for the control plane."),
   S("oc get pod hungry-6d5c4b3a2-m4k7p -o jsonpath='{.spec.containers[0].resources.requests.memory}{\"\\n\"}'", r"""
!! 6Gi
""", "What the pod asks for. If 6Gi is what the application needs, the missing piece is capacity, and that is the platform team’s to provide."),
   S("cat handoff.txt", r"""
!! TITLE      Pod Pending in parks-lab: no worker has 6Gi of memory free
SEVERITY   Low. Lab project, nothing in production is affected
SYMPTOM    hungry-6d5c4b3a2-m4k7p Pending for 11 minutes. Event: "0/6 nodes are available: 3 Insufficient memory"
RULED OUT  Image and settings: the same Deployment ran at 2Gi. Quota: the event blames the nodes, not the project
ASK        Can a worker with 6Gi free be made available, or what is the largest request this project should make?
""", "Five parts: a title with your diagnosis, the severity, the symptom with its output, what you ruled out, and one specific ask.", wrap=True)],
  "A handoff someone can act on without a single question back: the diagnosis in the title, the scheduler’s line as evidence, what you ruled out, and one ask.",
  "The platform team reads many tickets. One that already holds the evidence can be worked. One that says “my pod will not start” gets a question back first.",
  "Writing a handoff is a human skill, not a product feature. What the platform adds is the evidence: the scheduler states, node by node, why it could not place the pod, so your ticket quotes the cluster instead of guessing. Red Hat Support asks for the same five things in a case.",
  "Delineation of duties deck, handoff template (May 2026)")

L(18, "Collect what a case needs, then walk the form", "cli", CLUSTER + ", then the Customer Portal", ADMIN, 12, TERM,
  "See what Red Hat Support asks for first, where it comes from, and what a five-line summary looks like.",
  [S("oc get clusterversion -o jsonpath='{.items[].spec.clusterID}{\"\\n\"}'", r"""
!! 6f1c2a4e-0000-4000-8000-5b1d9e7c3a20
""", "The cluster ID. The case form asks for it. This one is made up."),
   S("oc adm must-gather", r"""
[must-gather      ] OUT 2026-12-03T16:02:11.482913374Z Using must-gather plug-in image: quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:5ab1...
When opening a support case, bugzilla, or issue please include the following summary data along with any other requested information:
!! ClusterID: 6f1c2a4e-0000-4000-8000-5b1d9e7c3a20
!! ClientVersion: 4.21.5
!! ClusterVersion: Stable at "4.21.5"
ClusterOperators:
	All healthy and stable

~~ ...output omitted...
""", "The platform team runs this: it needs cluster-admin. The summary at the top is what Support asks for first. The result is a folder named must-gather.local and a number.", wrap=True),
   S("tar cvaf must-gather.tar.gz must-gather.local.5421342344627712289/", r"""
must-gather.local.5421342344627712289/
~~ ...output omitted...
""", "One file to attach. It contains hostnames and addresses, so IRS data-handling rules apply before it leaves the building."),
   S("In the Customer Portal, open Support Cases and start a case. Fill in every field. Stop before Submit", r"""
Category · Summary · Product and version · Cluster ID · What you see and expected · Files
!! WHAT I SEE        Pods in one project stay Pending since 14:10. Event: "3 Insufficient memory"
!! WHAT I EXPECTED   Pods placed on a worker, as they were before 14:00
!! VERSION           OpenShift 4.21.5, cluster ID from step 1
!! WHAT CHANGED      One worker was drained for maintenance at 13:55
!! DATA              must-gather.tar.gz, gathered by the platform team
""", "Five lines a stranger could act on. The form suggests Knowledgebase solutions as you fill it in: read them before you submit.", act=True)],
  "A case is ready when a stranger could act on it: what you see, what you expected, the exact version, what changed, and the data. The cluster ID and the must-gather come from the platform team.",
  "Support’s first reply is either about your problem or a request for the data you left out. These five lines decide which.",
  "must-gather is OpenShift’s own collector: one command gathers the logs and settings Red Hat Support knows how to read, the same way on every cluster. And one case covers the whole stack, from the node’s operating system to the platform services, with one vendor.",
  "OpenShift 4.21 Support guide; oc 4.21 source, oc adm must-gather")

L(19, "Write it down where the next person will look", "cli", CLUSTER, PROJ, 6, TERM,
  "Close today’s lab incident in three lines, then leave the same note on the thing that changed.",
  [S("cat runbook-entry.txt", r"""
!! CAUSE     badtag would not start: image tag 1.9.9 does not exist. It was a typo for 1.0.9
!! EVIDENCE  oc describe pod: "reading manifest 1.9.9 ... manifest unknown"
!! FIX       Tag corrected in the Deployment manifest, rolled out 14:20. No Red Hat solution was needed
""", "Three lines: cause, evidence, fix. If a Red Hat solution helped, its number goes on the third line.", wrap=True),
   S("oc annotate deployment/badtag kubernetes.io/change-cause=\"fix image tag 1.9.9 to 1.0.9, lab incident Dec 3\"", r"""
deployment.apps/badtag annotated
""", "The same note, attached to the thing that changed. Fine in the lab. On ECP an annotation is a change like any other."),
   S("oc rollout history deployment/badtag", r"""
deployment.apps/badtag
REVISION  CHANGE-CAUSE
1         <none>
!! 2         fix image tag 1.9.9 to 1.0.9, lab incident Dec 3
""", "Whoever looks at this Deployment next sees why revision 2 exists.")],
  "A three-line entry that someone who missed today could follow to the same answer, and a note on the Deployment itself saying why it changed.",
  "Rule 2. The next person to hit this, perhaps you in six months, starts from your three lines instead of from zero.",
  "Red Hat’s support organization works the same way: solved cases become Knowledgebase solutions, each with a number. Put that number in your runbook and your fix stays tied to Red Hat’s write-up as it is updated.",
  "Planning call principles (Nov 2026); Red Hat Portal Guide, case-handling practices")

# ------------------------------------------------------------------------------ homework
L(20, "Build an image and read its layers", "cli", "A laptop with Podman", "No cluster needed", 10, "you@laptop · podman",
  "Podman Desktop does this with buttons. Here it is from a terminal, so each layer is in plain sight.",
  [S("cat Containerfile", r"""
FROM registry.access.redhat.com/ubi9/httpd-24
COPY index.html /var/www/html/
""", "Two lines: start from a Red Hat base image, then add one file of your own."),
   S("podman build -t hello-web:1.0 .", r"""
STEP 1/2: FROM registry.access.redhat.com/ubi9/httpd-24
Trying to pull registry.access.redhat.com/ubi9/httpd-24:latest...
~~ ...
STEP 2/2: COPY index.html /var/www/html/
COMMIT hello-web:1.0
--> 3f1c9a7b2d4e
!! Successfully tagged localhost/hello-web:1.0
""", "Step 1 pulled layers that Red Hat built. Step 2 added yours on top."),
   S("podman image tree hello-web:1.0", r"""
Image ID: 3f1c9a7b2d4e
Tags:     [localhost/hello-web:1.0]
Size:     389.4MB
Image Layers
├── ID: 5ea6d1c4b7a2 Size: 215.3MB
├── ID: 9b1f0e2c7d3a Size: 174.1MB Top Layer of: [registry.access.redhat.com/ubi9/httpd-24:latest]
!! └── ID: c4e7a1f29b05 Size: 3.072kB Top Layer of: [localhost/hello-web:1.0]
""", "Two layers from the base image and one small layer of yours: the file you copied in."),
   S("podman run -d --rm -p 8080:8080 hello-web:1.0 && curl -s localhost:8080", r"""
8f2d6c1e9a4b7c3d5e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d
!! <h1>Hello from my first image</h1>
""", "The same image would run the same way on a cluster. Getting it there, through Nexus, is bite 24.")],
  "An image is a stack of layers: Red Hat’s base layers at the bottom and the one file you added on top. You can point at each.",
  "ParksMap showed the result. This is what you actually ship, and what must be rebuilt when the base image gets a security fix: a container is never patched in place.",
  "The base is a Universal Base Image: built from Red Hat Enterprise Linux, free to use and to share, and rebuilt when fixes ship, with its health grade in the catalog. Podman runs it with no background service and without root.",
  "Podman Desktop lab guide (May 2026)")

L(21, "Restart the pod, keep the data", "cli", CLUSTER, PROJ, 8, TERM,
  "Give an application a storage claim, write a file, replace the pod, and see what survived.",
  [S("oc set volumes deployment/notes --add --name notes-data --type persistentVolumeClaim --claim-name notes-data --claim-size 1Gi --mount-path /data", r"""
deployment.apps/notes volume updated
""", "One command made a storage claim and mounted it at /data. The Deployment replaces its pod to pick it up."),
   S("oc get pvc notes-data", r"""
NAME         STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
!! notes-data   Bound    pvc-0c1f7a52-3b6e-4d8a-9f21-7e5c4b3a2d10   1Gi        RWO            lab-storage    <unset>                 40s
""", "Bound: the platform made a volume for the claim. The storage class is the lab’s. ECP’s classes differ."),
   S("oc exec deployment/notes -- sh -c 'echo written before the restart > /data/proof.txt'", "",
     "No output. A file now exists on the claimed volume."),
   S("oc rollout restart deployment/notes", r"""
deployment.apps/notes restarted
""", "A new pod replaces the old one. Anything written inside the old container itself is gone. Give it a moment to start."),
   S("oc exec deployment/notes -- cat /data/proof.txt", r"""
!! written before the restart
""", "Still there. The file lives in the claim, not in the pod.")],
  "The pod is new and the data is not. Configuration lives in ConfigMaps and Secrets, data lives in storage claims, and the image stays the same everywhere.",
  "A container’s own disk is thrown away with it. Anything that has to outlive a restart needs a claim, or it is lost on the first bad day.",
  "A claim asks for storage by size and class, and the platform’s storage drivers make the volume on demand. Red Hat’s own drivers are installed and updated by the platform’s operators; other vendors’ drivers plug in the same way. Which classes exist is the platform team’s choice.",
  "DO180 section 5.3 (4.18 edition); oc 4.21 source, oc set volumes")

L(22, "Running is not the same as ready", "cli", CLUSTER + " with the workshop’s nationalparks service", PROJ, 8, TERM,
  "Add a readiness probe, break it on purpose, and watch what the platform does with a pod that is not ready.",
  [S("oc set probe deployment/nationalparks --readiness --get-url=http://:8080/ws/healthz/", r"""
deployment.apps/nationalparks probes updated
""", "A readiness probe: the platform asks the application “are you ready?” before it sends any traffic. Mind the trailing slash."),
   S("oc set probe deployment/nationalparks --readiness --get-url=http://:8080/ws/nope/", r"""
deployment.apps/nationalparks probes updated
""", "Now break it on purpose, with a path that does not exist."),
   S("oc get pods -l deployment=nationalparks", r"""
NAME                             READY   STATUS    RESTARTS   AGE
nationalparks-5f7c9d8b6c-2xkqp   1/1     Running   0          6m
!! nationalparks-84d6b7f5c9-j8v2n   0/1     Running   0          48s
""", "Running, and 0 of 1 ready. The old pod is still there and still serving."),
   S("oc describe pod nationalparks-84d6b7f5c9-j8v2n | grep Unhealthy", r"""
!!   Warning  Unhealthy  4s (x5 over 44s)  kubelet  Readiness probe failed: HTTP probe failed with statuscode: 404
""", "The evidence: the probe gets a 404, so the pod never becomes ready and never receives traffic."),
   S("oc rollout undo deployment/nationalparks", r"""
deployment.apps/nationalparks rolled back
""", "Back to the working probe. The failing pod is removed. No user ever reached it.")],
  "Running means the process started. Ready means it answered its health check. A Service sends traffic only to ready pods, so the bad change sat harmlessly beside the good pod.",
  "Without a readiness probe the platform sends traffic the moment a container starts, ready or not. With one, a bad rollout stops itself.",
  "The probes are Kubernetes’. `oc set probe` is OpenShift’s: one line instead of editing YAML, and Red Hat’s course notes that it exists only in `oc`. The web console offers the same thing as Add Health Checks on a Deployment.",
  "DO180 section 6.3 and lab 6.11 (4.18 edition); ParksMap workshop, application health")

L(23, "Roll out a bad tag, then roll it back", "cli", CLUSTER, PROJ, 8, TERM,
  "Make the classic mistake in a lab, see that the application stays up, and practice the way back.",
  [S("oc create deployment web --image=registry.access.redhat.com/ubi9/httpd-24:latest --replicas=2", r"""
deployment.apps/web created
""", "Two copies of a web server, so there is something to update."),
   S("oc set image deployment/web httpd-24=registry.access.redhat.com/ubi9/httpd-24:no-such-tag", r"""
deployment.apps/web image updated
""", "A new version with a tag that does not exist: the classic mistake."),
   S("oc get pods -l app=web", r"""
NAME                   READY   STATUS             RESTARTS   AGE
web-6b8d9c7f5d-4hx7z   1/1     Running            0          3m
web-6b8d9c7f5d-tq9wl   1/1     Running            0          3m
!! web-7c5f8d9b64-zr2mk   0/1     ImagePullBackOff   0          50s
""", "Both old pods are still running. The Deployment does not remove a good pod until a new one is ready."),
   S("oc rollout undo deployment/web", r"""
deployment.apps/web rolled back
""", "One command, back to the last revision that worked."),
   S("oc rollout history deployment/web", r"""
deployment.apps/web
REVISION  CHANGE-CAUSE
2         <none>
!! 3         <none>
""", "Revision 1 came back as revision 3. Revision 2 is the bad one, kept as a record.")],
  "The bad tag never took the application down, and one command returned to the last good revision. Say those rollback steps aloud before you ever need them.",
  "The time to learn the way back is before the outage. On ECP a rollback is still a change, so your team’s process applies.",
  "Rolling updates and undo are Kubernetes’. Red Hat applies the same idea to the platform itself: a cluster update rolls through the nodes one at a time, along update paths Red Hat has tested. A cluster update is not casually undone, which is why the platform team plans it.",
  "DO180 chapter 7 (4.18 edition); DO280 chapter 9")

L(24, "Watch a deployment arrive, hands off", "cli", CLUSTER + ", beside a teammate", "Read access to the project", 8, TERM,
  "Four read-only commands that let you follow someone else’s deployment from the image to the running pod.",
  [S("oc get deployment hello-api -o jsonpath='{.spec.template.spec.containers[0].image}{\"\\n\"}'", r"""
!! registry.example.com/team/hello-api:1.4.2
""", "Where the image comes from. In the lab it is a made-up registry. At work your teammate will show you Nexus in this place."),
   S("oc get deployment,service,route,configmap,secret,pvc -l app=hello-api -o name", r"""
deployment.apps/hello-api
service/hello-api
route.route.openshift.io/hello-api
configmap/hello-api-config
secret/hello-api-db
persistentvolumeclaim/hello-api-data
""", "What one application is made of. Each line was a manifest somebody applied. Ask why each one exists."),
   S("oc rollout status deployment/hello-api", r"""
Waiting for deployment "hello-api" rollout to finish: 1 out of 2 new replicas have been updated...
Waiting for deployment "hello-api" rollout to finish: 1 old replicas are pending termination...
!! deployment "hello-api" successfully rolled out
""", "A read-only seat at the rollout. You watch. Your teammate drives."),
   S("oc get events --sort-by=.lastTimestamp | grep -E 'Pulling|Started' | tail -2", r"""
!! 40s         Normal    Pulling     pod/hello-api-7d9f8c6b5-x4k2p   Pulling image "registry.example.com/team/hello-api:1.4.2"
28s         Normal    Started     pod/hello-api-7d9f8c6b5-x4k2p   Started container hello-api
""", "The pull and the start, in order. From here on it is the ParksMap lab.")],
  "The path is build, push to the registry, pull, roll out. The image address shows where it came from, the object list names each manifest, and the events show the pull and the start.",
  "This is the job. Watching one real deployment from end to end, without driving, ties the three days to what your team does every week.",
  "The platform pulls from whichever registries the platform team has set it up to trust. On a disconnected platform that is a mirror, with the registry settings held cluster-wide so application manifests need not change. On ECP, your teammate has the details.",
  "Nexus-to-ECP deployment procedure (May 2026)")

# ------------------------------------------------------------------------------ level up
L(25, "One user, one project, read only", "cli", CLUSTER, ADMIN, 6, TERM,
  "Grant the smallest useful access, then prove its edges with three questions and one in reverse.",
  [S("oc adm policy add-role-to-user view dana -n team-a", r"""
!! clusterrole.rbac.authorization.k8s.io/view added: "dana"
""", "The view role, for one user, in one project."),
   S("oc auth can-i get pods -n team-a --as=dana", r"""
!! yes
""", "Dana can look."),
   S("oc auth can-i delete pods -n team-a --as=dana", r"""
!! no
""", "Dana cannot change anything."),
   S("oc auth can-i get pods -n team-b --as=dana", r"""
!! no
""", "And the project next door stays closed."),
   S("oc adm policy who-can delete pods -n team-a", r"""

Namespace: team-a
Verb:      delete
Resource:  pods

!! Users:  admin
        system:admin
~~         ...
Groups: system:cluster-admins
        system:masters
""", "The same question in reverse: who can do this? Useful before an audit, and before an incident.")],
  "One binding gave one person read access to one project. Dana can look in team-a, change nothing there, and see nothing of team-b. That is separation of duties in three checks.",
  "People who can see are not automatically people who can change. Keeping the two apart is what lets an auditor, a new hire or another team look without risk.",
  "OpenShift brings its own sign-in service, which connects to an agency’s identity provider, such as LDAP or OpenID Connect, and can bring its groups along, so access goes to groups people already belong to. `oc adm policy who-can` is OpenShift’s too.",
  "DO280 chapter 3 and DO380 chapter 1 (4.18 editions); oc 4.21 source, oc adm policy who-can")

L(26, "Close a project, then open one path", "cli", CLUSTER, "Admin of two lab projects", 10, TERM,
  "Start from the default, where everything can talk to everything, then close a project and open exactly one way in.",
  [S("oc exec -n team-b deployment/client -- curl -s -m 5 -o /dev/null -w '%{http_code}\\n' http://hello.team-a.svc:8080", r"""
!! 200
""", "By default every pod can reach every pod, in any project."),
   S("cat deny-all.yaml", r"""
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: deny-all
spec:
!!   podSelector: {}
""", "An empty selector means every pod in the project. No ingress rule means nothing may come in."),
   S("oc apply -n team-a -f deny-all.yaml", r"""
networkpolicy.networking.k8s.io/deny-all created
""", "team-a is now closed to all incoming traffic."),
   S("oc exec -n team-b deployment/client -- curl -s -m 5 -o /dev/null -w '%{http_code}\\n' http://hello.team-a.svc:8080", r"""
000
!! command terminated with exit code 28
""", "No answer within five seconds. Exit code 28 is curl’s timeout."),
   S("cat allow-team-b.yaml; oc apply -n team-a -f allow-team-b.yaml", r"""
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-from-team-b
spec:
  podSelector: {}
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
!!           kubernetes.io/metadata.name: team-b
networkpolicy.networking.k8s.io/allow-from-team-b created
""", "One path: pods in team-b may come in. Nobody else."),
   S("oc exec -n team-b deployment/client -- curl -s -m 5 -o /dev/null -w '%{http_code}\\n' http://hello.team-a.svc:8080", r"""
!! 200
""", "team-b is back in. Now open hello’s route in a browser: on most clusters it fails, because deny-all also shut out the platform’s routers. One more policy lets them in.")],
  "By default everything can talk to everything. A deny-all closes a project, and one more rule opens exactly one path. Forget the platform’s routers and your own route stops answering.",
  "Confidentiality: only team-b may call hello. Integrity: nothing else can reach it to tamper with it. Availability: a deny-all that forgets the router takes your own application offline.",
  "A NetworkPolicy does nothing unless the cluster’s network enforces it. OpenShift’s default network does, with nothing to install. The platform can also issue and renew TLS certificates for Services by itself, and Routes handle TLS at the edge.",
  "DO280 sections 4.3 to 4.5 (4.18 edition); Level-Up guide 2.4")

L(27, "Find an operator, its channel and its version", "cli", CLUSTER, READER, 6, TERM,
  "Read, without changing anything, which add-on is installed, where its updates come from, and whether one is waiting.",
  [S("oc get subscriptions.operators.coreos.com -A", r"""
NAMESPACE             NAME                              PACKAGE                           SOURCE             CHANNEL
!! openshift-operators   openshift-pipelines-operator-rh   openshift-pipelines-operator-rh   redhat-operators   latest
""", "An installed add-on operator, the catalog it came from, and the channel it follows for updates."),
   S("oc get csv -n openshift-operators", r"""
NAME                                      DISPLAY                       VERSION   REPLACES                                  PHASE
!! openshift-pipelines-operator-rh.v1.20.0   Red Hat OpenShift Pipelines   1.20.0    openshift-pipelines-operator-rh.v1.19.3   Succeeded
""", "The version running now, and the one it replaced."),
   S("oc get installplans -n openshift-operators", r"""
NAME            CSV                                       APPROVAL   APPROVED
install-7hk2p   openshift-pipelines-operator-rh.v1.20.0   Manual     true
!! install-q9d4z   openshift-pipelines-operator-rh.v1.20.1   Manual     false
""", "An update exists and is waiting. Manual approval means a person decides when."),
   S("oc get clusterversion -o jsonpath='{.items[0].spec.channel}{\"\\n\"}'", r"""
!! stable-4.21
""", "The platform follows a channel too. Stable is the one for production.")],
  "Operator: OpenShift Pipelines, from the redhat-operators catalog, on the channel named latest, at 1.20.0. An update to 1.20.1 is waiting for a person to approve it.",
  "On a shared platform an update touches every tenant at once. That is why it waits for a named person and a planned window, and why you ask before you assume.",
  "Two managed update paths. The Cluster Version Operator moves the platform along paths Red Hat has tested. The Operator Lifecycle Manager moves add-ons along channels their vendors publish. Either one can wait for a person’s approval.",
  "DO280 chapters 7 and 9 (4.18 edition); Operator Lifecycle Manager 4.21 definitions for the columns")

L(28, "From a symptom to the evidence, then the safety net", "cli", CLUSTER, ADMIN, 10, TERM,
  "Walk the path you would walk with a teammate: something looks wrong, what proves it, and what you could fall back on.",
  [S("In the web console, open Observe, then Alerting, and filter for alerts that are firing", r"""
NAME                                 SEVERITY   STATE
!! Watchdog                             None       Firing
AlertmanagerReceiversNotConfigured   Warning    Firing
""", "Watchdog always fires: it proves the alerting path works, and its silence would be the alarm. The second says nobody has told this lab cluster where to send alerts.", act=True),
   S("oc adm top pods -n parks-lab", r"""
NAME                        CPU(cores)   MEMORY(bytes)
!! lowmem-6d5c4b3a2-m4k7p      3m           63Mi
parksmap-65c4f8b676-bjz5g   4m           412Mi
""", "A number behind a symptom: 63Mi in use against a 64Mi limit. These metrics come with the platform."),
   S("oc logs badconfig-7b6f5d4c9-q8w2n --previous --tail=1", r"""
!! ERROR: LOG_LEVEL="verbosee" is not one of debug, info, warn, error
""", "From a symptom to a log line. For logs kept after a pod is gone, the platform’s logging stack is the place to look."),
   S("oc -n openshift-adp exec deployment/velero -c velero -- ./velero get backup", r"""
NAME                       STATUS      ERRORS   WARNINGS   CREATED                         EXPIRES   STORAGE LOCATION   SELECTOR
!! parks-lab-20261203020005   Completed   0        0          2026-12-03 02:00:05 +0000 UTC   29d       dpa-sample-1       <none>
parks-lab-20261202020005   Completed   0        0          2026-12-02 02:00:05 +0000 UTC   28d       dpa-sample-1       <none>
""", "The last completed backup and when it ran. A backup that nobody has restored is not yet a backup: ask when the last restore test was.")],
  "Symptom: an alert or a number. Evidence: a log line. Safety net: the last completed backup and its date. You can walk a teammate through all three.",
  "When you ask anyone for help, Red Hat Support included, this walk is what they need: what you saw, what proves it, and what you can fall back on.",
  "Metrics and alerting are part of the platform from the first day, run by its monitoring operator. Logging and application backup are Red Hat operators that the platform team adds from the catalog, supported by Red Hat like the rest.",
  "DO380 chapters 2, 5 and 6 (4.18 edition)")
