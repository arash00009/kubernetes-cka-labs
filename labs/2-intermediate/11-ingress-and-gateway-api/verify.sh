#!/usr/bin/env bash
# Checks the live cluster against the tasks in README.md.
source "$(dirname "$0")/../../../scripts/lib.sh"
cd "$(dirname "$0")/../../.." || exit 1
title "Lab 11 · Ingress and Gateway API"
check "Ingress apps uses class nginx" '[ "$(jp -n lab-11 ingress apps "{.spec.ingressClassName}")" = nginx ]'
check "Ingress routes /shop and /blog" 'kubectl -n lab-11 get ingress apps -o json | grep -q "/shop" && kubectl -n lab-11 get ingress apps -o json | grep -q "/blog"'
check "Gateway API CRDs installed" 'kubectl get crd httproutes.gateway.networking.k8s.io'
check "HTTPRoute apps-route has both hosts" 'kubectl -n lab-11 get httproute apps-route -o json | grep -q shop.local && kubectl -n lab-11 get httproute apps-route -o json | grep -q blog.local'
check "Ingress evidence saved" '[ -s labs/2-intermediate/11-ingress-and-gateway-api/evidence/ingress.txt ]'
summary
