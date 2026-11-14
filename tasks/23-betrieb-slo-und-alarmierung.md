# WS-23 Betrieb – Service-Ziele, Alarmierung und Bereitschaft – Aufgaben

Spec: `specs/23-betrieb-slo-und-alarmierung.md` · Status: T1/T3/T5–T7 lokal umgesetzt; T4 konfiguriert, aber nicht zur Laufzeit abgenommen; T2 teilweise. Zentrale Ablage unter `sdlc-plattform/observability/` statt je Repo (Abweichung von A-1 und A-6).

**Aktueller Stand 14.11.2026:** OpenWiki-Metriknamen/Labels sind statisch mit dem SLO abgeglichen, aber nicht live gescrapt. Der company-mcp-Webhook und Alertmanager-Dateiheader sind implementiert; fehlende Secret-Dateien verhindern bisher die authentifizierte Zustell-/Recovery-Probe. Prüfstand-Durchsatz und Gateway-Budgetquote sind Metrikverträge, keine aktiven Prometheus-Metriken. Exporter, Bereitschaftszuordnung und Laufzeitabnahme bleiben offen. Die detaillierten Metrikgrenzen stehen weiter unten.

**Historischer Stand 13.11.2026 (später ergänzt):**
- T1: `observability/slo/{speclab,actor,openwiki-hub,company-mcp,pruefstand}.yaml` (Zielwerte sind Vorschläge).
- T3: `scripts/slo-rules.py` mit engem YAML-Parser (kein PyYAML), erzeugt 24 Burn-Rate- und Erreichbarkeitsregeln in `alerting/rules/`.
- T4: `alertmanager/alertmanager.yml`, `compose.alerting.yml`. `docker compose … config -q` läuft durch. Der company-mcp-Webhook war zu diesem Zeitpunkt noch nicht umgesetzt; siehe aktuelle Einordnung oben und den Nachtrag vom 14.11.
- T5: fünf Dashboards unter `dashboards/`. T6: `runbooks/RUNBOOK-TEMPLATE.md` plus Dienstdateien (Besitzer sind Platzhalter). T7: `scripts/probe.py`.
- Nicht verifiziert: AK-2 (Alarm im laufenden Stack), AK-3 (Deploy-Annotation), `promtool`/`amtool` (nicht installiert).
- **T4-Endpunkt umgesetzt (lokal):** `POST /api/v1/incidents/webhook` in company-mcp (`de.papplic.ccr.incidents`). Übersetzt Alertmanager-Alarme in `sdlc-event/v1` (`alert.firing`, `alert.resolved`), idempotent über den Fingerprint, Auth über `ServiceTokenGuard`. 5 Integrationstests grün.
- **Alertmanager-Header konfiguriert (14.11.2026):** Das Overlay pinnt Alertmanager `v0.35.0` und liest `X-Company-Mcp-Token` sowie `X-SDLC-Tenant-Id` über `http_headers.files` aus Compose-Secrets. Host-Dateien werden nicht versioniert; Pfade sind per `COMPANY_MCP_TOKEN_FILE` und `COMPANY_MCP_TENANT_ID_FILE` setzbar. `docker compose ... config -q` und `amtool check-config` sind erfolgreich. Beim Containerlauf meldet Docker jedoch, dass die Secret-Dateien fehlen; Mount und Zustellung sind deshalb unbestätigt. AK-2 ist nicht durch einen Zustell-/Recovery-Lauf abgenommen.
- **Resolved-Zeit korrigiert (14.11.2026):** `alert.resolved.occurred_at` verwendet jetzt Alertmanager-`endsAt`; das Ereignis enthält zusätzlich `payload.ends_at`. Die Ereignis-ID bleibt an Fingerprint, Status und `startsAt` gebunden, damit wiederholte Zustellungen derselben Auflösung idempotent bleiben. `IncidentWebhookIntegrationTest` deckt den Zeitstempel ab. Der laufende Alertmanager-Stack ist damit nicht abgenommen.
- Offen: T2-Exporter und Laufzeitscrapes für OpenWiki/Prüfstand, RLS-konformer Gateway-Budget-Export, Bereitschaftszuordnung (WS-10 T1).

**Nachprüfung 14.11.2026 – T2 teilweise:** OpenWiki Hub exportiert unter `GET /metrics` das Histogramm `http_request_duration_seconds` mit `_bucket`, `_sum` und `_count`; Label `status_code` stimmt mit `observability/slo/openwiki-hub.yaml` überein. Unit-Test und Quellcodeabgleich belegen die Namen; ein Scrape im laufenden Prometheus-Stack wurde nicht ausgeführt. Der Prüfstand bleibt eine CLI ohne HTTP-Request-Metriken; für ihn sind Laufzeitereignisse statt HTTP-RED erforderlich. T2 ist daher teilweise und noch nicht abgenommen.

**Prüfstand-Metrikentscheidung (14.11.2026):** `pruefstand_review_completed_events_28d` ist als mandantengebundener Durchsatz aus deduplizierten `review.completed`-Events definiert. Die dauerhafte Quelle ist `company-mcp.sdlc_event`; `event_id` ist der eindeutige Zählschlüssel. Die Metrik misst erfolgreiche Fertigstellungen, keine Verfügbarkeit: gestartete und fehlgeschlagene Reviews senden derzeit kein Ereignis. Ein Prometheus-Exporter und Start-/Fehlerevents fehlen weiterhin; die Verfügbarkeitsquote bleibt ungemessen.

**Gateway-Budget-Metrikvertrag (14.11.2026):** `gateway_budget_usage_ratio_max` gehört zu `company-mcp.gateway.BudgetGuard` und wird aus `tpr_llm_budget.spent_eur / limit_eur` für den aktuellen Monat abgeleitet. Die maximale Quote über konfigurierte Budgets löst ab `0.8` aus; Tenant-/Projekt-Labels werden vermieden. Bei `limit_eur = 0` ist die Quote undefiniert; der vorhandene Guard sperrt den Aufruf bereits bei 100 %. Ein RLS-konformer Aggregat-Leseweg und der Export sind noch nicht implementiert.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | `slo.yaml` je Golden-Path-Dienst (SpecLab, ACTOR, openwiki-hub, company-mcp, Prüfstand) | jeweilige Repos | Review | A-1 |
| T2 | RED-Metriken einheitlich benennen, fehlende Metriken ergänzen | `sdlc-contracts/docs/observability-java.md`, Dienste | Prometheus-Abfrage je Dienst | A-2 |
| T3 | Generator `slo.yaml` → Prometheus-Regeln (Burn-Rate schnell/langsam) | `sdlc-plattform/observability/scripts/slo-rules.py` | pytest; AK-1 | A-3, AK-1 |
| T4 | Alertmanager im Observability-Stack, Weiterleitung an Webhook in company-mcp (offener Incident) | `sdlc-plattform/observability/compose.yml`, company-mcp | AK-2 im lokalen Stack | A-4, AK-2 |
| T5 | Grafana-Standard-Dashboard mit Deploy-Markierungen | `sdlc-plattform/observability/dashboards/` | AK-3 | A-5, AK-3 |
| T6 | `RUNBOOK.md` je Dienst | jeweilige Repos | Review | A-6 |
| T7 | Synthetischer Prober (Health und ein fachlicher Endpunkt) | `sdlc-plattform/observability/` | Ausfall wird ohne Last erkannt | A-7 |
