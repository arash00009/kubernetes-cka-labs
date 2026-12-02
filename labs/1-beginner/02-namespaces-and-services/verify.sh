#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 02 · Namespaces and Services"
check "web-svc is ClusterIP 80 -> 8080" '[ "$(jp -n lab-02 svc web-svc "{.spec.type} {.spec.ports[0].port} {.spec.ports[0].targetPort}")" = "ClusterIP 80 8080" ]'
check "web-svc has 2 endpoints" '[ "$(kubectl -n lab-02 get endpointslices -l kubernetes.io/service-name=web-svc -o jsonpath="{.items[*].endpoints[*].addresses[0]}" | wc -w)" -ge 2 ]'
check "web-np uses nodePort 30080" '[ "$(jp -n lab-02 svc web-np "{.spec.type} {.spec.ports[0].nodePort}")" = "NodePort 30080" ]'
check "client pod exists in lab-02-client" 'kubectl -n lab-02-client get pod client'
check "client can reach web-svc.lab-02" 'kubectl -n lab-02-client exec client -- wget -qO- -T3 web-svc.lab-02 '
check "nslookup evidence saved" '[ -s labs/1-beginner/02-namespaces-and-services/evidence/nslookup.txt ]'
check "broken-svc has endpoints" '[ -n "$(kubectl -n lab-02 get endpointslices -l kubernetes.io/service-name=broken-svc -o jsonpath="{.items[*].endpoints[*].addresses[0]}")" ]'
summary
