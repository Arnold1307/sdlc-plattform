# SDLC Integrationsreife nächste Schritte

> **Für agentische Bearbeitung:** Aufgaben einzeln abarbeiten und jeden Abschluss gegen den genannten Nachweis prüfen. Keine Commits oder Releases ohne ausdrücklichen Auftrag.

**Ziel:** Die vorhandenen SDLC-Produkte zu einem reproduzierbaren, nachvollziehbar belegten Pilotfluss verbinden und den aktuellen Reifegrad ehrlich dokumentieren.

**Architektur:** Bestehende Produktgrenzen und Contracts bleiben bestehen. Vor neuen Funktionen werden dokumentierte Ist-Stände abgeglichen; systemübergreifende Übergaben verwenden vorhandene Event-/Receipt-Verträge und die Java-Outbox, wo sie sich als belastbar erweist. Konfiguration und Geheimnisse liegen in Zielumgebungen, nicht im Repository.

**Technik:** Java/Spring, Python, Node/Fastify, JSON Schema, `sdlc-event/v1`, `sdlc-receipt/v1`, GitHub Actions, Prometheus/Alertmanager/Grafana.

**Grundlagen:** `specs/19-abnahme-und-bedienqualitaet.md`, `specs/20-rollenkontrollen-status-und-ereignisse.md`, `specs/21-testausfuehrung.md`, `specs/22-auslieferung-und-umgebungen.md`, `specs/23-betrieb-slo-und-alarmierung.md`, `tasks/06-nachweis-pro-release.md` und die bestehenden Produkt-Workflows.

**Umsetzungsstand 14.11.2026:** Task 1 ist fuer die in diesem Plan referenzierten Statusquellen konsolidiert. Task 2 ist anhand der Sender-/Schema-Aenderungen und `commit-from`-Validierung umgesetzt. Task 3: SpecLab-Outbox atomar angebunden; PostgreSQL/HTTP-Empfaenger-Integration belegt Erfolg, Retry, Ablehnung und Duplicate-Receipt. Echter ACTOR-Lauf samt Runtime-Secret und Empfaenger-Receipt fehlt. Task 4 teilweise: OpenWiki-Metrikvertrag abgeglichen; Pruefstand-Lifecycle-Events und tenant-gebundener EventStore-Exporter sind implementiert und per PostgreSQL/RLS-Integrationstest einschliesslich Prometheus-Endpoint belegt. Laufender Scrape, verfuegbare Secret-Dateien und authentifizierter Alarm-/Recovery-Lauf fehlen. Gateway-Budget-Gauge und RLS-konformer Aggregatpfad sind implementiert und mit JDK 25 kompilierbar; der PostgreSQL/RLS-Integrationstest konnte mangels Docker nicht laufen. Live-Scrape und Runtime-Tenantkonfiguration bleiben offen. Task 5: Vorhandenes lokales Compose-Staging ist als Ziel gewaehlt; konkrete Deploy-/Rollback-Aufrufe fehlen, daher kein echter Lauf.

**Nachtrag 14.11.2026:** Task 3: SpecLab-Outbox ist atomar mit dem Export und durch Integrationstests mit PostgreSQL sowie lokalem HTTP-Empfaenger fuer Erfolg, Retry, Ablehnung und Duplicate-Receipt belegt. ACTOR-URL/Team sind im lokalen Golden Path konfiguriert; der echte ACTOR-Lauf bleibt ohne Runtime-Secret und Receipt-Nachweis offen. Task 4 teilweise: OpenWiki-RED-Metriknamen und `status_code`-Label stimmen mit dem SLO ueberein; company-mcp-WebHook existiert; `alert.resolved` verwendet `endsAt`. Alertmanager `v0.35.0` liest Dienst-Token und Tenant-ID ueber file-backed HTTP-Header aus Compose-Secrets; `docker compose config -q` und `amtool check-config` sind gruen. Beim Containerlauf meldet Docker, dass die Secret-Dateien nicht existieren; Mount sowie authentifizierter Zustell-/Recovery-Lauf bleiben unbestaetigt. Der Pruefstand-Eventexporter samt Lifecycle-Events ist implementiert und im PostgreSQL/RLS-Integrationstest belegt; offengelegt bleiben Prometheus-Live-Scrape und Runtime-Tenantkonfiguration; Gateway-Budget-Gauge und RLS-konformer Aggregatpfad sind implementiert, aber mangels Docker nicht integrationstest-verifiziert.

