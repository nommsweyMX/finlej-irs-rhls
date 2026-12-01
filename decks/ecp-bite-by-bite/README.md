# ECP, one bite at a time

The combined new-hire deck for the OpenShift and ECP sessions of December 1 to 3, 2026 (10:00 to 2:00 Central),
written for the five new EPCNL hires. It pulls the earlier IRS enablement material into one deck that follows the
bite-by-bite method: every bite has one idea to learn, one thing to do, one proof, and one person to ask.

**Open it:** [`artifacts/ECP_Bite_by_Bite_Training_Deck.html`](../../artifacts/ECP_Bite_by_Bite_Training_Deck.html)
in any browser. It is one file with no server and no install. Fonts load from Google Fonts when there is a
network and fall back to system fonts when there is not.

66 slides · 28 bites in five stages · 28 labs, one per bite · 35 cards for the instructor to answer · 14 diagrams.

## Two forms of the same deck

| Form | Where | Use it for |
|---|---|---|
| **HTML deck** | `artifacts/ECP_Bite_by_Bite_Training_Deck.html`, also published as the page "ECP, One Bite at a Time" | Presenting from one file, the Bites, Labs and Instructor views, answers typed during class, reading on a phone |
| **Slides deck** | "ECP Bite by Bite — Training Deck (Dec 1–3, 2026)" in Claude | Editing slide by slide, and export to PowerPoint or PDF |

Both are generated from `src/content.py` and `src/labs.py`, so the words, the order, the instructor cards and the
labs are the same. Change the text there and rebuild both.

## Four views

| View | What it is |
|---|---|
| **Deck** | The slides. `←` `→` move, `S` switches Show and Tell, `N` shows speaker notes, `G` enlarges the diagram, `F` presents full screen. **Tell** shows sources and the "what we know" line on each instructor card; **Show** hides them for the room. |
| **Bites** | All 28 bites on one page with a tick box each. The same ticks appear on the three "can you prove it?" slides. Each bite links to its lab. |
| **Labs** | One lab per bite: a terminal that reveals its steps, then a card with the answer, why it matters and what Red Hat does differently. `L` on a bite slide, or its **Lab** button, opens that bite's lab. |
| **Instructor** | Every instructor card in one list, a prep checklist for before December 1, and buttons to copy the answers out as text. |

At 900 pixels and under (a phone, or a narrow side panel) the slides stack into one column instead of shrinking.
Printing gives one slide per page.

## Cards for the instructor to answer

Each amber card is a question that only someone who knows this environment can answer: which version ECP runs
today, who the Org Admins are, where tickets go. A card sits on its slide and in the Instructor view, and the two
share one answer field.

- Answers, ticks and the prep checklist are kept in the browser that typed them (`localStorage`). They are not
  sent anywhere, and nobody else who opens the file sees them. Use **Copy all answers** or **Show as text** to
  take them out.
- To ship a deck with answers already filled in, put them in `ANSWERS` in `src/content.py` and rebuild.
  `python3 src/build_deck.py --cards` lists the card ids.
- Keep hostnames, addresses and anything sensitive out of the fields.

## A lab for every bite

Each bite has a worked example of its Do and its Ask, in the Labs view of the HTML deck and as one still slide after
the bite in the Slides deck. The pattern follows the labs of the Intelligent Tax Administration deck.

- **In the HTML deck** a lab is a terminal. **Show** fills in the next command so it can be typed, **Run** runs the
  step, **Run all** runs the rest, **Reset** starts over, **Copy commands** copies them. A typed command has to match
  the step: the terminal runs only the lab's own steps. Steps that happen in a browser (the Customer Portal, the
  documentation, the web console) are shown as actions with what you should see. The line that carries the answer
  is highlighted, and each step has one line saying how to read it. After the last step a card gives the answer,
  why it matters, and what Red Hat does differently. **Show every step and answer** opens all 28 at once.
- **The commands are real. The output is representative.** It shows a lab cluster on OpenShift 4.21 with made-up
  names, addresses, ids, ages and version numbers (`RHSA-2026:NNNNN` is a placeholder, not an advisory). Nothing
  was run on a cluster, and nothing came from ECP or any IRS system. The Labs page and every lab slide say so.
