#!/usr/bin/env bash
# Builds the starting state for lab 04. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-04
kubectl delete priorityclass high-priority --ignore-not-found >/dev/null
docker exec "$CP" rm -f /etc/kubernetes/manifests/static-web.yaml 2>/dev/null || true
info "lab-04 is ready"
