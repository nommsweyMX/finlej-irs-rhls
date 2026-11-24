"""Content of the ECP bite-by-bite deck: 28 bites, the slides around them, and the instructor cards.

Edit text here, then run build_deck.py. Facts and their sources are listed in ../README.md.
"""
import graphics as G
from parts import (BITES, bite, bite_pair, card, checks, chip, cols, divider, gfx, icard, ladder, links, note,
                   pillars, statement, stats, std, table, term, title_slide)

G0, G1, G2, G3, G4, G5, G6 = ("Start", "Day 1 · Get in the door", "Day 2 · See it run", "Day 3 · When it breaks",
                              "Homework · Make it stick", "Level up", "Wrap-up")
S1, S2, S3, S4, S5 = ("Day 1 · Get in the door", "Day 2 · See it run", "Day 3 · When it breaks",
                      "Homework · Make it stick", "Level up")


def B(n, stage, title, learn, do, prove, ask, src="", cmds=None):
    BITES[n] = dict(title=title, stage=stage, learn=learn, do=do, prove=prove, ask=ask, src=src, cmds=cmds or [])


# ------------------------------------------------------------------------------ the bites
B(1, S1, "Get your Red Hat login the right way",
  "Your Red Hat login unlocks IRS support, downloads and learning only when it sits under the IRS organization account. An Org Admin invites you.",
  "Accept the invitation email from Red Hat and register with your IRS address. Then sign in:",
  "You can open Support Cases with no “subscription required” message.",
  "Kevin for IRS access. Brad for Red Hat account and learning-seat questions.",
  "Red Hat Customer Portal, Common User Management Questions (read Nov 2026)", ["access.redhat.com"])
B(2, S1, "Map the five front doors",
  "Each Red Hat site has one job. Knowing which door to knock on is half of getting an answer.",
  "Bookmark all five. On each one, find a page about the OpenShift version ECP runs.",
  "Given a need, name the site: “Is this image supported?” “What changed in this release?” “Who can open a case?”",
  "Brad, or a teammate who works cases today.",
  "Red Hat Portal Guide for EPCNL (May 2026)")
B(3, S1, "Find the documentation for your version",
  "Red Hat documentation is written per minor version, and the version is in the address. OpenShift 4.21, for example, is built on Kubernetes 1.34.",
  "Open the docs for ECP’s version. Find the release notes and the Support guide. Then find that version on the OpenShift life cycle page.",
  "Tell a teammate which support phase ECP’s version is in today, and when that phase ends.",
  "ECP platform team for the update plan. Updates are theirs to schedule.",
  "OpenShift 4.21 release notes; Red Hat OpenShift Life Cycle Policy (read Nov 2026)", ["docs.redhat.com"])
B(4, S1, "Search the Knowledgebase before the internet",
  "A Knowledgebase solution names a known problem, its root cause and the fix. Search with the component, what you were doing, and the exact error text.",
  "Sign in, search for an error you have seen, and filter by product: OpenShift Container Platform.",
  "Bring one solution. Say whether it applies to ECP’s version and to a disconnected cluster.",
  "Your EPCNL teammate, before you apply anything to ECP.",
  "OpenShift 4.21 Support guide, Getting support")
B(5, S1, "Read a security advisory",
  "Red Hat ships fixes as advisories: RHSA for security, RHBA for bugs, RHEA for enhancements. Each one lists the affected products and the fixed versions.",
  "Find one recent security advisory for OpenShift. Read which component it fixes, and in which version.",
  "In two sentences: how would you tell whether a cluster is exposed? Compare what it runs with the fixed version.",
  "The security and platform teams. You report, they decide.",
  "Red Hat Portal Guide for EPCNL, errata and security advisories")
B(6, S1, "Claim your learning seat and use it",
  "The Red Hat Learning Subscription is a year of access to Red Hat’s courses and hands-on labs. You sign in with the Red Hat login your seat is tied to.",
  "Sign in, open the OpenShift administration path, take the free skills assessment, and start DO180.",
  "First hands-on lab done within 14 days. Four hours a week blocked on your calendar.",
  "Ron for seats. Brad for which path fits your duties.",
  "Enablement Onboarding Playbook, phase 3; Red Hat Learning Subscription FAQ")
B(7, S1, "Watch the technical overview",
  "What containers, Kubernetes and OpenShift are, in Red Hat’s no-cost video overview, DO080. It was recorded on OpenShift 4.12: the ideas hold, some screens differ.",
  "Watch it tonight. Write down three terms you did not understand.",
  "Bring the three terms to Day 2.",
  "Nobody yet. Not knowing is the point of this bite.",
  "Red Hat Training, DO080 course page (read Nov 2026)")
B(8, S1, "Find a safe place to practice",
  "Red Hat’s interactive labs run in a browser at no cost with a Red Hat account, and are ready in minutes. Nobody has to practice on a production platform.",
  "Open the OpenShift interactive labs and finish one. Use made-up names: nothing from the IRS goes in.",
  "Show a teammate the lab you finished and one thing it taught you.",
  "Kevin, if the lab site is blocked from your laptop.",
  "Red Hat interactive labs (read Nov 2026)")

B(9, S2, "Name the building blocks",
  "Five objects carry almost every application: Pod, Deployment, Service, Route and Project.",
  "Sketch how a request travels from a browser to a pod. Label each object it passes.",
  "Explain your sketch to a teammate in two minutes.",
  "Your instructor, during the session.",
  "DO180 chapters 1 and 4 (4.18 edition); Building Blocks deck (May 2026)")
B(10, S2, "Deploy ParksMap end to end",
  "What happens between “run this image” and an application that people can reach.",
  "Complete the ParksMap lab in the training cluster.",
  "Your route opens in a browser, and you can say which object did what.",
  "Your lab partner first, then the instructor.",
  "ParksMap workshop (Red Hat getting-started lab); ParksMap workshop deck (May 2026)")
B(11, S2, "Read before you write",
  "A handful of read-only commands tell you the state of almost anything. Reading is free. Changing is not.",
  "In the lab, run:",
  "Given a broken pod in the lab, say what is wrong without changing anything.",
  "On ECP: your EPCNL teammate, before you touch anything.",
  "DO180 chapters 2 and 3 (4.18 edition); Level-Up guide 1.1",
  ["oc get pods", "oc describe pod <name>", "oc logs <name>", "oc get events"])
B(12, S2, "Break it gently: scale and self-heal",
  "A Deployment keeps the number of pods you declared. The Service keeps one address while the pods behind it come and go.",
  "In the lab:",
  "Explain why someone using the map did not notice the pod you deleted.",
  "Your instructor. On ECP, scaling is a change: rule 1.",
  "ParksMap workshop, scaling; lab questions from May 2026",
  ["oc scale deployment/parksmap --replicas=2", "oc delete pod <name>", "oc get pods -w"])
B(13, S2, "Give an application only the access it needs",
  "Every pod runs as a service account. What that account may see or change is granted by roles, project by project.",
  "Find the “Forbidden” message in ParksMap, then grant read access:",
  "Say what the view role allows, what it does not, and why that is enough here.",
  "ECP platform team, for how access is granted in production.",
  "ParksMap workshop, permissions; Level-Up guide 1.2; DO280 chapter 3",
  ["oc policy add-role-to-user view -z default"])
B(14, S2, "Meet the operators that run the platform",
  "An operator is software that does what an administrator would do, continuously. OpenShift’s own parts are run by cluster operators; on ECP they belong to the platform team.",
  "List them and read the three status columns:",
  "Say what Available, Progressing and Degraded mean, and who you tell if one is degraded.",
  "ECP platform team. Look, report, do not fix.",
  "DO180 chapter 2, cluster health (4.18 edition); OCP fundamentals reference (Nov 2026)",
  ["oc get clusteroperators"])

