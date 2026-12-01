# Collection Index — IRS Enablement / RHLS Materials

Provenance of everything collected into this repository (2026-09-01). Prior conversation transcripts themselves
are not exportable from a session; what is collected here are the **work products** those sessions produced
(published artifacts) plus the **files supplied** for this consolidation.

## Supplied files (uploaded 2026-09-01)

| Item | Location in repo | What it is |
|---|---|---|
| IRS_Enablement_RACI.docx | `governance/IRS_Enablement_RACI.docx` (+ extracted `governance/IRS_Enablement_RACI.md`) | Roles & responsibilities matrix v1.1 (11 Jun 2026): Ron Sloan (A) → Brad Scalio ASA (R for JIT/CSE/net-new) → 3 TAMs (incidents/engineering) → RHLS (courseware, VILT, labs, certs); RHLS-vs-ASA value split; TAM force-multiplier note |
| IRS_Red_Hat_Enablement_Skills_Survey.xlsx | `survey/IRS_Red_Hat_Enablement_Skills_Survey.xlsx` | Fillable 19-sheet survey workbook: profile → role/work context → 10 track sheets (211 skills, 0–5 current/target, gap, need-by, top-5) → priorities & enablement formats → manager validation → summary dashboard → normalized 9_EXPORT → SharePoint build map → lookup lists |
| IRS_Red_Hat_Skill_Catalog.csv | `survey/IRS_Red_Hat_Skill_Catalog.csv` | 211-row skill catalog (TrackCode A–J, TrackShort, TechnologyArea, Skill, DisplayOrder, Active) for the `RH_Skills_Catalog` SharePoint list |
| SharePoint_PowerApps_Build_Guide.md | `survey/SharePoint_PowerApps_Build_Guide.md` | Online-survey architecture: SharePoint page + Power Apps canvas app + 4 SharePoint lists + Power Automate email flow; Power Fx patterns; validation rules; wording check ("Red Hat Device Edge or Microsoft" → confirm MicroShift) |
| IRSRedHatNewsletter20260826.html | `newsletters/2026-08-26_IRS_RedHat_Newsletter.html` | Weekly account newsletter (edition 2026-16): AAP 2.6 prod window, RAAS VMware exit, supply-chain signing, ECP health; **enablement metrics: 68 sessions · 1,047 IRS staff · 16,927 attendee-hours**; events calendar; support-case summary |

## Prior artifacts (published in earlier sessions, collected here)

| Item | Location in repo | Origin | What it is |
|---|---|---|---|
| IRS AAP Architecture Review | `artifacts/IRS_AAP_Architecture_Review.html` | Artifact published 2026-08-31 | Evidence-based architecture review & engagement status v1.0: AAP 2.6 on ECP (MCC/TCC), upgrade-recovery arc (case 04496083), backup regression (AAP-83984), F5 front-end review (case 04510629), decision log D1–D6, findings F1–F11, next steps; enablement thread: RHEL 9 skills assessment → AAP/EDA training path |
| Intelligent Tax Administration | `artifacts/Intelligent_Tax_Administration_Event.html` | Artifact published 2026-08-27; synced 2026-09-08 to the current live version | Red Hat · Four Inc. · Carahsoft virtual event deck (Sept 17, 2026; presented by Jon Keam & Brad Scalio) + **seven** hands-on labs: Red Hat AI Inference Server serving (podman + vLLM + validated Granite), SDG Hub + Training Hub model customization (the deprecated InstructLab `ilab` flow is fully replaced), OpenShift AI/KServe autoscaling, RAG with citations, Event-Driven Ansible, trust/compliance, and an ops-notebook MTTR lab; AI-foundations slides + prove/ground/scale adoption path; full kit at `github.com/nommsweyMX/redhat-ai-tax-labs` |

Both artifact HTML files are standalone pages (viewer frame-runtime stripped); open directly in a browser.
Original artifact URLs remain in the owner's claude.ai gallery.

Other artifacts in the gallery (Vallarta Weather, HIVE + CIRRUS RFQ, AWIPS → CIRRUS/HIVE) were reviewed and
excluded as unrelated to IRS enablement.

## Documents authored for this consolidation (2026-09-01)

| Item | Purpose |
|---|---|
| `docs/enablement-onboarding-playbook.md` | The stepwise onboarding approach (Phases 0–6): governance → survey → gap/cohorts → RHLS onboarding → consumption → tracking → reinforcement loop |
| `docs/learning-paths-by-role.md` | Role & duty → track → RHLS course/lab/cert mapping, with ASA/CSE supplements per track |
| `docs/rhls-consumption-tracking.md` | RHLS consumption surface, tracking data model, KPI definitions, reporting cadence, privacy framing |
| `tracking/RHLS_Enablement_Tracker_Template.csv` | One-row-per-learner-per-course tracker template (SharePoint list twin) |
| `docs/aws-learning-alignment.md` | AWS classes mapped to hybrid duties in the survey (ROSA, RHEL-on-cloud, cloud automation/networking/identity/storage) with assignment rules |
| `docs/IRS_Enablement_Onboarding_Playbook.pdf` | PDF export of the playbook page (delivery copy) |
| `governance/IRS_Enablement_RACI.md` | Markdown extraction of the RACI for diff-able reference |

## ECP bite-by-bite training deck (added 2026-11-24)

| Item | Location in repo | What it is |
|---|---|---|
| ECP, one bite at a time | `artifacts/ECP_Bite_by_Bite_Training_Deck.html` | Combined new-hire deck for the December 1 to 3, 2026 OpenShift and ECP sessions (five new EPCNL hires): 66 slides, 28 bites in five stages (Learn / Do / Prove / Ask), a lab for every bite (a terminal to step through, the answer, why it matters, what Red Hat does differently), 35 cards for the instructor to answer, 14 diagrams, with Deck, Bites, Labs and Instructor views. Same single-file format as the Intelligent Tax Administration deck |
| Deck sources | `decks/ecp-bite-by-bite/` | Python generators (`src/`) for the HTML deck and for the Slides deck "ECP Bite by Bite — Training Deck (Dec 1–3, 2026)" (129 slides, same content, with a lab slide and a click-path slide after each bite), and the [source map, corrections to earlier material, and what was left out](../decks/ecp-bite-by-bite/README.md) |

Built from the Nov 18 bite-by-bite outline and planning call notes, the May 2026 EPCNL Level-Up set (reference guide,
slides, instructor guide, portal guide, building blocks, ParksMap, Podman Desktop lab, Nexus-to-ECP procedure,
delineation of duties), the workforce enablement one-pager, the zero-day patch loop lab, and the documents in this
repository. The source files themselves were supplied in the session and are not copied here. Two supplied
documents marked for internal Red Hat use were not incorporated; see the deck README.
