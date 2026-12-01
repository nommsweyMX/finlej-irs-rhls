# IRS × Red Hat Enablement — RHLS Coordination

Documentation and information on coordination of the Red Hat Learning Subscription (RHLS) at the IRS for
enablement support. This repository consolidates the enablement work products (governance RACI, skills survey
kit, newsletters, architecture/status artifacts) and the operating documents that turn them into a running
program.

## Start here

1. **[Enablement Onboarding Playbook](docs/enablement-onboarding-playbook.md)** — the stepwise approach:
   how teams and individual learners are onboarded into role-appropriate learning paths, and how enablement is
   consumed and tracked with RHLS methods (Phases 0–6, owners, exit criteria).
2. **[Learning Paths by Role](docs/learning-paths-by-role.md)** — survey roles & duties → tracks A–J → RHLS
   courses, labs, certifications, plus ASA-led CSE/JIT supplements.
3. **[RHLS Consumption & Tracking](docs/rhls-consumption-tracking.md)** — what the subscription provides, the
   tracking data model, KPI definitions, and the reporting cadence.
4. **[AWS Learning Alignment](docs/aws-learning-alignment.md)** — AWS classes that benefit Red Hat users on
   hybrid duties (ROSA, RHEL-on-cloud, cloud automation/networking/identity/storage) — a complement to RHLS,
   never a substitute.

## Repository map

| Path | Contents |
|---|---|
| `docs/` | Playbook, learning paths, tracking guide, [collection index](docs/collection-index.md) (provenance of everything here) |
| `governance/` | IRS Enablement RACI — [Word original](governance/IRS_Enablement_RACI.docx) + [Markdown](governance/IRS_Enablement_RACI.md). Delegation model: Ron Sloan (A) → Brad Scalio, ASA (R: JIT/CSE/net-new) → 3 TAMs (incidents/engineering) → RHLS (courseware/VILT/labs/certs) |
| `survey/` | Skills-discovery kit: fillable [Excel survey](survey/IRS_Red_Hat_Enablement_Skills_Survey.xlsx) (211 skills, 10 tracks, 0–5 current/target + gap + priorities + manager validation), the [skill catalog CSV](survey/IRS_Red_Hat_Skill_Catalog.csv), and the [SharePoint / Power Apps build guide](survey/SharePoint_PowerApps_Build_Guide.md) for the online version |
| `newsletters/` | Weekly IRS × Red Hat newsletter editions (2026-08-26: AAP 2.6 prod window, RAAS VMware exit, supply-chain signing; enablement running totals — 68 sessions · 1,047 staff · 16,927 hours) |
| `artifacts/` | Published work products as standalone HTML, open in a browser: [IRS AAP Architecture Review](artifacts/IRS_AAP_Architecture_Review.html) (v1.0, 2026-08-31), the [Intelligent Tax Administration event deck + labs](artifacts/Intelligent_Tax_Administration_Event.html), and the [ECP bite-by-bite training deck](artifacts/ECP_Bite_by_Bite_Training_Deck.html) for the December 1 to 3, 2026 new-hire sessions |
| `decks/` | Deck sources. [`decks/ecp-bite-by-bite/`](decks/ecp-bite-by-bite/README.md): the generators, source map and corrections list for the ECP bite-by-bite deck: the HTML deck (66 slides, 28 bites, a lab for each bite in the terminal and as web-UI clicks, 35 cards for the instructor to answer) and the Slides deck built from the same content (129 slides, including a lab slide and a click-path slide after each bite) |
| `tracking/` | [RHLS enablement tracker template](tracking/RHLS_Enablement_Tracker_Template.csv) (one row per learner per course; SharePoint-list twin) |

## The loop at a glance

```
survey (211 skills, 10 tracks)
   → gap analysis & cohorting (gap = target − current; triage by need-by)
      → learning-path assignment (role & duties → RHLS path + cert target)
         → RHLS onboarding (seat, path, first lab ≤14 days, protected time)
            → consumption (courses → labs → VILT/exams; ASA CSE/JIT for IRS-specific & pre-catalog)
               → tracking (RHLS reports → tracker → KPIs → newsletter/quarterly readouts)
                  → validation & reinforcement (manager-validated outcomes, CoP, mentors)
                     → re-survey ↺
```

Two engines, sequenced (per the RACI): **RHLS for scale and credential** (standard curriculum, 24×7 self-paced,
labs, certifications) and the **ASA for context and last-mile** (skills-gap design, IRS-customized enablement on
the deployed OCP/AAP/RHEL estate, just-in-time and net-new topics) — with TAMs feeding incident/engineering
signal into the enablement agenda, under IRS customer-lead accountability.