B(15, S3, "Diagnose a broken pod without touching it",
  "A pod’s status word tells you where to look: Pending, ImagePullBackOff, CrashLoopBackOff, OOMKilled, or running but not ready.",
  "Three pods are broken on purpose. For each, collect the evidence:",
  "For each pod, one sentence: the cause, and the line of output that shows it.",
  "Your lab partner, then the instructor.",
  "Level-Up guide, appendix A; instructor guide (May 2026)",
  ["oc describe pod <name>", "oc logs <name> --previous"])
B(16, S3, "Know who owns what",
  "A tenant team owns its applications. The ECP platform team owns the cluster. The EDB team owns databases and commercial product deployments.",
  "Sort ten sample problems into the right team.",
  "Name the owner for a full disk, a crashing pod and a slow database.",
  "Kevin and the ECP platform team, for the real escalation path.",
  "Delineation of duties deck (May 2026); planning call notes (Nov 2026)")
B(17, S3, "Write a handoff someone can act on",
  "A good handoff has five parts: a title with your diagnosis, the severity, the symptom with its output, what you already ruled out, and one specific ask.",
  "Write the ticket for the lab pod that is stuck in Pending.",
  "A teammate can act on it without asking you a single question.",
  "Kevin, for the real ticket queue and its format.",
  "Delineation of duties deck, handoff template (May 2026)")
B(18, S3, "Open a support case the right way",
  "What Red Hat Support needs from you: what you see, what you expected, the exact version, what changed, and data from the cluster.",
  "Walk through the case form in the Customer Portal. Stop before you submit.",
  "Write a five-line problem summary that a stranger could act on.",
  "Brad, or anyone on the team who has opened a case before.",
  "OpenShift 4.21 Support guide, Submitting a support case")
B(19, S3, "Close the loop: leave it better",
  "Rule 2 in practice. When a problem is solved, the cause, how you found it and any Red Hat solution number belong in the runbook or the ticket.",
  "Write a three-line entry for today’s lab incident: cause, evidence, fix.",
  "Someone who missed today could follow your entry to the same answer.",
  "Your team lead, for where runbooks and tickets live.",
  "Planning call principles (Nov 2026); Red Hat Portal Guide, case-handling practices")

B(20, S4, "Build an image yourself",
  "What is inside a container image and how it is built. ParksMap showed the result; this lab shows the mechanics.",
  "Complete the Podman Desktop lab.",
  "Show an image you built and explain each layer.",
  "Weekly check-in with the instructor.",
  "Podman Desktop lab guide (May 2026)")
B(21, S4, "Configuration and storage",
  "ConfigMaps, Secrets and storage claims (DO180 chapter 5). One image runs everywhere; what differs lives outside it.",
  "In a lab, restart a pod and show its data survived.",
  "Explain where configuration lives and where data lives.",
  "The platform team, for storage classes and capacity. ECP’s differ from the lab’s.",
  "DO180 chapter 5 (4.18 edition); Level-Up guide 1.4 and 2.2")
B(22, S4, "Keep it running",
  "Health probes, resource requests and limits, scaling (DO180 chapter 6).",
  "Add a readiness probe in a lab and watch what happens when it fails.",
  "Explain why a pod can be running but not ready.",
  "Your EPCNL teammate, for how limits are set in your projects.",
  "DO180 chapter 6 (4.18 edition); Level-Up guide 3.1")
B(23, S4, "Update and roll back",
  "Rolling out a new version and undoing it (DO180 chapter 7). A bad image tag does not take the application down.",
  "In a lab, roll out a change, then roll it back.",
  "Describe the rollback steps before you would ever need them.",
  "Your team lead, for the change process on ECP.",
  "DO180 chapter 7 (4.18 edition); Level-Up guide 1.3")
B(24, S4, "Follow one EPCNL deployment",
  "How an image goes from build to Nexus to ECP.",
  "Shadow a teammate through one real deployment. Watch, do not drive.",
  "Draw the path and name each manifest involved.",
  "The teammate you shadowed. Ask why each step exists.",
  "Nexus-to-ECP deployment procedure (May 2026)")

B(25, S5, "Who can do what",
  "Authentication, roles and role bindings (DO280 chapter 3).",
  "In a lab, give a user view access to one project only.",
  "Explain separation of duties using that example.",
  "ECP platform team, for how access is granted in production.",
  "DO280 chapter 3 (4.18 edition)")
B(26, S5, "Protect the traffic",
  "Network policies, TLS and service certificates (DO280 chapter 4).",
  "In a lab, block traffic between two projects, then allow one path.",
  "Explain confidentiality, integrity and availability with one example each.",
  "The security and platform teams, before any policy change.",
  "DO280 chapter 4 (4.18 edition); Level-Up guide 2.4")
B(27, S5, "Operators and updates",
  "What operators do, and how cluster and operator updates are managed (DO280 chapters 7 and 9).",
  "In a lab, find an installed operator, its channel and its version.",
  "Explain why an update on a shared platform is planned, not improvised.",
  "ECP platform team. Updates are theirs to schedule.",
  "DO280 chapters 7 and 9 (4.18 edition); Level-Up guide 3.2")
B(28, S5, "See it, log it, back it up",
  "Monitoring, logging and backup at scale (DO380 chapters 5, 6 and 2).",
  "In a lab, find an alert, trace it to a log line, and locate the last backup.",
  "Walk a teammate from symptom to evidence.",
  "Red Hat Support with the evidence attached, once the team agrees a case is needed.",
  "DO380 chapters 2, 5 and 6 (4.18 edition); Level-Up guide 3.3 and 3.4")


# ------------------------------------------------------------------------------ stages, for the Bites view
STAGES = [
    (S1, "Tuesday December 1 · agreed agenda", range(1, 9)),
    (S2, "Wednesday December 2 · proposed", range(9, 15)),
    (S3, "Thursday December 3 · proposed", range(15, 20)),
    (S4, "December to mid-January · self-paced", range(20, 25)),
    (S5, "After mid-January", range(25, 29)),
]

# Answers to bake into the page: instructor card id -> text. Leave empty to ship blank cards.
# Card ids are listed by `python3 build_deck.py --cards`. Example: ANSWERS = {"b03": "4.21, next window in March"}
ANSWERS = {}

# ------------------------------------------------------------------------------ prep list
PREP = [
    "Confirm with the IRS Org Admins how the five new hires get invited to the IRS Red Hat account (bite 1).",
    "Confirm a learning seat is assigned to each new hire (bite 6).",
    "Confirm ECP’s current OpenShift version and next update window with the platform team (bite 3).",
    "Confirm the lab cluster, the sign-ins and the head count: under 30, or request more lab environments (bite 8).",
    "Check that the lab and the five Red Hat sites open from an IRS laptop (bites 2 and 8).",
    "Ask Kevin and Ron for anything shareable on how EPCNL applications connect to outside systems.",
    "Check the list of teams on ECP with the platform team: it was last checked in August 2026.",
    "Open the training-credit form (Form 12210) if it applies to these sessions.",
    "Run the ParksMap lab once on the current lab build. In May the pipelines module failed on removed ClusterTasks.",
    "Pick three pods to break for bite 15: a bad image tag, a bad setting, a memory limit set too low.",
]


