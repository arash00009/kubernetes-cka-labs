#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 07 · Multi-container pods, init containers and autoscaling"
check "logger has a native sidecar shipper" '[ "$(jp -n lab-07 pod logger "{.spec.initContainers[?(@.name==\"shipper\")].restartPolicy}")" = "Always" ]'
check "logger shares an emptyDir" 'kubectl -n lab-07 get pod logger -o json | grep -q emptyDir'
check "shipper sees log lines" 'kubectl -n lab-07 logs logger -c shipper --tail=1 | grep -q .'
check "waiter has init container wait-for-db and is Ready" '[ "$(jp -n lab-07 pod waiter "{.spec.initContainers[0].name}")" = "wait-for-db" ] && ready -n lab-07 waiter'
check "api requests 200m CPU" '[ "$(jp -n lab-07 deploy api "{.spec.template.spec.containers[0].resources.requests.cpu}")" = "200m" ]'
check "HPA api 1..5 at 50 %" '[ "$(jp -n lab-07 hpa api "{.spec.minReplicas} {.spec.maxReplicas} {.spec.metrics[0].resource.target.averageUtilization}")" = "1 5 50" ]'
check "HPA evidence saved" '[ -s labs/2-intermediate/07-multi-container-autoscaling/evidence/hpa.txt ]'
summary
