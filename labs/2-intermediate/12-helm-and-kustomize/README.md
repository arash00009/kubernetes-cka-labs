# Lab 12 · Helm and Kustomize

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟡 Intermediate · **CKA domain:** Cluster Architecture (25 %) · **Time box:** ~45 min · **Status:** ⏳ Planned

## Why this matters
Nobody deploys real systems with loose YAML. Helm and Kustomize are how manifests are packaged and varied per environment.

## Scenario
Package an app for dev and prod with Kustomize, and manage a third-party chart with Helm.

## Tasks
1. Write a Kustomize base in `manifests/base` (Deployment + Service for nginx:1.27).
2. Create overlays `dev` (1 replica, namespace `lab-12-dev`) and `prod` (3 replicas, namespace `lab-12-prod`, label `env=prod`, a resource limit patch).
3. Apply both overlays with `kubectl apply -k`.
4. Install the bitnami/nginx chart (or another chart) as release `web` in `lab-12-helm` with replicaCount 2, upgrade it to 3, then roll back. Save `helm history web -n lab-12-helm` to `lab-12/evidence/helm.txt`.

## How to run
```bash
make lab L=12        # build the starting state
# ...solve the tasks...
make verify L=12     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=12` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

## How I solved it
<!-- The commands I ran, in order, with a one-line explanation each. Keep it honest: include the dead ends. -->

## What I learned
<!-- 3–5 bullets. What surprised me, what I will do differently next time. -->

## Problems I hit
| Symptom | Root cause | Fix |
|---|---|---|
|  |  |  |

## Exam notes
<!-- Fastest imperative commands, docs page I used, time it took me. -->

## References
- https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/
- https://helm.sh/docs/intro/using_helm/
