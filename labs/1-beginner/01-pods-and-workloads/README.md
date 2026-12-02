# Lab 01 · Pods, ReplicaSets and Deployments

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟢 Beginner · **CKA domain:** Workloads & Scheduling (15 %) · **Time box:** ~45 min · **Status:** ⏳ Planned

## Why this matters
Everything in Kubernetes ends up as a pod. Knowing how pods, ReplicaSets and Deployments relate is the base for every other lab.

## Scenario
Namespace `lab-01` contains a broken pod and a ReplicaSet with a wrong image. Fix them and create a Deployment the way you would on the exam: imperative commands first, YAML only when needed.

## Tasks
1. Create a pod `nginx` with image `nginx:1.27` in `lab-01`.
2. Pod `redis` runs the misspelled image `redis123`. Change it to `redis:7` so the pod becomes Ready.
3. ReplicaSet `web-rs` uses the image `busybox777`. Fix the template to use `busybox:1.36` and make sure all 3 pods run the new image.
4. Scale `web-rs` to 4 replicas.
5. Create a Deployment `frontend` with image `nginx:1.27` and 3 replicas.
6. Update `frontend` to `nginx:1.27-alpine`, then roll it back to the previous revision.

## How to run
```bash
make lab L=01        # build the starting state
# ...solve the tasks...
make verify L=01     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=01` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/concepts/workloads/pods/
- https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
- https://kubernetes.io/docs/reference/kubectl/quick-reference/
