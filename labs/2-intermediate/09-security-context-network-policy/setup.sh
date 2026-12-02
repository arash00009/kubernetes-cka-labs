#!/usr/bin/env bash
# Builds the starting state for lab 09. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-09
for t in frontend:80 api:8080 db:5432; do
  n=${t%%:*}; p=${t##*:}
  kubectl -n lab-09 run "$n" --image=registry.k8s.io/e2e-test-images/agnhost:2.53 --labels="tier=$n" --port="$p" -- /agnhost netexec --http-port="$p" >/dev/null
  kubectl -n lab-09 expose pod "$n" --port="$p" >/dev/null
done
info "lab-09 is ready. Note: kind's default CNI (kindnet) enforces NetworkPolicy from kind v0.24."