- **"What Red Hat does differently" says so when the answer is "nothing".** Where a lab uses plain Kubernetes
  (reading pods, scaling, roles, rolling back), the card says that and names the Red Hat part next to it. The
  comparisons are with plain Kubernetes only; other vendors' services are not compared.
- Each lab names who can run it. Labs 3, 5, 14 and 27 need a login that can read cluster settings, and labs 18, 25
  and 28 need cluster admin in a lab: on a projector the instructor runs those.

What the output was checked against, and what it was not:

| Checked against a source | Labs |
|---|---|
| `oc` 4.21 source (openshift/oc `release-4.21`): the messages of `new-project`, `new-app`, `policy add-role-to-user`, `set volumes`, `set probe`, `adm upgrade`, `adm must-gather`, `adm policy who-can`, `version` | 3, 5, 8, 10, 13, 18, 21, 22, 25 |
| `kubectl` 1.34 source: the `deleted from … namespace` message, `describe service` reading EndpointSlices, the Kustomize version | 3, 12 |
| Kubernetes 1.34 and openshift/api 4.21 type definitions: the text `oc explain` prints, and the `url` field of ClusterVersion | 5, 7, 9 |
| Operator Lifecycle Manager 4.21 definitions: the columns of subscriptions, cluster service versions and install plans | 27 |
| DO180, DO280 and DO380 student guides, 4.18 editions: `lab start` and login, the cluster operator and cluster version tables, the layout of `oc adm upgrade`, `oc set probe`, `oc set volumes`, the network policy messages, `velero get backup` | 3, 5, 6, 14, 21, 22, 26, 28 |
| ParksMap workshop pages (openshift-labs/starter-guides): the image, the route command and table, the scaling and self-healing samples, the `/ws/healthz/` path | 10, 11, 12, 13, 22 |

Written from knowledge of the tools and not checked against a source: the Customer Portal and documentation click
paths and field names (labs 1, 2, 4, 5, 6, 18), the interactive lab page (lab 8), the wording of events, logs and
errors (labs 4, 11, 13, 15, 16, 17, 22, 24, 26), the rollout and annotate messages (labs 19, 23, 24), Podman's
output (lab 20), the sample operator and its versions (lab 27), and the console's alert list (lab 28).
Treat those as illustrations and expect small differences on a real system.

## The Slides deck

101 slides, built by `src/build_slides.py` as the files a Slides deck keeps: an index, one shared stylesheet and one
file per slide. A slide there is a fixed 1920 × 1080 page with no script and text at 24px or larger, so some things
differ from the HTML deck:

- An instructor card is a box to type into in the Slides editor. What is typed there is saved in the deck and seen
  by everyone who opens it.
- "What we know" and the source line of each bite are in the speaker notes, not on the slide.
- An instructor card that does not fit beside its content has the next slide to itself (five of them). The poll and
  the homework questions are tables to fill in.
- The operators slide is two slides: the loop, then the table.
- The prep checklist is a last slide that is hidden when presenting.
- The 13 diagrams are drawn from boxes, connector lines and real text, so each part can be edited.
- Each lab is one still slide after its bite (28 of them; a slide that carries two bites is followed by both labs).
  It shows every command, as many of the answer lines as fit, and the three boxes: the answer, why it matters, what
  Red Hat does differently. How to read each step is in the speaker notes. The full output is in the HTML deck.

There are no Bites, Labs or Instructor views, no Show and Tell switch and no tick boxes that remember: those need
script.

To refresh it after a change to `content.py` or `labs.py`, run `python3 decks/ecp-bite-by-bite/src/build_slides.py`
and send the changed files under `decks/ecp-bite-by-bite/build/slides/project/` to the deck. Send only what changed:
answers typed into a slide live in that slide's file, and sending the file again would replace them. With
`--index FILE` the build keeps the deck's own index (save it from the deck first) and only adds slides that are new.
The `build/` folder is not committed.

## What is agreed and what is a proposal

Only the dates and the December 1 agenda were agreed on the November 18 planning call. December 2 and 3, the
homework and the level-up stage are proposals built from the existing material, to be adjusted after the Day 1
poll. The deck says so on the path slide and on each divider.

## Rebuild

