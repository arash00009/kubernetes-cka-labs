#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 08 · RBAC, ServiceAccounts and users"
check "dev-anna can create deployments in lab-08" '[ "$(kubectl auth can-i create deployments -n lab-08 --as dev-anna)" = yes ]'
check "dev-anna can delete pods in lab-08" '[ "$(kubectl auth can-i delete pods -n lab-08 --as dev-anna)" = yes ]'
check "dev-anna can NOT delete secrets" '[ "$(kubectl auth can-i delete secrets -n lab-08 --as dev-anna)" = no ]'
check "ci can update deployments in lab-08" '[ "$(kubectl auth can-i update deployments -n lab-08 --as system:serviceaccount:lab-08:ci)" = yes ]'
check "ci can NOT update deployments in default" '[ "$(kubectl auth can-i update deployments -n default --as system:serviceaccount:lab-08:ci)" = no ]'
check "group auditors can list nodes" '[ "$(kubectl auth can-i list nodes --as someone --as-group auditors)" = yes ]'
check "CSR for dev-anna approved" '[ "$(jp csr dev-anna "{.status.conditions[0].type}")" = Approved ]'
check "anna.txt evidence saved" '[ -s labs/2-intermediate/08-rbac-serviceaccounts/evidence/anna.txt ]'
summary
