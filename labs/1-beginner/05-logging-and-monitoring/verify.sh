#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 05 · Logging and monitoring"
check "user.txt contains anna.k" 'grep -q anna.k labs/1-beginner/05-logging-and-monitoring/evidence/user.txt'
check "db.txt contains the last db log line" 'grep -q "order 4711 stored" labs/1-beginner/05-logging-and-monitoring/evidence/db.txt'
check "top-pod.txt names burner" 'grep -q burner labs/1-beginner/05-logging-and-monitoring/evidence/top-pod.txt'
check "events.txt has Warning events" 'grep -q Warning labs/1-beginner/05-logging-and-monitoring/evidence/events.txt'
summary
