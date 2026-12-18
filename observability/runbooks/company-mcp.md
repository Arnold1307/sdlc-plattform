# Runbook: company-mcp

Vorlage nach WS-23 A-6. Eine Datei je Dienst. Platzhalter in doppelt geschweiften Klammern ersetzen. Nichts Erfundenes eintragen: fehlende Angaben bleiben als `[offen: ...]` stehen.

## Stammdaten

| Feld | Wert |
|---|---|
| Dienst | company-mcp |
| Besitzer | [Besitzer: offen] |
| Bereitschaftsrotation | [offen: Entscheidung Bereitschaftswerkzeug in WS-10 T1] |
| Dashboard | http://localhost:3000/d/sdlc-slo-company-mcp (lokal; produktiv offen) |
| Service-Ziele | `observability/slo/company-mcp.yaml` (Vorschlag, nicht vereinbart) |
| Alarmregeln | `observability/alerting/rules/slo-company-mcp.yml` (erzeugt) |
| Eskalation | [offen] |

## Häufige Alarme und Erstmaßnahmen

### Dienst nicht erreichbar (`SLO_..._nicht_erreichbar`, critical)

Ausgelöst, wenn der Scrape eine Minute lang fehlschlägt. Burn-Rate-Alarme dieses Dienstes sind dann unterdrückt.

1. Health-URL prüfen: `http://localhost:8080/actuator/health`. Antwort, Status und Dauer notieren.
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

### Ereignis-Feed-Konsument abgerufen seit über 15 Minuten nicht (`SDLC_event_feed_consumer_stalled`, warning)

Der Alarm ist pro aktiver Konsumenten-Token-ID. Ein neu angelegter Feed-Token löst ihn aus,
wenn er nach 15 Minuten noch keinen erfolgreichen Abruf hatte. Der Rückstand ist die
höchste Mandanten-Sequenz minus dem zuletzt zurückgegebenen Feed-Cursor; bei gefilterten
Feeds ist dies eine Sequenzdistanz, nicht unbedingt die Anzahl passender Ereignisse.

1. `sdlc_event_feed_backlog_events{consumer_id="..."}` im Prometheus prüfen.
2. Tokenstatus und Scopes beim Mandantenverantwortlichen prüfen; ein fehlender oder widerrufener Token erscheint nicht mehr als aktive Metrik.
3. Konsumentenlogs und zuletzt dauerhaft gespeicherten Cursor prüfen. Bei Bedarf mit `after=0` idempotent neu aufbauen.
4. Nach erfolgreichem Abruf den Alarmzustand und den Rückstand erneut prüfen.

## Dienst-spezifische Hinweise

- Host-Port 8080, eigenes Compose im Repo `company-mcp` (`docker-compose.yml`, Dienst `backend`, Datenbank `postgres`).
- Actuator-Endpunkt bei company-mcp ist nicht bestätigt. Die Health-URL ist eine Annahme (offen).
- Status: im Repo `company-mcp` `docker compose ps`; Logs: `docker compose logs --tail 200 backend`
- company-mcp nimmt die Alarm-Incidents an. Fällt es aus, kommen keine Incidents an. Alarme bleiben im Alertmanager sichtbar (http://localhost:9093, lokal).
- Der Webhook `/api/v1/incidents/webhook` ist **noch nicht implementiert**.

## Eskalation und Incident

- Alarme mit Schwere critical und warning gehen an den Webhook in company-mcp (`/api/v1/incidents/webhook`). **Der Endpunkt ist noch nicht implementiert.** Bis dahin ist die Anlage eines Incidents manuell.
- Nach Abschluss: Nachbetrachtung nach WS-10 (Rückkanal). Ergebnis als Regel, Lerneinheit oder Spec-Hinweis festhalten.

## Pflege

- Besitzer und Rotation werden vom Besitzer gepflegt, nicht vom Autor dieser Vorlage.
- Stand: [Datum eintragen]
