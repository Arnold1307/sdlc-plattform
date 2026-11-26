#!/usr/bin/env bash
# WS-03 T14 / AK-5: Prueft, dass direkte Anbieter-Schluessel (ANTHROPIC_API_KEY,
# OPENAI_API_KEY, AZURE_OPENAI_API_KEY) nur noch in company-mcp vorkommen.
#
# Aufruf:
#   bash scripts/check-no-provider-keys.sh [workspace-root]
# Exit-Code: 0 = keine Treffer ausserhalb company-mcp, 1 = Treffer gefunden.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE="${1:-$(cd "$SCRIPT_DIR/../.." && pwd)}"

PATTERN='(ANTHROPIC_API_KEY|OPENAI_API_KEY|AZURE_OPENAI_API_KEY)'
CONSUMERS=(ACTOR ai-learning company-brain Pipeline Pontix SpecLab)

found=0
for repo in "${CONSUMERS[@]}"; do
  dir="$WORKSPACE/$repo"
  [ -d "$dir" ] || continue
  while IFS= read -r file; do
    if grep -En "$PATTERN" "$file" >/dev/null 2>&1; then
      while IFS= read -r hit; do
        rel="${file#"$WORKSPACE/"}"
        echo "$rel:$hit"
        found=$((found + 1))
      done < <(grep -En "$PATTERN" "$file")
    fi
  done < <(
    find "$dir" \
      \( -name .git -o -name target -o -name node_modules -o -name dist -o -name build -o -name .venv -o -path '*/src/test' \) -prune -o \
      -type f \( -name 'application*.yml' -o -name 'application*.yaml' -o -name 'application*.properties' \
                 -o -name 'docker-compose*.yml' -o -name 'compose*.yml' -o -name '.env' -o -name '.env.*' \) \
      -print | sort
  )
done

if [ "$found" -gt 0 ]; then
  echo "FEHLER: $found Treffer fuer direkte Anbieterschluessel ausserhalb von company-mcp gefunden (WS-03 AK-5)." >&2
  exit 1
fi

echo "OK: keine direkten Anbieterschluessel ausserhalb von company-mcp gefunden (WS-03 AK-5)."
