#!/usr/bin/env bash
# Builds the starting state for lab 14. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
kubectl delete ns lab-14 --ignore-not-found >/dev/null
info "lab-14 is ready. Hint: kubectl -n kube-system get pod etcd-$CP -o yaml | grep -e cert -e key -e listen-client"
