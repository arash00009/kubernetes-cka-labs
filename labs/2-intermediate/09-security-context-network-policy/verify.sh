#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 09 · Security contexts and NetworkPolicies"
check "secure runs as 1000 with readOnlyRootFilesystem" '[ "$(jp -n lab-09 pod secure "{.spec.securityContext.runAsUser}{.spec.containers[0].securityContext.runAsUser} {.spec.containers[0].securityContext.readOnlyRootFilesystem}")" = "1000 true" ]'
check "secure drops ALL capabilities" 'kubectl -n lab-09 get pod secure -o json | grep -A2 drop | grep -q ALL'
check "default-deny selects all pods" '[ "$(jp -n lab-09 netpol default-deny "{.spec.podSelector}")" = "{}" ]'
check "frontend reaches api" 'kubectl -n lab-09 exec frontend -- /agnhost connect api:8080 --timeout=3s'
check "frontend can NOT reach db" '! kubectl -n lab-09 exec frontend -- /agnhost connect db:5432 --timeout=3s'
check "api reaches db" 'kubectl -n lab-09 exec api -- /agnhost connect db:5432 --timeout=3s'
check "Connectivity evidence saved" '[ -s labs/2-intermediate/09-security-context-network-policy/evidence/connectivity.txt ]'
summary