```
python3 decks/ecp-bite-by-bite/src/build_deck.py
```

Python 3 standard library only. The output is written to `artifacts/ECP_Bite_by_Bite_Training_Deck.html`.

| File | Holds |
|---|---|
| `src/content.py` | All text: the 28 bites, the slides around them, instructor cards, speaker notes, prep checklist |
| `src/labs.py` | The 28 labs: steps, representative output, the answer, why it matters, the Red Hat difference |
| `src/graphics.py` | The diagrams, drawn as inline SVG that follows the light and dark palettes |
| `src/parts.py` | Markup helpers for cards, tables, bite slides and instructor cards |
| `src/deck.css`, `src/deck.js` | Look and behaviour. The colour tokens live in `build_deck.py` |
| `src/build_deck.py` | Assembles the page |
| `src/build_slides.py` | Builds the Slides deck files from the same `content.py` |
| `src/slides_parts.py`, `src/slides_graphics.py`, `src/slides.css` | The Slides forms of the markup helpers, the diagrams and the stylesheet |
| `tools/check.cjs` | Optional render check (Node, Playwright, Chrome): flags content that leaves a slide or a diagram box |
| `tools/slides_check.cjs` | The same check for the Slides preview page written by `build_slides.py --preview` |
| `tools/labs_check.cjs` | Runs every lab in a headless browser at desktop and phone width: steps, typed commands, links to and from the bites |

## Where the content came from

| Source | Used for |
|---|---|
| ECP Bite by Bite outline (Nov 18, 2026) | The method, its 16 bites (kept and extended to 28), the ground rule, the escalation ladder |
| New-hire planning call notes (Nov 18, 2026) | Dates, agreed agenda, the five rules, program context, who is on the platform, open questions |
| OpenShift Level-Up reference guide and slides, 4.21 edition (May 2026) | The picture of the workload, read-only commands, roles, probes, operators, troubleshooting appendix, bites 11 to 15 and 21 to 28 |
| Level-Up instructor guide (May 2026) | The show, fail, recover, verify rhythm and the twelve mistakes made on purpose |
| Red Hat Portal Guide for EPCNL (May 2026) | The five sites, account roles, advisories, case-handling habits, disconnected-mirror practice |
| Building Blocks, ParksMap workshop, Podman Desktop lab, Nexus-to-ECP procedure (May 2026) | Day 2 and the homework bites |
| Delineation of duties deck (May 2026) | Three zones, the two triage questions, the symptom table, the handoff ticket |
| OCP fundamentals reference (Nov 2026) | Four layers, the nine objects, the operator table |
| Workforce Enablement one-pager (Aug 2026) | The three lanes of what the subscription includes, the session counts |
| Zero-day patch loop air-gapped lab | The "one fix, three roads" slide, and the library entry |
| Intelligent Tax Administration deck | The design and the single-file export format; listed in the library |
| Enablement playbook, learning paths, consumption tracking, RACI (this repository) | Seat rules, study-time targets, the course path, who owns what in enablement |
| `topics.docx` in the project library | The seven topics EPCNL asked for, in their order |
| DO180, DO280, DO380 student guides, 4.18 editions | Chapter references on the bites |
| Red Hat pages read in November 2026 | Version facts, account and permission rules, support severities, course pages |

## Corrections to earlier material

These differ from what earlier IRS material said. Each was checked against a Red Hat page in November 2026.

