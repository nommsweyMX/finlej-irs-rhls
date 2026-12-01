# OpenShift (OCP): Backing Up Projects & Templates, Importing into Dev, and Customizing Apps

This guide answers two common enablement questions:

1. **Can OpenShift projects and templates be backed up and imported into a dev cluster/environment?** — Yes. See [Part 1](#part-1-backing-up-projects-and-templates-and-importing-into-dev).
2. **How do I customize an application on OCP?** — Several supported approaches. See [Part 2](#part-2-customizing-an-application-on-ocp).

---

## Part 1: Backing Up Projects and Templates and Importing into Dev

### Option A: Export resources with `oc` (lightweight, manual)

Good for moving a project's configuration from one cluster (or namespace) to a dev environment.

**1. Export the project's resources:**

```bash
# Export the most common namespaced resources to YAML
oc get deployment,deploymentconfig,service,route,configmap,secret,\
serviceaccount,rolebinding,pvc,imagestream,buildconfig,cronjob,hpa \
  -n <source-project> -o yaml > project-backup.yaml

# Export templates stored in the project
oc get templates -n <source-project> -o yaml > templates-backup.yaml
```

> Note: `oc get all` does **not** return everything (it skips ConfigMaps, Secrets, PVCs, RoleBindings, Templates, and more), so list the resource types explicitly as above.

**2. Clean the export before importing.** Remove cluster-specific, server-generated fields or the import will fail or misbehave:

- `metadata.uid`, `metadata.resourceVersion`, `metadata.creationTimestamp`, `metadata.selfLink`, `metadata.managedFields`
- the entire `status:` block on each object
- `spec.clusterIP` / `spec.clusterIPs` on Services
- `spec.host` on Routes (let the dev cluster generate its own hostname)
- default token/dockercfg Secrets and the `default`/`builder`/`deployer` ServiceAccounts (the dev cluster creates its own)

A quick way to strip most of it with `yq`:

```bash
yq eval 'del(.items[].metadata.uid, .items[].metadata.resourceVersion,
  .items[].metadata.creationTimestamp, .items[].metadata.managedFields,
  .items[].status)' project-backup.yaml > project-clean.yaml
```

**3. Import into the dev project:**

```bash
oc new-project <dev-project>
oc apply -f project-clean.yaml -n <dev-project>
oc apply -f templates-backup.yaml -n <dev-project>
```

**Caveats to plan for:**

| Item | Why it matters |
|---|---|
| **PV data** | `oc get` exports only object definitions, not persistent volume *contents*. Use OADP (Option B) or an application-level dump/restore for data. |
| **Secrets** | Exported in base64 (effectively plaintext). Handle per your security policy; prefer re-creating them in dev or using a secrets manager (e.g., External Secrets, Vault). |
| **Image references** | ImageStreams referencing the source cluster's internal registry (`image-registry.openshift-image-registry.svc:5000/<ns>/...`) won't resolve on another cluster. Re-point to a shared registry or re-import images (`oc import-image`). |
| **Quotas / LimitRanges / NetworkPolicies** | Often owned by cluster admins; confirm the dev project gets equivalent ones. |
| **RBAC** | RoleBindings reference users/groups that must exist on the dev cluster. |

### Option B: OADP / Velero (supported, full backup & restore)

For real backup/restore — including PV data — use **OADP** (OpenShift API for Data Protection, the Red Hat–supported Velero operator):

1. Install the **OADP Operator** from OperatorHub and configure a `DataProtectionApplication` with object storage (S3-compatible bucket).
2. Back up a project:

   ```bash
   velero backup create myapp-backup --include-namespaces <source-project>
   ```

3. Restore into the same or another cluster (with OADP pointed at the same bucket):

   ```bash
   velero restore create --from-backup myapp-backup \
     --namespace-mappings <source-project>:<dev-project>
   ```

`--namespace-mappings` lets you restore a production project into a differently named dev project. OADP also supports PV snapshots or file-system backup (Restic/Kopia) for volume data.

### Option C: GitOps (recommended long-term practice)

Rather than treating the cluster as the source of truth and backing it up, keep manifests/templates **in Git** and have environments sync from it:

- Store Deployments, Services, Routes, ConfigMaps, and Templates in a Git repo.
- Use **OpenShift GitOps (Argo CD)** with one Application per environment (dev/test/prod), pointing at per-environment overlays.
- "Importing into dev" then becomes: create a dev overlay and let Argo CD sync it — reproducible, reviewable, and no export/cleanup step at all.

This is the approach to aim for; Options A/B are fine for one-off migrations or disaster recovery.

### Exporting/sharing Templates specifically

- Project-scoped templates: `oc get template <name> -n <project> -o yaml > mytemplate.yaml`
- Make a template available to a dev project: `oc create -f mytemplate.yaml -n <dev-project>`
- Make it available cluster-wide (admin): `oc create -f mytemplate.yaml -n openshift`
- Generate a template *from* existing objects as a starting point: export the objects (Option A), wrap them in a `kind: Template` with `parameters:`, and replace environment-specific values with `${PARAM}` references.

---

## Part 2: Customizing an Application on OCP

Choose based on how the app is packaged:

### 1. OpenShift Templates (parameterized YAML)

Templates take parameters at instantiation, so one template serves many environments:

```bash
# See what parameters a template accepts
oc process --parameters -f mytemplate.yaml

# Render with dev-specific values and apply
oc process -f mytemplate.yaml \
  -p APP_NAME=myapp-dev -p REPLICAS=1 -p ENVIRONMENT=dev \
  | oc apply -f -

# Or instantiate a template already in the cluster
oc new-app --template=<template-name> -p PARAM=value -n <dev-project>
```

### 2. Kustomize overlays (built into `oc`/`kubectl`)

Keep a common `base/` and per-environment `overlays/` that patch only what differs (replicas, resource limits, env vars, image tags):

```text
myapp/
├── base/                 # shared manifests + kustomization.yaml
└── overlays/
    ├── dev/              # patches: 1 replica, debug logging, small limits
    └── prod/
```

```bash
oc apply -k myapp/overlays/dev
```

This pairs naturally with the GitOps approach in Part 1, Option C.

### 3. Helm charts

If the app ships as a chart, customize via values files:

```bash
helm install myapp ./chart -f values-dev.yaml -n <dev-project>
```

### 4. Direct customization with `oc` (quick, ad-hoc)

```bash
# Environment variables (from literals, ConfigMaps, or Secrets)
oc set env deployment/myapp LOG_LEVEL=debug
oc set env deployment/myapp --from=configmap/myapp-config

# Configuration files via ConfigMap/Secret mounts
oc create configmap myapp-config --from-file=app.properties
oc set volume deployment/myapp --add --type=configmap \
  --configmap-name=myapp-config --mount-path=/opt/app/config

# Resources, replicas, images
oc set resources deployment/myapp --limits=cpu=500m,memory=512Mi
oc scale deployment/myapp --replicas=1
oc set image deployment/myapp myapp=<registry>/myapp:dev

# Probes
oc set probe deployment/myapp --readiness --get-url=http://:8080/health
```

Ad-hoc `oc set`/`oc patch` changes are great for experimenting in dev, but capture the result back into your template/Kustomize/Helm source so it isn't lost — especially if Argo CD is syncing the namespace (it will revert drift).

### 5. Build-time customization (S2I / BuildConfig)

- Set build-time env vars: `oc set env bc/myapp NPM_MIRROR=<url>`
- S2I assemble/run script overrides in `.s2i/bin/` in the app repo
- Custom Dockerfile builds via a `BuildConfig` with `dockerStrategy`

### 6. Routes and TLS

```bash
oc create route edge myapp --service=myapp --hostname=myapp-dev.apps.<cluster-domain>
```

Let dev clusters auto-generate hostnames where possible so exports/overlays stay portable.

---

## TL;DR

- **Yes**, projects and templates can be backed up and imported into dev: `oc get ... -o yaml` + cleanup + `oc apply` for configuration only; **OADP/Velero** (with `--namespace-mappings`) when you also need PV data or a supported restore path.
- **Long term**, keep manifests and templates in Git and sync per-environment overlays with **OpenShift GitOps (Argo CD)** instead of exporting from clusters.
- **Customize apps** with template parameters (`oc process -p`), Kustomize overlays (`oc apply -k`), Helm values files, or ad-hoc `oc set env/resources/volume` — and fold ad-hoc changes back into source control.
