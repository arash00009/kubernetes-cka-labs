# Kubernetes CKA Labs

Hands-on Kubernetes administration labs, from beginner to advanced, built while preparing for the
**Certified Kubernetes Administrator (CKA)** exam (Kubernetes v1.34). The lab environment and the automatic
checks are in place, and I add my own solution to each lab as I finish it. **Done so far: 0 of 17.**

[![CI](../../actions/workflows/ci.yml/badge.svg)](../../actions/workflows/ci.yml)

> **Honest scope.** These are training labs on a local three-node [kind](https://kind.sigs.k8s.io/) cluster,
> plus one lab on real VMs (kubeadm). A finished lab shows that I can do the task, not that I have run it in production.
> A lab only counts as done when it is marked ✅ below. Those labs are listed in [`completed.txt`](completed.txt)
> and CI rebuilds and verifies them on every push.

## How each lab works

Each lab follows the same loop, the method used by the big CKA courses:

1. **`setup.sh`** builds a starting state, often with something broken on purpose.
2. I solve the tasks in the lab README, first with imperative `kubectl`, then as YAML.
3. **`verify.sh`** checks the live cluster against every task and fails loudly if something is wrong.
4. I commit my solution (`manifests/`, `solve.sh`), evidence (`evidence/`) and notes: how I solved it,
   what I learned and which problems I hit.

```bash
make cluster          # kind cluster: 1 control plane + 2 workers, metrics-server
make lab L=03         # start lab 03
make verify L=03      # check my work
make solve L=03       # rebuild my committed solution from scratch
```

## Progress

Status: ✅ done and verified by CI · 🚧 in progress · ⏳ planned

| # | Lab | Level | CKA domain | Status |
|---|-----|-------|------------|--------|
| 01 | [Pods, ReplicaSets and Deployments](labs/1-beginner/01-pods-and-workloads) | 🟢 Beginner | Workloads & Scheduling | ⏳ |
| 02 | [Namespaces and Services](labs/1-beginner/02-namespaces-and-services) | 🟢 Beginner | Services & Networking | ⏳ |
| 03 | [Labels, taints, tolerations and node affinity](labs/1-beginner/03-scheduling) | 🟢 Beginner | Workloads & Scheduling | ⏳ |
| 04 | [Resources, DaemonSets, static pods and PriorityClasses](labs/1-beginner/04-resources-daemonsets-static-pods) | 🟢 Beginner | Workloads & Scheduling | ⏳ |
| 05 | [Logging and monitoring](labs/1-beginner/05-logging-and-monitoring) | 🟢 Beginner | Troubleshooting | ⏳ |
| 06 | [ConfigMaps, Secrets, commands and rolling updates](labs/2-intermediate/06-config-secrets-rollouts) | 🟡 Intermediate | Workloads & Scheduling | ⏳ |
| 07 | [Multi-container pods, init containers and autoscaling](labs/2-intermediate/07-multi-container-autoscaling) | 🟡 Intermediate | Workloads & Scheduling | ⏳ |
| 08 | [RBAC, ServiceAccounts and users](labs/2-intermediate/08-rbac-serviceaccounts) | 🟡 Intermediate | Cluster Architecture | ⏳ |
| 09 | [Security contexts and NetworkPolicies](labs/2-intermediate/09-security-context-network-policy) | 🟡 Intermediate | Services & Networking | ⏳ |
| 10 | [PersistentVolumes, claims and StorageClasses](labs/2-intermediate/10-storage) | 🟡 Intermediate | Storage | ⏳ |
| 11 | [Ingress and Gateway API](labs/2-intermediate/11-ingress-and-gateway-api) | 🟡 Intermediate | Services & Networking | ⏳ |
| 12 | [Helm and Kustomize](labs/2-intermediate/12-helm-and-kustomize) | 🟡 Intermediate | Cluster Architecture | ⏳ |
| 13 | [Node maintenance: drain, cordon and PDBs](labs/3-advanced/13-cluster-maintenance) | 🔴 Advanced | Cluster Architecture | ⏳ |
| 14 | [etcd backup and restore](labs/3-advanced/14-etcd-backup-restore) | 🔴 Advanced | Cluster Architecture | ⏳ |
| 15 | [Install and upgrade a cluster with kubeadm](labs/3-advanced/15-kubeadm-install-upgrade) | 🔴 Advanced | Cluster Architecture | ⏳ |
| 16 | [Troubleshooting: break and fix](labs/3-advanced/16-troubleshooting) | 🔴 Advanced | Troubleshooting | ⏳ |
| P1 | [Capstone: a production-ready app](projects/P1-production-ready-app) | 🔴 Advanced | All domains | ⏳ |

## Skills covered

| CKA domain (weight) | Where |
|---|---|
| Troubleshooting (30 %) | 05, 16, P1 |
| Cluster Architecture, Installation & Configuration (25 %) | 08, 12, 13, 14, 15 |
| Services & Networking (20 %) | 02, 09, 11 |
| Workloads & Scheduling (15 %) | 01, 03, 04, 06, 07 |
| Storage (10 %) | 10 |

## Related projects

Larger projects where I use the same skills together:

- [Terraform-k8s-platform](https://github.com/arash00009/Terraform-k8s-platform): kind clusters provisioned with Terraform modules, HCP Terraform remote state, dev/prod environments and FluxCD.
- [Flux-observability-platform](https://github.com/arash00009/Flux-observability-platform): a GitOps observability stack (Prometheus, Alertmanager, Loki, Tempo, Grafana, Traefik) reconciled by FluxCD. Thesis project, Cloudist AB 2026.
- [polaris-ai-platform](https://github.com/arash00009/polaris-ai-platform) and [polaris-gitops](https://github.com/arash00009/polaris-gitops): a local platform for delivering and observing AI services, deployed with Argo CD.

## Repository layout

```
kind/cluster.yaml        three-node lab cluster
labs/<level>/<NN-name>/  README.md · setup.sh · verify.sh · manifests/ · solve.sh · evidence/
projects/                capstone projects that combine several labs
scripts/                 shared helpers (lib.sh), cluster setup, lab runner
docs/                    workflow, lab template, learning journal, study plan
completed.txt            labs CI must rebuild and verify
```

## Requirements

Docker, [kind](https://kind.sigs.k8s.io/), kubectl, Helm and `make`. Lab 15 needs two Linux VMs.

## License

MIT. Scenarios and checks were drafted with an AI assistant (Claude) from the
[CKA curriculum](https://github.com/cncf/curriculum) and the [Kubernetes documentation](https://kubernetes.io/docs/).
