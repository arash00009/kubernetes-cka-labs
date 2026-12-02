#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 13 · Node maintenance: drain, cordon and PodDisruptionBudgets"
check "web-pdb minAvailable 2" '[ "$(jp -n lab-13 pdb web-pdb "{.spec.minAvailable}")" = 2 ]'
check "drain evidence saved" 'grep -qi drained labs/3-advanced/13-cluster-maintenance/evidence/drain.txt'
check "both workers schedulable again" '[ -z "$(jp node "$W1" "{.spec.unschedulable}")$(jp node "$W2" "{.spec.unschedulable}")" ]'
check "web has 3 ready replicas" '[ "$(jp -n lab-13 deploy web "{.status.readyReplicas}")" = 3 ]'
summary
