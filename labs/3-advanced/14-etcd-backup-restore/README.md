# Lab 14 · etcd backup and restore

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🔴 Advanced · **CKA domain:** Cluster Architecture (25 %) · **Time box:** ~60 min · **Status:** ⏳ Planned

## Why this matters
etcd holds the whole cluster state. A backup you have never restored is not a backup.

## Scenario
Take a snapshot, break things, restore, and prove the data came back.

## Tasks
1. Create namespace `lab-14` with ConfigMap `before-backup`.
2. Take an etcd snapshot with etcdctl (find the endpoint and certificate paths in the etcd static pod manifest). Save it as `/var/lib/etcd-backup/snap.db` on the control plane node.
3. Verify the snapshot with `etcdutl snapshot status` and save the output to `lab-14/evidence/snapshot-status.txt`.
4. Create ConfigMap `after-backup`, then restore the snapshot to `/var/lib/etcd-restore` and point the etcd static pod at the new data dir.
5. Prove it: `before-backup` exists and `after-backup` does not. Write the full runbook in the README.

## How to run
```bash
make lab L=14        # build the starting state
# ...solve the tasks...
make verify L=14     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=14` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/#backing-up-an-etcd-cluster
- https://etcd.io/docs/latest/op-guide/recovery/
