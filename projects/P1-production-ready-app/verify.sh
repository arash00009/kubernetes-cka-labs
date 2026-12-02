#!/usr/bin/env bash
# Checks the capstone against its requirements.
source "$(dirname "$0")/../../scripts/lib.sh"
cd "$(dirname "$0")/../.." || exit 1
title "P1 · Production-ready app"
check "ResourceQuota and LimitRange exist" 'kubectl -n p1-shop get resourcequota,limitrange --no-headers | grep -q .'
check "shop has 3 ready replicas" '[ "$(jp -n p1-shop deploy shop "{.status.readyReplicas}")" -ge 3 ]'
check "shop has requests, limits and both probes" 'kubectl -n p1-shop get deploy shop -o json | grep -q readinessProbe && kubectl -n p1-shop get deploy shop -o json | grep -q livenessProbe && kubectl -n p1-shop get deploy shop -o json | grep -q limits'
check "shop runs as non-root with read-only root fs" 'kubectl -n p1-shop get deploy shop -o json | grep -q "\"runAsNonRoot\": true" && kubectl -n p1-shop get deploy shop -o json | grep -q "\"readOnlyRootFilesystem\": true"'
check "shop pods are on different nodes" '[ "$(kubectl -n p1-shop get pods -l app=shop -o jsonpath="{.items[*].spec.nodeName}" | tr " " "\n" | sort -u | grep -c .)" -ge 2 ]'
check "PDB minAvailable 2" '[ "$(kubectl -n p1-shop get pdb -o jsonpath="{.items[0].spec.minAvailable}")" = 2 ]'
check "HPA 3..6" '[ "$(kubectl -n p1-shop get hpa -o jsonpath="{.items[0].spec.minReplicas} {.items[0].spec.maxReplicas}")" = "3 6" ]'
check "Default-deny NetworkPolicy exists" '[ "$(kubectl -n p1-shop get netpol -o jsonpath="{.items[?(@.spec.podSelector=={})].metadata.name}")" != "" ] || kubectl -n p1-shop get netpol -o json | grep -q "\"podSelector\": {}"'
check "ServiceAccount does not automount a token" 'kubectl -n p1-shop get sa -o json | grep -q "\"automountServiceAccountToken\": false"'
check "Drain evidence saved" '[ -n "$(ls projects/P1-production-ready-app/evidence/ 2>/dev/null | grep -v gitkeep)" ]'
summary
