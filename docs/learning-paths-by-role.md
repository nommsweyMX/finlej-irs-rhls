# Learning Paths by Role and Duty

Maps the survey's **primary roles** (sheet `99_LISTS`) and **ten technology tracks** (A–J) to Red Hat Learning
Subscription (RHLS) paths, hands-on labs, and certifications — plus the ASA-led supplements the catalog cannot
cover. Use with Phase 2–3 of the [onboarding playbook](enablement-onboarding-playbook.md).

> **Course codes:** codes below are the commonly used Red Hat catalog codes (RH1xx system administration,
> DOxxx OpenShift/DevOps, EXxxx exams, etc.). The RHLS catalog evolves — **verify current codes and titles in
> the RHLS catalog before publishing a cohort plan**, and let the account team confirm exam entitlements.

## Proficiency ladder

The survey's 0–5 scale maps onto four path tiers:

| Tier | Survey level | What the learner can do after |
|---|---|---|
| **Foundation** | 0–1 → 2 | Terminology + assisted tasks (with guidance) |
| **Practitioner** | 2 → 3 | Routine work independently — the default team target |
| **Advanced** | 3 → 4 | Complex work, troubleshooting, optimization |
| **Specialist / Architect** | 4 → 5 | Design, standards, mentoring |

---

## Paths by track

### Track A — RHEL (Red Hat Enterprise Linux)

| Tier | Path |
|---|---|
| Foundation | RH124 (System Administration I) |
| Practitioner | RH134 (System Administration II) → **EX200 (RHCSA)** · experienced admins: RH199 Rapid Track |
| Advanced | RH294 (RHEL Automation with Ansible) → **EX294 (RHCE)** · RH342 (Diagnostics & Troubleshooting) |
| Specialist | RH403 (Satellite) · RH436 (High Availability) · RH415 (Linux Security) — each with its EX exam toward RHCA |

*Duties served:* install/configure, daily ops, patching (Satellite), troubleshooting, hardening, HA, fleet
management with Insights.

### Track B — ANSIBLE (Ansible Automation Platform)

| Tier | Path |
|---|---|
| Foundation | RH294 first half (Ansible fundamentals, YAML, playbooks) |
| Practitioner | RH294 complete → **EX294 (RHCE)** |
| Advanced | DO374 (Developing Advanced Automation with AAP — collections, EEs, CI/CD) → EX374 |
| Specialist | DO467 (Managing Enterprise Automation with AAP — Controller, hub, RBAC at scale) → EX467 · Event-Driven Ansible content as it lands in the catalog |

*ASA/CSE supplements:* AAP-on-ECP operational patterns (operator lifecycle, backup/restore with per-component
`create_backup_pvc`, F5 front-end model), EDA pilot pattern (the tax-labs Lab 05 alert-to-resolution rulebook),
patch-automation guardrails (forks over slices, quota-backed ceilings — per the AAP architecture review).

### Track C — OPENSHIFT (platform administration)

| Tier | Path |
|---|---|
| Foundation | DO180 (OpenShift Administration I) — containers, Kubernetes objects |
| Practitioner | DO280 (Administration II) → **EX280 (Red Hat Certified OpenShift Administrator)** |
| Advanced | DO380 (Administration III — scaling/day-2) → EX380 · DO370 (Storage with ODF) → EX370 |
| Specialist | DO480 (Multicluster Management with ACM/ACS/Quay) → EX480 · GitOps/Pipelines catalog content |

*ASA/CSE supplements:* ECP-specific guardrails (quotas, node maintenance windows, image pre-staging), disconnected
operation, platform diagnostics runbook (delivered in the ECP health review).

### Track D — APPDEV (cloud-native application development)

| Tier | Path |
|---|---|
| Foundation | DO188 (OpenShift Development I — containers with Podman) |
| Practitioner | DO288 (Development II — deploying cloud-native apps) → EX288 |
| Advanced | DO378 (Microservices with Quarkus) → EX378 · DO328 (Service Mesh) |
| Specialist | Secure supply chain + GitOps delivery content · developer-portal patterns |

*ASA/CSE supplements:* pipeline-signed EE/image builds (TAS/cosign into Nexus, tag-mode signing), app
modernization assessment for legacy estates.

### Track E — VIRT (OpenShift Virtualization & workload migration)

| Tier | Path |
|---|---|
| Foundation→Practitioner | DO316 (Managing Virtual Machines with OpenShift Virtualization) → EX316 |
| Advanced | Migration toolkit content (MTV) + DO370 storage for VM workloads |

*ASA/CSE supplements:* RAAS VMware-exit patterns — Commvault snapshot protection, storage-capacity hygiene, day-2
runbooks, migration wave planning and cutover validation. This is the flagship "net-new" track where the field
experience (Sep 30 milestone) is ahead of the catalog.

### Track F — HYBRID (hybrid cloud, private cloud, edge)

| Tier | Path |
|---|---|
| Foundation | Public-cloud + hybrid architecture overview content; ROSA/ARO technical overviews |
| Practitioner→Advanced | Managed OpenShift operations content · CL-series (OpenStack Services on OpenShift) where private cloud applies · IaC content |

*ASA/CSE supplements:* workload placement, disconnected/restricted operations, Device Edge (catalog wording
"Red Hat Device Edge or Microsoft" — confirm MicroShift intent per the build guide note).

### Track G — SECURITY (security, identity, compliance)

