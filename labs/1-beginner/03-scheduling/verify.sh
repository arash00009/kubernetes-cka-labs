#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 03 · Labels, taints, tolerations and node affinity"
check "cka-worker has disk=ssd" '[ "$(jp node "$W1" "{.metadata.labels.disk}")" = "ssd" ]'
check "fast uses required nodeAffinity on disk=ssd" 'kubectl -n lab-03 get pod fast -o json | grep -q "requiredDuringSchedulingIgnoredDuringExecution" && kubectl -n lab-03 get pod fast -o json | grep -q "\"disk\""'
check "fast runs on cka-worker" '[ "$(jp -n lab-03 pod fast "{.spec.nodeName}")" = "$W1" ]'
check "blue tolerates team=blue" '[ "$(jp -n lab-03 pod blue "{.spec.tolerations[?(@.key==\"team\")].value}")" = "blue" ]'
check "blue runs on cka-worker2" '[ "$(jp -n lab-03 pod blue "{.spec.nodeName}")" = "$W2" ]'
check "spread uses podAntiAffinity" 'kubectl -n lab-03 get deploy spread -o json | grep -q podAntiAffinity'
check "spread pods are on different nodes" '[ "$(kubectl -n lab-03 get pods -l app=spread -o jsonpath="{.items[*].spec.nodeName}" | tr " " "\n" | sort -u | grep -c .)" -ge 2 ]'
check "prod-db.txt lists db-a and db-d only" 'f=labs/1-beginner/03-scheduling/evidence/prod-db.txt; grep -q db-a "$f" && grep -q db-d "$f" && ! grep -q db-b "$f" && ! grep -q db-c "$f"'
summary
