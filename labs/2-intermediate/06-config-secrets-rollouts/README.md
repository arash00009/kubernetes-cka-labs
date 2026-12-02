# Lab 06 · ConfigMaps, Secrets, commands and rolling updates

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟡 Intermediate · **CKA domain:** Workloads & Scheduling (15 %) · **Time box:** ~50 min · **Status:** ⏳ Planned

## Why this matters
Real apps need configuration, secrets and zero-downtime releases.

## Scenario
Release a configurable app in `lab-06` and control how it rolls out.

## Tasks
1. Create ConfigMap `app-config` with `APP_COLOR=blue` and `APP_MODE=prod`.
2. Create Secret `db-secret` with `DB_USER=app` and `DB_PASSWORD=S3cr3t!`.
3. Create Deployment `app` (busybox:1.36, 2 replicas) that runs `sh -c 'env; sleep 3600'`, loads all keys from `app-config` with envFrom, and gets `DB_PASSWORD` from the Secret as env var `PASSWORD`.
4. Mount `app-config` as files at `/etc/app` in the same Deployment.
5. Set the rollout strategy of `app` to RollingUpdate with maxSurge 1 and maxUnavailable 0.
6. Change `APP_COLOR` to `green` and restart the Deployment so the pods pick it up. Record the steps in the README.

## How to run
```bash
make lab L=06        # build the starting state
# ...solve the tasks...
make verify L=06     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=06` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/concepts/configuration/configmap/
- https://kubernetes.io/docs/concepts/configuration/secret/
- https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#rolling-update-deployment
