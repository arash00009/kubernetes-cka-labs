#!/usr/bin/env bash
# Creates a new lab or project folder from the template.
# Usage: scripts/new-lab.sh labs/2-intermediate 17-my-topic "Title of the lab"
set -euo pipefail
cd "$(dirname "$0")/.."
parent="$1"; name="$2"; title="$3"
dir="$parent/$name"
[ ! -e "$dir" ] || { echo "$dir already exists"; exit 1; }
mkdir -p "$dir/manifests"
sed "s/{{TITLE}}/$title/" docs/LAB_TEMPLATE.md > "$dir/README.md"
printf '#!/usr/bin/env bash\nsource "$(dirname "$0")/../../../scripts/lib.sh"\n# Build the starting state here.\n' > "$dir/setup.sh"
printf '#!/usr/bin/env bash\nsource "$(dirname "$0")/../../../scripts/lib.sh"\ntitle "Verifying: %s"\n# check "description" '"'"'test'"'"'\nsummary\n' "$title" > "$dir/verify.sh"
touch "$dir/manifests/.gitkeep"
echo "Created $dir"
