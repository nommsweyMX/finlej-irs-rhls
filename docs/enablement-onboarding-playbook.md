# IRS × Red Hat — Enablement Onboarding Playbook

**A stepwise approach to onboarding teams and individual learners into role-appropriate learning paths, and to
consuming and tracking that enablement through the Red Hat Learning Subscription (RHLS).**

- Audience: IRS technical leads, team leads, and the Red Hat account team (ASA + TAMs + RHLS coordinator)
- Governance: [`governance/IRS_Enablement_RACI.md`](../governance/IRS_Enablement_RACI.md) — Ron Sloan Accountable;
  Brad Scalio (ASA) Responsible for path design, JIT and CSE; RHLS Responsible for courseware, VILT, labs and
  certification; TAMs own incident/engineering signal that feeds the enablement agenda
- Inputs: the 211-skill / 10-track skills survey (`survey/`), the RACI, the weekly newsletter's live workstreams,
  and the AAP architecture review (`artifacts/`)
- Companion documents: [`learning-paths-by-role.md`](learning-paths-by-role.md) (role → path mapping),
  [`rhls-consumption-tracking.md`](rhls-consumption-tracking.md) (RHLS mechanics, KPIs, reporting cadence) and
  [`aws-learning-alignment.md`](aws-learning-alignment.md) (AWS classes for hybrid duties — complement, not
  substitute)

---

## The operating idea

Two enablement engines run in parallel, and this playbook sequences them (per the RACI, "sequence the engines,
don't substitute them"):

1. **RHLS carries the scale**: role-based curriculum, self-paced courses, VILT cohorts, hands-on labs (ROL), and
   certification. Every foundational and role-based need routes here first.
2. **The ASA carries the context**: skills-gap assessment, path design, IRS-customized solution enablement (CSE)
   tied to the deployed OCP/AAP/RHEL estate, just-in-time (JIT) sessions at the moment of need, and net-new topics
   before courseware exists (OpenShift Virtualization migration patterns, post-quantum crypto, EDA).

Everything below is a loop, not a one-shot: **survey → gap → path → consume → track → validate → re-survey.**

---

## Phase 0 — Readiness (before any learner touches a course)

**Owner: ASA, with Ron's sign-off. Target: 1–2 weeks.**

1. **Confirm governance.** The RACI is signed and current; backups named (Tony B., Christine N.). Every step
   below names its owner from that matrix.
2. **Stand up the intake instrument.** Deploy the skills survey — either the fillable Excel workbook
   (`survey/IRS_Red_Hat_Enablement_Skills_Survey.xlsx`) distributed per team, or the SharePoint + Power Apps
   online build (`survey/SharePoint_PowerApps_Build_Guide.md`, catalog import from
   `survey/IRS_Red_Hat_Skill_Catalog.csv`). The online build is preferred at scale: track cards + filtered skill
   galleries instead of a 211-question flat form.
3. **Stand up the tracker.** Create the enablement tracker (SharePoint list or the CSV template at
   `tracking/RHLS_Enablement_Tracker_Template.csv`) so consumption data has somewhere to land from day one.
4. **Confirm RHLS seat inventory with the account team**: seats available, tier (Standard vs Premium — Premium
   adds live VILT sessions and certification exam entitlements), renewal date, and current utilization. Reclaim
   dormant seats before requesting more.
5. **Name the cadence**: a monthly enablement sync (ASA + team leads + RHLS coordinator) and the quarterly review
   with Ron. The weekly newsletter's *Enablement* section is the standing status channel (pattern already
   established: sessions delivered, staff enabled, attendee-hours).

**Exit criteria:** survey live · tracker live · seat inventory known · cadence on calendars.

---

## Phase 1 — Skills discovery (teams and individuals declare need)

**Owner: ASA (Responsible per RACI: skills-gap assessment & path design). Target: 2–3 weeks per wave.**

1. **Launch by team, not all-at-once.** Sequence teams by mission pressure (e.g., teams attached to live
   workstreams first: AAP 2.6 operations, RAAS virtualization migration, ECP platform, supply-chain security).
2. Each respondent completes: profile → role & work context (what they actually do) → track selection (only
   tracks supporting real work in the next 12–24 months) → skill ratings (0–5 current / 0–5 target, need-by
   date, top-5 priority ranks) → enablement-format preferences (max 4) → existing expertise & willingness to
   mentor.
3. **Managers validate at the role level** (survey sheet `7_MANAGER`): minimum proficiency per role, capability
   needed by when, project/service supported. This is capability planning, **not** performance evaluation — the
   survey says so and every communication should repeat it.
4. Collect the normalized export (survey sheet `9_EXPORT`, one row per rated skill) into the tracker site.

