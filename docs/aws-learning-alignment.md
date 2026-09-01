# AWS Learning Aligned to Red Hat & Open-Source Work

AWS training that benefits IRS Red Hat users — the **AWS half of hybrid duties** already named in the skills
survey (Track F: ROSA, public-cloud fundamentals, cloud networking/identity/storage; Track A: RHEL in
public-cloud environments; Track B: cloud automation). This is a **complement to RHLS, not a substitute** —
per the RACI, Red Hat curriculum routes through RHLS; AWS classes cover the AWS side of the same duty.

> **Sources & codes:** digital courses live on **AWS Skill Builder** (large free tier; Team subscription adds
> labs/exam prep); classroom courses come through **AWS Training** or AWS training partners (federal procurement
> via existing vehicles). Course names and certification codes change — verify in Skill Builder / the AWS
> Training catalog before publishing a cohort plan, exactly as with RHLS codes.

## Where AWS classes plug into the tracks

| IRS track / duty (survey skill) | AWS learning | Format | Target credential |
|---|---|---|---|
| F — Public-cloud fundamentals (all roles touching AWS) | AWS Cloud Practitioner Essentials · AWS Technical Essentials | Digital / 1-day class | AWS Certified Cloud Practitioner (CLF) |
| F — Red Hat OpenShift Service on AWS (ROSA) | ROSA primer/getting-started content on Skill Builder + Red Hat's ROSA content in RHLS (pair them) | Digital | — (EX280 remains the platform cert) |
| F — Cloud networking and connectivity | AWS networking fundamentals content; Advanced Networking learning path for network engineers | Digital / path | AWS Advanced Networking – Specialty (ANS) |
| F — Cloud identity and access integration | IAM + identity federation content (maps to ADFS/OIDC patterns already used for AAP SAML) | Digital | — |
| F — Cloud storage integration · H — storage duties | S3/EBS/EFS deep-dive digital courses | Digital | — |
| F — Infrastructure as code · B — Cloud automation | Getting started with CloudFormation; pair with RH294/DO374 for Ansible-on-AWS (amazon.aws collection) | Digital | — |
| A — RHEL operation in public-cloud environments | EC2 fundamentals + Linux-on-AWS content (licensing/BYOS, image pipelines) | Digital | — |
| C — Managed OpenShift services · Kubernetes breadth | Amazon EKS primer / Running Containers on Amazon EKS (useful contrast even where ROSA is the target) | Digital / 3-day class | — |
| J / architects | Architecting on AWS → Advanced Architecting on AWS | 3-day classes | AWS Solutions Architect – Associate (SAA), then Professional (SAP) |
| B/D — DevOps engineers | DevOps Engineering on AWS (pair with OpenShift Pipelines/GitOps content) | 3-day class | AWS DevOps Engineer – Professional (DOP) |
| G — Security engineers | AWS Security Essentials → Security Engineering on AWS; GovCloud/compliance content for the federal boundary | 1-day + 3-day | AWS Security – Specialty (SCS) |
| E — VM migration duties | AWS migration courses (MGN/DMS) — contrast material for the OpenShift Virtualization exit patterns | Digital / class | — |
| I — AI/MLOps | AI practitioner-level content (Bedrock/SageMaker intros) — pair with OpenShift AI so the boundary story (data stays in-boundary vs managed endpoints) is understood | Digital | AWS Certified AI Practitioner (AIF) |

## Assignment rules

1. **AWS classes attach to a hybrid duty, not to curiosity.** Assign only where the survey shows AWS-facing
   work (ROSA, RHEL-on-cloud, cloud automation/networking/identity/storage) — same duties-first rule as the
   Red Hat paths.
2. **Sequence after the Red Hat foundation.** The platform skill (RHCSA/EX280/RHCE) comes first; the AWS
   class then covers the landing zone that platform runs in. Exception: Cloud Practitioner Essentials can run
   any time as awareness-tier content.
3. **One credential track at a time.** An AWS cert window never overlaps a Red Hat exam window for the same
   learner.
4. **Free tier first.** Skill Builder's free digital tier covers most foundation/primer needs; spend paid
   classroom/Team-subscription budget only on priority cohorts (same triage rules as VILT seats).
5. **Track it the same way.** AWS courses land in the same tracker
   (`tracking/RHLS_Enablement_Tracker_Template.csv`) with `Format = AWS-digital` or `AWS-classroom`; the KPI
   definitions apply unchanged.
6. **GovCloud awareness for anything touching FTI boundaries** — architects and security engineers add the
   GovCloud/compliance content before designing AWS-side integrations.

## Open-source adjacency worth knowing

AWS's open-source-adjacent services show up around the Red Hat estate and deserve awareness-tier content where
a team runs them: Amazon Linux (RPM-family), OpenSearch Service, Amazon RDS/Aurora PostgreSQL (the AAP database
family), Amazon MSK (Kafka — pairs with AMQ streams concepts), and EKS (upstream Kubernetes — contrast with
OpenShift). Where a duty is genuinely Red Hat-side (OpenShift, AAP, RHEL), RHLS remains the system of record
for training.
