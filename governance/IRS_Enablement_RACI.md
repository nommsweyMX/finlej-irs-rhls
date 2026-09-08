# IRS Enablement — Roles & Responsibilities (RACI)

> Markdown rendition of `IRS_Enablement_RACI.docx` (Red Hat Solution Architecture · v1.1 · 11 Jun 2026).
> Scope: ASA · CSE & JIT | RHLS · Certifications & Training | IRS Customer Lead delegation model | FED-LEJ Pod.

This matrix splits IRS enablement so a scarce architect is never spent on commodity training, and shows the
delegation chain: **Ron Sloan** (IRS Senior Technical Lead) is Accountable but delegates execution — he owns the
agenda, not the delivery — routing it to **ASA Brad Scalio**, to **RHLS** for training, and to **three TAMs** for
incident and engineering support.

## Delegation & support model

| Who | Role | Responsibilities |
|---|---|---|
| **Ron Sloan** | IRS Senior Technical Lead — Customer Lead | **Owns** IRS enablement outcomes & priorities (Accountable). **Delegates** execution to the ASA — sets direction, does not deliver. **Backups:** Tony B. · Christine N. (cover accountability when out). |
| **Brad Scalio** | Associate Solution Architect (ASA) | **Responsible** for ASA-led JIT, CSE & net-new enablement. Reports up to Ron on the IRS enablement agenda. |
| **3 × TAMs** | Technical Account Management | **Support** Brad on delivery; complement, not duplicate. **Own** incident management & Red Hat Engineering escalation. |

## RACI — enablement workstreams

Legend: **R** Responsible (does the work) · **A** Accountable (owns outcome / delegates) · **C** Consulted (two-way input) · **I** Informed (kept in loop)

| Enablement workstream | Ron Sloan (IRS Sr. Tech Lead) | Brad Scalio (ASA / Sol. Architect) | 3 TAMs (Tech Acct Mgmt) | RHLS (Learning Sub.) | IRS Staff (Learners) |
|---|:-:|:-:|:-:|:-:|:-:|
| Role-based certification tracks & exams (RHCSA · RHCE · OCP · AAP specialist) | A | C | I | R | R |
| Self-paced courseware & skills paths (on-demand video · 24×7 catalog) | A | – | I | R | R |
| Virtual instructor-led training (VILT) — scheduled cohort delivery | A | C | I | R | R |
| Hands-on lab environments (ROL) — provisioned, repeatable labs | A | C | I | R | R |
| Skills-gap assessment & path design — map IRS estate → learning plan | A | R | C | C | I |
| Ad-hoc JIT enablement (point-of-need) — migration · incident · live design | A | R | C | – | C |
| IRS-customized solution enablement (CSE) — tied to deployed OCP / AAP / RHEL | A | R | C | I | I |
| Net-new / emerging-tech enablement — pre-catalog: OCP Virt · PQC | A | R | C | I | I |
| Incident management & engineering escalation — case coordination · eng. notes | I | C | **A·R** | – | I |
| Adoption tracking & enablement reporting — platform analytics + field signal | C | C | R | R | I |

## TAM force-multiplier

**900+ private notes logged to Red Hat Engineering during active support.** Across IRS support cases the three
TAMs have captured 900+ private engineering notes — reproduction detail, case context, and escalation history that
compress time-to-resolution and preserve institutional memory. They coordinate incident management end-to-end and
translate engineering signal back to the account. This is a deliberate complement to the ASA: Brad Scalio drives
solution design and enablement; the TAMs sustain operational continuity and the engineering relationship. Neither
replaces the other — together they cover both the build and the run.

## Why both — RHLS vs ASA value

| RHLS — scale & credential | ASA — context & last-mile |
|---|---|
| Standardized curriculum across the full Red Hat portfolio — consistent team baseline. | Mapped to the live IRS stack — OCP, AAP, and the RHEL estate as deployed. |
| Recognized certifications (RHCSA/RHCE/specialist) — portable, audit-evidenced skills. | Just-in-time & event-driven — delivered at the moment of need. |
| 24×7 self-paced + ROL labs with unlimited retakes; low marginal cost per learner. | Covers net-new / pre-catalog tech before courseware exists (OCP Virt, PQC). |
| Protects scarce SA capacity by absorbing all foundational, role-based demand. | Bidirectional — surfaces account risk & pipeline signal to the team. |

> **Better together — sequence the engines, don't substitute them.** Route foundational and role-based
> skill-building to RHLS first; engage Brad (ASA) for IRS-customized, JIT and emerging-tech work; let the TAMs run
> incidents & engineering escalation — all under Ron's accountability.

---
*Red Hat NAPS · FED-LEJ · IRS Account Enablement R&R · Internal working reference · Generated 11 Jun 2026 · v1.1*
