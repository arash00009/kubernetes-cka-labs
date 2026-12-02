# Lab 05 · Logging and monitoring

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟢 Beginner · **CKA domain:** Troubleshooting (30 %) · **Time box:** ~30 min · **Status:** ⏳ Planned

## Why this matters
Before you fix anything you have to see it: logs, events and resource usage.

## Scenario
Several apps in `lab-05` print messages. Find the right information fast and save it as evidence.

## Tasks
1. Pod `payments` writes an error line about a user. Save that user name to `lab-05/evidence/user.txt`.
2. Pod `shop` has two containers. Save the last line of container `db`'s log to `lab-05/evidence/db.txt`.
3. Save the name of the pod in `lab-05` that uses the most CPU (kubectl top) to `lab-05/evidence/top-pod.txt`.
4. Save all Warning events in `lab-05`, sorted by time, to `lab-05/evidence/events.txt`.

## How to run
```bash
make lab L=05        # build the starting state
# ...solve the tasks...
make verify L=05     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=05` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/concepts/cluster-administration/logging/
- https://kubernetes.io/docs/tasks/debug/debug-cluster/resource-metrics-pipeline/
