# Lab 11 · Ingress and Gateway API

<!-- Status is updated by me when the lab is done. Only labs marked ✅ are in completed.txt and tested by CI. -->
**Level:** 🟡 Intermediate · **CKA domain:** Services & Networking (20 %) · **Time box:** ~60 min · **Status:** ⏳ Planned

## Why this matters
Ingress routes HTTP traffic into the cluster. Gateway API is its successor and is part of the CKA curriculum since 2025.

## Scenario
Two apps (`shop`, `blog`) in `lab-11` need to be reachable on one address by path and host. Run `WITH_INGRESS=1 make cluster` first.

## Tasks
1. Create Ingress `apps` (class nginx): `/shop` -> `shop:80`, `/blog` -> `blog:80`, pathType Prefix.
2. Test it from your machine with `curl localhost:8080/shop` and save the output to `lab-11/evidence/ingress.txt`.
3. Install the Gateway API CRDs and an implementation of your choice (e.g. NGINX Gateway Fabric or Envoy Gateway). Document what you installed and why.
4. Create a Gateway `web` and an HTTPRoute `apps-route` that routes host `shop.local` to `shop` and `blog.local` to `blog`.
5. Migrate the Ingress rules to the HTTPRoute and explain the differences in the README.

## How to run
```bash
make lab L=11        # build the starting state
# ...solve the tasks...
make verify L=11     # automatic checks against the live cluster
```

My solution lives in [`manifests/`](manifests/) (declarative) and [`solve.sh`](solve.sh) (imperative steps), so
`make solve L=11` rebuilds it from scratch. Evidence (command output, screenshots) is in [`evidence/`](evidence/).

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
- https://kubernetes.io/docs/concepts/services-networking/ingress/
- https://gateway-api.sigs.k8s.io/guides/
- https://kubernetes.io/docs/concepts/services-networking/gateway/
