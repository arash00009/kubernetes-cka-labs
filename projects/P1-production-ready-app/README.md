# P1 · Capstone: a production-ready app

**Level:** 🔴 Advanced · **CKA domains:** all · **Status:** ⏳ Planned

## Goal
Take a plain Deployment and make it ready for production, using everything from labs 01–16.
The result is one Kustomize base with `dev` and `prod` overlays that `make solve L=P1` deploys from scratch.

## Requirements
1. Namespace `p1-shop` with a ResourceQuota and a LimitRange.
2. Deployment `shop` (3 replicas in prod) with requests and limits, readiness and liveness probes,
   a non-root security context with a read-only root filesystem, and pod anti-affinity across nodes.
3. Configuration from a ConfigMap and a Secret. No secrets committed in plain text (document how they are created).
4. A PodDisruptionBudget (minAvailable 2) and an HPA (3–6 replicas, 60 % CPU).
5. A ClusterIP Service and an Ingress or HTTPRoute.
6. NetworkPolicies: default deny, allow only ingress controller → shop and shop → DNS.
7. A ServiceAccount with no token automount and only the RBAC it needs (none, if possible).
8. Drain a worker while a load test runs and show that no request failed. Save the output in `evidence/`.

## Architecture
<!-- A diagram and a short explanation of every decision. -->

## Decisions
| Decision | Why | Alternative I rejected |
|---|---|---|
|  |  |  |

## Results
<!-- What I measured, what broke, what I changed. -->
