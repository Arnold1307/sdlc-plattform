# Runbook: company-brain

Vorlage nach WS-23 A-6. Eine Datei je Dienst. Platzhalter in doppelt geschweiften Klammern ersetzen. Nichts Erfundenes eintragen: fehlende Angaben bleiben als `[offen: ...]` stehen.

## Stammdaten

| Feld | Wert |
|---|---|
| Dienst | company-brain |
| Besitzer | [Besitzer: offen] |
| Bereitschaftsrotation | [offen: Entscheidung Bereitschaftswerkzeug in WS-10 T1] |
| Dashboard | http://localhost:3000/d/sdlc-slo-company-brain (lokal; produktiv offen) |
| Service-Ziele | `observability/slo/company-brain.yaml` (Vorschlag, nicht vereinbart) |
| Alarmregeln | `observability/alerting/rules/slo-company-brain.yml` (erzeugt) |
| Eskalation | [offen] |

## Häufige Alarme und Erstmaßnahmen

### Dienst nicht erreichbar (`SLO_..._nicht_erreichbar`, critical)

Ausgelöst, wenn der Scrape eine Minute lang fehlschlägt. Burn-Rate-Alarme dieses Dienstes sind dann unterdrückt.

1. Health-URL prüfen: `http://localhost:8083/actuator/health`. Antwort, Status und Dauer notieren.
2. Prozess oder Container prüfen (siehe Dienst-Abschnitt unten).
3. Letzte Logs prüfen. Trace-IDs aus Loki (Label `trace_id`) mit Tempo verknüpfen.
4. Letzte Deploys im Dashboard (Annotation `release.deployed`) gegenprüfen: liegt der Ausfall nach einem Deploy?
5. Ist der Dienst wiederhergestellt, Alarm schließen und den Vorfall für WS-10 festhalten.

### Fehlerbudget brennt schnell (`SLO_..._fast`, critical)

Burn-Rate 14,4 über 1 Stunde und 5 Minuten. Bei dieser Rate ist das Budget für den 28-Tage-Zeitraum in etwa zwei Tagen aufgebraucht.

1. Dashboard öffnen: Panel „Burn-Rate“ und „5xx-Anteil“. Hat der Fehler gerade begonnen?
2. Fehlerhafte Pfade ermitteln (Label `uri` bei Java-Diensten, Trace in Tempo).
3. Letzten Deploy prüfen. Bei Zusammenhang Zurücknahme prüfen; die Entscheidung trifft der Besitzer.
4. Ursache oder Zurücknahme dokumentieren; Vorfall für WS-10 anlegen.

### Fehlerbudget brennt langsam (`SLO_..._slow`, warning)

Burn-Rate 6 über 6 Stunden und 30 Minuten. Keine Sofortmaßnahme nötig, aber innerhalb des Arbeitstags prüfen.

1. Fehlerursache im Dashboard und in den Logs eingrenzen.
2. Ticket anlegen, wenn die Ursache nicht sofort klar ist.

### Fehlerquote über Schwelle (`SLO_..._fehlerquote`, info)

Nur Dashboard, keine Benachrichtigung. Bei Bedarf im Dashboard beobachten.

## Dienst-spezifische Hinweise

- Host-Port 8083 (Container-Port 8080), Compose `company-brain/docker-compose.yml`, Dienst `app`; lokal mit `OPEN_BRAIN_HTTP_PORT=8083` starten, damit Prometheus und Probe den Dienst finden.
- Abhängigkeit: Datenbank `db` (PostgreSQL 17 mit `pgvector`). Erst prüfen, ob die Datenbank gesund ist.
- Status: `docker compose -f company-brain/docker-compose.yml ps app db`
- Logs: `docker compose -f company-brain/docker-compose.yml logs --tail 200 app`
- Fachlicher Endpunkt für die Prüfung: `/api/search` (401 erwartet, ohne Anmeldung).
- Metriken: `/actuator/prometheus` verlangt die Rolle `ADMIN`. Ein authentifizierter Scrape ist noch offen (wie bei SpecLab).
- company-brain ist Teil des Golden Path (Port 8083, Schritt 7: `POST/GET /api/local/pages` mit `X-Company-Brain-Token` und Versand von `wiki.updated`).
- Das eigene Compose exportiert keine OTLP-Traces und keine OTLP-Metriken. Verbindungsfehler auf `localhost:4318` kommen von einem Export ohne Collector. Der Golden Path setzt `OTEL_TRACES_EXPORT_ENABLED=true` und `MANAGEMENT_OPENTELEMETRY_TRACING_EXPORT_OTLP_ENDPOINT`. `OTEL_EXPORTER_OTLP_ENDPOINT` nicht auf eine Trace-URL setzen.
- `POST /api/reviews/merge-request` mit `X-Company-Brain-Token` prüft einen Diff gegen Specs und Fachwissen. Der Endpunkt bleibt während der Einrichtung erreichbar. Die Pipeline (`Pipeline` / `Arnold1307/Pruefstand`, `pruefstand.brain_review`) bindet ihn opt-in über `COMPANY_BRAIN_URL` und `COMPANY_BRAIN_TOKEN` an.
- Doku-Erzeugung aus Code (`docgen`, UI `/doku`, Endpunkte `/api/doc-runs*`) nutzt `codePaths` aus dem Katalog und schlägt erzeugte Notizen über Vault-MR vor (`409 DOCGEN_CONFLICT` schützt manuelle Notizen ohne `generated: true`).
- Einrichtung (`/api/setup`): Nach Admin-Anlage bleibt `/api/setup` erreichbar und liefert `adminAuthenticated`, sodass ein Reload auf Schritt 2–4 ohne Sitzung explizit den Setup-Code (`X-Setup-Code`) anfordert statt mit `GITLAB_CONNECTION_REQUIRED` abzuweisen.
- Ist Host-Port 5432 belegt, die Datenbank mit einer Compose-Override-Datei auf `127.0.0.1:5433` legen. `docker-compose.yml` veröffentlicht standardmäßig `5432`.

## Eskalation und Incident

- Alarme mit Schwere critical und warning gehen an den Webhook in company-mcp (`/api/v1/incidents/webhook`). **Der Endpunkt ist noch nicht implementiert.** Bis dahin ist die Anlage eines Incidents manuell.
- Nach Abschluss: Nachbetrachtung nach WS-10 (Rückkanal). Ergebnis als Regel, Lerneinheit oder Spec-Hinweis festhalten.

## Pflege

- Besitzer und Rotation werden vom Besitzer gepflegt, nicht vom Autor dieser Vorlage.
- Stand: 02.12.2026