| Earlier material | This deck | Checked against |
|---|---|---|
| Level-Up: OpenShift 4.21 is built on Kubernetes 1.32 | Kubernetes 1.34 | [OpenShift 4.21 release notes](https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html/release_notes/) |
| Level-Up: 4.21 is an extended update support release | Extended update support applies to even-numbered 4.x releases | [OpenShift life cycle policy](https://access.redhat.com/support/policy/updates/openshift) |
| Nov 18 outline, bite 1: create a Red Hat login with your IRS email | An Org Admin invites you; a login you make yourself lands in a personal account and cannot be moved | [Common user management questions](https://access.redhat.com/articles/customer-service-users) |
| Portal guide: uploads top out at 1 GB; use `redhat-support-tool` | The portal takes 250 GB per attachment; the tool is limited to 1 GB and is no longer shipped from RHEL 9 | Red Hat's guidance on sending files to Support |
| Portal guide: severity wording | Red Hat's current definitions and first-response targets | [Production support terms](https://access.redhat.com/support/offerings/production/sla) |
| Portal guide: health grade table | The grade reflects the oldest and most severe Critical or Important fix not applied | Red Hat's Container Health Index article |
| Earlier material: "Insights" | Red Hat Lightspeed (formerly Insights) | Red Hat's rename, late 2025 |
| Nov 18 outline: the overview course takes about 90 minutes | No duration given; Red Hat does not state one. The course is recorded on OpenShift 4.12 | [DO080 course page](https://www.redhat.com/en/services/training/do080-deploying-containerized-applications-technical-overview) |
| Nov 18 outline: two documentation links | Replaced with current `docs.redhat.com` addresses | [Getting support, 4.21](https://docs.redhat.com/en/documentation/openshift_container_platform/4.21/html/support/getting-support) |
| Fundamentals reference: a "Certificate Signing Operator", automatic etcd backups, comparisons with other Kubernetes services | Left out: not a cluster operator name, overstated, and not re-checked | OpenShift 4.21 documentation |
| Instructor guide summary: thirteen mistakes | Twelve are listed, so the deck lists twelve | The guide itself |

## Left out on purpose

- **The account value-realization page.** It is marked for internal Red Hat account use. Nothing from its
  renewal, competitive or pricing content is in the deck. Two incident summaries from it appear only as optional
  story candidates in the "what we know" line of the bite 15 card, with product names removed. Delete that line
  in `content.py` if they should not be there.
- **The CI Fortify addendum.** It is marked internal use. Only the public idea behind CISA's CI Fortify
  initiative, isolation and recovery, appears, as background on one instructor card.
- **The dollar-value figure** on the workforce enablement one-pager.
- **The build team's separate session** and the reason for it, and seat wait-list numbers.
- **The Level-Up list of what is new in 4.21.** It was not re-checked, so it was not carried over.
- **The 4.18 edition of the three-day guide.** Superseded by the 4.21 edition; it was not read for this deck.

## Not confirmed

- Which OpenShift version ECP runs today. The May material says 4.21 and one account summary says 4.20. It is an
  instructor card and a prep item, and bite 3 has learners look up the support phase rather than stating dates.
- How the five new hires get invited to the IRS Red Hat account, and whether five learning seats are free.
- Which registry mirrors Red Hat images for ECP, and who owns each of the three patch roads at the IRS.
- The workload names in "What you will help run" are the sample names from the May material, not a survey of
  production.
- The five Day 1 poll questions are a draft; they were not agreed on the call.

## How it was checked

Every slide was rendered at 1180 × 664 in headless Chrome with the Red Hat fonts and looked at. A script flagged
content leaving a slide, text leaving a diagram or its box, and text overlapping text; the build has none. The
controls were exercised by script: keys, hash links, the diagram pop-out, ticks, answer fields shared between slide
and Instructor view, copy and clear, and state after a reload. The stacked layout was checked at 390 pixels wide
and the dark palette on four slides.

The Slides deck was checked in a local preview page: every slide at 1920 × 1080 with the Red Hat fonts, looked at,
with a script flagging content past the margins, text taller or wider than its box, labels on top of boxes, and
more than 24 pinned parts in one diagram. The build has none. The preview draws the connector lines itself, the way
the Slides reference describes them.

The labs were run by script in headless Chrome at 1512 and at 390 pixels wide: every step of every lab appears in
turn and ends in its answer card; a wrong typed command is refused and the right one, with stray spaces, runs; Show,
Tab completion, Run all, Reset and "Show every step and answer" work; the links from each bite to its lab and back
land on the right slide; and nothing leaves a lab or makes the page scroll sideways. The 28 lab slides of the Slides
deck were checked in the same preview as the rest, each with at least 36 pixels to spare below its content.

Not checked: Safari, Firefox, iOS, a real projector, and printed output. The Slides deck was not looked at in the
Slides page itself, so connector lines, a few line breaks and the spacing inside the lab terminals may differ from
the preview. No lab was run on a cluster: see "A lab for every bite" for what the output was checked against.