## Leitplanken

- Bestehende lokale Änderungen erhalten; kein Reset, keine ungezielte Bereinigung und keine stillen Flyway-Reparaturen.
- Keine synchronen Netzwerkaufrufe innerhalb von Spec-Exporttransaktionen.
- Keine echten URLs, Tokens, Kundendaten oder Produktionsnachweise in Fixtures oder Git.
- Simulation, lokaler Lauf, CI, E2E und Produktion als getrennte Nachweisstufen ausweisen.
- Bestehende Deploy-/Rollback-Sender und ACTOR-Idempotenz wiederverwenden, nicht duplizieren.
- Keine Produktivfreigabe aus grünem Review, CI oder Healthcheck allein ableiten.

## Review-Schwerpunkte

1. Doppelte oder widersprüchliche Task-Status: Iststand in Task-Datei, README und Gesamtstatus muss zusammenpassen.
2. Handoff-Wiederholung, Timeout und Ablehnung: kein verlorenes oder doppelt angelegtes Spec/Ticket.
3. Outbox-Relay parallel auf mehreren Instanzen: keine unkontrollierte Mehrfachzustellung; Empfänger bleibt idempotent.
4. Release-Ereignisse: nur nach erfolgreichem Deploy/Healthcheck bzw. Rollback; Digest und Umgebung müssen exakt sein.
5. Observability: Metriknamen und Labels müssen tatsächlich exportiert und mit SLO-Regeln abgefragt werden.

## Task 1: Dokumentationsstand konsolidieren

**Dateien:** `PROJEKTSTATUS.md`, `PROJEKTUEBERSICHT.md`, `VERBESSERUNGSPLAN.md`, `tasks/06-nachweis-pro-release.md`, `tasks/19-abnahme-und-bedienqualitaet.md`, `tasks/21-testausfuehrung.md`, `tasks/22-auslieferung-und-umgebungen.md`, `tasks/23-betrieb-slo-und-alarmierung.md`.

- [x] Status der in diesem Plan genannten WS-06/19/21/22/23-Artefakte mit aktuellem Git-Stand und dokumentierten Laufprotokollen abgleichen.
- [x] WS-23 T2 als teilweise markieren: OpenWiki-Metriken stimmen statisch mit dem SLO überein; Scrape offen. Prüfstand ist CLI und braucht Laufzeit-/Review-Ereignisse statt HTTP-RED.
- [x] WS-22 T4 und WS-06 Release-Ereignisse als implementierte Sender markieren; Laufzeit-/Zielumgebungsnachweis offen lassen.
- [x] WS-06 Java-Outbox und company-mcp Evidence-Builder am aktuellen Commit-Stand einordnen; veraltete „lokal, nicht committet“-Aussagen im aktuellen Statusbericht korrigieren.
- [x] Aktuellen Status, Datum und Plattform-Commit in `PROJEKTSTATUS.md` ergänzen; ältere Tabellen ausdrücklich als historische Momentaufnahme kennzeichnen.

**Abnahme:** Jede Statusaussage nennt Quelle, Datum und Prüfebene; keine widersprüchlichen „offen/erledigt“-Aussagen zwischen Task und Gesamtübersicht.

## Task 2: Event- und Receipt-Verträge auf Sender abstimmen

