#!/usr/bin/env bash
set -euo pipefail

# Stellt einen einzelnen PostgreSQL-Dump (`backup.sh`) wieder her.
# Nutzung:
#   ./restore.sh <speclab-db|brain-db|mcp-db|lodestar-db> <pfad-zur-dump-datei>

if [ "$#" -ne 2 ]; then
  echo "Nutzung: $0 <speclab-db|brain-db|mcp-db|lodestar-db> <dump-datei>" >&2
  exit 1
fi

SERVICE="$1"
DUMP_FILE="$2"
COMPOSE_FILE="${COMPOSE_FILE:-compose.prod.yml}"

if [ ! -f "$DUMP_FILE" ]; then
  echo "Dump-Datei nicht gefunden: $DUMP_FILE" >&2
  exit 1
fi

case "$SERVICE" in
  speclab-db)  USER="speclab";   DB="speclab" ;;
  brain-db)    USER="openbrain"; DB="openbrain" ;;
  mcp-db)      USER="tpr";       DB="tpr" ;;
  lodestar-db) USER="lodestar";  DB="lodestar" ;;
  *)
    echo "Unbekannter DB-Service: $SERVICE" >&2
    exit 1 ;;
esac

echo "Stelle $SERVICE ($DB) aus $DUMP_FILE wieder her..."
docker compose -f "$COMPOSE_FILE" exec -T "$SERVICE" \
  pg_restore --clean --if-exists -U "$USER" -d "$DB" < "$DUMP_FILE"
echo "Restore abgeschlossen."
