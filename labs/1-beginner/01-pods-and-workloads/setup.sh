#!/usr/bin/env bash
# Builds the starting state for lab 01. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-01
kubectl -n lab-01 run redis --image=redis123 >/dev/null
cat <<'Y' | kubectl apply -f - >/dev/null
apiVersion: apps/v1
kind: ReplicaSet
metadata: {name: web-rs, namespace: lab-01}
spec:
  replicas: 3
  selector: {matchLabels: {app: web-rs}}
  template:
    metadata: {labels: {app: web-rs}}
    spec:
      containers:
      - name: busybox
        image: busybox777
        command: ["sh", "-c", "sleep 3600"]
Y
info "lab-01 is ready: kubectl -n lab-01 get all"
