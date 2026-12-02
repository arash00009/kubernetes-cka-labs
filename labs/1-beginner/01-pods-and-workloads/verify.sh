#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 01 · Pods, ReplicaSets and Deployments"
check "Pod nginx runs nginx:1.27" '[ "$(jp -n lab-01 pod nginx "{.spec.containers[0].image}")" = "nginx:1.27" ]'
check "Pod redis uses redis:7 and is Ready" '[ "$(jp -n lab-01 pod redis "{.spec.containers[0].image}")" = "redis:7" ] && ready -n lab-01 redis'
check "web-rs template uses busybox:1.36" '[ "$(jp -n lab-01 rs web-rs "{.spec.template.spec.containers[0].image}")" = "busybox:1.36" ]'
check "All web-rs pods run busybox:1.36" '[ -z "$(kubectl -n lab-01 get pods -l app=web-rs -o jsonpath="{.items[*].spec.containers[0].image}" | tr " " "\n" | grep -vx busybox:1.36)" ]'
check "web-rs has 4 replicas" '[ "$(jp -n lab-01 rs web-rs "{.spec.replicas}")" = "4" ]'
check "Deployment frontend has 3 replicas" '[ "$(jp -n lab-01 deploy frontend "{.spec.replicas}")" = "3" ]'
check "frontend was rolled back to nginx:1.27" '[ "$(jp -n lab-01 deploy frontend "{.spec.template.spec.containers[0].image}")" = "nginx:1.27" ] && [ "$(jp -n lab-01 deploy frontend "{.metadata.annotations.deployment\.kubernetes\.io/revision}")" -ge 3 ]'
summary
