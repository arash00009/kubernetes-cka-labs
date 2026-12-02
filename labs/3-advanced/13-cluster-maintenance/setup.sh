#!/usr/bin/env bash
# Builds the starting state for lab 13. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-13
kubectl uncordon "$W1" "$W2" >/dev/null 2>&1 || true
kubectl -n lab-13 create deployment web --image=nginx:1.27 --replicas=3 >/dev/null
kubectl -n lab-13 run orphan --image=nginx:1.27 --overrides="{\"spec\":{\"nodeName\":\"$W1\"}}" >/dev/null
info "lab-13 is ready"
