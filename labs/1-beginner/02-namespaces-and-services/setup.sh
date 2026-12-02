#!/usr/bin/env bash
# Builds the starting state for lab 02. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-02
kubectl -n lab-02 create deployment web --image=registry.k8s.io/e2e-test-images/agnhost:2.53 --replicas=2 -- /agnhost netexec --http-port=8080 >/dev/null
kubectl -n lab-02 create service clusterip broken-svc --tcp=80:8080 >/dev/null
kubectl -n lab-02 patch svc broken-svc -p '{"spec":{"selector":{"app":"wbe"}}}' >/dev/null
kubectl delete ns lab-02-client --ignore-not-found >/dev/null
info "lab-02 is ready: kubectl -n lab-02 get deploy,svc,ep"
