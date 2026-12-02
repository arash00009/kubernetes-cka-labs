# Lab 04 · Resources, DaemonSets, static pods and PriorityClasses

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟢 Beginner · **CKA domain:** Workloads & Scheduling (15 %) · **Time box:** ~50 min · **Status:** ⏳ Planned

## Why this matters
Requests and limits decide where pods fit and who gets killed first. DaemonSets and static pods are how the cluster itself runs.

## Scenario
Namespace `lab-04` needs guard rails, a node agent and a priority setup.

## Tasks
1. Create pod `limited` (nginx:1.27) with requests cpu 100m / memory 64Mi and limits cpu 200m / memory 128Mi.
2. Create a LimitRange `defaults` in `lab-04` giving containers a default request of cpu 50m and memory 32Mi.
3. Create a ResourceQuota `quota` in `lab-04`: max 10 pods, requests.cpu 2, limits.memory 2Gi.
4. Create a DaemonSet `node-agent` (busybox:1.36, `sleep 3600`) that runs on every node, including the control plane.
5. Create a PriorityClass `high-priority` with value 100000 and a pod `important` (nginx:1.27) in `lab-04` that uses it.
6. Create a static pod `static-web` (nginx:1.27) on the control plane node. On kind: `docker exec -it cka-control-plane bash` and write the manifest to `/etc/kubernetes/manifests/`.

## How to run
```bash
make lab L=04        # build the starting state
# ...solve the tasks...
make verify L=04     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=04` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/
- https://kubernetes.io/docs/tasks/configure-pod-container/static-pod/