**Dateien:** `sdlc-contracts/schemas/payloads/release-deployed.payload.schema.json`, `release-rolled-back.payload.schema.json`, dazugehörige Fixtures/Tests, `sdlc-plattform/.github/workflows/deploy.yml`.

- [x] Felder des tatsächlichen Workflow-Payloads mit Schema und Fixtures vergleichen.
- [x] Pflichtfelder für Umgebung, Release-Version und Image-Digest gegen die Senderform absichern.
- [x] Contract-Prüfung für Sender-Fixture und Schema ergänzen.
- [x] `sdlc-receipt/v1` als Empfängerbestätigung für Handoffs beibehalten; keinen zweiten, inhaltlich doppelten Receipt-Typ erfinden.

**Abnahme:** Reale Workflow-Payloads validieren gegen die versionierten Schemas; Simulationen sind als solche markiert.

## Task 3: Outbox in SpecLab technisch einordnen und anbinden

**Dateien:** `sdlc-contracts/java-outbox/`, SpecLab `backend/pom.xml`, SpecLab-Migrationen, Export-Service und Konfiguration.

- [ ] `de.sdlc:sdlc-outbox:0.2.0` ist versioniert und GitHub-Packages-Release konfiguriert; Bezug durch Zielsysteme erst nach explizitem Tag-Release. Tag/Ver?ffentlichung bleiben offen.
- [x] JDBC-Outbox mit SpecLab-Datenbanktransaktion verbinden; Exportpersistenz und Outbox-Eintrag sind atomar.
- [x] Mehrinstanz-Relay durch PostgreSQL-Claiming (`FOR UPDATE SKIP LOCKED`, 2-Minuten-Lease) absichern; Backoff (2 s bis 5 min), Retry (Netzwerkfehler/Timeout/5xx/429), Dead-Letter (permanente 4xx, rejected oder ung?ltige Receipt) und mindestens-einmal-Semantik dokumentiert.
- [ ] Senderkonfiguration für ACTOR-Endpunkt, Runtime-Token, Tenant und Team-/Backlog-Zuordnung für die Zielumgebung bereitstellen. URL/Team sind nur im lokalen Golden Path konfiguriert.
- [ ] Echte ACTOR-Zustellung mit Empfänger-Receipt `accepted`, `duplicate` und `rejected` korrelieren und sichtbar speichern. Lokale HTTP-Empfänger-Tests ersetzen diese Probe nicht.

**Externer Konfigurationsblocker:** Vor echtem End-to-End-Lauf müssen ACTOR-URL, Team-/Backlog-ID und Bereitstellungsweg des Dienst-Tokens in der Zielumgebung vorliegen. Fehlen sie, darf der Sender nicht stillschweigend als zugestellt melden.

**Abnahme:** Wiederholter Export erzeugt keine doppelte ACTOR-Aufgabe; Timeout bleibt erneut zustellbar; Ablehnung und Dead-Letter sind sichtbar; akzeptierte Receipt referenziert ursprüngliche Event-ID.

## Task 4: WS-23 T2 und Incident-Weiterleitung schließen

**Dateien:** OpenWiki Hub `src/telemetry.ts`, `observability/slo/openwiki-hub.yaml`, `observability/slo/pruefstand.yaml`, Pipeline-Review-Ereignisse, `observability/alertmanager/alertmanager.yml`.

