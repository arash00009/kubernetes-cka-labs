#!/usr/bin/env bash
# Shared helpers for setup.sh and verify.sh in every lab.
# Node names match kind/cluster.yaml. Override them to run a lab on another cluster:
#   CP=controlplane W1=node01 W2=node02 ./verify.sh
set -uo pipefail

CP="${CP:-cka-control-plane}"
W1="${W1:-cka-worker}"
W2="${W2:-cka-worker2}"
export CP W1 W2

PASS=0
FAIL=0
if [ -t 1 ]; then G=$'\e[32m'; R=$'\e[31m'; Y=$'\e[33m'; B=$'\e[1m'; N=$'\e[0m'; else G=''; R=''; Y=''; B=''; N=''; fi

# check "description" 'shell test that returns 0 when the task is done'
check() {
  local desc="$1" test="$2"
  if bash -c "$test" >/dev/null 2>&1; then
    PASS=$((PASS + 1)); printf '  %s✔%s %s\n' "$G" "$N" "$desc"
  else
    FAIL=$((FAIL + 1)); printf '  %s✘%s %s\n' "$R" "$N" "$desc"
  fi
}

# jp <kubectl get args...> <jsonpath>  -> prints the value, empty on error
jp() { local path="${*: -1}"; kubectl get "${@:1:$#-1}" -o jsonpath="$path" 2>/dev/null; }

title() { printf '\n%s%s%s\n' "$B" "$1" "$N"; }

summary() {
  local total=$((PASS + FAIL))
  echo
  if [ "$FAIL" -eq 0 ]; then
    printf '%s%sAll %d checks passed.%s\n' "$G" "$B" "$total" "$N"; exit 0
  else
    printf '%s%s%d of %d checks failed.%s Read the task again, fix it and run verify.sh again.\n' "$R" "$B" "$FAIL" "$total" "$N"; exit 1
  fi
}

# Wait until all pods matching a selector are Ready (used by verify scripts).
ready() { kubectl wait --for=condition=Ready pod "$@" --timeout=90s >/dev/null 2>&1; }

reset_ns() { kubectl delete ns "$1" --ignore-not-found --wait=true >/dev/null 2>&1; kubectl create ns "$1" >/dev/null; }

info() { printf '%s›%s %s\n' "$Y" "$N" "$1"; }

# check() runs each test in a fresh bash, so the helpers must be exported.
export -f jp ready
