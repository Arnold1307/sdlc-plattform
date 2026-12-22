#!/usr/bin/env bash
set -euo pipefail

# Täglicher PostgreSQL-Backup-Lauf für alle 4 Datenbanken des SDLC-VPS-Stacks.
# Beispiel-Cron (täglich 03:00 Uhr):
#   0 3 * * * cd /opt/sdlc/sdlc-plattform/deploy/vps && ./backup.sh >> /var/log/sdlc-backup.log 2>&1

BACKUP_DIR="${BACKUP_DIR:-./backups}"
RETENTION_DAYS="${RETENTION_DAYS:-14}"
COMPOSE_FILE="${COMPOSE_FILE:-compose.prod.yml}"
TIMESTAMP="$(date -u +%Y%m%dT%H%M%SZ)"

mkdir -p "$BACKUP_DIR"
chmod 700 "$BACKUP_DIR"

dump_db() {
  local service="$1"
  local user="$2"
  local db="$3"
  local out="${BACKUP_DIR}/${service}-${TIMESTAMP}.dump"
  docker compose -f "$COMPOSE_FILE" exec -T "$service" \
    pg_dump -U "$user" -d "$db" -Fc > "$out"
  chmod 600 "$out"
  echo "[$(date -u +%FT%TZ)] Backup OK: $out"
}

dump_db speclab-db  speclab   speclab
dump_db brain-db    openbrain openbrain
dump_db mcp-db      tpr       tpr
dump_db lodestar-db lodestar  lodestar

find "$BACKUP_DIR" -name '*.dump' -type f -mtime +"$RETENTION_DAYS" -delete
echo "[$(date -u +%FT%TZ)] Alte Backups (> ${RETENTION_DAYS} Tage) bereinigt."
