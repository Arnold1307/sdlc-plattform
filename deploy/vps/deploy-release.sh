#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Nutzung:
  deploy-release.sh deploy --env-file .env \
    --speclab-backend ghcr.io/owner/speclab-backend@sha256:<64-hex> \
    --speclab-frontend ghcr.io/owner/speclab-frontend@sha256:<64-hex> \
    --brain ghcr.io/owner/company-brain@sha256:<64-hex> \
    --mcp-backend ghcr.io/owner/company-mcp-backend@sha256:<64-hex> \
    --mcp-frontend ghcr.io/owner/company-mcp-frontend@sha256:<64-hex> \
    --lodestar ghcr.io/owner/lodestar@sha256:<64-hex>

Mit "rollback" statt "deploy" wird dieselbe Map für vorherige Digests verwendet.
EOF
}

if [[ $# -lt 3 ]]; then
  usage >&2
  exit 2
fi

MODE="$1"
shift
case "$MODE" in
  deploy|rollback) ;;
  *) usage >&2; exit 2 ;;
esac

ENV_FILE=""
declare -A refs=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --env-file)
      [[ $# -ge 2 ]] || { usage >&2; exit 2; }
      ENV_FILE="$2"
      shift 2
      ;;
    --speclab-backend|--speclab-frontend|--brain|--mcp-backend|--mcp-frontend|--lodestar)
      [[ $# -ge 2 ]] || { usage >&2; exit 2; }
      key="${1#--}"
      refs["$key"]="$2"
      shift 2
      ;;
    *)
      echo "Unbekannte Option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [[ -z "$ENV_FILE" || ! -f "$ENV_FILE" ]]; then
  echo "Env-Datei fehlt: ${ENV_FILE:-<nicht gesetzt>}" >&2
  exit 2
fi

required=(speclab-backend speclab-frontend brain mcp-backend mcp-frontend lodestar)
for key in "${required[@]}"; do
  ref="${refs[$key]:-}"
  if [[ ! "$ref" =~ ^ghcr\.io/[a-z0-9][a-z0-9._/-]*@sha256:[0-9a-f]{64}$ ]]; then
    echo "Ungültiger oder fehlender digestfester GHCR-Verweis für '$key'." >&2
    exit 2
  fi
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMPOSE_FILE="${COMPOSE_FILE:-${SCRIPT_DIR}/compose.prod.yml}"

export SPECLAB_BACKEND_IMAGE="${refs[speclab-backend]}"
export SPECLAB_FRONTEND_IMAGE="${refs[speclab-frontend]}"
export BRAIN_IMAGE="${refs[brain]}"
export MCP_BACKEND_IMAGE="${refs[mcp-backend]}"
export MCP_FRONTEND_IMAGE="${refs[mcp-frontend]}"
export LODESTAR_IMAGE="${refs[lodestar]}"

COMPOSE=(docker compose --env-file "$ENV_FILE" -f "$COMPOSE_FILE")

echo "Ziehe digestfest gebundene Images..."
"${COMPOSE[@]}" pull \
  speclab-backend speclab-frontend brain-app mcp-backend mcp-frontend lodestar-backend

echo "Starte ${MODE}-Release ohne lokalen Image-Build..."
"${COMPOSE[@]}" up -d --no-build

check_health() {
  local service="$1"
  local url="$2"
  for attempt in $(seq 1 30); do
    if curl --fail --silent --show-error --max-time 5 "$url" >/dev/null; then
      echo "$service: gesund (Versuch $attempt)"
      return 0
    fi
    sleep 2
  done
  echo "$service: im Prüffenster nicht gesund: $url" >&2
  return 1
}

PUBLIC_IP="$(awk -F= '$1 == "PUBLIC_IP" {gsub(/^[[:space:]"\047]+|[[:space:]"\047]+$/, "", $2); print $2; exit}' "$ENV_FILE")"
if [[ -z "$PUBLIC_IP" ]]; then
  echo "PUBLIC_IP fehlt in $ENV_FILE." >&2
  exit 2
fi

if ! check_health lodestar "https://${PUBLIC_IP}:8446/actuator/health"; then
  echo "Neuer Release ist nicht gesund; kein automatischer Datenbank-Restore." >&2
  exit 1
fi

echo "Release ${MODE} ist gesund."
