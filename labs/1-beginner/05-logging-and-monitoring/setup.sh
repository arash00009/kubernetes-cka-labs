#!/usr/bin/env bash
# Builds the starting state for lab 05. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-05
kubectl -n lab-05 run payments --image=busybox:1.36 -- sh -c 'echo "ERROR user=anna.k payment declined"; sleep 3600' >/dev/null
cat <<'Y' | kubectl apply -f - >/dev/null
apiVersion: v1
kind: Pod
metadata: {name: shop, namespace: lab-05}
spec:
  containers:
  - {name: web, image: nginx:1.27}
  - {name: db, image: busybox:1.36, command: ["sh", "-c", "echo starting; echo order 4711 stored; sleep 3600"]}
Y
kubectl -n lab-05 run burner --image=busybox:1.36 -- sh -c 'while true; do :; done' >/dev/null
kubectl -n lab-05 run missing --image=does-not-exist:1.0 >/dev/null
info "lab-05 is ready. Give metrics-server a minute before kubectl top."
