# Lab 09 · Security contexts and NetworkPolicies

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟡 Intermediate · **CKA domain:** Services & Networking (20 %) · **Time box:** ~50 min · **Status:** ⏳ Planned

## Why this matters
Containers should not run as root, and pods should only talk to what they need.

## Scenario
A three-tier app (frontend, api, db) runs in `lab-09` with no restrictions. Lock it down.

## Tasks
1. Create pod `secure` (busybox:1.36, `sleep 3600`) that runs as user 1000, group 3000, with a read-only root filesystem, no privilege escalation and all capabilities dropped.
2. Apply a default-deny ingress policy `default-deny` in `lab-09`.
3. Allow `frontend` -> `api` on TCP 8080 and `api` -> `db` on TCP 5432 only (policies `allow-frontend-api` and `allow-api-db`).
4. Prove it: frontend can reach api, frontend can NOT reach db. Save the commands and output to `lab-09/evidence/connectivity.txt`.

## How to run
```bash
make lab L=09        # build the starting state
# ...solve the tasks...
make verify L=09     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=09` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
- https://kubernetes.io/docs/concepts/services-networking/network-policies/
