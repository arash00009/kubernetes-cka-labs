#!/usr/bin/env bash
# Usage: scripts/run-lab.sh <number> <setup|verify|solve|reset>
set -euo pipefail
cd "$(dirname "$0")/.."
n="$1"; action="${2:-setup}"
dir="$(find labs projects -maxdepth 2 -mindepth 1 -type d -name "${n}-*" | head -1)"
[ -n "$dir" ] || { echo "No lab $n found"; exit 1; }
case "$action" in
  setup)  bash "$dir/setup.sh" ;;
  verify) bash "$dir/verify.sh" ;;
  solve)  # Replays my own solution: manifests first, then solve.sh if I wrote one.
          if compgen -G "$dir/manifests/*.y*ml" >/dev/null; then kubectl apply -R -f "$dir/manifests"; fi
          if [ -f "$dir/solve.sh" ]; then bash "$dir/solve.sh"; fi ;;
  reset)  bash "$dir/setup.sh" ;;
  *) echo "Unknown action $action"; exit 1 ;;
esac
