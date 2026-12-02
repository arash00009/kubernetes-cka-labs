#!/usr/bin/env bash
# Builds the starting state for lab 08. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-08
kubectl delete clusterrole node-reader --ignore-not-found >/dev/null
kubectl delete clusterrolebinding node-reader --ignore-not-found >/dev/null
info "lab-08 is ready"
