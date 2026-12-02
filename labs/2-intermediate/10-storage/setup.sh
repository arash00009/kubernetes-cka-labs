#!/usr/bin/env bash
# Builds the starting state for lab 10. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-10
kubectl delete pv pv-log --ignore-not-found >/dev/null
kubectl delete sc fast --ignore-not-found >/dev/null
info "lab-10 is ready"
