#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 04 · Resources, DaemonSets, static pods and PriorityClasses"
check "limited has requests and limits" '[ "$(jp -n lab-04 pod limited "{.spec.containers[0].resources.requests.cpu} {.spec.containers[0].resources.limits.memory}")" = "100m 128Mi" ]'
check "LimitRange defaults exists with 50m default request" '[ "$(jp -n lab-04 limitrange defaults "{.spec.limits[0].defaultRequest.cpu}")" = "50m" ]'
check "ResourceQuota allows 10 pods" '[ "$(jp -n lab-04 resourcequota quota "{.spec.hard.pods}")" = "10" ]'
check "node-agent runs on all 3 nodes" '[ "$(jp -n lab-04 ds node-agent "{.status.numberReady}")" = "$(kubectl get nodes --no-headers | wc -l)" ]'
check "PriorityClass high-priority = 100000" '[ "$(jp priorityclass high-priority "{.value}")" = "100000" ]'
check "important uses high-priority" '[ "$(jp -n lab-04 pod important "{.spec.priorityClassName}")" = "high-priority" ]'
check "static-web mirror pod exists" 'kubectl get pods -A --no-headers | grep -q "static-web-$CP"'
summary
