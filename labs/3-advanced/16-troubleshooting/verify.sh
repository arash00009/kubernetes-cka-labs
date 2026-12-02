#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 16 · Troubleshooting: break and fix"
check "checkout is ready" '[ "$(jp -n lab-16 deploy checkout "{.status.readyReplicas}")" = 1 ]'
check "orders targets port 80" '[ "$(jp -n lab-16 svc orders "{.spec.ports[0].targetPort}")" = 80 ]'
check "reports is Running" '[ "$(jp -n lab-16 pod reports "{.status.phase}")" = Running ]'
check "cache is ready" '[ "$(jp -n lab-16 deploy cache "{.status.readyReplicas}")" = 1 ]'
check "scheduler is running" 'kubectl -n kube-system get pod "kube-scheduler-$CP" -o jsonpath="{.status.phase}" | grep -q Running'
summary
