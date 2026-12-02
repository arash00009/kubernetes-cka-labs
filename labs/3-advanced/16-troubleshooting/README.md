# Lab 16 · Troubleshooting: break and fix

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🔴 Advanced · **CKA domain:** Troubleshooting (30 %) · **Time box:** ~90 min · **Status:** ⏳ Planned

## Why this matters
30 % of the exam and most of the real job. The skill is a calm method, not memorised fixes.

## Scenario
`setup.sh` breaks things on purpose. Fix each one using the method: observe, read events/logs, form a hypothesis, change one thing, verify. Write down each incident like a short postmortem in the README.

## Tasks
1. Incident 1: Deployment `checkout` in `lab-16` never becomes ready.
2. Incident 2: Service `orders` answers with connection refused.
3. Incident 3: Pod `reports` is stuck in Pending.
4. Incident 4: Deployment `cache` restarts over and over (CrashLoopBackOff).
5. Incident 5 (control plane): run `make break-scheduler`, then find out why new pods stay Pending and fix the scheduler manifest.
6. For each incident write: symptom, commands used, root cause, fix, how to prevent it.

## How to run
```bash
make lab L=16        # build the starting state
# ...solve the tasks...
make verify L=16     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=16` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/tasks/debug/debug-application/
- https://kubernetes.io/docs/tasks/debug/debug-cluster/