- [x] Tatsächliche OpenWiki-Metriknamen, Statuscode-Labels und Histogrammbuckets aus `/metrics` mit SLO-Abfragen abgleichen (Quellcode und Unit-Test; laufender Scrape steht separat aus).
- [x] Pruefstand-Durchsatzkennzahl pruefstand_review_completed_events_28d aus deduplizierten review.completed-Events definiert; nicht als Verfuegbarkeitsmetrik ausgeben.
- [x] Dauerhaften EventStore-zu-Prometheus-Exporter samt Pruefstand-Start-/Fehlerevents implementiert und unter PostgreSQL/RLS sowie `/actuator/prometheus` integriert; Live-Scrape bleibt offen.
- [x] Gateway-Budget-Metrik als WS-03/WS-23-Vertrag definieren: `gateway_budget_usage_ratio_max`, Quelle `tpr_llm_budget`, Owner `company-mcp.gateway.BudgetGuard`, aktuelle Monatsbudgets, Maximalquote ohne Tenant-/Projektlabels; RLS-konformer Aggregatpfad und Export sind implementiert; PostgreSQL/RLS-Integrationstest und Live-Scrape bleiben offen (Docker nicht verfuegbar).
- [x] Alertmanager-Webhook-Authentifizierung über file-backed `http_headers` und Compose-Secrets sowie Tenant-ID vervollständigen; Compose-Konfiguration geprüft, Laufzeitprobe offen.
- [x] `resolved` auf Alertmanager-`endsAt` abbilden; Ereignis-ID bleibt für Idempotenz an Status und Start gebunden.

**Abnahme:** Compose-Overlay und Alertmanager-Syntax validiert. Scrape und Prometheus-Abfragen im laufenden lokalen Stack sowie Alarm-/Recovery-Zustellung mit echtem company-mcp bleiben offen, bis der Secret-Mount nachweislich funktioniert und der Zielservice verfügbar ist.

## Task 5: Zielumgebung und produktionsnahe Nachweise

**Dateien:** `deploy/environments/`, `.github/workflows/deploy.yml`, GitHub Environment-Konfiguration, `observability/NACHWEIS.md`, Rollback-Protokoll.

- [x] Vorhandenes Staging als lokalen Compose-Stack (`http://localhost:8081`) festlegen; es ist kein Produktionsziel.
- [ ] Ausführungsweg und erreichbare Health-URL festlegen: GitHub-hosted Runner kann das lokale `localhost:8081` nicht erreichen. Zusätzlich konkreten sicheren `deploy-command`, Gate-3-Quelle und Rollback-Quelle verifizieren. Das Workflow-Input `deploy-command` ist derzeit nicht konfiguriert und bricht sonst vor dem Deploy ab.
- [ ] GitHub Environments, Freigaben und Secrets konfigurieren; keine Geheimnisse versionieren.
- [ ] Erst in Staging deployen; Digest, Freigabe, Healthcheck und Deployment-Ereignis vergleichen.
- [ ] Rollback in Staging tatsächlich ausführen und `release.rolled_back` samt Zielversion verifizieren.
- [ ] Observability-Beleg mit Trace-/Event-ID und tatsächlichem Release-Commit sichern.

**Abnahme:** Vollständige Staging-Probe mit Artefakt-Digest und Rollback-Protokoll; Produktionsstatus bleibt offen, bis produktive Umgebung separat freigegeben und nachgewiesen ist.

## Empfohlene Reihenfolge und Stop-Kriterien

1. Task 1 korrigiert den gemeinsamen Ist-Stand.
2. Task 2 schließt Schema-/Senderdrift ohne externe Geheimnisse.
3. Task 3 kann ohne ACTOR-Zielkonfiguration nur bis zum konfigurierbaren Outbox-/Relay-Stand umgesetzt werden; kein Erfolgsstatus ohne Receipt.
4. Task 4 ist unabhängig und kann parallel zum Contract-Abgleich bearbeitet werden.
5. Task 5 beginnt erst nach benannter Zielplattform und Bereitstellung der Runtime-Konfiguration.

## Nicht-Ziele

- Kein neues Dashboard-Produkt, keine zweite Eventplattform und kein zweiter Budgetdienst.
- Keine automatische menschliche Freigabe durch Agenten, CI oder Modell.
- Kein produktives Deployment ohne ausdrücklich ausgewiesene Release-Verantwortung.
- Keine Umbenennung aller bestehenden Statuswerte vor erfolgreichem Mapping-Pilot.
