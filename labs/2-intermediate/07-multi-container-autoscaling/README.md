# Lab 07 · Multi-container pods, init containers and autoscaling

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟡 Intermediate · **CKA domain:** Workloads & Scheduling (15 %) · **Time box:** ~45 min · **Status:** ⏳ Planned

## Why this matters
Sidecars and init containers are standard patterns, and HPA is how apps handle load.

## Scenario
Build a pod with a sidecar that ships logs, an init step, and an autoscaled Deployment in `lab-07`.

## Tasks
1. Create pod `logger` with container `app` (busybox:1.36) that appends the date to `/var/log/app.log` every 5 s, and a native sidecar `shipper` (initContainer with `restartPolicy: Always`) that runs `tail -F /var/log/app.log`. They share an emptyDir.
2. Create pod `waiter` (nginx:1.27) with an init container `wait-for-db` that waits until the Service `db` in `lab-07` resolves in DNS. Then create Service `db` and watch the pod start.
3. Create Deployment `api` (registry.k8s.io/hpa-example, 1 replica, request cpu 200m) and a Service `api` on port 80.
4. Create an HPA for `api`: 1 to 5 replicas, 50 % CPU. Generate load and save `kubectl get hpa -w` output to `lab-07/evidence/hpa.txt`.

## How to run
```bash
make lab L=07        # build the starting state
# ...solve the tasks...
make verify L=07     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=07` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/concepts/workloads/pods/sidecar-containers/
- https://kubernetes.io/docs/concepts/workloads/pods/init-containers/
- https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/
