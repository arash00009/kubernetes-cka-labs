# Lab 13 · Node maintenance: drain, cordon and PodDisruptionBudgets

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🔴 Advanced · **CKA domain:** Cluster Architecture (25 %) · **Time box:** ~40 min · **Status:** ⏳ Planned

## Why this matters
Nodes get patched and replaced all the time. Doing it without downtime is a core admin skill.

## Scenario
Patch worker 1 without taking the app in `lab-13` down.

## Tasks
1. Create a PodDisruptionBudget `web-pdb` for Deployment `web` (minAvailable 2).
2. Drain `cka-worker` (ignore DaemonSets) and watch the PDB keep the app available. Save the drain output to `lab-13/evidence/drain.txt`.
3. Explain why `orphan` blocks the drain and how you handled it.
4. Uncordon the node and rebalance `web` with a rollout restart.
5. Cordon `cka-worker2` and confirm that new pods avoid it. Then uncordon it.

## How to run
```bash
make lab L=13        # build the starting state
# ...solve the tasks...
make verify L=13     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=13` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/
- https://kubernetes.io/docs/tasks/run-application/configure-pdb/
