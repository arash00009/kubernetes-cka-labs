# Lab 08 · RBAC, ServiceAccounts and users

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟡 Intermediate · **CKA domain:** Cluster Architecture (25 %) · **Time box:** ~50 min · **Status:** ⏳ Planned

## Why this matters
Least privilege is the first thing a security review checks. RBAC is on every CKA exam.

## Scenario
Give a developer, a CI pipeline and an auditor exactly the rights they need.

## Tasks
1. Create Role `developer` in `lab-08` that can get, list, create and delete pods and deployments, and bind it to user `dev-anna`.
2. Create ServiceAccount `ci` in `lab-08` and give it rights to update deployments in `lab-08` only (Role `deployer`, RoleBinding `ci-deployer`).
3. Create ClusterRole `node-reader` (get, list, watch nodes) and bind it to group `auditors`.
4. Create a user certificate for `dev-anna` with a CertificateSigningRequest named `dev-anna`, approve it, and add a kubeconfig context `anna` that uses it. Save `kubectl --context anna auth can-i --list -n lab-08` to `lab-08/evidence/anna.txt`.
5. Prove with `kubectl auth can-i` that `dev-anna` can NOT delete secrets in `lab-08`.

## How to run
```bash
make lab L=08        # build the starting state
# ...solve the tasks...
make verify L=08     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=08` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/reference/access-authn-authz/rbac/
- https://kubernetes.io/docs/reference/access-authn-authz/certificate-signing-requests/