**Exit criteria:** ≥80% response rate for the wave · manager validation rows for every participating role.

---

## Phase 2 — Gap analysis and cohorting

**Owner: ASA, consulted by RHLS and TAMs. Target: 1 week per wave.**

1. **Compute gaps** (the workbook does this): `gap = target − current` per skill; track-level averages come from
   the summary sheet.
2. **Triage each learner-track pair:**

   | Rule | Disposition |
   |---|---|
   | Gap ≥ 2 **and** need-by ≤ 6 months | Priority cohort — scheduled VILT/cohort path now |
   | Gap ≥ 2, need-by > 6 months | Standard cohort — self-paced path with quarterly checkpoints |
   | Gap 1 | Self-paced refresher + labs; no cohort seat |
   | Gap ≤ 0 | No training; candidate **mentor/lab facilitator** (cross-check the survey's willingness-to-serve section) |
   | Top-5 priority skill (any gap) | Must appear in the learner's first 90-day plan with its named work outcome |

3. **Form cohorts of 6–12** by role + track + need-by horizon. Smaller than 6: fold into an adjacent cohort or
   self-paced. Bigger than 12: split — cohort energy dies in large groups.
4. **Map every cohort to a learning path** from [`learning-paths-by-role.md`](learning-paths-by-role.md). The
   path names the RHLS courses in order, the labs, the target certification (where one applies), and the JIT/CSE
   supplements the catalog cannot cover.
5. **Route the demand correctly (RACI):** catalog-covered demand → RHLS. IRS-stack-specific, migration-driven or
   pre-catalog demand → ASA-led CSE/JIT. Incident-derived learning needs (recurring ticket themes) → TAMs feed
   them into the monthly sync as enablement candidates — the newsletter's support-ticket analysis section exists
   exactly for this.

**Exit criteria:** every respondent is in exactly one disposition; every cohort has a path, a start date, and a
named lead.

---

## Phase 3 — Learner onboarding into RHLS

**Owner: RHLS coordinator + team leads. Target: 1 week per cohort.**

Per learner (the "student" checklist):

1. **Day 1 — Access.** Red Hat account created/confirmed with the work email; RHLS seat assigned under the IRS
   org; login to the learning platform verified; learner attached to the org's reporting so consumption is
   visible to the program (see tracking doc).
2. **Day 1 — Assignment.** Learner receives their path: ordered course list, lab expectations, target cert +
   exam window, and the *work outcome* the path serves (taken from their survey top-5 "required outcome / task"
   — e.g., "automate OS patching across the server fleet", not "learn Ansible").
3. **Week 1 — Baseline.** Learner takes the path's skills assessment (where offered in RHLS) and completes the
   first course module + first hands-on lab. Early lab time is the strongest predictor of path completion —
   verify it happened.
4. **Week 1 — Protected time.** Manager blocks recurring study time (recommend 4 hours/week minimum for active
   cohorts, on the calendar, treated like project work). This was the survey's own "what helps you apply the
   skill" signal: manager-assigned practice time, sandbox access, SME coaching.
5. **Week 2 — Cohort kickoff.** 45 minutes: the path, the cadence, the shared channel, the mentor(s) drawn from
   Phase 2 dispositions, VILT dates (Premium seats), and how progress is tracked (so nothing feels surveilled —
   metrics are program-level, evaluation is out of scope).

**Team onboarding wrapper:** each team gets one visible page (SharePoint) with its cohorts, paths, calendar, and
tracker view; team leads receive the monthly consumption summary for their people.

**Exit criteria:** 100% of cohort seated and logged in · first lab completed inside 14 days · study time on
calendars.

---

## Phase 4 — Consumption (how enablement is actually taken)

**Owner: RHLS delivers; ASA supplements; team leads protect the time.**

Match the format to the skill and to what respondents said works (survey formats section):

| Need | RHLS method |
|---|---|
| Foundational knowledge, new track | Self-paced course (video + e-book), sequenced by the path |
| Muscle memory on real systems | Hands-on labs (ROL) attached to each course — budget lab hours per learner, per the tracking doc |
| Cohort momentum, hard topics | VILT sessions (Premium) scheduled against the cohort calendar |
| Credential and audit-evidenced skill | Certification exams (RHCSA, RHCE, EX280, specialist exams) in a declared exam window |
| Staying current between courses | Skills paths / expert extras / early-access content in the subscription |

And what RHLS deliberately does **not** carry (per the RACI):

| Need | Method |
|---|---|
| IRS-stack-specific patterns (deployed OCP/AAP/RHEL, F5 front-end, ECP guardrails) | **CSE** workshops by the ASA |
| Point-of-need help during a migration/incident/design | **JIT** enablement by the ASA (with TAM signal) |
| Pre-catalog and emerging topics (OCP Virt migration waves, PQC, EDA patterns) | ASA-authored sessions; graduate them into RHLS paths when courseware lands |
| Applying skills after training | Pilot projects tied to live workstreams; reusable templates; office hours; community of practice |

**Anchor consumption to real work.** The current estate offers ready-made application targets: AAP 2.6 day-2
operations and the backup/retention runbook items; RAAS VMware-exit migration waves on OpenShift Virtualization;
supply-chain signing (TAS/cosign) pipeline adoption; fleet patching and STIG compliance automation; EDA pilot
(the Lab 05 alert-to-resolution pattern from the tax-administration event package). Every cohort should leave
with one applied task on a real system inside 30 days of finishing a course.

---

## Phase 5 — Tracking (RHLS methods + program tracker)

**Owner: RHLS coordinator reports; TAMs/RHLS Responsible for adoption tracking per RACI; ASA interprets.**

Details, KPI definitions and the reporting calendar live in
[`rhls-consumption-tracking.md`](rhls-consumption-tracking.md). The short version:

1. **Pull from RHLS** (monthly): per-learner course starts/completions, % progress, video hours, lab hours,
   exam attempts/results — via the subscription's management reporting and the account team's consumption
   reports.
2. **Land in the tracker** (`tracking/RHLS_Enablement_Tracker_Template.csv` or its SharePoint list twin), keyed
   by learner + path, joined to the survey's gap data.
3. **Watch five KPIs:** activation (seat logged in ≤30 days), engagement (hours/learner/month), progression
   (% of path complete vs plan), certification (pass rate & count), application (validated work outcome ≤90
   days post-course, confirmed by the manager — closing the loop with survey sheet `7_MANAGER`).
4. **Report on the standing channels:** monthly sync → team leads; newsletter *Enablement* block → everyone
   (sessions, staff enabled, attendee-hours — keep the running totals pattern: e.g. "68 sessions · 1,047 staff ·
   16,927 hours"); quarterly review → Ron, with seat-utilization and renewal recommendations.

---

## Phase 6 — Reinforce, validate, and re-plan

**Owner: ASA + team leads.**

1. **Reinforcement structures** (all flagged as wanted in the survey): community of practice + standing office
   hours (already a recurring newsletter event — put dates on it), mentors/lab facilitators/cert study-group
   leads drawn from the survey's willingness-to-serve volunteers, reusable templates and SOPs from CSE sessions,
   sandbox access.
2. **Validate application, not attendance.** 60–90 days after a path completes: manager confirms the learner
   performs the survey's "required outcome/task" independently. That flips the tracker's `ManagerValidated`
   flag — the program's real success metric.
3. **Certifications ledger.** Record earned certs (learner-consented) in the tracker; celebrate them in the
   newsletter.
4. **Re-survey every 6–12 months** (lightweight delta: re-rate only previously-selected tracks + new tracks).
   Rebuild cohorts from fresh gaps. Retire paths that stopped mapping to mission work; add emerging tracks
   (AI/MLOps is already in the catalog for this reason).
5. **Feed the loop from operations:** TAM case themes and platform analytics → new JIT topics; completed
   JIT/CSE topics that recur → promoted into standing RHLS path additions.

---

## Quick-reference: the whole loop on one page

| # | Step | Owner (RACI) | Instrument | Exit signal |
|--:|---|---|---|---|
| 0 | Readiness | ASA (A: Ron) | RACI, tracker, seat inventory | Cadence live |
| 1 | Skills discovery | ASA | Survey (Excel / SharePoint app) | ≥80% wave response + manager validation |
| 2 | Gap analysis & cohorting | ASA (C: RHLS, TAM) | 9_EXPORT data, triage rules | Cohorts with paths & dates |
| 3 | Learner onboarding | RHLS coordinator | Seats, path assignment, kickoff | 100% activated, first lab ≤14 days |
| 4 | Consumption | RHLS (R) + ASA (CSE/JIT) | Courses, VILT, ROL labs, exams | Applied task ≤30 days post-course |
| 5 | Tracking | TAMs + RHLS (R) | RHLS reports → tracker → KPIs | Monthly + quarterly reporting |
| 6 | Reinforce & re-plan | ASA + leads | CoP, mentors, re-survey | Manager-validated outcomes; refreshed cohorts |

---

*Sources: `governance/IRS_Enablement_RACI.docx` (v1.1, Jun 2026); `survey/` workbook + catalog + build guide;
`newsletters/2026-08-26_IRS_RedHat_Newsletter.html` (enablement metrics & live workstreams);
`artifacts/IRS_AAP_Architecture_Review.html` (§ enablement & expansion, next steps);
`artifacts/Intelligent_Tax_Administration_Event.html` (six-lab event package, adoption phases).*
