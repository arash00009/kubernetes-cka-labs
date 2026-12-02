#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 15 · Install and upgrade a cluster with kubeadm"
check "Runbook evidence exists" '[ -n "$(ls labs/3-advanced/15-kubeadm-install-upgrade/evidence/ 2>/dev/null)" ]'
summary
