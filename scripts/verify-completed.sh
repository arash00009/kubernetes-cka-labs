#!/usr/bin/env bash
# Used by CI: for every lab listed in completed.txt, build the scenario, replay my solution and verify it.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
fail=0
while read -r n; do
  [[ -z "$n" || "$n" == \#* ]] && continue
  echo "::group::Lab $n"
  bash scripts/run-lab.sh "$n" setup && bash scripts/run-lab.sh "$n" solve && sleep 5 && bash scripts/run-lab.sh "$n" verify || fail=1
  echo "::endgroup::"
done < completed.txt
exit $fail
