#!/usr/bin/env bash
# Builds the starting state for lab 03. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-03
reset_ns lab-03-data
kubectl label node "$W1" disk- >/dev/null 2>&1 || true
kubectl taint node "$W2" team- >/dev/null 2>&1 || true
kubectl taint node "$W2" team=blue:NoSchedule >/dev/null
for p in "a env=prod,tier=db" "b env=dev,tier=db" "c env=prod,tier=web" "d env=prod,tier=db"; do
  set -- $p; kubectl -n lab-03-data run "db-$1" --image=busybox:1.36 --labels="$2" -- sleep 3600 >/dev/null
done
info "lab-03 is ready. Note: $W2 is tainted team=blue:NoSchedule"