# ------------------------------------------------------------------------------ the slides
def slides():
    s = []
    A = s.append

    # ---------------- start
    A(title_slide("Title", G0,
                  "IRS Enterprise Container Platform · new-hire enablement · December 1 to 3, 2026",
                  "ECP, one bite at a time",
                  "OpenShift onboarding, the Red Hat Customer Portal and day-two basics, in 28 small proofs. Nobody eats the whole cake on day one.",
                  ["10:00 to 2:00 Central", "28 bites · 5 stages", "Basics by mid-January"],
                  G.g_stairs(),
                  notes="One deck for the December round, built from the Nov 18 bite-by-bite outline and planning notes, the May Level-Up material "
                        "(reference guide, slides, instructor guide, portal guide, building blocks, ParksMap, Podman Desktop lab, deployment "
                        "procedure, delineation of duties), the November fundamentals reference, the workforce enablement one-pager and the "
                        "enablement playbook. Only the dates and the Dec 1 agenda are agreed; Dec 2 and 3 and the homework are proposals. "
                        "Keys: arrows move, S hides the presenter extras, N shows these notes, G enlarges a graphic, F presents full screen."))
    A(statement("Why this matters", G0, "Why this matters",
                "A notice is often the most direct contact a taxpayer has with the IRS.",
                "EPCNL produces those notices with OpenText Exstream on ECP. On time, correct and secure depends on the platform underneath, and on the people who run it.",
                "red",
                notes="From the planning notes, program context. The new hires are federal staff taking over OpenShift work that system "
                      "integrators have done until now."))
    A(statement("The question", G0, "The question this training answers",
                "If you were dropped onto this platform today, what would you need to know to get started and do no harm?",
                "Every slide that follows is part of the answer, one bite at a time.",
                "night",
                notes="Kevin’s test from the Nov 18 planning call. Scope agreed on the call: day-two operations and troubleshooting first, "
                      "with some application development, and concepts such as confidentiality, integrity and availability."))
    A(std("What you will help run", G0, "The picture", "What you will help run",
          gfx(G.g_picture()) +
          icard("s-integrations", "What does EPCNL connect to outside the cluster?", "Kevin",
                "Brad asked Kevin and Ron for anything shareable on how EPCNL applications integrate with external systems. "
                "The workload names in the picture are the sample names from the May training material, not a survey of production.",
                ref="The picture", group=G0),
          lede="A request comes in along the top. An image comes in from the left. The platform team keeps the floor under both.",
          notes="Redrawn from slide 5 of the May Level-Up deck. Treat the boxes as the shape of the system, not an inventory: "
                "confirm real component names with the team before presenting."))
    A(std("A shared platform", G0, "Who is on ECP", "A shared platform, not a single application",
          table(["Group", "What it does on ECP"],
                [["ECP platform team", "Runs the OpenShift clusters: nodes, storage, quotas, upgrades, cluster operators"],
                 ["EPCNL and NOTCON", "OpenText Exstream plus in-house notice microservices, built as images, pushed to Nexus and deployed to ECP"],
                 ["EDB team", "Commercial product deployments and database provisioning"],
                 ["Build team", "Linux builds and system management, including Satellite and Red Hat Lightspeed (formerly Insights)"],
                 ["Other tenants", "Ansible Automation Platform, RAAS with OpenShift AI, Kafka, Dev Spaces, and applications migrating in"]]) +
          icard("s-tenants", "Which teams are on ECP today, and what should a newcomer know about each?", "Kevin, with the ECP platform team",
                "This list was last checked in August 2026: about 58 active projects then, with 50 to 60 more applications in the pipeline.",
                ref="Shared platform", group=G0),
          lede="What you do on ECP touches other programs, and what they do touches you.",
          notes="Background from earlier enablement work, not from the planning call. Red Hat renamed Insights to Red Hat Lightspeed in "
                "late 2025. The build team has its own separate session on monitoring, security and maintenance; it has no date yet."))
    A(std("Five rules", G0, "Before any command", "Five rules that come before any command",
          pillars([("Do no harm", "Look before you change. Reading a cluster is free. Changing it can touch every program on it. Not sure it is safe? Stop and ask."),
                   ("Leave it better than you found it", "Write down the cause and how you found it. Fix the runbook or ticket that misled you. Small counts."),
                   ("Know that you don’t know", "That includes why past teams chose a pattern, product or process. They had reasons, and making your day harder was not one of them."),
                   ("Know when to reach out, and to whom", "Do not go it alone. This is a team of teams. Reach out early."),
                   ("Ask the people who know, not the internet", "Ask the vendor. Ask the person who has been there. If the answer comes with attitude, that is on them, not you.")]) +
          note("AI tools can give you information. They cannot give you judgment, and they do not know this environment.", "amber"),
          notes="Brad’s five principles from the planning notes. Rule 3 is the one to dwell on with a new cohort: earlier choices had "
                "reasons such as security rules, budgets, filing-season deadlines, or what the tools could do at the time."))
    A(std("How a bite works", G0, "The method", "How a bite works",
          '<div class="bite4">'
          '<div class="bcell"><span class="tag">Learn</span><p>One idea, from a Red Hat source.</p></div>'
          '<div class="bcell"><span class="tag">Do</span><p>One small hands-on action, in a lab or with read-only commands.</p></div>'
          '<div class="bcell prove"><span class="tag">Prove</span><p>Something you can show or explain to a teammate.</p></div>'
          '<div class="bcell"><span class="tag">Ask</span><p>Who to go to when this bite goes wrong on ECP.</p></div></div>' +
          cols(2,
               card("Instructor to answer", "Most bites carry a fifth card: a question only someone who knows this environment can answer. "
                    "The answer is typed in during the session and kept in the browser.", cls="plain", tag="The amber card"),
               card("Tick it when you can prove it", "The Bites view lists all 28 with a tick box each. A bite is done when you can prove it, "
                    "not when you have read it.", cls="plain", tag="The Bites view")) +
          note("Practice in labs and training environments only. Never put IRS data, hostnames or configuration into a public sandbox or an AI tool. "
               "ECP is disconnected from Red Hat hosted services, so some online steps will not match what you see at work."),
          lede="Every bite is the smallest useful proof of one idea: one idea, one action, one proof, one owner.",
          notes="Same method as the Tech Tuesday talk: start with a bite, one question, one proof, one owner, and build only when the "
                "evidence justifies the next layer."))
    phases = [("Get in the door", "Tue Dec 1", "1–8", "Accounts, portals and where answers live", "Agreed"),
              ("See it run", "Wed Dec 2", "9–14", "Building blocks and the ParksMap lab", "Proposed"),
              ("When it breaks", "Thu Dec 3", "15–19", "Troubleshooting, who owns what, support cases", "Proposed"),
              ("Make it stick", "Dec to mid-Jan", "20–24", "Self-paced homework with a weekly check-in", "Proposed"),
              ("Level up", "After mid-Jan", "25–28", "Administration: access, network, operators, observability", "Target")]
    ph = '<div class="phases">' + "".join(
        f'<div class="phase"><header><b>{a}</b><span>{b}</span></header><div class="pbody"><span class="big">{c}</span>'
        f'<p>{d}</p><span class="status">{chip(st, "s" if st == "Agreed" else "")}</span></div></div>'
        for a, b, c, d, st in phases) + "</div>"
    A(std("The path", G0, "The path", "Five stages, 28 bites",
          ph + note("Only the dates and the Dec 1 agenda are agreed. Dec 2 and 3 and the homework are proposals that change after the "
                    "Day 1 poll. A refresher session or two is likely after January 1.", "amber"),
          lede="Three live days, 10:00 to 2:00 Central, then self-paced work to a mid-January baseline.",
          notes="From the planning notes. Before Dec 1: IRS onboarding, access requests, Red Hat accounts and learning seats. Hands-on "
                "labs stay under 30 people unless more lab environments are approved."))
    polls = [("p1", "What have you run in production before, if anything?"),
             ("p2", "Containers: never used one, ran one, built an image, or ran Kubernetes?"),
             ("p3", "How do you learn best: read, watch, do, or pair with someone?"),
             ("p4", "Which AI tools do you use day to day, and for what?"),
             ("p5", "What is one thing you want to be able to do on ECP by mid-January?")]
    A(std("Who is in the room", G0, "Day 1 poll", "First, who is in the room",
          '<div class="icards">' + "".join(
              icard(f"poll-{k}", q, "The room", None, ref=f"Poll {i}", group=G0, label="Instructor records")
              for i, (k, q) in enumerate(polls, 1)) + "</div>",
          lede="Five questions. The answers decide what Day 2 and Day 3 look like.",
          notes="The call agreed a poll on background and learning style on Day 1, with later lessons built just in time from it. "
                "These five questions are a draft, not from the call: change them freely. Type the room’s answers into the cards."))

    # ---------------- day 1
    A(divider("Day 1", G1, "Stage 1 · Tuesday December 1 · agreed agenda", "Get in the door",
              "Accounts, portals and where answers live.", range(1, 9),
              notes="Agreed Dec 1 agenda: resources available, account creation, the poll, an overview of Red Hat platforms, the five principles."))
    A(std("What the subscription includes", G1, "Workforce enablement", "What the subscription already includes",
          cols(3,
               card("Portal self-service", None, ["Versioned docs and the Knowledgebase", "Learning paths and getting-started series",
                                                  "No-cost technical overview courses", "Interactive labs and sandboxes",
                                                  "Customer Portal Labs helper apps"], tag="Every IRS login, today"),
               card("Classes from the account team", None, ["Container foundations with Podman", "Secure supply chain and SBOMs",
                                                            "Patching and vulnerability scanning", "OpenShift fundamentals workshop",
                                                            "Event-Driven Ansible workshop and labs"], tag="Delivered and on offer"),
               card("Working sessions on live programs", None, ["Ansible Automation Platform 2.4 to 2.6", "OpenShift AI for RAAS",
                                                                "VMware exit to OpenShift Virtualization", "ECP platform health"],
                    tag="As of August 2026")) +
          stats([("68", "sessions through August 2026"), ("1,047", "IRS staff reached"), ("16,927", "attendee-hours of instruction")]) +
          icard("s-credit", "Is the training-credit form open for these sessions?", "Ron",
                "The one-pager says attendance flows to training-credit records (Form 12210) where applicable. Requests go through "
                "managers, the IRS training coordinator and the account solution architect.",
                ref="Enablement", group=G1),
          lede="Three lanes, already paid for. Certification-bearing training, the Red Hat Learning Subscription, is bought separately and connects to any of them.",
          notes="From the Workforce Enablement one-pager (Aug 1, 2026) and the Aug 26 newsletter. Roles, per the enablement RACI: Ron "
                "owns enablement priorities, Brad designs paths and delivers the IRS-specific sessions, three technical account managers "
                "run incidents and engineering escalation, and the learning subscription carries courses, labs and exams."))
    A(std("How a login gets its powers", G1, "Your Red Hat account", "How your login gets its powers",
          gfx(G.g_account()) +
          cols(2,
               card("“Valid credentials, but no direct support from Red Hat”", "Your login lacks the support-case permission. Ask an Org Admin to grant it.", cls="plain", tag="If you see"),
               card("Only two products offered when you open a case", "The account has no support subscription. You are probably signed in to a personal account.", cls="plain", tag="If you see")) +
          note("An Org Admin can grant: Manage Support Cases, View or Renew Subscription Information, and Manage Your Subscriptions. "
               "Downloads stopped needing their own permission on November 12, 2026.", "steel"),
          notes="Facts from Red Hat’s Common User Management Questions article, read November 2026. The portal guide adds: every team member "
                "has their own account, no shared accounts, and Org Admins are a small named group."))
    A(bite(1, G1, dict(q="Who are the IRS Organization Administrators, and how do the five of you get invited?", who="Brad, with Ron",
                       hint="Per Red Hat, only an Org Admin can invite users, and an existing login cannot be added to another account. "
                            "Red Hat added auto-registration in May 2026 for accounts with an identity provider connected; whether the IRS "
                            "account uses it is not known here."),
           notes="Changed from the Nov 18 outline, which told each person to create a login. A self-made login lands in a personal account "
                 "and cannot be moved, so confirm the invitation path with the Org Admins before Dec 1."))
    A(std("Five front doors", G1, "The Red Hat sites", "Five front doors, five jobs",
          gfx(G.g_doors()) +
          note("ECP does not report to Red Hat’s hosted services, so console pages that expect a connected cluster will not show ECP.", "amber"),
          notes="From the Red Hat Portal Guide for EPCNL. The guide also covers registry.redhat.io, where images are pulled from, and quay.io. "
                "The catalog’s health grade runs A to F and reflects how old and how severe the unapplied security fixes in an image are."))
    A(bite(2, G1, dict(q="Which of these sites can you reach from an IRS laptop today, and which need a request?", who="Kevin",
                       hint="Not known here. If a site is blocked, say how access is requested."),
           notes="Portal guide habit worth repeating: bookmark the documentation index for your version, the CVE pages and the catalog "
                 "page of any image you build on."))
    A(bite(3, G1, dict(q="Which OpenShift version is ECP running today, and when is the next update window?", who="ECP platform team, via Kevin",
                       hint="The May material says 4.21; one account summary says 4.20. Red Hat’s pages say: 4.21 uses Kubernetes 1.34, "
                            "4.22 became generally available on July 9, 2026, and extended update support applies to even-numbered 4.x releases only."),
           notes="Two corrections to the May material: it gave Kubernetes 1.32 for 4.21 and called 4.21 an extended-support release. "
                 "Red Hat’s release notes say Kubernetes 1.34, and the life cycle pages give extended update support to even-numbered releases."))
    A(bite(4, G1, dict(q="May AI assistants be used for work questions here, and what must never go into a prompt?", who="Kevin, with IRS policy",
                       hint="Ground rule in this deck: no IRS data, hostnames or configuration in any public sandbox or AI tool. The Customer "
                            "Portal has its own assistant, Ask Red Hat. Whether IRS policy allows it, or any other assistant, is not known here."),
           notes="Rule 5 in practice. From the support guide: search with the component, the procedure and the exact error, then filter by "
                 "product. Brad’s point from the call: AI is not judgment; judgment stays with the person."))
    A(bite(5, G1, dict(q="When a CVE makes the news, who here decides whether ECP is exposed, and how fast?", who="Kevin, with the platform and security teams",
                       hint="The portal guide suggests reviewing critical advisories within 24 hours and high ones within a week, and logging "
                            "each review. Those are the guide’s suggestions, not IRS policy."),
           notes="Portal guide workflow: find the CVE page, read the affected products, compare with the version you run, follow the linked "
                 "advisory to the fixed version, and record the date and the disposition."))
    A(std("One fix, three roads", G1, "From advisory to action", "One fix, three roads",
          gfx(G.g_patch()) +
          icard("s-patch", "When a base image gets a security fix, who rebuilds EPCNL’s images, and how soon?", "Kevin, with the EPCNL team",
                "Not known here. The catalog page of a base image shows its health grade and its newest tag. Who owns the other two "
                "roads at the IRS is also the instructor’s to confirm.",
                ref="Three roads", group=G1),
          lede="An advisory names the fixed version. How the fix arrives depends on what is being fixed.",
          notes="From the zero-day patch loop lab: an air-gapped walk-through with Satellite, Event-Driven Ansible and Ansible Automation "
                "Platform. The lab is a worked design, not a description of what runs in production today. Its point for this room: "
                "cluster nodes are updated by the cluster, RHEL machines get packages through Satellite, and a container is fixed by "
                "rebuilding its image. The same event can trigger all three."))
    A(std("Why ECP is disconnected", G1, "The boundary", "Why ECP is disconnected, and what that changes",
          gfx(G.g_boundary()) +
          icard("s-boundary", "Why is ECP disconnected, and who approves what crosses the boundary?", "Kevin, with the security officer",
                "Not known here: the specific IRS reasons, and which registry mirrors Red Hat images for ECP. General background only: "
                "CISA’s CI Fortify initiative of May 2026 asks critical infrastructure operators to plan for isolation and for recovery.",
                ref="The boundary", group=G1),
          lede="Images arrive through a mirror. Support data leaves only by an approved path.",
          notes="Rule 3 applied: the disconnection is a choice with reasons. A tutorial that pulls from a public registry fails here by "
                "design. From the portal guide: a disconnected cluster does not phone "
                "home, so the mirror has to be kept current and treated like production. Red Hat Lightspeed can mask hostnames and "
                "addresses on hosts that do connect; whether anything connects is a policy decision, not a technical one."))
    A(bite(6, G1, dict(q="Does each of you have a learning seat today, and what happens to a seat nobody uses?", who="Ron",
                       hint="Program rule, from the consumption-tracking guide: no login in 60 days gets a nudge, and a seat idle for 90 days "
                            "goes back to the wait list. Red Hat’s tiers today are Course, Standard and Premium. Whether five seats are free "
                            "for this cohort was still to be confirmed on Nov 18."),
           notes="Playbook exit criteria for onboarding: everyone seated and logged in, first lab inside 14 days, study time on calendars. "
                 "The free skills assessment is at skills.ole.redhat.com."))
    A(bite(7, G1, dict(q="Which terms trip people up most, and how do you explain them?", who="Brad",
                       hint="Collect the room’s terms on Day 2 and answer them against the four-layers picture. Likely candidates: pod versus "
                            "container, Service versus Route, project versus namespace."),
           notes="Tonight’s homework. Red Hat lists DO080 as a series of on-demand videos at no charge, based on OpenShift 4.12. "
                 "How long it takes is not stated on the course page, so no duration is promised here."))
    A(bite(8, G1, dict(q="Where do we practice: which lab cluster, which sign-in, and for how long is it ours?", who="Brad",
                       hint="The live labs run in a Red Hat training cluster. Hands-on attendance stays under 30 unless extra lab "
                            "environments are approved."),
           notes="Red Hat’s interactive labs need only a Red Hat account. Whether they open from an IRS laptop is on the prep list."))
    A(std("Day 1 proof", G1, "Day 1", "Day 1: can you prove it?",
          checks([(1, "I can sign in under the IRS account and reach Support Cases."),
                  (2, "I can name the right Red Hat site for a given question."),
                  (3, "I can say which version ECP runs and which support phase it is in."),
                  (4, "I found a Knowledgebase solution and judged whether it applies."),
                  (5, "I can read an advisory and say how to check exposure."),
                  (6, "I am signed in to my learning seat, with study time blocked."),
                  (7, "I have three terms from the overview to bring tomorrow."),
                  (8, "I finished one interactive lab using nothing from the IRS.")]) +
          note("**Tonight: bite 7.** Watch the technical overview and bring three terms you did not understand."),
          notes="Ticks here are the same ticks as in the Bites view; they are saved in the browser."))

    # ---------------- day 2
    A(divider("Day 2", G2, "Stage 2 · Wednesday December 2 · proposed", "See it run",
              "Building blocks, then a full deployment in the lab. Adjusts after the Day 1 poll.", range(9, 15),
              notes="Proposed in the planning notes: OpenShift building blocks, then the ParksMap lab to see a full deployment end to end."))
    A(std("Four layers", G2, "From a laptop to a platform", "Four layers, each adding one thing",
          gfx(G.g_layers()),
          notes="Start with the three terms from last night’s DO080 homework and place each one on this picture. From the November "
                "fundamentals reference and DO180 chapter 1."))
    A(bite(9, G2, dict(q="Which comparison fits this room: web server and load balancer, cloud services, or none at all?", who="Brad, from the Day 1 poll",
                       hint="The May round anchored on what that audience already ran: JBoss maps to a Deployment, Apache to a Route, F5 to a "
                            "Service. This group is earlier in career and more AI-oriented, so choose from the poll."),
           notes="The planning notes flag that the starting analogies may need to change for this cohort."))
    A(std("The request path", G2, "Building blocks", "How a request reaches your application",
          gfx(G.g_request()),
          notes="This is the sketch bite 9 asks for. From the Building Blocks deck and the Level-Up guide, section 2.1."))
    A(std("Nine objects", G2, "Building blocks", "Nine objects you will read every day",
          table(["Object", "What it is"],
                [["Pod", "The smallest thing that runs: one or more containers sharing one address"],
                 ["Deployment", "Declares the image and the number of copies, and keeps them that way"],
                 ["Service", "A stable name and address that spreads traffic across matching pods"],
                 ["Route", "Publishes a Service outside the cluster under a hostname"],
                 ["ConfigMap", "Settings that are not secret, handed to pods as files or variables"],
                 ["Secret", "Credentials and keys, handed over the same way with tighter access"],
                 ["Project", "A namespace with access rules and quotas: your team’s space"],
                 ["PersistentVolumeClaim", "A request for storage that survives pod restarts"],
                 ["ServiceAccount", "The identity a pod runs as when it calls the cluster"]], cls="roomy"),
          notes="From the November fundamentals reference, object glossary. `oc explain <object>` prints the fields of any of these."))
    A(bite(10, G2, dict(q="What is different about how EPCNL deploys, compared with what you just did?", who="Kevin, or an EPCNL teammate",
                        hint="From the May material: EPCNL builds its images outside the cluster and pushes them to Nexus, and ECP pulls from "
                             "Nexus. Everything after the pull is what the lab showed."),
           notes="The lab runs in the Red Hat training cluster. Each learner has their own project."))
    A(std("ParksMap, step by step", G2, "The lab", "ParksMap: what each step is teaching",
          table(["Lab step", "What you do", "What it shows"],
                [["Deploy the image", "Create the ParksMap application from a container image", "Deployment, ReplicaSet, Pod and Service appear from one action"],
                 ["Expose it", "Create a route and open it", "A hostname and TLS in front of the Service"],
                 ["Grant access", "Give the default service account the view role", "Pods have identities, and access is granted per project"],
                 ["Scale it", "Go from one copy to two, then delete one", "The Deployment replaces it; the Service address never changes"],
                 ["Add health checks", "Add readiness and liveness probes", "Running is not the same as ready"],
                 ["Add the backend", "Deploy the national parks service and its database", "Settings in ConfigMaps and Secrets; services find each other by name"]],
                cls="roomy", widths=["19%", "38%", "43%"]) +
          note("The “Forbidden” message in the map is part of the lab, not a fault. Bite 13 fixes it.", "amber"),
          notes="From the ParksMap workshop deck and the lab pages. The pipelines module is optional: in May, learners hit a CouldntGetTask "
                "error from ClusterTask references that newer OpenShift Pipelines releases no longer ship, and Git clone failures from TLS "
                "trust and a missing auth secret. Run it once on the current lab build before using it."))
    A(bite(11, G2, dict(q="On ECP, what may a new team member run on day one, and in which projects?", who="Kevin",
                        hint="Not known here. A common shape: read access to the team’s projects first, changes through the team’s change process."),
           notes="Level-Up guide: get, describe and logs are the diagnostic loop. Always know which project you are in."))
    A(std("Look first", G2, "Read before you write", "Look first: the read-only set",
          cols(2,
               term("safe to run: these only read", [("oc whoami", "who the cluster thinks you are"),
                                                     ("oc project", "which project you are in"),
                                                     ("oc get pods -o wide", "pods, with state and node"),
                                                     ("oc describe pod <name>", "events and reasons for one pod"),
                                                     ("oc logs <name> --previous", "the crashed container’s output"),
                                                     ("oc get events --sort-by=.lastTimestamp", "what happened, in order"),
                                                     ("oc explain deployment", "which fields an object has")]),
               card("These change state", "In the lab, go ahead. On ECP, rule 1 applies: stop and ask.",
                    ["`oc apply`, `oc edit`, `oc delete`", "`oc scale`, `oc rollout restart`", "`oc set image`, `oc set env`",
                     "`oc rsh`: a shell inside a running pod"], cls="dark", tag="Stop and ask"),
               style="grid-template-columns:1.75fr 1fr") +
          note("**Know which project you are in before you run anything.** `oc project` first, every time. What a new team member "
               "may run on ECP is the instructor card on bite 11."),
          notes="From the Level-Up guide, section 1.1 and appendix A.8, and DO180 chapters 2 and 3."))
    A(bite(12, G2, dict(q="On ECP, who may scale or restart a production workload, and through which change process?", who="Kevin",
                        hint="Not known here."),
           notes="From the May lab sessions: scaling a Deployment updates the list of pod addresses behind the Service while the Service "
                 "address stays the same. `oc describe service parksmap` shows the addresses behind it."))
    A(std("What happened to the pod", G2, "Self-healing", "What happened when you deleted the pod",
          gfx(G.g_heal()) +
          cols(2,
               card("The Deployment noticed", "It declared two copies and found one. Starting a replacement is its whole job.", cls="plain"),
               card("The Service never moved", "Its address stayed the same, and it sent traffic only to the pod that was ready.", cls="plain")),
          notes="This is why the first rule of troubleshooting is to read: the platform is already acting, and a hasty change competes with it."))
    A(bite(13, G2, dict(q="How is access to an EPCNL project granted, and who approves it?", who="Kevin, with the platform team",
                        hint="From the Level-Up guide: view reads without seeing secrets, edit changes most resources, admin also manages "
                             "access inside the project, and cluster-admin is for emergencies only. Check any grant with `oc auth can-i`."),
           notes="The lab’s Forbidden message appears because the application asks the cluster about other services and its service "
                 "account has no permission to read them. Granting view to that one account in that one project is least privilege in practice."))
    A(bite(14, G2, dict(q="If you see a degraded cluster operator on ECP, who do you tell, and how?", who="ECP platform team, via Kevin",
                        hint="Name the channel or queue. In the lab this command needs a cluster-reader role; if learners lack it, run it "
                             "on the projector."),
           notes="DO180 section 2.5: operators automate the tasks that keep a cluster healthy; cluster operators are installed by default "
                 "and managed by the Cluster Version Operator."))
    A(std("The platform’s own playbook", G2, "Operators", "The platform runs its own playbook",
          gfx(G.g_loop(), fill=False) +
          table(["Operator", "What it looks after", "Why an administrator cares"],
                [["Cluster Version Operator", "The versions of every platform component", "An update is one coordinated, ordered operation"],
                 ["Machine Config Operator", "Operating-system settings on every node", "Node settings are declared once and rolled out with drains and reboots handled"],
                 ["etcd Operator", "The database that holds all cluster state", "Membership and health are managed, and trouble raises alerts early"],
                 ["Ingress Operator", "The routers behind every Route", "Application hostnames and certificates are handled in one place"],
                 ["Monitoring Operator", "The built-in metrics and alerting stack", "Alerts and dashboards exist from the first day"],
                 ["Operator Lifecycle Manager", "Add-on operators from the catalog", "Installing and updating add-ons follows one pattern"]],
                cls="wrap1", widths=["23%", "32%", "45%"]),
          notes="From the operators section of the November fundamentals reference. Left out on purpose: its entry for a Certificate Signing "
                "Operator, which is not a cluster operator name; its claim that the etcd operator schedules backups automatically; and its "
                "side-by-side claims about other Kubernetes services, which were not re-verified. All of these operators are platform-team "
                "territory on ECP: a tenant reads their status and does not change them."))
    A(std("ParksMap and EPCNL", G2, "Back to the job", "ParksMap is your job with one difference",
          gfx(G.g_nexus()) +
          note("One image moves from dev to test to production. The image stays the same; the ConfigMap and Secret change per environment.", "steel"),
          notes="From the Nexus-to-ECP deployment procedure deck (May 2026): everything from the image pull onward is identical to the "
                "workshop. Bite 24 has each learner shadow one real deployment."))
    A(std("Day 2 proof", G2, "Day 2", "Day 2: can you prove it?",
          checks([(9, "I can sketch a request from browser to pod and name each object."),
                  (10, "My ParksMap route opens, and I can say which object did what."),
                  (11, "I can say what is wrong with a broken pod without changing it."),
                  (12, "I can explain why deleting a pod did not break the application."),
                  (13, "I can say what the view role allows and why it was enough."),
                  (14, "I can read cluster operator status and say who to tell.")]) +
          note("**Tomorrow** we break things on purpose. Reread the nine objects tonight."),
          notes="Check the poll answers again here: if the room moved faster or slower than planned, Day 3 changes."))

    # ---------------- day 3
    A(divider("Day 3", G3, "Stage 3 · Thursday December 3 · proposed", "When it breaks",
              "Troubleshooting, who owns what, and how to ask for help.", range(15, 20),
              notes="Proposed in the planning notes: day-two operations and troubleshooting, who owns what on ECP, how to open a support "
                    "case, homework assigned. The group decides today whether more sessions are needed."))
    A(std("How we practice", G3, "The method for today", "How we practice: show, fail, recover, verify",
          cols(5,
               card("Ask the room", "Guess first. A wrong guess teaches more than a right slide.", tag="1"),
               card("Run it", "Project the terminal. Read the output aloud.", tag="2"),
               card("Break it on purpose", "The error message is the lesson.", cls="accent", tag="3"),
               card("Diagnose and fix", "Read the evidence, then change one thing.", tag="4"),
               card("Verify", "Say what you confirmed, not just that you confirmed.", tag="5")) +
          note("Always describe before you act.") +
          cols(3,
               card(None, None, ["A wrong server address", "Access granted at cluster scope", "A bad image tag", "A setting changed without a restart"], cls="plain", tag="Mistakes we make on purpose"),
               card(None, None, ["A route left on plain HTTP", "The wrong storage class on a claim", "An image that insists on a fixed user ID", "A deny-all policy that locks out the router"], cls="plain", tag="More"),
               card(None, None, ["A liveness probe that is too eager", "An operator install waiting for approval", "A monitor pointing at the wrong port name", "A pipeline account missing access"], cls="plain", tag="And more")),
          notes="The rhythm and the mistakes come from the May instructor guide, which scripts each one: ask, demo, intentional mistake, "
                "diagnose and fix, verify. Pick the ones that match the poll."))
    A(bite(15, G3, dict(q="What has actually broken on this platform, and how was the cause found?", who="Brad and Kevin",
                        hint="Tell one real story. Candidates from the account record: a web console slowdown traced to a scanning agent "
                             "competing for resources, and an ImagePullBackOff traced to a registry that had stopped syncing. Use only what "
                             "the room is cleared to hear."),
           notes="Prep: break three pods, one with a bad image tag, one with a bad setting, one with a memory limit set too low. "
                 "Level-Up appendix A walks each status in the same order: read the status, describe, read the logs."))
    T, S, P, E = chip("Tenant", "t"), chip("Shared", "s"), chip("Platform", "p"), chip("Tenant, then EDB", "e")
    A(std("Status, evidence, owner", G3, "Troubleshooting", "Status word, where to look, who owns it",
          table(["What you see", "Where the evidence is", "Owner"],
                [["CrashLoopBackOff, application error in the log", "`oc logs <name> --previous`", T],
                 ["ImagePullBackOff, wrong image name or tag", "Events in `oc describe pod`", T],
                 ["ImagePullBackOff, sign-in to the registry failed", "Events in `oc describe pod`", S],
                 ["Pending: storage not bound, quota exceeded, or nodes full", "Events on the pod and on the claim", S],
                 ["OOMKilled again and again", "Last state in the pod description. Look for a leak first.", S],
                 ["Many projects failing, or a node not ready", "Not yours to dig into. Report what you see.", P],
                 ["Database refuses connections", "The application log, then the database team", E]],
                cls="wrap1 roomy", widths=["42%", "40%", "18%"]) +
          note("**Shared** means: you diagnose, the platform team provides, and you stay engaged until it is fixed.", "steel"),
          notes="Condensed from the 14-row symptom-to-owner sheet in the delineation-of-duties deck and from Level-Up appendix A. "
                "OOMKilled shows as exit code 137."))
    A(bite(16, G3, dict(q="Who are the real people or queues behind each zone?", who="Kevin",
                        hint="Fill in names or queues for the tenant team, the ECP platform team and the EDB team, and who covers after hours."),
           notes="From the delineation-of-duties deck: if you are not sure who owns it, start with your own team. Triage is fast; the "
                 "wrong page is costly."))
    A(std("Three zones", G3, "Who owns what", "Three zones on one platform",
          cols(3,
               card("Yours, end to end", None, ["Application code and images", "Manifests and their settings", "Routes for your applications",
                                                "Access inside your projects", "Probes, logs, application incidents"], cls="plain", tag="Tenant · EPCNL"),
               card("A conversation", None, ["Storage capacity", "Memory and CPU quota", "Node availability", "Sign-in to the registry"],
                    cls="steel", tag="Shared"),
               card("Theirs: you are a customer, not a responder", None, ["Cluster operators and updates", "Node configuration",
                                                                         "etcd and the API server", "Cluster-wide access rules",
                                                                         "Default storage classes and security constraints",
                                                                         "Router configuration"], cls="dark", tag="Platform · ECP team")) +
          note("**Application is yours. Platform is theirs. The middle is a conversation, not a coin flip.** Databases and commercial products go to the EDB team."),
          notes="From the delineation-of-duties deck (May 2026), which was scoped to the actual escalation paths rather than ideal ones: "
                "the tenant handles pod-level problems in its own services and stays engaged when a platform resource is the cause."))
    A(std("Two questions", G3, "Triage", "Two questions route almost any pod problem",
          gfx(G.g_triage()) +
          note("Not sure? Start with your own team. Triage is fast; the wrong page is costly.", "amber"),
          notes="The triage flow from the delineation-of-duties deck."))
    A(bite(17, G3, dict(q="Where do tickets for the platform team go, and what does a good one look like here?", who="Kevin",
                        hint="Show one real ticket that worked, with names removed."),
           notes="The five fields come from the handoff template in the delineation-of-duties deck."))
    A(bite(18, G3, dict(q="Who on this team may open a Red Hat case, and at which severity without asking first?", who="Kevin, with Brad",
                        hint="Also say which support level covers ECP: the May portal guide describes the IRS subscription as Premium, "
                             "which is worth confirming. The account’s three technical account managers coordinate incidents and escalation "
                             "into Red Hat engineering."),
           notes="Support guide steps: category, summary, product and version, suggested solutions, cluster ID, what you see and expected, "
                 "diagnostic files, submit. Portal guide habits: one issue per case, be specific in the summary, reply in the case rather "
                 "than by email."))
    A(std("Severity", G3, "Support cases", "Severity describes business impact",
          table(["Severity", "Red Hat’s definition, in short", "First response, Standard", "First response, Premium"],
                [["1 · Urgent", "Actively causing serious interruption to business-critical operations", "1 business hour", "1 hour"],
                 ["2 · High", "Degraded but available, and actively affecting a business-critical system", "4 business hours", "2 hours"],
                 ["3 · Medium", "Working, with a degradation being watched or a root cause being sought", "1 business day", "4 business hours"],
                 ["4 · Low", "A question that is not urgent", "2 business days", "8 business hours"]],
                cls="roomy", widths=["13%", "47%", "20%", "20%"]) +
          cols(3,
               card("Around the clock is for 1 and 2", "Premium covers severity 1 and 2 at any hour. For severity 2 you have to ask for it.", cls="plain"),
               card("Call after you click", "For severity 1 or 2, Red Hat recommends following the online case with a phone call.", cls="plain"),
               card("It can change", "You or Red Hat can raise or lower the severity as the impact changes. Use severity 1 honestly.", cls="plain")),
          notes="From Red Hat’s Production Support Terms of Service and Severity Level Definitions, read November 2026. The May portal "
                "guide used older wording for the definitions. Which support level covers ECP is an instructor card on bite 18."))
    A(std("What goes into a case", G3, "Support cases", "What goes into a case, and who gathers it",
          gfx(G.g_case()) +
          note("Diagnostics contain hostnames and addresses. Follow IRS data-handling rules before anything leaves the building. "
               "Files go through the Customer Portal or Red Hat’s secure file transfer, never by email.", "amber"),
          notes="Facts from Red Hat, read November 2026: the portal takes attachments up to 250 GB each; the older redhat-support-tool "
                "tops out at 1 GB and is no longer shipped from RHEL 9, so the upload command in the May portal guide is out of date. "
                "must-gather needs the cluster-admin role, and a disconnected cluster first imports the must-gather image from its mirror. "
                "A tool called must-gather-clean can mask addresses, but Red Hat does not support it commercially; whether the IRS uses "
                "it is a question for the platform and security teams."))
    A(bite(19, G3, dict(q="Where do runbooks live, and who keeps them current?", who="Kevin", hint="Not known here."),
           notes="Portal guide habit: note the Red Hat solution number of every resolved case in the runbook."))
    A(std("Day 3 proof", G3, "Day 3", "Day 3: can you prove it?",
          checks([(15, "I can name the cause of a broken pod and show the line that proves it."),
                  (16, "I can name the owner for a full disk, a crashing pod and a slow database."),
                  (17, "My handoff ticket needs no follow-up question."),
                  (18, "I can write a five-line case summary and pick a severity honestly."),
                  (19, "My fix is written down where the next person will find it.")]) +
          icard("s-next", "Do we need more sessions, and when is the January refresher?", "Brad and Kevin, decided today",
                "The planning call left this to be decided on Dec 3. A refresher session or two after January 1 was thought likely.",
                ref="Day 3 close", group=G3),
          notes="Assign the homework bites before closing, and set the weekly check-in."))

    # ---------------- homework
    A(divider("Homework", G4, "Stage 4 · December to mid-January · self-paced", "Make it stick",
              "Five bites at your own pace, with a weekly check-in.", range(20, 25),
              notes="Proposed in the planning notes: the learning subscription’s OpenShift administration path, the Podman Desktop lab, "
                    "and a weekly check-in on homework. The new hires have no other duties yet, so they can take this at full pace."))
    A(bite_pair("Bites 20 and 21", G4, "Homework · self-paced", [20, 21],
                notes="The Podman Desktop lab is the inverse of ParksMap: ParksMap showed the top of the stack first, this lab peels it "
                      "back from the bottom. Storage examples in the May material use Ceph and AWS classes; see the instructor card on storage."))
    A(bite_pair("Bites 22 and 23", G4, "Homework · self-paced", [22, 23],
                notes="Level-Up guide: startup, readiness and liveness probes do different jobs; `oc rollout undo` is the fastest way "
                      "back to a known-good revision."))
    A(bite_pair("Bite 24 and the check-in", G4, "Homework · self-paced", [24],
                extra='<div class="icards">' +
                      icard("h-checkin", "When is the weekly check-in, and who runs it?", "Brad and Kevin",
                            "Bring what you proved, what blocked you, and one question. Order of work from the playbook: course, then lab, then an applied task.",
                            ref="Homework", group=G4) +
                      icard("h-storage", "Which storage classes do ECP projects use?", "ECP platform team",
                            "The May material uses Ceph and AWS examples. The Pure Storage classes and Portworx used at the IRS are not in the material yet.",
                            ref="Homework", group=G4) +
                      icard("h-shadow", "Who will each new hire shadow for bite 24?", "Kevin", None, ref="Homework", group=G4) +
                      icard("h-change", "What is the change process for an EPCNL deployment?", "Kevin", None, ref="Homework", group=G4) +
                      "</div>",
                notes="Bite 24 is the bridge to the real job: watch, do not drive."))

    # ---------------- level up
    A(divider("Level up", G5, "Stage 5 · after mid-January", "Level up",
              "From running applications to administering the platform.", range(25, 29),
              notes="Begins when the basics are done. Chapter numbers are from the 4.18 editions of DO280 and DO380 in the project library."))
    A(bite_pair("Bites 25 and 26", G5, "Administration", [25, 26],
                notes="Level-Up guide 2.4: a default-deny policy that forgets the router makes every route return 503."))
    A(bite_pair("Bites 27 and 28", G5, "Administration", [27, 28],
                notes="Level-Up guide 3.2 to 3.4: production installs of operators wait for manual approval; a backup that has never been "
                      "restored is not yet a backup."))
    A(std("The course path", G5, "Learning subscription", "The course path behind the bites",
          gfx(G.g_path()) +
          note("Courses move with the product: DO180 is on OpenShift 4.22 today. Chapter numbers in this deck come from the 4.18 editions.", "steel") +
          icard("l-exam", "Which of you is headed for the administration exam, and by when?", "Ron and Kevin",
                "From the learning-path guide: assign from duties before job titles, one primary path per learner, and set the target "
                "from what the role needs rather than personal ambition.",
                ref="Course path", group=G5),
          notes="From learning-paths-by-role in the enablement repository, track C: DO180, then DO280, then the EX280 exam, then "
                "DO380, DO370 or DO316 by duty. Check current course codes in the catalog before publishing a cohort plan."))
    A(std("Seven topics", G5, "What EPCNL asked for", "The seven topics EPCNL asked for, and where each lives",
          table(["Topic, in the order requested", "Where it is covered"],
                [["1 · Linux and networking basics", "RH124 in the learning subscription; bite 9 for how a request travels"],
                 ["2 · PostgreSQL on its own", "Not Red Hat courseware. Covered with the EDB team"],
                 ["3 · Kubernetes core", "Bites 9 to 13 and 20 to 23; DO180"],
                 ["4 · OpenShift administration", "Bites 14 and 25 to 28; DO280"],
                 ["5 · Certificates and secrets", "Bites 21 and 26; DO280 chapter 4"],
                 ["6 · Microservices", "Bite 24 for the EPCNL flow; DO378 in the learning subscription"],
                 ["7 · PostgreSQL operators", "Operator ideas in bites 14 and 27; the Postgres operator demo in the three-day Level-Up"]],
                cls="wrap1 roomy", widths=["36%", "64%"]),
          notes="From the EPCNL and NOTCON technical knowledge requirements list in the project library (added May 2026). The order is "
                "theirs. RH124 and DO378 are the course codes the learning-path guide gives for Linux basics and microservices."))

    # ---------------- wrap-up
    A(std("The rest of the library", G6, "Where to go next", "The rest of the library",
          cols(3,
               card("OpenShift on ECP", None, ["Three-day Level-Up: reference guide, 33 slides, instructor guide", "Building Blocks and ParksMap decks",
                                               "Podman Desktop lab", "Nexus-to-ECP deployment procedure", "Delineation of duties"], tag="Platform"),
               card("Portals and program", None, ["Red Hat Portal Guide for EPCNL", "Workforce enablement one-pager", "Enablement onboarding playbook",
                                                  "Learning paths by role"], tag="Getting help"),
               card("Automation", None, ["Ansible introduction, Event-Driven Ansible and controller labs",
                                         "Zero-day patch loop: an air-gapped lab with Satellite, Event-Driven Ansible and Ansible Automation Platform"], tag="Ansible"),
               card("Containers and supply chain", None, ["Container foundations with Podman", "Secure supply chain and SBOMs",
                                                          "Patching and vulnerability scanning"], tag="Delivered sessions"),
               card("Data and AI", None, ["Intelligent Tax Administration: deck and eight hands-on labs", "Kafka guide with curated labs",
                                          "Postgres on OpenShift curriculum"], tag="Further tracks"),
               card("Ask for any of these", "Through your manager, the IRS training coordinator, or the account team.", cls="accent", tag="How")),
          notes="Titles from the enablement repository’s collection index, the workforce enablement one-pager and the project history. "
                "This deck replaces none of them; it is the front door."))
    A(std("Who to ask", G6, "Rule 4", "Who to ask, in order",
          ladder([("Your own team", "The EPCNL colleague you are shadowing. Start here for anything in your own application or project."),
                  ("ECP platform team", "Storage capacity, memory quota, node availability, cluster operators. Stay engaged while they work it."),
                  ("EDB team", "Databases and commercial product deployments."),
                  ("Red Hat", "A support case through the Customer Portal. The account team for enablement and architecture questions.")]) +
          note("Reach out early. An hour stuck alone on a production problem is an hour too long."),
          notes="From the Nov 18 outline and the planning notes. If an answer comes with attitude, that is on them: ask again, or ask someone else."))
    A(std("Vendor resources", G6, "Rule 5", "Vendor resources, not forums",
          links([("Red Hat Customer Portal", "https://access.redhat.com/", "access.redhat.com", "Knowledgebase, advisories, support cases"),
                 ("Get started with Red Hat", "https://access.redhat.com/start", "access.redhat.com/start", "Red Hat’s own first-week paths for a new login"),
                 ("OpenShift 4.21: Getting support", "https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html/support/getting-support",
                  "docs.redhat.com · OpenShift 4.21 · Support", "Searching the Knowledgebase and submitting a case"),
                 ("OpenShift 4.21 release notes", "https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html/release_notes/",
                  "docs.redhat.com · OpenShift 4.21 · Release notes", "What changed in this version"),
                 ("Technical overview, DO080", "https://www.redhat.com/en/services/training/do080-deploying-containerized-applications-technical-overview",
                  "redhat.com · training · DO080", "No-cost video series. Bite 7"),
                 ("Interactive labs for OpenShift", "https://www.redhat.com/en/interactive-labs/openshift", "redhat.com/en/interactive-labs/openshift",
                  "Browser labs, no cost with a Red Hat account. Bite 8"),
                 ("Red Hat Learning Subscription", "https://www.redhat.com/en/services/training/learning-subscription",
                  "redhat.com · training · learning-subscription", "Sign-in for your learning seat. Bite 6"),
                 ("Support terms and severity", "https://access.redhat.com/support/offerings/production/sla",
                  "access.redhat.com/support/offerings/production/sla", "Response times by severity and support level")]),
          lede="These come from Red Hat. Use them to learn, and check with the platform team before applying anything to ECP.",
          notes="Every address here was checked in November 2026. The Nov 18 outline’s two documentation links pointed at a path that "
                "does not match Red Hat’s current documentation addresses; they are replaced here."))
    A(statement("Close", G6, "One more time", "Take one bite. Prove it.\nThen take the next.",
                "Questions and session requests: bscalio@redhat.com · Red Hat account team for the IRS", "night",
                notes="Close on the method, not the content. The Bites view is the take-away; the Instructor view holds everything the room answered."))
    return s
