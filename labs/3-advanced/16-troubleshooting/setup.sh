#!/usr/bin/env bash
# Builds the starting state for lab 16. Safe to run again: it resets the lab.
source "$(dirname "$0")/../../../scripts/lib.sh"
reset_ns lab-16
kubectl -n lab-16 create deployment checkout --image=nginx:1.27 >/dev/null
kubectl -n lab-16 patch deploy checkout --type=json -p='[{"op":"add","path":"/spec/template/spec/containers/0/readinessProbe","value":{"httpGet":{"path":"/","port":8081},"periodSeconds":3}}]' >/dev/null
kubectl -n lab-16 create deployment orders --image=nginx:1.27 >/dev/null
kubectl -n lab-16 create service clusterip orders --tcp=80:8080 >/dev/null
kubectl -n lab-16 run reports --image=nginx:1.27 --overrides='{"spec":{"nodeSelector":{"disk":"nvme"}}}' >/dev/null
kubectl -n lab-16 create deployment cache --image=redis:7 >/dev/null
kubectl -n lab-16 patch deploy cache --type=json -p='[{"op":"add","path":"/spec/template/spec/containers/0/command","value":["redis-server","--maxmemory","lots"]}]' >/dev/null
info "Incidents created in lab-16. Good luck."
