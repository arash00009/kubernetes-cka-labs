#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 10 · PersistentVolumes, claims and StorageClasses"
check "pv-log is Retain / manual" '[ "$(jp pv pv-log "{.spec.persistentVolumeReclaimPolicy} {.spec.storageClassName}")" = "Retain manual" ]'
check "claim-log is Bound to pv-log" '[ "$(jp -n lab-10 pvc claim-log "{.status.phase} {.spec.volumeName}")" = "Bound pv-log" ]'
check "writer mounts claim-log at /data" '[ "$(jp -n lab-10 pod writer "{.spec.containers[0].volumeMounts[0].mountPath}")" = "/data" ]'
check "StorageClass fast is WaitForFirstConsumer" '[ "$(jp sc fast "{.volumeBindingMode} {.allowVolumeExpansion}")" = "WaitForFirstConsumer true" ]'
check "dyn is Bound" '[ "$(jp -n lab-10 pvc dyn "{.status.phase}")" = Bound ]'
summary
