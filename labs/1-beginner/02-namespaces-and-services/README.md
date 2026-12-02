# Lab 02 · Namespaces and Services

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟢 Beginner · **CKA domain:** Services & Networking (20 %) · **Time box:** ~40 min · **Status:** ⏳ Planned

## Why this matters
Services give pods a stable address. Most exam troubleshooting tasks end with a Service that has no endpoints.

## Scenario
An app runs in `lab-02`. Expose it in three ways and prove that DNS works across namespaces.

## Tasks
1. Expose Deployment `web` (port 8080) as a ClusterIP Service `web-svc` on port 80, targetPort 8080.
2. Create a NodePort Service `web-np` for `web`: port 80, targetPort 8080, nodePort 30080.
3. Create namespace `lab-02-client` and a pod `client` (busybox:1.36, `sleep 3600`) in it.
4. From `client`, resolve `web-svc.lab-02` with nslookup and save the output to `lab-02/evidence/nslookup.txt` in this repo.
5. Service `broken-svc` has no endpoints. Find out why and fix it without touching the Deployment.

## How to run
```bash
make lab L=02        # build the starting state
# ...solve the tasks...
make verify L=02     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=02` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/concepts/services-networking/service/
- https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/