| Tier | Path |
|---|---|
| Foundation | RHEL security hardening content within RH134/RH294 |
| Practitioner | RH415 (Security: Linux) → EX415 · RH362 (Identity Management & AD integration) → EX362 |
| Advanced | DO425 (Securing Containers & OpenShift) · ACS content within DO480 |
| Specialist | Compliance-as-code (Compliance Operator, OpenSCAP) · supply-chain security (Sigstore/TAS) |

*ASA/CSE supplements:* IRS signing chain specifics (short-lived certs against ADFS/OIDC, Rekor, SBOM-in-CI/CD),
admission-policy rollout to tenant pipelines, PQC readiness (pre-catalog).

### Track H — STORAGE (storage & data protection)

| Tier | Path |
|---|---|
| Foundation | Enterprise storage concepts within DO180/DO280 |
| Practitioner | DO370 (OpenShift Data Foundation) → EX370 |
| Advanced | CL260 (Ceph Storage) → EX260 · backup/DR content (OADP) |

*ASA/CSE supplements:* hub backup retention design (~500 GB/backup reality from the AAP review), ODF CephFS on ECP.

### Track I — AI_MLOPS (AI & MLOps)

| Tier | Path |
|---|---|
| Foundation | AI/ML and generative-AI overview content in RHLS |
| Practitioner | OpenShift AI course (e.g. AI267 — developing/deploying AI/ML on OpenShift AI; verify current code) |
| Advanced | Model serving (KServe/vLLM), pipelines, RAG patterns; RHEL AI / synthetic data generation (SDG) content as it lands — InstructLab is deprecated; SDG is the current model-customization approach |

*ASA/CSE supplements:* the seven-lab **Intelligent Tax Administration** package
(`artifacts/Intelligent_Tax_Administration_Event.html`) — Red Hat AI Inference Server serving inside the
boundary (podman + vLLM + validated Granite), taxonomy tuning with SDG Hub + Training Hub (the deprecated
InstructLab flow is fully replaced), KServe/vLLM autoscaling, RAG with citations, EDA remediation,
trust/compliance (signature verification, FIPS, drift), and the ops-notebook MTTR lab — plus model/dataset
quarantine-broker ingestion per the RAAS engagement guardrails.

### Track J — ARCH_OPS (architecture, operations, technical leadership)

| Tier | Path |
|---|---|
| Practitioner | Role-relevant admin certs first (RHCSA + EX280 baseline) |
| Advanced | RH342 · DO380 · SRE/SLO content · RHCA planning across five specialist exams |
| Specialist | Portfolio/reference architecture study; architecture decision records; operating-model design |

*ASA/CSE supplements:* Portfolio Architecture working sessions (the drawio current-state pages), ADR practice,
platform standards/guardrails authoring, subscription & support-case management (TAM-led orientation).

---

## Paths by primary role (survey roles → tracks → target credential)

| Primary role (survey list) | Core tracks | First 12-month path | Target credential |
|---|---|---|---|
| Linux system administrator | A, B, G | RH124 → RH134 → EX200 → RH294 | **RHCSA**, then RHCE |
| OpenShift / Kubernetes administrator | C, H, E | DO180 → DO280 → EX280 → DO370 or DO316 by duty | **EX280**, specialist EX370/EX316 |
| Cloud or platform engineer | C, F, A | DO280 → DO380 → hybrid/managed-cloud content | EX280 → EX380 |
| Automation engineer | B, A | RH294 → EX294 → DO374 | **RHCE**, EX374 |
| DevOps engineer | B, C, D | RH294 → DO288 → DO374 + Pipelines/GitOps | EX294 or EX288 + EX374 |
| Site reliability engineer | C, J, B | DO280 → DO380 → RH342 → SLO/SRE content | EX280 → EX380 |
| Application developer | D | DO188 → DO288 → DO378 | EX288 |
| Application / middleware administrator | D, C | DO180 → JBoss EAP admin content → DO288 | EX280 or EAP specialist |
| Security engineer | G, C, A | RH415 → RH362 → DO425/ACS | EX415, EX362 |
| Network engineer | C, F, B | DO280 (networking focus) → network automation (RH294) | EX280 |
| Storage engineer | H, C | DO370 → CL260 | EX370, EX260 |
| Enterprise / solution architect | J + breadth | Baseline certs → RHCA plan (5 specialist exams) | **RHCA** trajectory |
| Service desk / technical support | A, C | RH124 → RH134 → DO180 | RHCSA (stretch) |
| Technical team lead | J + team's track | Team's practitioner path + mentoring/CoP role | Team-relevant cert |
| Manager or product owner | J (awareness) | Technical-overview courses across the estate's tracks | — (awareness tier) |
| Automation / AI-curious any role | I | AI overview → OpenShift AI practitioner course | Specialist as catalog matures |

**Assignment rules of thumb**

1. Assign from **duties** (survey section 2 "what do you do?") before job titles — a "network engineer" doing
   mostly Ansible work gets the automation path.
2. One **primary path** per learner per cycle; a second track only as self-paced refresher. Overloaded plans
   stall.
3. Certification targets follow the **manager-validated minimum proficiency** for the role, not personal
   ambition — Practitioner tier (level 3, "routine work independently") is the default team target.
4. Every path ends in an **applied outcome** on a live system (the survey's "required work outcome / task"),
   not just a completion certificate.
