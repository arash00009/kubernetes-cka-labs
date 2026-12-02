# Lab 03 · Labels, taints, tolerations and node affinity

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟢 Beginner · **CKA domain:** Workloads & Scheduling (15 %) · **Time box:** ~50 min · **Status:** ⏳ Planned

## Why this matters
Placing pods on the right nodes is daily work: GPU nodes, dedicated nodes, spreading replicas. The exam tests taints, tolerations and affinity every time.

## Scenario
Worker 2 is reserved for a special team and is tainted. Place workloads correctly.

## Tasks
1. Label worker 1 (`cka-worker`) with `disk=ssd`.
2. Create pod `fast` (nginx:1.27) in `lab-03` that must run on a node with `disk=ssd` (use nodeAffinity, not nodeName).
3. Worker 2 has the taint `team=blue:NoSchedule`. Create pod `blue` (nginx:1.27) in `lab-03` that tolerates it and runs on worker 2.
4. Create Deployment `spread` (nginx:1.27, 2 replicas) whose pods never land on the same node (podAntiAffinity on hostname).
5. Find all pods in `lab-03-data` with labels `env=prod` and `tier=db` and write their names to `lab-03/evidence/prod-db.txt`.

## How to run
```bash
make lab L=03        # build the starting state
# ...solve the tasks...
make verify L=03     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=03` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/
- https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/
