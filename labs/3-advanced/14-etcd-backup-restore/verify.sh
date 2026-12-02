#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 14 · etcd backup and restore"
check "before-backup exists after restore" 'kubectl -n lab-14 get cm before-backup'
check "after-backup is gone after restore" '! kubectl -n lab-14 get cm after-backup'
check "snapshot status evidence saved" '[ -s labs/3-advanced/14-etcd-backup-restore/evidence/snapshot-status.txt ]'
summary
