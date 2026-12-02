#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 12 · Helm and Kustomize"
check "dev overlay: 1 replica" '[ "$(jp -n lab-12-dev deploy -l app=web "{.items[0].spec.replicas}")" = 1 ]'
check "prod overlay: 3 replicas with env=prod" '[ "$(jp -n lab-12-prod deploy -l env=prod "{.items[0].spec.replicas}")" = 3 ]'
check "Helm release web exists" 'helm status web -n lab-12-helm'
check "Helm history has a rollback" 'helm history web -n lab-12-helm | grep -qi rollback'
summary
