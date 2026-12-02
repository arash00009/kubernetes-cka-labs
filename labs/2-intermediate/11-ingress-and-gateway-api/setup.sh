#!/usr/bin/env bash
# Builds the starting state for lab 11. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-11
for a in shop blog; do
  kubectl -n lab-11 create deployment "$a" --image=registry.k8s.io/e2e-test-images/agnhost:2.53 -- /agnhost netexec --http-port=80 >/dev/null
  kubectl -n lab-11 expose deployment "$a" --port=80 >/dev/null
done
info "lab-11 is ready"
