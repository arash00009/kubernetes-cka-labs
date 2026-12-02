#!/usr/bin/env bash
# Creates the local lab cluster and the add-ons some labs need.
set -euo pipefail
cd "$(dirname "$0")/.."

if ! kind get clusters 2>/dev/null | grep -qx cka; then
  kind create cluster --config kind/cluster.yaml
fi
kubectl config use-context kind-cka >/dev/null

echo "› metrics-server (needed for kubectl top and HPA)"
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml >/dev/null
kubectl -n kube-system patch deploy metrics-server --type=json \
  -p='[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]' >/dev/null 2>&1 || true

if [ "${WITH_INGRESS:-0}" = "1" ]; then
  echo "› ingress-nginx (lab 11)"
  kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/main/deploy/static/provider/kind/deploy.yaml >/dev/null
fi

kubectl get nodes
echo "Cluster ready. Start with: make lab L=01"
