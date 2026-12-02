#!/usr/bin/env bash
# Builds the starting state for lab 12. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
kubectl delete ns lab-12-dev lab-12-prod lab-12-helm --ignore-not-found >/dev/null
info "lab-12 is ready"
