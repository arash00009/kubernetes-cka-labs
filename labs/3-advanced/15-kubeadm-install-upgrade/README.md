# Lab 15 · Install and upgrade a cluster with kubeadm

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🔴 Advanced · **CKA domain:** Cluster Architecture (25 %) · **Time box:** ~180 min · **Status:** ⏳ Planned

## Why this matters
kind hides the installation. The exam and real on-prem work do not. This lab is done on real VMs.

## Scenario
Build a 1 + 1 node cluster with kubeadm on two VMs (Multipass, Vagrant, a cloud provider or killercoda.com), then upgrade it one minor version. kind cannot do this, so the proof is a terminal log and screenshots in `evidence/`.

## Tasks
1. Prepare both nodes: containerd, kernel modules, sysctl, swap off, kubeadm/kubelet/kubectl from pkgs.k8s.io.
2. `kubeadm init` on the control plane with a pod CIDR, install a CNI (Calico or Cilium), and `kubeadm join` the worker.
3. Upgrade the control plane one minor version: kubeadm, `kubeadm upgrade plan/apply`, drain, kubelet + kubectl, restart kubelet, uncordon.
4. Upgrade the worker with `kubeadm upgrade node`.
5. Check certificate expiry with `kubeadm certs check-expiration` and save it to evidence.
6. Write the full runbook in the README, including every error you hit and how you fixed it.

## How to run
```bash
make lab L=15        # build the starting state
# ...solve the tasks...
make verify L=15     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=15` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/
- https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/
