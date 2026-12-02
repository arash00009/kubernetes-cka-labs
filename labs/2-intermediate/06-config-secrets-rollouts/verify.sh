#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 06 · ConfigMaps, Secrets, commands and rolling updates"
check "app-config has APP_COLOR=green and APP_MODE=prod" '[ "$(jp -n lab-06 cm app-config "{.data.APP_COLOR} {.data.APP_MODE}")" = "green prod" ]'
check "db-secret has DB_PASSWORD" '[ "$(jp -n lab-06 secret db-secret "{.data.DB_PASSWORD}" | base64 -d)" = "S3cr3t!" ]'
check "app uses envFrom app-config" '[ "$(jp -n lab-06 deploy app "{.spec.template.spec.containers[0].envFrom[0].configMapRef.name}")" = "app-config" ]'
check "PASSWORD comes from db-secret" 'kubectl -n lab-06 get deploy app -o json | grep -q secretKeyRef'
check "app-config mounted at /etc/app" '[ "$(jp -n lab-06 deploy app "{.spec.template.spec.containers[0].volumeMounts[0].mountPath}")" = "/etc/app" ]'
check "maxSurge 1 / maxUnavailable 0" '[ "$(jp -n lab-06 deploy app "{.spec.strategy.rollingUpdate.maxSurge} {.spec.strategy.rollingUpdate.maxUnavailable}")" = "1 0" ]'
check "Running pods see APP_COLOR=green" 'p=$(kubectl -n lab-06 get pods -l app=app -o name | head -1); kubectl -n lab-06 exec "$p" -- env | grep -q APP_COLOR=green'
summary
