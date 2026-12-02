# Lab 10 · PersistentVolumes, claims and StorageClasses

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟡 Intermediate · **CKA domain:** Storage (10 %) · **Time box:** ~45 min · **Status:** ⏳ Planned

## Why this matters
Databases and queues need data that survives a pod restart.

## Scenario
Give an app in `lab-10` persistent storage, both static and dynamic.

## Tasks
1. Create PV `pv-log` (100Mi, ReadWriteOnce, hostPath `/tmp/pv-log`, Retain, storageClassName `manual`).
2. Create PVC `claim-log` (50Mi, RWO, storageClassName `manual`) in `lab-10` and confirm it binds to `pv-log`.
3. Create pod `writer` (busybox:1.36) that mounts `claim-log` at `/data` and writes a file. Delete and recreate the pod and show the file is still there.
4. Create StorageClass `fast` (provisioner `rancher.io/local-path`, WaitForFirstConsumer, allowVolumeExpansion true) and a PVC `dyn` (1Gi) using it plus a pod that uses `dyn`.
5. Explain in the README what happens to `pv-log` when `claim-log` is deleted, and why.

## How to run
```bash
make lab L=10        # build the starting state
# ...solve the tasks...
make verify L=10     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=10` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/concepts/storage/persistent-volumes/
- https://kubernetes.io/docs/concepts/storage/storage-classes/
