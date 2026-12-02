#!/usr/bin/env bash
# Resets the capstone namespace.
source "$(dirname "$0")/../../scripts/lib.sh"
kubectl delete ns p1-shop --ignore-not-found --wait=true >/dev/null 2>&1
info "p1-shop removed. Deploy with: make solve L=P1"
