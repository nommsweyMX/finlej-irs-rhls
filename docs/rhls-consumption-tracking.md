# Consuming and Tracking Enablement with RHLS

How the IRS program **consumes** the Red Hat Learning Subscription and **tracks** that consumption to
manager-validated outcomes. Companion to the [onboarding playbook](enablement-onboarding-playbook.md)
(Phases 4–6). RACI: adoption tracking & enablement reporting is **R: TAMs + RHLS**, **C: Ron + ASA**,
**I: learners**.

> Entitlement details (seat counts, tier, lab-hour and exam allowances) are contract-specific — confirm the
> current numbers with the Red Hat account team at each Phase 0 pass and each renewal.

---

## 1. What the subscription provides (consumption surface)

| RHLS component | What it is | How this program uses it |
|---|---|---|
| **Self-paced courses** | Full course catalog: video classroom + course content, 24×7 | The backbone of every path tier; sequenced by `learning-paths-by-role.md` |
| **Hands-on labs (ROL)** | Cloud-hosted lab environments attached to courses, repeatable | Mandatory per course; first lab within 14 days of seat activation; budget hours per learner per quarter |
| **Skills paths** | Curated course sequences by role/technology | Starting point for path design; ASA tailors them to IRS duties |
| **E-books / course downloads** | Offline course material | Reference after course completion; feeds team SOPs |
| **Expert extras / early access** | Short expert sessions, new-tech previews | Between-course engagement; watch-list for emerging tracks (AI, EDA) |
| **VILT sessions** (Premium tier) | Scheduled live virtual instructor-led classes | Priority cohorts (gap ≥2, need-by ≤6 months); align dates to cohort calendar |
| **Certification exams** (Premium tier) | Exam entitlements incl. retakes (count per contract) | Declared exam windows per cohort; the credential ledger below |
| **Skills assessment** | Pre-course self-assessment where offered | Baseline at Week 1; re-test at path end — pairs with the internal 0–5 survey |

**Consumption principles**

1. **Course → lab → applied task**, in that order, every time. A course without its lab is half-consumed; a lab
   without an applied task on IRS systems within 30 days evaporates.
2. **Protected time is part of the subscription's cost model** — 4 hrs/week for active cohort members, on the
   calendar (manager-assigned practice time was a top survey ask).
3. **Seats are a managed inventory.** A seat with no login in 60 days gets a nudge; 90 days idle → reassign to
   the waitlist. Utilization drives the renewal conversation.
4. **Premium entitlements are scarce** — VILT seats and exam vouchers go to priority cohorts first, per the
   Phase 2 triage.

---

## 2. Tracking model

### Data sources

| Source | Data | Cadence |
|---|---|---|
| RHLS management reporting / account-team consumption reports | Per-learner course starts, completions, % progress, video hours, lab hours, VILT attendance, exam results (learner-consented) | Monthly pull |
| Skills survey (`survey/`) | Current/target/gap per skill, need-by, top-5 outcomes, manager role validation | Per wave (6–12 months) |
| Program tracker (this repo → SharePoint) | Path assignment, status, applied-outcome validation | Continuous |
| TAM case analytics + newsletter support section | Recurring incident themes → JIT/enablement candidates | Weekly/monthly |
| ASA session log (CSE/JIT deliveries) | Sessions, attendees, attendee-hours | Per session |

### The tracker

Template: [`tracking/RHLS_Enablement_Tracker_Template.csv`](../tracking/RHLS_Enablement_Tracker_Template.csv) —
one row per learner-per-course. Build it as a SharePoint list next to the survey lists (`RH_Skills_*`) so the
`ResponseID`/email joins work; the Power Automate flow that mails survey summaries can also seed tracker rows for
new cohort members.

Key fields (see the CSV header for the full set): learner + team + role · track + path + tier · course code +
format (self-paced / VILT / lab / exam / CSE / JIT) · status + % complete + lab hours · dates (start, target,
completed) · exam + result + certification · `AppliedOutcome` (the survey's required task) ·
`ManagerValidated` (Y/N + date) · `SurveyGapAtStart` for before/after evidence.

### KPIs (definitions)

| KPI | Definition | Target | Cadence |
|---|---|---|---|
| **Activation** | % of assigned seats with a login + first lab ≤30 days of assignment | ≥90% | Monthly |
| **Engagement** | Avg learning hours (video + lab) per active learner per month | ≥6 hrs | Monthly |
| **Progression** | % of path milestones on schedule (course completions vs cohort plan) | ≥75% | Monthly |
| **Certification** | Exams passed / exams attempted; certs earned vs cohort targets | ≥70% pass | Quarterly |
| **Application** | % of completed paths with `ManagerValidated` applied outcome ≤90 days | ≥60% | Quarterly |
| **Utilization** | Active seats / total seats; lab-hours consumed vs pool | ≥80% seats | Quarterly |
| **Gap closure** | Avg (target − current) delta between survey waves, per track | Shrinking | Per wave |

Activation and Engagement are leading indicators; Application and Gap closure are the program's actual outcomes.
Certification is evidence, not the goal — the RACI's language is "portable, audit-evidenced skills" in service of
mission work.

### Reporting cadence

| Cadence | Audience | Content | Channel |
|---|---|---|---|
| Weekly | All IRS teams | Enablement block: sessions delivered, staff enabled, attendee-hours (running totals — the "68 sessions · 1,047 staff · 16,927 hours" pattern), upcoming VILT/CoP dates | Weekly newsletter (`newsletters/`) |
| Monthly | Team leads + ASA + RHLS coordinator | KPI dashboard, per-team consumption, stalled learners, seat inventory | Enablement sync |
| Quarterly | Ron Sloan (+ backups) | KPI trends, certification ledger, utilization vs renewal, path adjustments, next-wave plan | Quarterly review |
| Per wave | Everyone | Survey results, gap movement, new cohort map | Survey readout |

### Privacy & framing

Program-level metrics, not individual scoreboards. The survey and tracker exist to design training — **not** to
evaluate employees (stated in the survey, restated in every readout). Individual exam results are shared at the
learner's consent; managers see progression for their own team in service of protected time and validation.

---

## 3. Operating rhythm (checklist)

**Monthly**
- [ ] Pull RHLS consumption report; update tracker; compute KPIs
- [ ] Flag idle seats (60/90-day rule) and stalled paths (no activity 30 days)
- [ ] TAM case-theme review → JIT candidates for next month
- [ ] Newsletter enablement block updated with running totals + next dates

**Quarterly**
- [ ] KPI trend review with Ron; seat utilization vs renewal position
- [ ] Certification ledger update; celebrate in newsletter
- [ ] Manager validation sweep for paths completed last quarter
- [ ] VILT/exam-window plan for next quarter's priority cohorts

**Every 6–12 months**
- [ ] Delta re-survey; recompute gaps; rebuild cohorts
- [ ] Retire/add tracks and paths (catalog changes, mission changes)
- [ ] Promote recurring JIT/CSE topics into standing path additions
