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

  deploy-release.sh rollback --env-file .env

Der letzte erfolgreiche Digest-Satz wird standardmäßig neben der Env-Datei als
<env-file>.images gespeichert. Mit --state-file kann der Pfad überschrieben werden.
EOF
}

if [[ $# -lt 1 ]]; then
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
STATE_FILE=""
declare -A refs=()
required=(speclab-backend speclab-frontend brain mcp-backend mcp-frontend lodestar)

while [[ $# -gt 0 ]]; do
  case "$1" in
    --env-file|--state-file)
      [[ $# -ge 2 ]] || { usage >&2; exit 2; }
      if [[ "$1" == "--env-file" ]]; then
        ENV_FILE="$2"
      else
        STATE_FILE="$2"
      fi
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

STATE_FILE="${STATE_FILE:-${ENV_FILE}.images}"
if [[ -L "$STATE_FILE" ]]; then
  echo "Image-Statusdatei darf kein Symlink sein: $STATE_FILE" >&2
  exit 2
fi
if [[ -e "$STATE_FILE" && "$STATE_FILE" -ef "$ENV_FILE" ]]; then
  echo "Image-Statusdatei darf nicht auf die Env-Datei zeigen." >&2
  exit 2
fi

validate_ref() {
  [[ "$1" =~ ^ghcr\.io/[a-z0-9][a-z0-9._/-]*@sha256:[0-9a-f]{64}$ ]]
}

for key in "${!refs[@]}"; do
  if [[ "$MODE" != "deploy" ]]; then
    echo "Digest-Optionen sind nur bei 'deploy' erlaubt." >&2
    exit 2
  fi
  if ! validate_ref "${refs[$key]}"; then
    echo "Ungültiger digestfester GHCR-Verweis für '$key'." >&2
    exit 2
  fi
done

if [[ "$MODE" == "deploy" ]]; then
  for key in "${required[@]}"; do
    if [[ -z "${refs[$key]:-}" ]]; then
      echo "Ungültiger oder fehlender digestfester GHCR-Verweis für '$key'." >&2
      exit 2
    fi
  done
fi

PUBLIC_IP="$(awk -F= '$1 == "PUBLIC_IP" {gsub(/^[[:space:]"\047]+|[[:space:]"\047]+$/, "", $2); print $2; exit}' "$ENV_FILE")"
if [[ -z "$PUBLIC_IP" ]]; then
  echo "PUBLIC_IP fehlt in $ENV_FILE." >&2
  exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMPOSE_FILE="${COMPOSE_FILE:-${SCRIPT_DIR}/compose.prod.yml}"
COMPOSE=(docker compose --env-file "$ENV_FILE" -f "$COMPOSE_FILE")

declare -A active_images=()
declare -A previous_images=()

load_state() {
  active_images=()
  previous_images=()
  [[ -f "$STATE_FILE" ]] || return 0

  local name value section key
  while IFS='=' read -r name value || [[ -n "$name" ]]; do
    [[ -z "$name" ]] && continue
    case "$name" in
      active.*) section="active"; key="${name#active.}" ;;
      previous.*) section="previous"; key="${name#previous.}" ;;
      *) echo "Ungültiger Eintrag in Image-Statusdatei: $name" >&2; return 1 ;;
    esac
    case "$key" in
      speclab-backend|speclab-frontend|brain|mcp-backend|mcp-frontend|lodestar) ;;
      *) echo "Unbekannter Dienst in Image-Statusdatei: $key" >&2; return 1 ;;
    esac
    if ! validate_ref "$value"; then
      echo "Ungültiger Digest in Image-Statusdatei für '$key'." >&2
      return 1
    fi
    if [[ "$section" == "active" ]]; then
      [[ -z "${active_images[$key]:-}" ]] || { echo "Doppelter Image-Status für '$key'." >&2; return 1; }
      active_images["$key"]="$value"
    else
      [[ -z "${previous_images[$key]:-}" ]] || { echo "Doppelter Rollback-Status für '$key'." >&2; return 1; }
      previous_images["$key"]="$value"
    fi
  done < "$STATE_FILE"

  if [[ ${#active_images[@]} -ne 6 ]] ||
      { [[ ${#previous_images[@]} -ne 0 ]] && [[ ${#previous_images[@]} -ne 6 ]]; }; then
    echo "Unvollständige Image-Statusdatei: $STATE_FILE" >&2
    return 1
  fi
}

write_state() {
  local -n active_map="$1"
  local -n previous_map="$2"
  local temporary="${STATE_FILE}.tmp.$$"

  if ! {
    for key in "${required[@]}"; do
      [[ -n "${active_map[$key]:-}" ]] || continue
      printf 'active.%s=%s\n' "$key" "${active_map[$key]}"
    done
    for key in "${required[@]}"; do
      [[ -n "${previous_map[$key]:-}" ]] || continue
      printf 'previous.%s=%s\n' "$key" "${previous_map[$key]}"
    done
  } > "$temporary"; then
    echo "Image-Statusdatei konnte nicht geschrieben werden: $temporary" >&2
    return 1
  fi
  chmod 600 "$temporary" && mv -f -- "$temporary" "$STATE_FILE"
}

apply_images() {
  local -n image_map="$1"
  export SPECLAB_BACKEND_IMAGE="${image_map[speclab-backend]}"
  export SPECLAB_FRONTEND_IMAGE="${image_map[speclab-frontend]}"
  export BRAIN_IMAGE="${image_map[brain]}"
  export MCP_BACKEND_IMAGE="${image_map[mcp-backend]}"
  export MCP_FRONTEND_IMAGE="${image_map[mcp-frontend]}"
  export LODESTAR_IMAGE="${image_map[lodestar]}"

  echo "Ziehe digestfest gebundene Images..."
  if ! "${COMPOSE[@]}" pull \
      speclab-backend speclab-frontend brain-app mcp-backend mcp-frontend lodestar-backend; then
    echo "Image-Pull fehlgeschlagen." >&2
    return 1
  fi

  echo "Starte Release ohne lokalen Image-Build..."
  if ! "${COMPOSE[@]}" up -d --no-build --wait --wait-timeout 180; then
    echo "Compose-Start oder Container-Healthcheck fehlgeschlagen." >&2
    return 1
  fi
}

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

check_all_health() {
  local failed=0
  check_health "SpecLab" "https://${PUBLIC_IP}/" || failed=1
  check_health "company-brain" "https://${PUBLIC_IP}:8444/actuator/health" || failed=1
  check_health "company-mcp" "https://${PUBLIC_IP}:8445/" || failed=1
  check_health "Lodestar" "https://${PUBLIC_IP}:8446/actuator/health" || failed=1
  return "$failed"
}

load_state || exit 2

if [[ "$MODE" == "deploy" ]]; then
  if apply_images refs && check_all_health; then
    if ! write_state refs active_images; then
      echo "Release läuft, aber sein Image-Status konnte nicht gespeichert werden; künftiger automatischer Rollback ist blockiert." >&2
      exit 1
    fi
    echo "Release ist gesund; Image-Status wurde gespeichert."
    exit 0
  fi

  echo "Neuer Release ist fehlgeschlagen; kein automatischer Datenbank-Restore." >&2
  if [[ ${#active_images[@]} -ne 6 ]]; then
    echo "Kein zuvor erfolgreicher Digest-Satz vorhanden; automatischer Rollback nicht möglich." >&2
    exit 1
  fi
  echo "Stelle den zuletzt gespeicherten Digest-Satz wieder her..." >&2
  if apply_images active_images && check_all_health; then
    echo "Voriger Digest-Satz ist wiederhergestellt und gesund." >&2
  else
    echo "KRITISCH: Rollback auf den gespeicherten Digest-Satz ist fehlgeschlagen." >&2
  fi
  exit 1
fi

if [[ ${#active_images[@]} -ne 6 || ${#previous_images[@]} -ne 6 ]]; then
  echo "Kein vorheriger erfolgreicher Digest-Satz für den Rollback gespeichert." >&2
  exit 2
fi

if apply_images previous_images && check_all_health; then
  if ! write_state previous_images active_images; then
    echo "Rollback läuft, aber der Image-Status konnte nicht aktualisiert werden." >&2
    exit 1
  fi
  echo "Rollback ist gesund; aktiver und vorheriger Digest-Satz wurden getauscht."
  exit 0
fi

echo "Rollback-Ziel ist fehlgeschlagen; stelle den vorherigen aktiven Digest-Satz wieder her..." >&2
if apply_images active_images && check_all_health; then
  echo "Bisher aktiver Digest-Satz ist wiederhergestellt und gesund." >&2
else
  echo "KRITISCH: Weder Rollback-Ziel noch bisheriger aktiver Digest-Satz sind gesund." >&2
fi
exit 1
