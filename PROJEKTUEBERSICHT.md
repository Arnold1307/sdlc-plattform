# Projektübersicht SDLC-Workspace

> **Ergänzung 01.01.2027:** **Rulewright** `0.6.0` liegt jetzt öffentlich unter [Arnold1307/Rulewright](https://github.com/Arnold1307/Rulewright) (MIT), **ACTOR** ist ebenfalls öffentlich. Auf `main` eingebunden ist Rulewright in Lodestar, company-mcp, ACTOR, ai-learning und SpecLab (seit 02.01.2027), nicht in company-brain. In company-mcp, SpecLab und ACTOR sind Sicherheitskorrekturen gemergt. Einzelheiten und CI-Läufe: [PROJEKTSTATUS.md](PROJEKTSTATUS.md). Die Ergänzung vom 31.12. darunter ist in diesen Punkten überholt.

> **Ergänzung 31.12.2026:** Neu im Workspace ist **Rulewright** (`Rulewright`, Version `0.6.0`), eine Maven-Bibliothek, mit der Spring-Projekte neuen und bestehenden Code gegen Verträge prüfen (ab `0.6.0` mit `criteria`-Verknüpfung zu JUnit-XML für Crucible). Sie liegt nur lokal, hat noch kein GitHub-Repository (Lizenz, `SECURITY.md`, `AGENTS.md`, `CODEOWNERS` und CI sind vorbereitet) und zählt deshalb nicht zu den 19 Repositories unten. Eingebunden und unter `backend/libs/maven-repo` vendoriert (vorerst `0.5.0`) ist sie in **Lodestar**, **SpecLab**, **company-mcp**, **ACTOR** und **ai-learning**; **company-brain** ist offen (`main` aktuell ohne `backend/src/`).

> **Aktualisierung 29.12.2026:** Alle 19 eigenständigen Repositories stehen auf `main` (inkl. `company-brain#15` `file-presumptions`, `sdlc-plattform#21` Provenienz-/SBOM-Gate und `sdlc-plattform#23` Agenten-/Skill-Doku; `ai-learning#30` ist gemergt, der frühere Worktree `ai-learning-demo` existiert nicht mehr im Workspace). Führende Statusquelle mit den aktuellen lokalen Prüfergebnissen, GitHub-CI-Ständen und Bugfixes (u. a. `golden-path` HTTP-403-Cookie-Fix, `chain-demo` `gate3_ref`-Fix, `scripts/tests` Python-3.12-Fix, `CONTRACTS_READ_TOKEN`-Fallback) ist [PROJEKTSTATUS.md](PROJEKTSTATUS.md). Historische Stichtagsblöcke darunter bleiben unverändert erhalten.

> **Aktualisierung 26.12.2026:** Die neun Phasenwerkzeuge haben inzwischen Code (Kommandozeile, GitHub Action, Demo); der lokale Stand ist committet. Für Tests und Abnahmen gilt der datierte [Projektstatus](PROJEKTSTATUS.md), nicht der historische Snapshot darunter. Der Workspace hat 19 eigenständige Repos und den zusätzlichen Worktree `ai-learning-demo`; dessen `feature/demo`-Branch weicht von `ai-learning/main` ab.

> **Historischer Arbeitsstand 23.12.2026:** Wo unten „Entwurf“, „kein Code“ oder „zurückgestellt“ steht, gilt der [Nachtrag in ADR-005](adr/ADR-005-phasenprojekte.md) und der [Verbesserungsplan 2026-12](VERBESSERUNGSPLAN-2026-12.md). Geplante Dienste und Oberflächen aus den Tabellen sind nicht gebaut.

> **Arbeitsstand 18.12.2026 (lokale Prüfung, nicht live gegen GitHub abgeglichen):**
> - Die vorherigen Lodestar-, SpecLab-, Contracts- und Statusänderungen sind lokal committed; neue CI-Snapshots/-Prüfungen in Lodestar und SpecLab sind uncommittet. `sdlc-plattform/harnesses/` bleibt ungetrackt und unangetastet. Nichts wurde gepusht. Die CI-Angaben darunter sind der letzte dokumentierte Stand vom 16.12., keine am 18.12. neu abgefragten GitHub-Runs.
> - **WS-24 Ereignis-Feed:** Cursor, Filter, tenant-scoped Lesescopes, persistente Poller-Metriken, Alertregel und getestete Java-/Python-Clients sind lokal umgesetzt. Gezielte Backend-Tests: 32 grün; 1-Mio.-Testcontainer-Messung: p95 4,67 ms (`limit=500`), kein Produktionsnachweis. Live-Scrape und Alertmanager-Zustellung offen. Details: `tasks/24-ereignis-feed.md`.
> - **Lodestar/SpecLab-Integration (lokal):** SpecLab empfängt `idea.accepted`/`idea.rejected` unter `/api/integrations/lodestar/events`; dedupliziert über Event-ID und Idea-Referenz, erstellt Work Item plus DRAFT-Spec atomar und verlangt `idea:import` plus PO-Projektzugriff. SpecLab-Integrationstests: 5 grün, Lodestar-Payloadtests: 13 grün. Vorläufige Schemas/Fixtures sind in `sdlc-contracts` (`036bfe5`) definiert und als versionierte Snapshots in beiden Consumer-CIs geprüft. Live-Zustellung wartet auf `LODESTAR_HANDOFF_URL`; UI und Portcullis fehlen.
> - **Verträge:** die geprüften Laufzeitpins und CI-Checkouts von ACTOR, SpecLab, company-mcp, ai-learning und Pipeline verwenden `sdlc-contracts` 2.2.0; company-brain prüft gegen Kopien aus 2.2.0. Der letzte fehlende Pin von ai-learning wurde laut dessen Changelog am 16.12. angehoben.
> - **Portcullis:** Spezifikation um `events.read` (mit Typfilter) und `events.read.all` (ungefiltert, Tidemark/Auditor) ergänzt. Die Übergangsscopes in company-mcp sind keine OIDC-/Föderationsimplementierung; Portcullis bleibt Entwurf.

> **Statushinweis 16.12.2026 (führend, Abgleich aller 19 SDLC-Repos):**
> - **Git-Stand (historischer Snapshot):** Alle 19 Repos unter `C:\Develop\SDLC` standen bei dieser Prüfung auf `main`, hatten keine lokalen Änderungen und stimmten mit GitHub überein. Das ist nicht der aktuelle lokale Stand; siehe Arbeitsstand 18.12. oben.
> - **Bestand:** 9 aktive Projekte mit Code (neu im Katalog unten: `ReleaseProof`) und 10 Phasenprojekte, die nur README und Specs enthalten (ADR-005, zurückgestellt).
> - **CI grün auf dem damaligen Commit:** ACTOR `9c7df4e`, SpecLab `3989933`, company-brain `d782f3a` (Workflow `CI`), ReleaseProof `4be8508`, sdlc-contracts `f705dbc`.
> - **CI rot:** `golden-path` in sdlc-plattform (`87b4bd0`), weil das Secret `GH_MULTI_REPO_TOKEN` fehlt. `Mutation` in company-brain (`d782f3a`, 14.12.), weil `SourceTableTest` im PIT-Lauf mit zwei Tests schon ohne Mutation fehlschlägt.
> - **CI ohne Beleg für den aktuellen Commit:** company-mcp (letzter grüner Lauf `0a50592`, nicht `98f60c7`), ai-learning (kein Lauf auf `main`, letzter grüner PR-Lauf 11.12.) und Prüfstand (auf `main` nur Dependabot-Läufe).
> - **Vertragsversionen (historischer Snapshot):** Diese Prüfung hielt ai-learning noch auf 2.1.0 und die Prüfstand-CI auf 2.0.0 fest. Die Pins wurden seither auf 2.2.0 angehoben; siehe Arbeitsstand 18.12.
> - **Pontix:** `pons` ist auf GitHub archiviert, `veritas` leitet dorthin weiter. Der Punkt ist erledigt. Die lokale Sicherung `C:\Develop\_archiv` existiert nicht mehr.
> - **Nicht neu ausgeführt:** Testsuiten. Die Testzahlen unten tragen das Datum ihrer letzten Messung.

> **Statushinweis 14.12.2026 (historisch — CI grün, Branches bereinigt, ReleaseProof veröffentlicht):**
> - **Branches & PRs bereinigt (13./14.12.2026):** Alle SDLC- und Portfolio-Repos synchron auf `main`, Dependabot-Updates gemergt, `drive-to-company` PR #11 gemäß Java-25-LTS-Regel geschlossen; `blog` von ungenutztem `data-init` bereinigt und Freeze-Regel auf ReleaseProof (3 bezahlte Piloten) umgestellt.
> - **`SpecLab` CI-Blocker behoben (`5dbacb0`):** `feat/ws25-teil-a-approved-by` gemergt, `de.sdlc:sdlc-contracts:2.2.0` nach `backend/libs/maven-repo` vendoriert (kein `CONTRACTS_READ_TOKEN` nötig). GitHub Actions CI (`49233446840`) komplett grün (`backend` 779 Tests, `maven-security`, `frontend` 238 Tests, `e2e`, `docker`).
> - **`ACTOR` CI behoben (`9a8de2f`):** `POST /api/v1/tasks` ordnet `sprintId` zu und prüft Teammitgliedschaft (`TeamSecurity.canAccessSprint`). GitHub Actions CI (`49233271974`) komplett grün (Frontend, Backend inkl. Testcontainers-ITs, Docker Build).
> - **`company-brain` CI behoben (`d782f3a`):** OS-Upgrade im Runtime-Dockerfile schließt `CVE-2026-136270` (`glibc`). GitHub Actions CI (`49233304947`) komplett grün (`image-scan` 0 HIGH/CRITICAL).
> - **ReleaseProof veröffentlicht (damaliger Repository-Name `nachweis`, privat, `2ec8575`):** Eigenständiges Python-CLI & Composite GitHub Action für Lückenbericht und `sdlc-evidence/v1`-Release-Nachweis; GitHub Actions CI (`49233734069`) grün (`test` 42/42 + Demo, `action-smoke`).
> - **ADR-005 (10 Phasenprojekte):** Weiterhin zurückgestellt.
> - **Offen in CI:** `sdlc-plattform` `golden-path.yml` braucht ein feingranulares Read-Only-PAT im Repo-Secret `GH_MULTI_REPO_TOKEN`.

> **Statushinweis 13.12.2026, Stand nach Push und Zugriffsschutz (historisch):**
> - **Gepusht auf `main` bzw. Feature-Branch:** ACTOR `ff65333` (Outbox T4 V9, Team-Zugriff auf Task-, Agent-, Zeit- und ADR-Endpunkte, Zeiterfassung nur für Besitzer, Readiness-Probe; Suite 245 grün). company-brain `f6b6ff4` (Readiness-Probe, `ActuatorProbeIT`). sdlc-plattform `b771b29` (Healthchecks und SLOs auf Readiness) und `ac61af0` (diese Übersicht). SpecLab `fc3c5c8` (Testkonfiguration `sdlcEvents`) und `23c903f` auf `feat/ws25-teil-a-approved-by` (Zugriffsfixes, nicht gemergt).
> - **SpecLab, Zugriffsschutz behoben:** Freigabe in Produktion (`release-to-prod`) und Demo-Start waren für jede Persona mit Rolle USER erreichbar, auch für fremde Projekte. Jetzt nur `PO` oder `PROJECT_ADMIN` im eigenen Projekt. Die Zeitachse eines Work Items prüft die Projektmitgliedschaft. Tests `ReleaseAccessTest` 2/2 und `TimelineAccessTest` 2/2 (vorher rot). Backend **779 Tests, 0 Fehler**.
> - **company-brain und ai-learning, Zugriffsprüfung:** Keine Lücke. Eigentümerressourcen prüfen den Eigentümer im Service. ai-learning ist über den fail-closed `EndpunktZugriffsInterceptor` und `ControllerBerechtigungTest` abgesichert.
> - **Offene Entscheidungen (nicht umgesetzt):**
>   1. company-brain `spec_ref.checksum`: Vertrag verlangt `sha256:<64 hex>`, geprüft wird nur „nicht leer“. Strikte Prüfung ändert das API-Verhalten (bestehende Tests nutzen `sha256:51a3`).
>   2. Staging-Health-Probe: nginx `/actuator/` → 404 ist beabsichtigt (Actuator nur im Container-Netz). Die Probe muss innerhalb des Netzes laufen.
>   3. Ticket-Endpunkte SpecLab (`/api/tickets/open`, `/api/tickets/{key}`): für jede angemeldete Persona sichtbar, Tickets haben kein Projektfeld.
>   4. Demo-Start: nur `PO`/`PROJECT_ADMIN`. Soll `DEV` ihn dürfen?
> - **Gemessene Testzahlen (13.12.2026, aktualisiert):** SpecLab 779 (0 Fehler) · ACTOR 245 · company-mcp 595 · company-brain 445 · ai-learning 1302 · Pipeline 373 · sdlc-contracts 88 + 252 (pytest), Java 59, java-outbox 19 · golden-path 45.
> - **Noch unkommittiert:** Nur diese Übersicht.

> **Statushinweis 13.12.2026, früher (Analyse und Sicherheitsfixes):**
> - **ACTOR, T4 umgesetzt (unkommittiert):** Transaktionale Outbox `sdlc_event_outbox` (Migration `V9`). `SdlcEventOutbox` reiht `task.created`, `task.done`, `review.feedback` und `merge.approved` in der Transaktion der fachlichen Änderung ein. Das Relay sendet mit fester `event_id` (`X-SDLC-Event-Id`), 503 und Netzfehler gehen mit Backoff zurück, nach 5 Versuchen `FAILED`, 4xx außer 429 → `REJECTED`. Test `SdlcEventOutboxTest` 4/4 (Testcontainers): Empfänger fällt aus, spätere Zustellung mit derselben `event_id`; Ablehnung; ohne Konfiguration bleibt PENDING; Rollback erzeugt kein Ereignis.
> - **ACTOR, Zugriffsschutz (unkommittiert):** Analyse fand Lücken, die jeder angemeldete Nutzer ausnutzen konnte. Behoben: Task-Endpunkte, Agent-Ergebnisse inkl. `push-code`, Zeiterfassung und ADR-Einzelexport sind auf Team-Mitglieder begrenzt (`TeamSecurity.canAccessTask`). `ADR export-all` nur noch für `ADMIN`. Timer stoppen nur durch den Besitzer. `PUT` ohne `clearDocument` lieferte 500, jetzt wird es akzeptiert. Kaputtes JSON liefert 400 statt 500. Tests: `TaskAccessIntegrationTest` 4/4, `TimeTrackingServiceTest` 3/3. Backend-Suite **245 Tests, 0 Fehler**.
> - **SpecLab (Feature-Branch, unkommittiert):** Zwei rote Tracing-Tests lagen am Health-Indikator `sdlcEvents`, der ohne konfigurierten Empfänger DOWN ist. Test-Properties ergänzt, `TracingIntegrationTest` 3/3 grün. Vor der Korrektur liefen 773 von 775 Tests durch.
> - **Gesamtanalyse aller 18 Projekte:** Keine Secret-Muster in getrackten Dateien. Die zehn Phasenprojekte enthalten nur Spezifikationen (je 5 Dateien), keinen Code. Zugriffsschutz in SpecLab, company-brain und ai-learning ist noch nicht nach dem ACTOR-Muster geprüft. Das ist der nächste Schritt.
> - **Gemessene Testzahlen heute (13.12.2026):** ACTOR 245 · SpecLab 775 (nach Korrektur 3/3 im betroffenen Test) · company-mcp 595 (1 übersprungen) · company-brain 445 (1 übersprungen) · ai-learning 1302 (20 übersprungen) · Pipeline 373 · sdlc-contracts pytest 88 + 252, Java 59, java-outbox 19 · golden-path 45. Alle grün außer den genannten Korrekturen.
> - **Commit-Stand:** ACTOR 22 Dateien, sdlc-plattform 8 (Healthcheck auf Readiness, SLO), company-brain 2 (Healthcheck), SpecLab 1 (Testkonfiguration). Pipeline, company-mcp, ACTOR-T4 und SpecLab-CLAUDE.md sind ebenfalls offen. Freigabe zu Commits und Merges steht aus.

> **Statushinweis 13.12.2026 (WS-25 Golden Path, Schritt 7):**
> - **company-brain** `f7d7649` (gepusht) meldet `eventDelivery = queued`, nicht mehr `sent`. Damit Schritt 7 nicht dauerhaft rot wird, prüft er beim Empfänger: `GET /api/v1/events/{eventId}` in company-mcp (lokal, `company-mcp` unkommittiert, Tests 599 grün, inkl. Checkstyle). `golden-path` prüft mit Wartezeit von 60 s, fail-closed ohne Prüfung. 52 Tests grün. Offen: Live-Lauf gegen den Stack, Commit und Push.
> 
> **Statushinweis 13.12.2026 (WS-25 Teil A):**
> - **sdlc-contracts 2.2.0 ist getaggt und veröffentlicht** (Tag `v2.2.0`, Release-Workflow grün): `spec.approved` trägt `approved_by`, `work_item_id`, `spec_version_id` und `self_approved`; das Feld „vorläufig“ ist entfernt; Evidenz-Lückencodes `DESIGN_NOT_APPROVED`, `PROVENANCE_MISSING`, `SECURITY_GATE_FAILED`, `EXCEPTION_EXPIRED`, `DEPLOYED_WITHOUT_GATE3`. Tests: Python 88 bzw. 252, Java `mvn verify` 59 grün. Factory-Spec bleibt bei Format 2.1.0.
> - **SpecLab** (Branch `feat/ws25-teil-a-approved-by`, gepusht, **nicht gemergt**): T2 `approved_by` und `self_approved` im Publisher (Test zuerst rot); T3 transaktionale Outbox `spec_event_outbox` (Migration `V31`, Relay mit Backoff, 4xx außer 429 → `REJECTED`), Testcontainers-Test mit abgeschaltetem Empfänger; T8 Health-Indikator `sdlcEvents` (DOWN mit Namen der fehlenden Einstellung, Readiness bleibt UP); AK-3 Schematest gegen `sdlc-contracts` 2.2.0, CI-Ref auf `v2.2.0`. Gezielte Testgruppen grün (264, Relay, Health, Schematest). **Blocker:** SpecLab-CI bricht am Checkout der Verträge ab, weil das Secret `CONTRACTS_READ_TOKEN` fehlt oder keinen Zugriff hat. Die Spec-CLAUDE.md-Korrektur ist unkommittiert.
> - **Prüfstand (`Pipeline`, lokal, unkommittiert):** T5 Spool-Datei je Lauf, Nachsendung im nächsten Lauf, drei Versuche je Ereignis, Exit 2 bei konfiguriertem Endpunkt und Zustellfehler. **Nachsendung funktioniert nur, wenn `out/events/` zwischen CI-Läufen erhalten bleibt**; dafür fehlt im Workflow noch ein Cache. T6 Schematest gegen `sdlc-event-v1` und die Payload-Schemas: 373 Tests grün.
> - **company-mcp** (lokal, unkommittiert): T7 Zähler `sdlc_event_schema_violations_total{type,source}`, unbekannte Labels als `unknown`. `EventStoreIntegrationTest` 12/12 grün.
> - **ACTOR** (lokal, unkommittiert): T6 Schematest für `task.created`, `task.done`, `review.feedback`, `merge.approved` gegen `sdlc-contracts` 2.1.0. Testabhängigkeit `json-schema-validator` 2.0.8 (Scope test). Volle Backend-Suite 230 Tests grün.
> - **WS-25 T9 (sdlc-contracts, lokal committet `fd813af`, nicht getaggt):** `spec-approved.payload` trägt die optionalen Booleans `threat_model_required` und `threat_model_present`; die Lücke `THREAT_MODEL_MISSING` wertet company-mcp aus. Tests: Root 104, Python 252, Java 59 grün. Der Sender-Teil ist bis T10 zurückgestellt: Keystone A-14 verlangt, dass SpecLab `required` aus Kritikalität oder `design_relevant` und `present` aus `design.risks` ableitet. SpecLab kennt beides noch nicht; ein Sender ohne diese Werte würde die Lücke still abschalten. Offen: Version 2.3.0 und Tag, Entscheidung beim Release.
> - **Offen:** T8 in ACTOR (Sender auf `java-outbox`). company-brain T4 ist gepusht (`f7d7649`), T6 und T8 dort sind vorhanden. T10 (Quelle der Felder aus Lodestar und Keystone), T11 bis T14, 15 zurückgestellte Payload-Schemas und die Typfrage `caused_by_deployment`.
> - **Commit-Stand:** company-brain `f7d7649` und sdlc-plattform `ae491f6` gepusht; sdlc-contracts `fd813af` lokal. Pipeline, company-mcp, ACTOR und SpecLab-CLAUDE.md sind unkommittiert. Freigabe zum Commit und zum Merge der SpecLab-Branch steht aus.

> **Statushinweis 12.12.2026 (führend, Phasenprojekte):**
> - **Zehn neue Projekte für die fehlenden SDLC-Phasen** (ADR-005, *vorgeschlagen*), je mit `README.md` und `specs/01`–`04` (Vision und Abgrenzung, Anforderungen mit Akzeptanzkriterien, Schnittstellen und Ereignisse, Architektur und Plan), Recherche zu Stand der Praxis und Quellen: **Lodestar** (Idee, Priorisierung), **Keystone** (Architektur, Design, Bedrohungsmodell), **Foundry** (Build, CI, SBOM, SLSA-Provenance), **Crucible** (Testausführung, Testdaten, Flaky-Quarantäne), **Aegis** (Sicherheit, Lieferkette, OpenVEX, CRA-Fristen), **Slipway** (Umgebungen als Code, Deploy-Richtlinie, Rollback, Feature-Flags), **Sentinel** (SLO als Code, Alarmierung, Bereitschaft, Fehlerbudget), **Phoenix** (Incidents, Nachbetrachtung, Rückkanal), **Tidemark** (DORA, SDLC- und KI-Kennzahlen), **Portcullis** (Identität, Zugang, Geheimnisse). Nur Specs, kein Code; seit 12.12.2026 je ein privates Repo unter `Arnold1307/<Projekt>` (gepusht). Im Katalog mit Status `entwurf` (`catalog-check` OK, 22 Einträge, `repo_remote` eingetragen).
> - **Durchgehende Kette:** [`docs/sdlc-kette.md`](docs/sdlc-kette.md) legt Kennungen, Gates, Ereignisse, Zustellregel (Übergabe mit Receipt vs. Beobachtung über Feed) und die Abgabe von Dateien aus `sdlc-plattform` an die Phasenprojekte fest. Neuer Workstream [WS-24 Ereignis-Feed](specs/24-ereignis-feed.md) in company-mcp ist Voraussetzung für fast alle Phasenprojekte.
> - **Abgelöste Workstreams:** WS-04 → Portcullis, WS-07 → Tidemark, WS-10 → Phoenix, WS-12 → Foundry/Aegis/Slipway/Sentinel, WS-20 → Keystone, WS-21 → Crucible, WS-22 → Slipway, WS-23 → Sentinel (Hinweis jeweils am Kopf der Spec).
> - **Befunde der Prüfrunde** (Abschnitt 6.3): company-mcp hat den WS-10-Empfänger (`POST /api/v1/incidents/closed`) und DORA (`/api/v1/metrics/dora`) bereits gebaut, deshalb wird Phoenix die Quelle und Tidemark löst DORA nach einem Gleichstand ab. Das Ereignisregister führte `incident.closed` fälschlich als „geplant ohne Fixture“ und ist korrigiert (35 Typen, `event-registry-check` OK). ACTOR exportiert ADRs nach `docs/adrs/` statt `docs/adr/`. Die Lizenzprüfung des Prüfstands zieht zu Aegis.
> - **Zweite Prüfrunde (Code gegen Verträge):** Kein Ereignis-Sender nutzt eine Outbox; SpecLab meldet in `spec.approved` die Autorin statt der Freigebenden; Sender, Payload-Schemas und Nachweis laufen auseinander (`THREAT_MODEL_MISSING` kann nie anschlagen). Dafür neu [WS-25 Anschluss der Bestandsprojekte](specs/25-anschluss-bestandsprojekte.md); Teil A kommt vor allen Phasenprojekten. Vertragsänderungen gesammelt in `docs/sdlc-kette.md` 6.3 (sdlc-contracts 2.2.0).
> - Abschnitt 4 (SDLC-Abdeckung) ist auf diesen Stand gebracht. Word-Fassung neu erzeugt.

> **Statushinweis 12.12.2026 (führend, Portfolio-Bereinigung):**
> - **Pontix entfernt (ADR-002 revidiert):** Der Jira-Sidecar Pontix und sein Duplikat `pons` (gleiche Historie, Remotes `Arnold1307/veritas` und `Arnold1307/pons`) sind aus dem Portfolio entfernt. ACTOR ist das einzige Umsetzungssystem, Reviews laufen nur über den Prüfstand. Die lokalen Klone und ihre Git-Worktrees sind gelöscht; Sicherung als Git-Bundle und Arbeitskopie unter `C:\Develop\_archiv`. Offen: beide GitHub-Repos archivieren.
> - **SpecLab:** Der optionale Pontix-Validator (`PontixFactorySpecValidator`, `SPECLAB_PONTIX_VALIDATOR_*`) ist entfernt; der Export wird nur noch lokal gegen `factory-spec/v1` geprüft.
> - **Übersichtsseite:** Das frühere Einzel-Repo `sdlc-overview` (lokal, ohne Remote) liegt jetzt unter `sdlc-plattform/site/`.
> - **Skills (ADR-001 revidiert):** Die Dokumentation folgt dem Stand seit 16.11.: KANON und company-skill-path sind in company-mcp aufgegangen; company-mcp ist die einzige Skill-Plattform.
> - **Portfolio danach (8 Repos, je eine Aufgabe):** SpecLab (Anforderung), ACTOR (Planen und Umsetzen), Prüfstand/`Pipeline` (Review), company-brain (Wissen), company-mcp (Skills, Gateway, Ereignisse, Nachweis), ai-learning (Lernen), sdlc-contracts (Formate), sdlc-plattform (übergreifende Specs, Golden Path, Observability, Übersichtsseite).
> - Ältere Statushinweise unten sind historische Stände und nennen Pontix noch.

> **Statushinweis 02.12.2026 (führend, Abschluss Phase 2):**
> - **`company-brain` (Agenten-Webhooks & durchsuchbare Uploads inkl. PDFBox):** Flyway `V22__agent_webhook_and_upload_search.sql`, signierte Agenten-Webhooks (`POST /hooks/agents/{token}`, `X-Agent-Signature-256`, Rotation, Rate-Limit `10/min`, `AgentsPage.tsx`), PDF-Textextraktion über Apache PDFBox `3.0.8`, überlappendes Chunking (`upload_chunk` mit GIN-FTS), `GET /api/context/uploads/search` und Such-UI in `ContextPage.tsx`. Nachweis: Backend `mvn -B verify` **440 Surefire** (0 Fehler, 1 pre-existing übersprungen in `DriftEvalProfileTest`) + **354 Failsafe-ITs** (0 Fehler) + JaCoCo `>= 85 %` (325 Klassen); Frontend `npm run check` (**31 Dateien / 102 Tests**) + `npm run build` grün; lokaler Standalone-Container auf `:8080` (`V22` migriert) healthy.
> - **`sdlc-contracts` & `Pipeline`:** Vorläufiges Payload-Schema + Fixture für `skill.publish_requested`, `tests/test_event_fixtures.py` nach `tests/test_root_event_fixtures.py` umbenannt (**279 / 236 Python, 56 Java**); `Pipeline/.gitignore` ignoriert tägliche `eval/replay/out/*.json` und `pruefstand.brain_review` propagiert `TRACEPARENT` per `cli_span` (**362 passed, 72 subtests passed**).
> - **`company-mcp` (WS-11):** Flyway `V29__regression_run.sql`, `SkillPublishRequestedPublisher` (`SubmissionSubmitted` → `skill.publish_requested`), `EventStoreService` → `RegressionTriggerListener` → `RegressionRunService`/`RegressionController` (`/api/v1/regressions*`, Drop-Schwelle `0.03`, Budgetlimit `20 EUR`, `CURATOR`/`PLATFORM_ADMIN`/`ADMIN`-Override mit Pflichtbegründung). Nachweis: `mvn -B test` **502 Tests** (0 Fehler, 1 pre-existing übersprungen in `GatewayLatencyBenchmarkTest`).
> - **Golden Path & WS-23 Live-Nachweis (`sdlc-plattform`):** `golden-path/steps/review.py` + `run.py` rufen `pruefstand.brain_review` (`review.company_brain`); voller Live-Lauf `2026-12-02T083723Z-c35f95df` inkl. `--check-trace` grün mit allen **5 Diensten** in Tempo (`['actor', 'company-mcp', 'open-brain', 'pruefstand', 'speclab']`). Alertmanager lieferte `alert.firing` (`08:36:22Z`) und `alert.resolved` (`08:41:22Z`) mit File-Secrets (`/run/secrets/*`) in `company-mcp` `sdlc_event`; Live-`model.changed` erzeugte `tpr_regression_run` (`PASSED`).
>
> *Vorlauf 02.12.2026 (`company-brain` `7b8c493`, `Pipeline` `88f6d22`, `sdlc-plattform` `ad60f1d`):*
> - **`company-brain` (`7b8c493`):** Einrichtungs-Assistent für Reload nach Schritt 1 ohne Sitzung behoben (`adminAuthenticated`), **`docgen`-Modul („Doku aus Code“)** + `codePaths`, **`review`-Endpunkt** (`POST /api/reviews/merge-request`) und **`pruefstand.brain_review`** (`88f6d22`) umgesetzt sowie live gegen `:8080` geprüft.

> **Statushinweis 29.11.2026:**
> - **company-brain, lokal und nicht committet:** `POST /api/reviews/merge-request` prüft einen Diff gegen Specs und Fachwissen (`X-Company-Brain-Token`, Modul `review`). `ok` nur bei gefundenem Wissen ohne belegtes Konfliktzitat. Die Pipeline ruft den Endpunkt noch nicht auf. Das eigene Compose exportiert keine OTLP-Traces und keine OTLP-Metriken; der Golden Path schaltet den Trace-Export für company-brain ein. Geändert sind die Arbeitskopien von `company-brain` und `sdlc-plattform`. Die übrigen sieben Repos sind davon unberührt.
> - **`data-init`:** In allen neun Repos ein lokales Spring-Boot-Modul. Ein Start legt drei Benutzer, drei Szenarien und die zugehörigen Sätze unter `../../data-init/<projekt>` (eigener Ordner je Projekt unter `data-init` neben den Projekten, ohne führenden Punkt) ab. Zweiter Start, gleiche Identitäten. Profile `prod`, `production` und `kubernetes` werden abgelehnt. Kein Actions-Job, kein Deploy, kein Golden-Path-Dienst. Pipeline, sdlc-contracts und sdlc-plattform schreiben nur Dateien.
> - **Commits:** ACTOR `b0d4d9a`, ai-learning `e03e3c5`, company-brain `5174619`, company-mcp `650e932`, Pipeline `84bdf1e`, Pontix `d572198` (Remote `Arnold1307/veritas`), sdlc-contracts `befd8e0`, sdlc-plattform `fbafeb5`, SpecLab `358ce94`. Nachweis je Repo: `DataInitSeedTest` 3/3 und zwei Starts mit Exit 0.
> - **Gateway-Alias `test`:** company-mcp `427e881` (in `650e932` auf `origin/main`) lädt die vorbereiteten Antworten nicht mehr aus dem Laufzeit-Classpath und nicht mehr über das Spring-Profil `test`. Der Alias ist nur mit `gateway.test-mode.enabled=true` aktiv und in `prod`, `production` und `kubernetes` aus. Dateien: `backend/src/test/resources/gateway/fixed-replies/`.
> - **Nachweis:** `TestResponseCatalogTest` 7/7, `GatewayStreamingTest` 7/7, Pipeline `GitHubActionContractTests` 4/4. Die Suiten vom 26.11. wurden nicht erneut gefahren.
> - **Bleibt:** Boot-Seed `V2__seed_testdata.sql`, Demo-Profil `demo`, die beiden lokalen `wip/`-Branches. Nicht zusammengelegt: Gateway-Header-Clients, factory-spec v1, die zwei Model-Registries in company-mcp.
> - **Git:** Alle neun Repos auf `main`, gleich `origin/main`.

> **Statushinweis 27.11.2026:**
> - **Branches:** Alle Feature-Branches der 9 aktiven Repos sind in `main` enthalten. Der einzige offene Branch war ein Dependabot-Update in SpecLab (npm-Patch/Minor-Gruppe). Er war überholt: `main` hatte `lucide-react`, `@playwright/test`, `@testing-library/user-event` und `axe-core` bereits neuer, und der Branch hätte TypeScript von 5.9 auf 7.x angehoben. Der Merge (`1286f23`) behält den Stand von `main`. SpecLab nach dem Merge: `npm ci`, Build, 238 Unit-Tests und Theme-Kontrast grün.
> - **Aufgeräumt:** 36 Remote-Branches und die zugehörigen lokalen Branches wurden gelöscht. Auf GitHub steht je Repo nur noch `main`. company-mcp hat zusätzlich `master`, einen Vorfahren von `main` (kein Feature-Branch, bleibt).
> - **Offen (nur lokal):** `wip/stash-foreign-session-2026-11-06` (SpecLab, 3 Commits) und `wip/stash-drift-findingopened-2026-11-06` (company-brain, 3 Commits). Sie sind nicht gepusht und nicht gemerged. Ob sie gelöscht oder als Backup gepusht werden, ist offen.
> - **Server-Wartung im Deploy (sdlc-plattform #10, `188078d`):** `deploy.yml` entfernt vor dem Deploy alte Images des Dienstes auf dem Zielserver (behalten werden `version` und `previous-version`) und führt `apt-get update` und `upgrade` aus. Der Schritt läuft nur mit `deploy-command`. Er braucht je GitHub-Environment die Variablen `DEPLOY_HOST`, `DEPLOY_USER`, `DEPLOY_KNOWN_HOSTS` und das Secret `DEPLOY_SSH_KEY`. Gegen einen echten Server ist er nicht gelaufen (WS-22).
> - **Dokumente:** Die CHANGELOGs von ACTOR (Electron-E2E), company-mcp (Konkurrenztest am Ereignisspeicher) und SpecLab (Dependabot-Stand) sind aktualisiert. `.github/workflows/README.md` beschreibt die Server-Wartung.
> - **Git-Stand 27.11.:** Alle 9 Repos stehen auf `main`, synchron mit `origin/main`, ohne offene PRs.

> **Statushinweis 26.11.2026:**
> - **Gesamtprüfung 26.11. (Nachtrag):** Volle Suiten auf dem Stand `main` ausgeführt: company-mcp 493 Tests (0 Fehler, 1 übersprungen), ai-learning Backend 1103 (0 Fehler, 20 übersprungen ohne Schlüssel), ai-learning Frontend 366, ai-learning Playwright 15 bestanden + 3 neue Use-Case-E2E-Tests, SpecLab Backend 770, ACTOR Backend 187, Pontix MCP-Server 27 und Plattform-Frontend 534, company-brain 379 (1 übersprungen), Pipeline 354, Golden Path 44. Alle grün.
> - **Gefundene und behobene Fehler (PRs gemergt):** (1) ai-learning: Audio-TTS-Kosten wurden nicht auf die Einheit gebucht (ai-learning #9). (2) company-mcp: Ein nicht erzeugbares `llm.run`-Ereignis verwarf die Ereignisse der übrigen Läufe im selben Batch; Regressionstest ohne Fix rot (company-mcp #6). (3) sdlc-plattform: Der Rollback lief auch, wenn nur `release.deployed` fehlschlug, und rollte eine gesunde Version zurück (sdlc-plattform #6). (4) Testinfrastruktur: Verbindungsplätze des Testcontainer-Postgres erschöpften sich, ein doppelter YAML-Schlüssel verhinderte den Start eines Testkontexts, Prometheus-Labels stimmten nicht mit Spring Boot 4 überein.
> - **Nachtrag 27.11.:** SpecLab-Frontend im Browser geprüft: Playwright-E2E 20 von 20 grün (CI-Ablauf nachgestellt: Build, Preview auf Port 8081). ACTOR-Frontend: vitest 55 von 55 grün, `tsc` für Web und Node sauber; neues Electron-E2E mit Playwright (`_electron`, Start ohne git/claude, Login ohne Backend, keine Renderer-Fehler): 3 von 3 grün (ACTOR #2). Pontix-Java-Sidecar: `mvn test` 1447 Tests, 0 Fehler, 1 übersprungen. actionlint über alle Workflows aller Repos: keine Befunde. `deploy.yml` inhaltlich gelesen: keine Fehler gefunden. company-mcp: gleichzeitige Einreichungen am Ereignisspeicher gegen PostgreSQL (8 Threads): 3 von 3 grün; ohne `ON CONFLICT` brechen zwei davon ab (company-mcp #7).
> - **Offen nach der Prüfung:** Der Deploy-Workflow ist nicht gegen eine echte Zielplattform gelaufen (Platzhalter, WS-22). Der Konkurrenz-Test von company-mcp läuft in einer JVM über mehrere Datenbankverbindungen, nicht über zwei getrennte Prozesse; ein Lauf mit zwei echten Prozessen steht aus.
> - **WS-03 T9 Latenz & konfigurierbare Ledger-Haltbarkeit (26.11., Abschluss):** Alle Tasks T1–T14 in WS-03 sind abgeschlossen. Median-Aufschlag des Gateways unter 50 parallelen Clients: **20,77 ms** (500 Requests, 0 Fehler, `1232,5 req/s`, Ziel `< 30 ms`; `company-mcp/perf/BERICHT.md`). Das Ledger bündelt Zeilen in Batches je Mandant; `gateway.ledger.warten-auf-commit` (`GATEWAY_LEDGER_WAIT_FOR_COMMIT`) steuert den Zielkonflikt (`false` Standard = `< 30 ms` Latenz, `true` = Anfrage wartet auf Group-Commit, belegt durch `LedgerDurabilityIntegrationTest`).
> - **Produktionshärtung (26.11.):** `ACTOR` lehnt das Default-DB-Passwort `changeme` im Profil `prod`/`production` beim Start ab (`DatabasePasswordGuard`, 6/6 Tests); `company-brain` erzwingt im Profil `prod`/`production` einen gültigen `ENCRYPTION_KEY` beim Start statt lokaler Schlüsseldatei (`EncryptionKeyProvider`, `SettingsConfig`); `Pontix` nutzt in `.github/workflows/deploy.yml` jetzt GitHub Environments (`dev`/`prod`). `sdlc-contracts` (`f7abdd8`) ist auf `origin/main` gepusht.
> - **WS-21 / WS-22 / WS-23 Integrationsnachweise (26.11.):** `SpecLab` bietet nun den Gate-3-Endpunkt `GET /api/releases/{version}/gates/3` für `deploy.yml` (WS-22 T3, 9/9 Tests inkl. `ModularityTest`); `sdlc-contracts` + `company-mcp` übernehmen `test.completed` samt Lücke `E2E_NOT_PASSED` und Flaky-Ausschluss im Nachweis (WS-21 T7, `EvidenceBuilderTest` 18/18); `Pipeline` löst `sdlc-contracts`-Fixtures per Paket-Fallback ohne `SDLC_CONTRACTS_FIXTURES` auf (WS-21 T2); `company-mcp` `gateway_budget_usage_ratio_max` ist im PostgreSQL/RLS-Integrationstest über `/actuator/prometheus` verifiziert (WS-23, `ReviewEventMetricsIntegrationTest` 3/3). Einheitliche Toolchain-Deklaration (WS-21 T3) über alle 9 Repos ausgerollt (`maven-enforcer-plugin:3.7.0` mit JDK `[25,)` in `Pontix` & `company-brain` und `[21,)` in den übrigen 6 POMs, `.nvmrc` + `engines` + CI `node-version-file`, `.python-version` `3.12`).
> - **`company-brain` `/mcp`-Server & Prüfstand → `company-mcp` Regelvorschläge (26.11.):** `company-brain` stellt `POST /mcp` (JSON-RPC 2.0, authentifiziert unter `AccessScope`) mit `brain_search`, `brain_resolve_wiki_ref`, `brain_read_document` und `brain_list_projects` bereit (`McpServerServiceTest` + `ArchitectureTest` grün; `docgen` bleibt offen). `Pipeline` ergänzt `pruefstand-submit-proposals` (`proposal_submit.py`, Opt-in-Übermittlung validierter Entwürfe an `company-mcp` `POST /api/v1/rule-proposals`; 14/14 Python-Tests + `company-mcp` `RuleProposalIngestIntegrationTest` 2/2 grün).
> - **WS-06 A-3 Automatischer Nachweis-Bau (`company-mcp`, 26.11.):** Ein neu akzeptiertes `release.deployed` in `EventStoreService` triggert über `EvidenceAutoBuildListener` (`company-mcp.evidence.auto-build-on-deploy: true` als Standard) automatisch Revision 1 (`built_by: "system:release.deployed"`), normiert `prod` → `production` und lässt Duplikate/unvollständige Events fehlerfrei passieren (`EvidenceAutoBuildListenerTest` 3/3 + `EvidenceAutoBuildIntegrationTest` 2/2 + gesamte Evidence-Suite grün).
> - **Alias-Cache über Instanzen (company-mcp PR #5):** Modell- und Aliasänderungen senden ein PostgreSQL-NOTIFY; jede Instanz leert ihren Cache. Der Weg über Instanzgrenzen ist durch `CacheInvalidierungTest` gegen echtes PostgreSQL belegt.
> - **Lernformate im Browser und live geprüft (ai-learning PR #8):** Playwright 4/4 (Mindmap als SVG, Infografik als Bild, Folien-Download, Lernkarten). Folien-PDF mit dem echten Marp-CLI erzeugt; unter Windows war `marp.cmd` ein echter Fehler, behoben. Infografik gegen OpenRouter erzeugt ein PNG/JPEG.
> - **Golden Path live (26.11., Nachtrag):** Stack mit `docker compose --env-file .env up -d --build --wait` healthy; `python run.py` Schritte 1–8 ausgeführt, Schritt 7 meldet `eventDelivery: sent`. Fehler behoben: company-brain brauchte einen Base64-Schlüssel (32 Byte), jetzt eigene Variable `COMPANY_BRAIN_ENCRYPTION_KEY` (sdlc-plattform PR #3).
> - **ai-learning Lernformate (PRs #5, #6, #7 gemergt):** Je Einheit wählbar bei der Erstellung bzw. über `PUT …/formate`: Lernkarten, Folien (PDF, Marp), Audio, Mindmap (Mermaid) und Infografik (Bildmodell, Kosten gebucht). Text und Quiz immer dabei. Doku `docs/03` § 3.8l. Testzahlen Backend 1100 (19 übersprungen ohne Schlüssel), Frontend 366, alle grün.
> - **Live-LLM-Tests gegen OpenRouter grün (19/19, 26.11.):** Die Testkonfiguration bindet Schlüssel und Basis-URL jetzt an Umgebungsvariablen. Der End-to-End-Test wartet auf den Inhalt (HTTP 202). Aufruf in `docs/10`.
> - **company-mcp Alias-Cache (PR #4 gemergt):** Eine Modelländerung leert den Auflösungs-Cache auf der speichernden Instanz, deaktivierte Modelle wirken sofort. Über mehrere Instanzen gilt weiter die 30-s-Grenze; verteilte Invalidierung bleibt offen.
> - **Gating Lernformate:** Die Verweildauer auf der Kapitelseite zählt wie bisher, auch während Audio läuft. Der Folien-Download allein zählt nicht als Besuch.
> - **Env-Vorlagen für dev und prod in allen 7 Repos:** `env-dev.example` (lokale Läufe, Golden Path) und `env-prod.example` (Werte als Secrets bzw. Variablen im GitHub-Environment `prod`) mit allen benötigten Attributen. Die ausgefüllten Dateien `env-dev` und `env-prod` stehen in `.gitignore`. Die Vorlagen enthalten keine Werte, nur Markierungen `[Secret]`, `[Variable]` und `[optional]`. Gemergt über PRs: sdlc-plattform #1, SpecLab #19, ACTOR #1, Pontix (Remote `Arnold1307/veritas`, GitHub leitet auf `pons` um) #5, Pipeline (`Pruefstand`) #11, company-brain #1, company-mcp #1.
> - **sdlc-plattform:** `production` ist in `deploy.yml`, `deploy/environments/prod.yaml` und der README zu `prod` umbenannt. Gate 3 (SpecLab-Freigabe) greift nur für `prod`. Der Golden-Path-Compose-Stack enthält jetzt `postgres-company-mcp` und den `company-mcp`-Service (`docker/Dockerfile.company-mcp`), und speclab sowie company-brain erhalten die `COMPANY_MCP_*`-Werte mit lokalen Standardwerten (`31a4007`).
> - **company-mcp Gateway (WS-03 T1–T14 abgeschlossen):** Alias-Auflösung wird 30 s pro Instanz gecacht und über PostgreSQL-`NOTIFY` instanzübergreifend bei Modell- und Aliasänderungen invalidiert (`AliasRegistryCacheTest` 5/5, `CacheInvalidierungTest` grün). Der Latenz-Benchmark (`perf/` + `GatewayLatencyBenchmarkTest`, `-Dgateway.benchmark=true`) besteht mit **20,77 ms** Median-Aufschlag (`< 30 ms`, 0 Fehler, `perf/BERICHT.md`).
> - **ai-learning:** Die Commits `a3ef309` (WS-02, OpenTelemetry, Prometheus, `spec_ref`-Filter) und `9ea5ab6` (WS-03 T14, Provider-Schlüssel entfernt) sind auf `origin/main`.
> - **SpecLab:** Vier Dependabot-PRs sind gemergt (#11 `actions/checkout` 4 → 7, #15 `actions/setup-java` 4 → 5, #16 Maven-Patch/Minor, #18 npm-Patch/Minor). Die Major-Sprünge bei den Actions sind nicht per CI geprüft.
> - **Blocker CI (unverändert):** Alle Workflow-Läufe auf den PRs und auf `main` brechen ab, bevor ein Job startet. Die Annotation lautet „recent account payments have failed or your spending limit needs to be increased". Alle Merges sind deshalb ungeprüft durch CI. Der Stand des letzten grünen Laufs ist nicht belegt.
> - **Offene Betriebs-Punkte (GitHub/Extern):** GitHub Billing / Actions-Limit für `Arnold1307` freischalten; GitHub-Environments `dev` und `prod` je Repo in den GitHub-Settings anlegen und Secrets/Variablen eintragen (`ai-learning`: `RUNTIME_ENV`; `sdlc-plattform` prod: `SPECLAB_TOKEN`, `COSIGN_PRIVATE_KEY`, `COSIGN_PASSWORD`, `COMPANY_MCP_SERVICE_TOKEN`, `SPECLAB_RELEASE_API`, `COMPANY_MCP_EVENTS_URL`, `COMPANY_MCP_TENANT_ID`).
> - **Git-Stand 26.11.:** Alle 9 aktiven Repos stehen sauber auf `main` synchron mit `origin/main`, keine offenen PRs.

> **Statushinweis 25.11.2026:**
> - **WS-03 KI-Gateway T12, T13 & T14 abgeschlossen (AK-5 erfüllt):** Alle Consumer-Umstellungen (`SpecLab`, `ACTOR`, `Pontix`, `company-brain`, `ai-learning`, `company-mcp` inkl. KANON-Admin-UI) sind lokal getestet und committet; alle direkten Anbieter-Schlüssel wurden aus den Diensten entfernt (`scripts/check-no-provider-keys.sh` Exit 0). Offen in WS-03 bleibt nur T9 (Lasttest).
> - **OpenTelemetry in allen 6 Java-Backends:** `company-mcp`, `ai-learning` und `Pontix` nutzen nun wie `SpecLab`, `ACTOR` und `company-brain` den Spring-Boot-4.1-Starter `spring-boot-starter-opentelemetry` inkl. `TracingConfig` (`sdlc.spec_ref`).
> - **Golden Path (`sdlc-plattform`):** `steps/wiki.py` schließt Fehler-Streams sauber (`with exc:`); **44/44** Unit-Tests grün.
> - **Event-Kette (15/20 lokal umgesetzt):** `company-mcp` persistiert `llm.run` und `budget.warning` direkt im Ereignisspeicher; `SpecLab` sendet `spec.approved`; `ACTOR` sendet `task.created`, `task.done`, `review.feedback` und `merge.approved` (`sdlc-contracts` ergänzt um die 4 Fixtures/Payload-Schemas).
> - **Katalog & Doku synchronisiert:** `catalog.yaml` (Spring Boot 4.1 bei `ai-learning`, Ereignislisten für `speclab`/`actor`/`pruefstand`/`company-brain`/`company-mcp`) und `docs/event-registry.md` sind gegen den Code abgeglichen (`catalog-check` und `event-registry-check` OK).
> - **Blocker CI:** GitHub Actions auf `Arnold1307` blockiert alle Jobs wegen Billing/Spending-Limit (`Billing & plans`). Die neuen Commits vom 25.11. sind lokal auf `main` und noch nicht gepusht.

> **Statushinweis 23.11.2026:** Seit dem 21.11. ist Folgendes umgesetzt und in Git bzw. auf GitHub festgehalten:
> - **Golden Path (sdlc-plattform `bf19163`, `ab23312`):** Schritt 7 (`steps/wiki.py`) läuft direkt gegen company-brain (`--steps-6-7`). Schritt 7 gilt nur als bestanden, wenn `eventDelivery == "sent"` ist. `skipped` und `failed` brechen ab, weil AK-1 ohne `wiki.updated` nicht belegt ist. 40 Unit-Tests grün (23.11.). Der Live-Lauf gegen den Docker-Stack mit company-mcp-Zugangsdaten ist nicht erfolgt.
> - **company-brain (`79407e9`, `6638327`, `8771761`, `e982ba3`):** Schreib- und Lesepfad `POST/GET /api/local/pages` mit `spec_ref`. Fehlt die `wiki.updated`-Konfiguration, meldet der Dienst `eventDelivery: skipped` und loggt die Namen der fehlenden Einstellungen (nie die Werte). Das Design-Dokument ist korrigiert: `/api/ref` liefert lokale Seiten nicht. `/actuator/prometheus` ist nur für ADMIN erreichbar, andere Actuator-Endpunkte sind gesperrt. Voller Build `mvn verify` grün (23.11.): 369 Unit-Tests (1 übersprungen), 347 Integrationstests (0 übersprungen, Docker verfügbar). Darunter `WikiIT` mit 3 Tests.
> - **Alt-Wiki überall entfernt (sdlc-plattform `7ad38fa`, ACTOR `1183392`, company-mcp `4bf94d7`, sdlc-contracts `fa5ed36`, `e36b0cf`, Pipeline `f5d1603`, SpecLab `c5dcaa0`):** `openwiki` ist aus Golden Path, Compose, Observability, Katalog und Doku entfernt. Die Wiki-Konvention ist `wiki/`. Der MCP-Anbieter in ACTOR heißt `COMPANY_BRAIN` (Migration V8). `rule_proposal.source_system` lautet `company-brain` (company-mcp V28).
> - **Observability:** SLO, Prometheus-Regeln, Dashboard und Runbook für company-brain liegen in sdlc-plattform. Der Katalog hat keinen openwiki-Eintrag mehr, `catalog-check` ist OK (21.11.).
> - **Verträge:** Der Tag `v2.0.0` für `sdlc-contracts` ist auf GitHub (23.11. über die API geprüft). Alle Verbraucher pinnen `2.0.0`, Pipeline verlangt `>=2.0,<3`.
> - **ai-learning:** Spring Boot 4.1.2, Spring AI 2.0.2 und Jackson 3 sind auf `main` (`497aa66`, gemergt in `e21d133`, Entscheidung E61). Eine Regression im Demo-Test nach dem Merge ist behoben (`9796cae`).
> - **WS-03 Gateway:** Der SpecLab-Cutover (T11) ist im Plan als erledigt vermerkt (`75ca7c6`, `89ace89`). Weitere Umstellungen sind offen.
> - **Git-Stand 23.11.:** Alle Repos stehen auf `origin/main`. Offen sind nur unkommittierte Änderungen anderer Sitzungen: ACTOR (8 Dateien), Pontix (12), company-brain (12), company-mcp (15), ai-learning (9). Es handelt sich um AI-Gateway-Arbeit, die nicht Teil dieser Übersicht ist und nicht committet wurde.
> - **Weiter offen:** Live-Lauf des Golden Path (es fehlen `COMPANY_MCP_EVENTS_URL`, `COMPANY_MCP_SERVICE_TOKEN`, `COMPANY_MCP_TENANT_ID` und der Docker-Stack). Live-Test von ai-learning gegen OpenRouter (API-Schlüssel nötig). Entscheidung über den Commit der fremden Gateway-Änderungen.

> **Statushinweis 21.11.2026 (führend):** Das Alt-Wiki ist aus allen Repos, dem Golden Path, der Observability und dem Katalog entfernt. company-brain nutzt den Wiki-Ordner `wiki/` (Referenzen `[projekt/]wiki/<seite>.md[#anker][@sha]`, Header `x-wiki-sha`), bietet den dienst-authentifizierten Schreib-/Lese-Endpunkt `POST/GET /api/local/pages` (`X-Company-Brain-Token`) für Wiki-Seiten mit `spec_ref`, sendet `wiki.updated` (`sdlc-event/v1`) an `company-mcp` und exportiert OpenTelemetry-Traces (`spring-boot-starter-opentelemetry`). ACTOR spricht company-brain über den MCP-Anbieter `COMPANY_BRAIN` an. Der Golden Path führt Schritt 7 (`--steps-6-7`, `steps/wiki.py`) direkt gegen `company-brain` aus. **Korrektur:** company-brain hat weder ein `docgen`-Modul noch einen `/mcp`-Server (beides war hier als umgesetzt geführt, existierte aber nie im Code; die eigene README von company-brain nennt beides korrekt als offen). Die lokalen Ordner `Flightdeck` und `pons` (Dublette von Pontix mit Remote `Arnold1307/pons`) sind gelöscht. Alle Verbraucher pinnen `sdlc-contracts` 2.0.0 (Tag `v2.0.0` auf GitHub gepusht). Portfolio: **9 aktive Repositories**, archiviert: `contextchat`, `company-skill-path`, `KANON` und das Alt-Wiki.

> **Statushinweis 16.11.2026:** Diese Datei beschreibt Architektur und Portfoliozusammenhang. Am 16.11.2026 wurden Alt-Wiki und `contextchat` gemäß revidiertem [ADR-003](adr/ADR-003-wissen.md) vollständig in **`company-brain` (Open Brain)** konsolidiert (Spring Boot 4.1.2 Modulith, Java 25, React 19, PostgreSQL 17 mit `pgvector`). Alt-Wiki und `contextchat` sind mit Deprecation-Banner versehen, auf GitHub schreibgeschützt archiviert (`isArchived: true`) `contextchat` ist lokal entfernt, das Alt-Wiki blieb lokal bis zur Entfernung aus dem Golden Path am 21.11.2026 (Portfolio laut `catalog.yaml`: **9 aktive Repositories** + 4 archivierte).

> **Statushinweis 18.11.2026:** Am 16.11.2026 wurden auch `KANON` und `company-skill-path` vollständig in **`company-mcp`** überführt (Module `governance`, `org`, `ai` bzw. `personalskill`, `skillcatalog`, `discover`, `eval`, `ruleproposal`; Flyway `V24`–`V25`). Beide Repositories tragen ein `ARCHIVED.md` und sind auf GitHub archiviert (`isArchived: true`). Am 18.11.2026 wurden die lokalen Klone von `KANON`, `company-skill-path` und `contextchat` entfernt. Das Alt-Wiki blieb lokal, bis es am 21.11.2026 aus dem Golden Path entfernt wurde. Portfolio: **9 aktive Repositories** + 4 archivierte. Für den neuesten Integrationsstand gilt [PROJEKTSTATUS.md](PROJEKTSTATUS.md); ausführbare nächste Schritte stehen im [Integrationsplan](docs/superpowers/plans/2026-11-14-sdlc-naechste-schritte.md).

## Aktueller Stand 16.11.2026 (Kurzfassung)

**Konsolidierung Wissens-Plattform (`company-brain`, 16.11.2026):**
- `company-brain` vereint nun alle drei bisherigen Wissens-Werkzeuge in einem Spring-Boot-4.1.2-Modulith (`catalog`, `ingestion`, `drift`, `changes`, `proposals`, `knowledge`, `assistant`, `identity`, `platform`, `settings`, `setup`, `docgen`, `mcp`, `context`, `agent`, `mcpclient`, `wiki`) mit einer PostgreSQL-17-(`pgvector`)-Datenbank (Flyway V1–V20) und einem React-19-Frontend (88 Frontend-Tests, 347+ Backend-Unit-/Architektur-Tests + Testcontainers-ITs grün).
- Alt-Wiki (`wiki` mit `/api/ref` und `/api/projects/{id}/context`; `docgen` ist noch offen, `POST /mcp` ist seit 26.11. umgesetzt) und `contextchat` (Context-Ring, Kontext-Zirkel, PostgreSQL-Uploads `bytea`, Agenten, verschlüsselte persönliche MCP-Tokens, optionale SearXNG-Websuche) sind vollständig unter strikter `AccessScope`- und `owner_id`-Isolation integriert.
- Alt-Wiki und `contextchat` sind im Dienstkatalog ([`catalog.yaml`](catalog.yaml)) auf `archiviert` gesetzt, auf GitHub schreibgeschützt archiviert (Alt-Wiki-Repo und `Arnold1307/contextchat`). Beide sind lokal entfernt; das Alt-Wiki steht seit 21.11.2026 nicht mehr im Katalog.

**Repositories (Stand 16.11.2026):** 9 aktive Repositories + 4 archivierte (Alt-Wiki, `contextchat`, `company-skill-path`, `KANON`), siehe [`catalog.yaml`](catalog.yaml).

**Seit 13.11. belegt:**
- SpecLab: Die doppelte Migration `V16` ist behoben; `V16__app_settings.sql` und `V27__persona_email.sql` sind getrackt.
- Pipeline: Das Telemetrie-Modul `src/pruefstand/telemetry.py` ist committet; der Vertragspin lautet `sdlc-contracts>=2.0,<3`.
- ACTOR: Die Flyway-Versionen im Hauptstand sind eindeutig (V1 bis V7). Die doppelten Versionen V1 und V3 stecken nur im Worktree `feat+skill-board-m1`.

**Weiter offen (Blocker für einen Produktionsnachweis):**
- Keine echte ACTOR-Zustellung mit Empfänger-Receipt; das Runtime-Secret fehlt.
- Kein Staging-Deploy und kein Rollback. `release.deployed` ist simuliert; `deploy.yml` bricht ohne `deploy-command` ab.
- Alertmanager: Die Secret-Dateien fehlten beim Containerlauf; die authentifizierte Zustellung ist ungeprüft.
- Kein CI-Lauf auf GitHub belegt (Golden Path, Vertragstag, Checkout von `company-mcp`).
- Vertragsversion: Alle Verbraucher pinnen `2.0.0` (company-mcp seit 15.11.); der Tag `v2.0.0` ist seit 23.11. auf GitHub.
- Testzahlen stammen aus dem Stand 13.11. (bzw. 16.11. für `company-brain`).

## Ergänzung 13.11.2026: Rollen, Status und Ereignisse

Die fachliche Bestandsaufnahme ist in `specs/20-rollenkontrollen-status-und-ereignisse.md` dokumentiert. Sie schlägt vor, Arbeitsstatus, fachliche Entscheidung und technischen Nachweis getrennt zu führen und die Rollen aus SpecLab, ACTOR, company-mcp und Pipeline auf gemeinsame Verantwortungen abzubilden. Die Spec ist ein Vorschlag, keine organisationsweit freigegebene Policy.

Für den Pilotfluss gilt als Ziel: SpecLab `APPROVED` → Versand `task.handoff` → bestätigte Annahme durch den Empfänger → Umsetzung, Review und Test → echtes Deployment- oder Rollback-Ereignis. Versand ist keine Annahme; Review und CI sind keine fachliche Freigabe; Demo-/Healthcheck-Daten belegen kein Produktionsdeployment. Die SpecLab-Outbox und Receipt-Fälle sind lokal mit PostgreSQL und HTTP-Empfänger geprüft; die echte ACTOR-Zustellung, Live-Deployment-Ereignisse und vollständige Statuswechselkette sind noch nicht abgenommen.

**Offen:** Pflichtfreigaben für Security, Datenschutz, QA und Release Manager risikobasiert festlegen; Status-Mapping versionieren; echte ACTOR-Receipt-Zustellung sowie Deploy-/Rollback- und Betriebsnachweise integrieren. Bis dahin sind diese Punkte als geplant/offen zu behandeln.

Stand: 16.12.2026 · Ersetzt die Fassung vom 14.12.2026 (Statushinweise 26.11.–12.12. wurden übernommen). Die Statushinweise am Anfang sind führend. Die Fassung vom 05.11.2026 (mit `ki` und Flightdeck) ist überholt und liegt unverändert unter `archiv/Projektuebersicht-2026-11-05.docx`; siehe Abschnitt 9.
Word-Fassung: `Projektuebersicht.docx` im Workspace, erzeugt mit `node scripts/build-projektuebersicht.js PROJEKTUEBERSICHT.md ../Projektuebersicht.docx` (benötigt das npm-Paket `docx`).
Grundlage: Doku und Code aller Repos, ADR-001 bis ADR-004, Specs WS-01 bis WS-23, lokale Testläufe vom 13.11. und 16.11.2026. Detailstände: [`PROJEKTSTATUS.md`](PROJEKTSTATUS.md), Produktgrenzen: [`PRODUKTKARTE.md`](PRODUKTKARTE.md).

---

## 1 Der rote Faden

> **Jede KI-Änderung im Code lässt sich bis zur freigegebenen Anforderung zurückverfolgen – mit Beleg, Modell, Kosten und dem Menschen, der freigegeben hat.**

Der Leitgedanke ist Spec-Driven Development: Nicht der Prompt, sondern die geprüfte Spezifikation ist die verbindliche Grundlage. Agenten bekommen Kontext (Specs, Code-Wissen, Skills), arbeiten unter Prüfstationen und hinterlassen Ereignisse. Der Mensch gibt frei. Am Ende jedes Releases steht ein Nachweis.

Die Portfolio-Struktur bildet **drei Ketten und eine Klammer**:

| Kette | Projekte | Was sie leistet |
|---|---|---|
| **Liefer-Kette** (der eigentliche SDLC) | Lodestar → SpecLab → Keystone → ACTOR → Prüfstand → Foundry → Crucible → Aegis → Slipway → Sentinel → Phoenix *(alle neuen Phasenprojekte: Entwurf, ADR-005)* | Eine Idee wird zur freigegebenen Spec, zum freigegebenen Design, zu Code, zur geprüften Änderung, zum belegten Artefakt und zum Release; Vorfälle fließen als Lehren und Folgeideen zurück. Kette: [`docs/sdlc-kette.md`](docs/sdlc-kette.md). |
| **Wissens-Kette** | **company-brain** *(konsolidiert aus Alt-Wiki, company-brain, contextchat)* | Wissen aus Code (`wiki`, `docgen`) und Fachdoku (Vault) wird unter `AccessScope` lesbar für Menschen, Agenten (`POST /mcp`) und Prüfung; Abweichungen (`drift`), Merge-Request-Prüfung (`POST /api/reviews/merge-request`), Wissens-Chat (Context-Ring, Zirkel, Uploads) und Agenten in einer Plattform. |
| **Regel- und Modell-Kette** | **company-mcp** *(konsolidiert mit `company-skill-path` und `KANON`)* | Regeln werden vorgeschlagen, als Skill freigegeben und über MCP ausgeliefert; Modelle laufen über ein Gateway mit Budget und Ledger. |
| **Befähigung** | ai-learning | Freigegebene Specs und Incident-Lehren werden Lerneinheiten. |
| **Klammer** | sdlc-contracts, sdlc-plattform, ReleaseProof, Rulewright, Portcullis *(Entwurf)*, Tidemark *(Entwurf)* | Gemeinsame Formate und Ereignisse; Specs, Golden Path, Kettendokument, Katalog und Übersichtsseite (`site/`) für alle; Release-Nachweis ohne Plattform (ReleaseProof); Vertragsprüfung im Spring-Code (Rulewright); Identität und Zugang (Portcullis); Wirkungsmessung (Tidemark). Observability, Deploy und Sicherheits-Workflows wandern an Sentinel, Slipway und Aegis. |

Die Klammer ist neu gegenüber dem Stand vom 05.11.: Ohne `sdlc-contracts` sprechen die Projekte keine gemeinsame Sprache, ohne `sdlc-plattform` gibt es keinen geprüften Ende-zu-Ende-Lauf.

---

## 2 Alle Projekte auf einen Blick

| Projekt | Ordner | Rolle in der Kette | Für sich allein nutzbar als | Stack | Letzter gemessener Teststand |
|---|---|---|---|---|---|
| **sdlc-contracts** | `sdlc-contracts` | Vertragspaket: `factory-spec/v1`, `sdlc-event/v1`, `sdlc-receipt/v1`, `sdlc-evidence/v1` | Bibliothek zum Parsen und Prüfen von Spec-Dateien mit Prüfsumme in Java und Python; CLI `sdlc-evidence verify` | Java, Python; Version 2.2.0 | pytest 88 + 252, Java 59, java-outbox 19 (13.12.) |
| **sdlc-plattform** | `sdlc-plattform` | Specs WS-01…25, ADRs, Golden Path, Observability-Stack | Lokaler Observability-Stack (OTel, Tempo, Prometheus, Loki, Grafana) und Vorlage für Spec-Driven Planning | Markdown, Python, Compose; Übersichtsseite unter `site/` (statisch, Python-Build) | Golden-Path-Unit-Tests 45 grün (13.12.); Katalog-Check OK (21.11.) |
| **SpecLab** | `SpecLab` | Anforderung → freigegebene Spec (Gates 1–3), Export `factory-spec/v1` | Spec-Werkstatt mit KI-Rückfragen, Qualitätsampel, Review, Freigabe und Audit-Log | Java 25, Spring Boot 4.2, Modulith, React 19 | Frontend 238; Backend 779 (13.12., 0 Fehler) |
| **ACTOR** | `ACTOR` | Einziges Umsetzungssystem: Spec → Aufgaben → Agenten → Review-Feedback (ADR-002) | KI-Kanban-Desktop-App mit Agenten-Pipeline und VCS-Anbindung | Electron 45, React 19, Java 25, Spring Boot 4.2 | Backend 245 (13.12., 0 Fehler) |
| **Prüfstand** | `Pipeline` | Änderung gegen Spec, Regeln und Tests prüfen (read-only) | Review-CLI für Diffs und GitLab-MRs, Secret-Scan, Offline-Replay | Python | 373 (13.12.) |
| **company-brain** | `company-brain` | **Einheitliche Wissens-Plattform (ADR-003):** Code-Wiki (`wiki`), Abweichung Vault ↔ Projekt (`drift`), Merge-Request-Prüfung (`POST /api/reviews/merge-request`), Go-live, Wissens-Chat mit Context-Ring, Kontext-Zirkeln, Ad-hoc-Uploads, Agenten; Doku aus Code (`docgen`); `POST /mcp` lesend | Vollständige Wissens-, Drift-, Wiki- und Chat-Plattform mit GitLab-`AccessScope` und eigenem Eval-Korpus | Java 25, Spring Boot 4.2, Modulith, React 19, PostgreSQL 17 (`pgvector`) | Backend 445 (13.12., 1 übersprungen), Frontend 102 (02.12.) |
| *(archiviert)* **Alt-Wiki** | — | *Aufgegangen in `company-brain` (`wiki`) gemäß ADR-003* | *(Archiviert – siehe `company-brain`)* | TypeScript, Node, React | archiviert (16.11.), lokal und im Katalog entfernt (21.11.) |
| *(archiviert)* **contextchat** | — | *Aufgegangen in `company-brain` (`context`, `assistant`, `agent`, `mcpclient`) gemäß ADR-003* | *(Archiviert – siehe `company-brain`)* | Spring Boot 4.1, React 19 | archiviert (16.11.), lokal entfernt (18.11.) |
| *(archiviert)* **company-skill-path** | — | *Aufgegangen in `company-mcp` (`personalskill`, `skillcatalog`, `discover`, `eval`, `ruleproposal`)* | *(Archiviert – siehe `company-mcp`)* | Spring Boot 4.1, Angular 22 | archiviert (16.11.), lokal entfernt (18.11.) |
| *(entfernt)* **Pontix** (inkl. Duplikat `pons`) | — | *Jira-Sidecar; aus dem Portfolio entfernt gemäß ADR-002 (revidiert 12.12.2026)* | *(Entfernt – Umsetzung nur noch in `ACTOR`)* | Java 25, Spring Boot 4.1, React 19, Node-MCP | lokal entfernt (12.12.), auf GitHub archiviert (geprüft 16.12.); keine lokale Sicherung mehr |
| *(archiviert)* **KANON** | — | *Aufgegangen in `company-mcp` (`governance`, `org`, `ai`): Prüfkette, Vier-Augen-Freigabe, Releases, Kill-Switch* | *(Archiviert – siehe `company-mcp`)* | Spring Boot 4.1, React 19 | archiviert (16.11.), lokal entfernt (18.11.) |
| **company-mcp** | `company-mcp` | Auslieferung (MCP), KI-Gateway `/llm/v1`, Ledger, Budget, Ereignisspeicher, Nachweis (Builder, JSON/HTML/PDF, Revisionen) und Alertmanager-Webhook | MCP-Server mit Katalog für Tools, Prompts, Resources pro Mandant/Projekt/Person | Java 25, Spring Boot 4.2, Angular 22 | Backend 599 (13.12., 0 Fehler) |
| **ai-learning** | `ai-learning` | Freigegebene Specs und Lehren → Lerneinheiten | Microlearning aus einer Quelle (Video, Text, Fragenbank) | Java 25, Spring Boot 4.2, Angular 22 | Backend 1302 (13.12., 20 übersprungen) |
| **ReleaseProof** | `ReleaseProof` | Eigenständiger Release-Nachweis (`sdlc-evidence/v1`) und Lückenbericht: Anforderung, Freigabe, KI-Herkunft und Kosten je Release | CLI, GitHub Action und GitLab-Job für fremde Repos, ohne die übrige Plattform | Python 3.11+, ohne Laufzeitabhängigkeiten | 43 (19.12., lokal) |
| **Rulewright** | `Rulewright` | Vertragsprüfung im Code: Regeln am Java-Interface, von der KI geschriebene Klasse, Annahme oder Ablehnung im Build | Maven-Bibliothek für bestehende Spring-Projekte, ohne die übrige Plattform | Java 17+, Spring Boot 4.2 und 3.5, JUnit | 56 (31.12., lokal: 38 Bibliothek, 18 Beispiele) |

**Namen der Phasenprojekte (umbenannt 12.12.2026).** Englische Bildnamen statt deutscher Arbeitstitel; die GitHub-Repos und Ordner sind umbenannt (GitHub leitet alte Adressen weiter).

| Name | Früher | Bedeutung |
|---|---|---|
| **Lodestar** | Radar | Leitstern der Seefahrer: zeigt, was als Nächstes gebaut wird. |
| **Keystone** | Bauplan | Schlussstein im Bogen: hält Architektur und Design zusammen. |
| **Foundry** | Werkbank | Gießerei: aus Quellcode werden belegte, signierte Artefakte gegossen. |
| **Crucible** | Testfeld | Schmelztiegel und Feuerprobe: hier muss jedes Artefakt bestehen. |
| **Aegis** | Schild | Schild der Athene: schützt Code und Lieferkette. |
| **Slipway** | Rampe | Helling: von hier läuft das Schiff vom Stapel, kontrolliert und umkehrbar. |
| **Sentinel** | Leitstand | Wache: beobachtet SLOs und schlägt Alarm. |
| **Phoenix** | Einsatz | Phönix: aus jedem Vorfall entsteht etwas Stärkeres (Lehren, Folgeideen). |
| **Tidemark** | Pegel | Flutmarke am Pegel: zeigt, wie hoch die Wirkung wirklich steht. |
| **Portcullis** | Pforte | Fallgatter der Burg: entscheidet, wer und was hereinkommt. |

**Phasenprojekte (Entwurf, ADR-005, 12.12.2026)** – nur README und Specs, kein Code, privates Repo `Arnold1307/<Projekt>`, Owner offen:

| Projekt | Ordner | Phase / Rolle in der Kette | Für sich allein nutzbar als | Geplanter Stack | Löst ab |
|---|---|---|---|---|---|
| **Lodestar** | `Lodestar` | 0 · Idee, Bedarf, Priorisierung (Gate G0), Folgeideen aus Incidents | Intake, Ideenbündelung, RICE, G0, Audit und persistente Outbox (lokaler Teilstand) | Spring Boot 4.2, Modulith, React 19, PostgreSQL 17 + pgvector | Lücke nach Entfernung von Pontix; revidiert 7.3 |
| **Keystone** | `Keystone` | 2 · Architektur, Design-Dossier, ADRs (MADR), Bedrohungsmodell `threats.yaml`, Gate G1a | CLI `keystone check/register/publish/scaffold`, ADR-Portal, Fitness-Function-Vorlagen | Python, Structurizr DSL, GitHub Action, statisches Portal | WS-20, `scripts/adr-register.py` |
| **Foundry** | `Foundry` | 5 · Build und CI, ein Artefakt je Commit, CycloneDX-SBOM, SLSA-L3-Provenance | CLI `foundry run/doctor/lint-ci/release`, wiederverwendbare Workflows | Python, GitHub Actions (reusable), GitLab-Vorlage | WS-12 (CI-Teil), `pruefstand-sbom` |
| **Crucible** | `Crucible` | 6 · Teststufen, flüchtige Umgebungen, synthetische Testdaten, Kriterien-Belege, Flaky-Quarantäne | CLI + Ergebnisdienst mit `/criteria`- und `/gates`-API | Python, FastAPI, PostgreSQL | WS-21, `test-stages.yml`, Absender `test.completed` |
| **Aegis** | `Aegis` | 7 · Sicherheits-Gate, Richtlinie als Code, OpenVEX-Ausnahmen, Überwachung deployter Versionen, CRA-Fristen | CLI `aegis scan`, Gate-Dienst, Dependency-Track-Anbindung | Python, FastAPI, OPA/Rego, Dependency-Track, Renovate | WS-12 (Scans), `security.yml`, Prüfstand-Lizenzprüfung |
| **Slipway** | `Slipway` | 8 · Umgebungen als Code, Deploy-Richtlinie (fail closed), Rollback, Feature-Flags | CLI `slipway`, GitOps-Umgebungsdateien, Compose-over-SSH-Agent | Python, Compose, Traefik, flagd; Stufe 2 Argo CD | WS-22, `deploy.yml`, `deploy/environments` |
| **Sentinel** | `Sentinel` | 10 · SLO als Code, Burn-Rate-Alarme, Bereitschaft, Fehlerbudget-API | Observability-Stack mit Alarm-Router | Prometheus/Grafana/Loki/Tempo, Alertmanager, Sloth-Format, Python | WS-23, `observability/` |
| **Phoenix** | `Phoenix` | 11 · Incident-Führung, Zeitleiste, Nachbetrachtung, Maßnahmen; Quelle für den company-mcp-Rückkanal | Incident-Anwendung mit Rollen S1–S4 und Postmortem-Vorlage | Spring Boot 4.1, React 19, PostgreSQL 17 | WS-10 (Quelle), Alertmanager-Pfad in company-mcp |
| **Tidemark** | `Tidemark` | 12 · DORA (5 Kennzahlen) und K-1…K-12, Teamebene, Monatsbericht | Kennzahlen-Dienst auf dem Ereignis-Feed | Python, PostgreSQL (abgeleitet), Grafana | WS-07, `/api/v1/metrics/dora` (nach Gleichstand) |
| **Portcullis** | `Portcullis` | Querschnitt · SSO, App-Rollen, CI-Föderation, Geheimnis-Inventar, Rezertifizierung | Starter `sdlc-security`, Python `sdlc_auth`, OpenTofu-Module | Spring Boot 4.1, Python, OpenTofu (azuread) | WS-04, `docs/dienstidentitaeten.md`, geteilte Tokens |

„Nicht neu geprüft“ heißt: in dieser Runde keine Suite ausgeführt; kein Hinweis auf Fehler.

---

## 3 Wie die Projekte zusammenhängen

### 3.1 Gesamtbild

```mermaid
flowchart LR
  subgraph Klammer
    C[sdlc-contracts<br/>Formate & Ereignisse]
    P[sdlc-plattform<br/>Specs, Golden Path, Observability]
    RW[Rulewright<br/>Vertragsprüfung im Build]
  end
  subgraph Liefer-Kette
    SL[SpecLab<br/>Spec & Gates]
    AC[ACTOR<br/>Umsetzung]
    PR[Prüfstand<br/>Review]
    DEP[(Auslieferung<br/>WS-22, teilweise lokal)]
    OPS[(Betrieb/Alarm<br/>WS-23, Laufzeitabnahme offen)]
  end
  subgraph Wissens-Kette
    CB[company-brain<br/>Wiki, Drift, Chat, Agenten]
  end
  subgraph Regel- und Modell-Kette
    MCP[company-mcp<br/>MCP, Gateway, Skills, Ereignisse, Nachweis]
  end
  AL[ai-learning]

  SL -- factory-spec/v1 --> AC
  SL -- factory-spec/v1 --> AL
  AC -- Diff/MR --> PR
  PR -- review.feedback --> AC
  PR -- Kontext lesen (/api/projects/.../context) --> CB
  AC -- Merge --> CB
  P -- Schritt 7: spec_ref, POST /api/local/pages --> CB
  PR -. Regelvorschlag, fehlt .-> MCP
  MCP -- Skills via MCP --> AC
  MCP -- /llm/v1 --> SL & AC & PR & CB & AL
  SL & AC & PR & CB -. sdlc-event/v1 .-> MCP
  AC --> DEP --> OPS
  OPS -. incident.closed WS-10 .-> MCP & AL & SL
  C -.-> SL & AC & PR & AL & MCP
  RW -- Vertragstests --> LO[Lodestar] & SL & MCP & AC & AL
  RW -. offen (main ohne src) .-> CB
```

Durchgezogen: umgesetzt (mindestens lokal belegt). Gestrichelt: vorbereitet oder geplant. Doppelte Linien sind gewollt: Ein Projekt kann Zulieferer mehrerer Ketten sein.

**Zielbild mit Phasenprojekten (ADR-005, Entwurf).** Die Kästen `Auslieferung` und `Betrieb/Alarm` oben werden zu Slipway und Sentinel. Die vollständige Fassung mit Gates und Kennungen steht in [`docs/sdlc-kette.md`](docs/sdlc-kette.md).

```mermaid
flowchart LR
  RA[Lodestar<br/>G0 Idee] -- idea.accepted + Receipt --> SL[SpecLab<br/>G1/G3]
  SL -- spec.approved --> BP[Keystone<br/>G1a Design]
  BP -- design.approved --> AC[ACTOR]
  SL -- factory-spec/v1 --> AC
  AC -- Diff/MR --> PR[Prüfstand]
  AC -- Merge --> WB[Foundry<br/>Build, SBOM, Provenance]
  WB -- build.completed --> TF[Crucible]
  WB -- build.completed --> SC[Aegis]
  TF -- Gate-API --> RP[Slipway<br/>Deploy-Richtlinie]
  SC -- Gate-API --> RP
  SL -- Gate 3 --> RP
  RP -- release.deployed --> LS[Sentinel<br/>SLO, Alarm]
  LS -- Fehlerbudget --> RP
  LS -- Page + Receipt --> EI[Phoenix<br/>Incident]
  EI -- incidents/closed + Receipt --> MCP[(company-mcp<br/>Ereignisse, Feed, Nachweis)]
  EI -- Maßnahmen + Receipt --> AC
  MCP -. Feed WS-24 .-> RA & LS & EI & PG[Tidemark<br/>DORA, Kennzahlen]
  PF[Portcullis<br/>Identität] -. App-Rollen .-> RA & BP & WB & TF & SC & RP & LS & EI & PG
```

### 3.2 Übergaben und ihr Stand

| Von → An | Was | Vertrag / Schnittstelle | Stand 13./16.11. |
|---|---|---|---|
| SpecLab → ACTOR | Freigegebene Spec | `factory-spec/v1`, Receipt `sdlc-receipt/v1`, JDBC-Outbox | Outbox-Erfolg/Retry/Ablehnung/Duplicate-Receipt mit PostgreSQL und lokalem HTTP-Empfänger belegt; echter ACTOR-Lauf wartet auf Runtime-Secret und Receipt |
| SpecLab → ai-learning | Spec als Lernquelle | `factory-spec/v1` Ingest | umgesetzt, Vertragstests grün |
| ACTOR → Prüfstand → ACTOR | Review und Feedback | Handoff-CLI, `review.feedback` | lokal belegt im Golden Path |
| ACTOR/Prüfstand → company-brain | Wiki-Seite & Kontext-Bundle zur Änderung | `/api/ref`, `/api/projects/{id}/context`; ACTOR-Anbieter `COMPANY_BRAIN` | Lesepfad durch `WikiIT` belegt; ACTOR-Anbieter `COMPANY_BRAIN` committet (`1183392`); `/mcp` seit 26.11. vorhanden |
| Golden Path → company-brain | Wiki-Seite mit `spec_ref` und Ereignis `wiki.updated` (Schritt 7) | `POST/GET /api/local/pages`, Header `X-Company-Brain-Token`, Antwortfeld `eventDelivery` | Lokal umgesetzt und per Unit-Tests belegt (40 Tests, 23.11.). Stand 13.12.: company-brain reiht `wiki.updated` nur ein (`eventDelivery = queued`). Schritt 7 gilt erst, wenn company-mcp die `event_id` über `GET /api/v1/events/{eventId}` bestätigt. Live-Lauf offen |
| Prüfstand → company-brain | Diff eines Merge Requests gegen Specs und Fachwissen | `POST /api/reviews/merge-request`, Header `X-Company-Brain-Token` | **Umgesetzt & lokal verdrahtet (02.12., `7b8c493` / `88f6d22`):** Endpunkt in `company-brain` + Opt-in-Client `pruefstand.brain_review` (`integrated_cli`, `action_runner`, `pruefstand-brain-review`); Live-HTTP- und lokaler Secret-Fail-Closed-Nachweis gegen `localhost:8080` belegt. |
| Alle → Tempo | Trace über Dienste | W3C `traceparent`, OTLP | lokal belegt (speclab, actor, Alt-Wiki-Hub, pruefstand) |
| company-skill-path → KANON | Regelvorschlag | Service-Token-Einreichung | vorbereitet, nicht Ende-zu-Ende getestet |
| KANON → company-mcp | Freigegebene Skills | Katalog-Sync | vorbereitet, nicht Ende-zu-Ende getestet |
| company-mcp → Agenten | Skills | MCP `skill_search`, `load_skill` | umgesetzt |
| Dienste → company-mcp Gateway | Modellaufrufe mit Budget | `/llm/v1` (OpenAI-kompatibel) | Gateway umgesetzt (58 Tests); SpecLab-Cutover (T11) im Plan erledigt; weitere Umstellung offen |
| Dienste → company-mcp Ereignisse | Ereignisse für Nachweis | `POST /api/v1/events`, `sdlc-event/v1` | Empfang umgesetzt; Absender: SpecLab (spec.approved, über Outbox, auf `main`), ACTOR (4 Typen), Pipeline (review.*) lokal belegt. company-brain: Outbox `wiki.updated` auf `main` (`c576e74`, T4), Schematest vorhanden (T6). Stand 16.12. |
| Alertmanager → company-mcp | Alarm als Ereignis `alert.firing` / `alert.resolved` | `POST /api/v1/incidents/webhook`, file-backed HTTP-Header | Webhook und Header konfiguriert; Compose-/Alertmanager-Syntax geprüft. Secret-Dateien fehlten beim Containerlauf; authentifizierte Zustellung/Recovery offen (WS-23) |
| Golden Path / CI → company-mcp | `test.completed`, `release.deployed`, `release.rolled_back` | `sdlc-event/v1`, Payload-Schemas vorläufig | Sender/Workflow-Schritte vorhanden; echter Release-Lauf benötigt Zielbefehl, Runtime-Konfiguration und Receipt-/Eventnachweis (WS-21/22) |
| company-mcp → Auditor | Nachweis pro Release | `sdlc-evidence/v1`, `GET/POST /api/v1/evidence/releases/{id}` | Builder, JSON, HTML, Revisionen lokal fertig (WS-06 T6/T7); PDF-Abhängigkeit fehlt in der POM; Rolle `AUDITOR` nur als Konstante |
| Golden Path → Nachweis | Schritt 8 prüft AK-1 | `golden-path/steps/evidence.py` | fertig (8 Tests), nur im Modus `staging`, gegen laufenden company-mcp noch nicht geprüft |
| Prüfstand → company-skill-path | Wiederkehrende Befunde | Regelvorschlag | fehlt (Prüfstand schreibt nur lokal) |
| Alt-Wiki + contextchat → company-brain | Konsolidierung in einer Plattform | Modulith (`wiki`, `context`, `agent`, `mcpclient`) | **umgesetzt und getestet (16.11., ADR-003)**; `/mcp` (26.11.) und `docgen` (02.12.) ergänzt |
| Betrieb → company-mcp / ai-learning / SpecLab | Lehren aus Incidents | `incident.closed` (WS-10) | Entwurf; Erkennung des Incidents fehlt (WS-23) |
| CI/CD → company-mcp | Release in Umgebung | `release.deployed` | nur simuliert (WS-22) |

**Geplante Übergaben der Phasenprojekte (Entwurf, ADR-005).** Zustellregel aus [`docs/sdlc-kette.md`](docs/sdlc-kette.md) 6.1: Übergaben mit Annahmepflicht gehen direkt mit Outbox und `sdlc-receipt/v1`. Beobachtungen holen sich die Empfänger aus dem company-mcp-Feed (WS-24). Gate-Fragen sind synchrone Abfragen beim Eigentümer der Information.

| Von → An | Was | Art | Stand |
|---|---|---|---|
| Lodestar → SpecLab | angenommene Idee (`idea.accepted`, `idea_ref`) | Übergabe mit Receipt | Entwurf |
| SpecLab → Keystone | `design_relevant`-Spec | Feed (`spec.approved`) | Entwurf |
| Keystone → ACTOR, Prüfstand | `design.approved`, `register.json` | Feed + Repo-Datei | Entwurf |
| Foundry → Crucible, Aegis, Slipway | `build.completed` (Digest, SBOM, Provenance) | Feed | Entwurf |
| Slipway → Crucible, Aegis, SpecLab, Sentinel | Gate-Fragen vor dem Deploy | synchrone API, fail closed | Entwurf |
| Sentinel → Phoenix | Page-Alarm | Übergabe mit Receipt | Entwurf |
| Phoenix → company-mcp | Abschluss an vorhandenes `POST /api/v1/incidents/closed` | Übergabe mit Receipt | **Empfänger gebaut**, Quelle Entwurf |
| Phoenix → ACTOR | Maßnahmen aus der Nachbetrachtung | Übergabe mit Receipt | Entwurf |
| Aegis → ACTOR | Rotationsaufgabe bei geleaktem Geheimnis (Besitzer aus Portcullis-Inventar) | Übergabe mit Receipt | Entwurf |
| company-mcp → Lodestar, Sentinel, Phoenix, Tidemark, Aegis | Beobachtungen | Feed `GET /api/v1/events` (WS-24) | **lokal umgesetzt, noch nicht gepusht** |

### 3.3 Die Verträge als Rückgrat

| Format | Zweck | Produzent | Konsumenten |
|---|---|---|---|
| `factory-spec/v1` (Markdown + Prüfsumme, 2.0.0 mit Ticket-Plan) | Freigegebene Anforderung | SpecLab | ACTOR, Prüfstand, ai-learning |
| `sdlc-event/v1` | Ereignis-Umschlag mit `event_id`, `trace_id`, `spec_ref` | alle Dienste | company-mcp |
| `sdlc-receipt/v1` | Empfangsbestätigung `accepted` / `duplicate` / `rejected` | Empfänger | Absender |
| `sdlc-evidence/v1` (neu, 13.11.) | Nachweis pro Release mit Lücken und Hash-Kette | company-mcp | Auditor, CLI `sdlc-evidence verify` |
| Observability-Muster | Spans, Metriken, Logs | alle Java-Dienste | Collector → Tempo/Prometheus/Loki |

Wichtig: Der Quellstand `sdlc-contracts 2.0.0` einschließlich Commit `9bf158a` ist auf `main` gepusht. Der Tag `v2.0.0` ist seit 23.11. auf GitHub, ebenso `v1.0.0`. Der aktuelle geprüfte Tag ist `v2.2.0`. Laufzeitpins und CI-Checkouts von SpecLab, ACTOR, company-mcp, ai-learning und Prüfstand stehen auf `2.2.0`; company-brain nutzt Vertragskopien aus `2.2.0`. Die Bibliothek `Pipeline` deklariert weiterhin den kompatiblen Bereich `>=2.0,<3`.

---

## 4 SDLC-Abdeckung: Was ist da, was fehlt

Stand 18.12.2026. „Führend“ ist das Projekt, das die Phase besitzt. Lodestar hat einen lokalen Teilstand von M1; die übrigen neuen Phasenprojekte sind weiterhin **Entwurf** (README und Specs, ADR-005 vorgeschlagen). „Heute“ beschreibt den tatsächlich vorhandenen Code oder die vorhandenen Dateien, unabhängig vom Zielprojekt. Die WS-24- und Lodestar/SpecLab-Zeilen berücksichtigen lokale, noch nicht gepushte Stände.

| # | Phase | Führend (Ziel) | Heute vorhanden | Abdeckung | Nächster Schritt |
|---|---|---|---|---|---|
| 0 | Idee, Bedarf, Priorisierung | **Lodestar** *(Entwurf)* | Intake, Ideenbündelung, RICE, G0, Hash-Audit, retryfähiger Outbox-Sender; SpecLab-Empfänger mit idempotentem Inbox-Ledger lokal | **teilweise** (Backend und Empfänger lokal; produktive Übergabe nicht konfiguriert) | `LODESTAR_HANDOFF_URL` setzen und Live-E2E abnehmen; danach Dubletten, WSJF, UI und produktive Portcullis-Anbindung |
| 1 | Anforderung und Spec | SpecLab | Gates 1–3, `factory-spec/v1`, Audit | **gut** | Kriterien-IDs über Versionen (WS-19 T11); Felder `idea_ref`, `design_relevant`, `design_ref` |
| 2 | Architektur und Design | **Keystone** *(Entwurf)* | `adr/` + `scripts/adr-register.py` nur für die Plattform; ACTOR-Architect exportiert ADRs nach `docs/adrs/` | **fehlt** (Specs vorhanden, ex WS-20) | Keystone M1: Dossier-Vorlage, `keystone check`, `threats.yaml`; ACTOR-Pfad angleichen |
| 3 | Umsetzung | ACTOR | Agenten-Pipeline, VCS, Review-Feedback | gut | Gateway-Umstellung (WS-03); Commit-Trailer `Spec-Ref`/`Task-Ref` |
| 4 | Code-Review | Prüfstand | read-only Review, Secret-Scan, Brain-Review | gut (read-only) | echte MRs (WS-14); ADR-Hinweise aus `register.json`; Kriterien aus Crucible |
| 5 | Build und CI | **Foundry** *(Entwurf)* | CI je Repo uneinheitlich; `pruefstand-sbom`; Cosign-Schlüssel geplant | **teilweise** (Specs vorhanden, ex WS-12) | Foundry M1: `foundry run` lokal = CI, SBOM, Digest; dann SLSA L3 keyless |
| 6 | Testausführung, Testdaten, Umgebungen | **Crucible** *(Entwurf)* | `test-stages.yml`, Flaky-/PII-Skripte, Sender `test.completed` (nicht ausgeführt) | **Dateien angelegt** (Specs vorhanden, ex WS-21) | Crucible M1: vier Stufen in zwei Repos, Kriterien-Belege, Quarantäne-Datei |
| 7 | Sicherheit und Lieferkette | **Aegis** *(Entwurf)* | `security.yml`, Dependabot-Vorlage (nicht eingebunden); Prüfstand-Lizenzprüfung | **Dateien angelegt** (Specs vorhanden, ex WS-12) | Aegis M1: `aegis scan` + Richtlinie v1 inkl. Lizenzregeln; M2 OpenVEX und Dependency-Track |
| 8 | Auslieferung und Umgebungen | **Slipway** *(Entwurf)* | `deploy.yml`, `deploy/environments`, Release-/Rollback-Sender, Probevorlage; kein echter Deploy | **teilweise** (Specs vorhanden, ex WS-22) | Slipway M1: Umgebungsdateien mit Digest, Deploy-Richtlinie, Compose-over-SSH; erster echter `release.deployed` |
| 9 | Release-Nachweis | company-mcp; ReleaseProof für Repos ohne Plattform | Ereignisspeicher, Builder, PDF, Revisionen, Auto-Build; CLI und GitHub Action `releaseproof` | **gut** | neue Lückencodes (`DESIGN_NOT_APPROVED`, `PROVENANCE_MISSING`, `SECURITY_GATE_FAILED`, `EXCEPTION_EXPIRED`, `DEPLOYED_WITHOUT_GATE3`); realer Staging-Nachweis |
| 10 | Betrieb, Alarmierung, Bereitschaft | **Sentinel** *(Entwurf)* | `observability/` lokal: SLOs, Burn-Rate-Regeln, Dashboards, Runbooks, Alertmanager → company-mcp | **lokal nachgewiesen** (Specs vorhanden, ex WS-23) | Sentinel M1: Übernahme `observability/`, Sloth-Format; Bereitschaftsplan, Router an Phoenix |
| 11 | Incident und Lernen | **Phoenix** *(Entwurf)* | **Rückkanal in company-mcp gebaut:** `POST /api/v1/incidents/closed`, Regelvorschlag, Spec-Kandidaten, Weiterleitung ai-learning/SpecLab; keine Incident-Führung, keine Quelle | **Empfänger da, Quelle fehlt** (Specs vorhanden, ex WS-10) | Phoenix M1: Incident-Lebenszyklus, Zeitleiste; M3: Übergabe an den vorhandenen Empfänger |
| 12 | Wirkung messen | **Tidemark** *(Entwurf)* | company-mcp `GET /api/v1/metrics/dora` (3 DORA-Kennzahlen, getestet) | **teilweise** (Specs vorhanden, ex WS-07) | WS-24 Feed; Tidemark M1 mit Gleichstandstest, danach DORA-Endpunkt abkündigen |
| Q | Identität und Zugang | **Portcullis** *(Entwurf)* | geteilte Dienst-Tokens, `docs/dienstidentitaeten.md`, `ServiceTokenGuard` | **geplant** (Specs vorhanden, ex WS-04) | Portcullis M1: Rollenkatalog, mock-oauth2 lokal, CI-Föderation; Entra-Mandant nötig |
| Q | Ereignisverteilung | company-mcp | Speicher und Receipt vorhanden; WS-24 Feed lokal mit mandantenspezifischem Cursor, Filtern und Lesescopes; Outbox in SpecLab, ACTOR und company-brain, Spool im Prüfstand | **teilweise** (Feed lokal, Betrieb/Performance nicht nachgewiesen) | WS-24: Metriken/Alarm, Beispielclients, Lasttest, CI und Push |
| Q | KI-Governance | company-mcp Gateway, Modell-Registry | Regressionsläufe, Budget, Ledger | **gut (inkl. WS-11)** | WS-17 Datenschutzbeschluss |
| Q | Wissen | company-brain | Wiki, Drift, Chat, `/mcp`, Review, docgen, Uploads | **gut** | ADRs, Nachbetrachtungen und Runbooks indexieren (`postmortem.published`, `design.approved`) |

**Bewusst noch ohne Projekt** (siehe 6.3): Stilllegung von Diensten, Infrastrukturkosten (FinOps), Endnutzer-Dokumentation, Barrierefreiheit als Gate.

---

## 5 Projektsteckbriefe und historische Einzelstände

Die Steckbriefe beschreiben die Produktrollen. Ihre damaligen „Offen“-Listen sind Snapshot-Aussagen vom 13.11.2026 und durch die aktuellen Statusquellen weiter oben bzw. in `PROJEKTSTATUS.md` zu ersetzen.

Jeder Steckbrief beantwortet zwei Fragen: *Was leistet das Projekt allein?* und *Was liefert es dem Verbund?*

### sdlc-contracts
- **Allein:** Bibliotheken (Java, Python) zum Parsen von `factory-spec/v1` mit Prüfsummen-, Struktur- und Ticket-Plan-Prüfung; JSON-Schemas und Konformitätsfixtures.
- **Im Verbund:** Einzige Quelle der Formate. Jede Formatänderung zuerst hier, dann in den Konsumenten.
- **Eingang:** Änderungswünsche aus Specs. **Ausgang:** Tags `v1.0.0`, `v2.0.0`, `v2.1.0` und `v2.2.0` (aktuell).
- **Neu 13.11.:** CLI `sdlc-evidence verify` (Hash, Kette, Status; WS-06 T8, lokal).
- **Outbox-Nachtrag 15.11.2026:** Modul `java-outbox` ist auf `0.2.0` versioniert; PostgreSQL-Relay nutzt `FOR UPDATE SKIP LOCKED` mit Lease und dokumentiert Retry/Dead-Letter. Ein expliziter Release-Tag fehlt; Dienst-Scheduler und ACTOR-Absender sind weiterhin offen. Historische Testzahlen unten sind kein aktueller Laufnachweis.
- **Historisch 13.11.:** Outbox-Modul `java-outbox` mit JDBC-Speicher (16 Tests; WS-06 T3 weitgehend). Nachweis-Endpunkte JSON, HTML, `:build` mit Revisionen (V21; 28 Tests in den Nachweisklassen). Oberfläche „Nachweise“ im Admin-Frontend (170 Tests, Build grün). Fixtures für Ereignisse `test.completed`, `release.deployed`, `release.rolled_back` (sdlc-contracts Python 108 grün).
- **Erledigt nach 13.11.:** Scheduler-/Outbox-Bausteine (`java-outbox` 0.2.0), Tag `v2.0.0`, vorläufiges Payload-Schema + Fixture für `skill.publish_requested` sowie Umbenennung von `tests/test_root_event_fixtures.py` umgesetzt. Offen bleibt der Design-Abschnitt (WS-20 T1).

### sdlc-plattform
- **Allein:** Spec- und Planungsarchiv mit Golden-Path-Runner und lokalem Observability-Stack.
- **Im Verbund:** Hält die Workstreams, die ADRs und den Ende-zu-Ende-Lauf (inkl. `Prüfstand → company-brain`, `trace.tempo` und lokalem Alertmanager-Nachweis); künftig wiederverwendbare Workflows im realen CI-Betrieb.
- **Offen:** Realer CI-Lauf des Golden Path und produktiver Server-Deploy (WS-22); Loki-Log-Screenshot (AK-3).
- **Neu 12.12.2026 (ADR-005):** Wird reine Klammer. Gibt ab: `test-stages.yml` → Crucible, `security.yml` + Dependabot → Aegis, `deploy.yml` + `deploy/environments` + Rollback-Probe → Slipway, `observability/` → Sentinel, `scripts/adr-register.py` → Keystone, `docs/dienstidentitaeten.md` → Portcullis. Behält Specs, ADRs, Golden Path, Katalog, Ereignisregister und Kettendokument.

### SpecLab
- **Allein:** Spec-Werkstatt: KI-Rückfragen, Workshops, Qualitätsampel, Review, Gates 1–3, Workflow-Vorlagen, Audit-Log mit Hash-Kette, Retro.
- **Im Verbund:** Erzeugt `factory-spec/v1` für ACTOR, Prüfstand und ai-learning; künftig `spec.approved` und Gate-3-Status für den Deploy.
- **Offen:** Design-Stufe (WS-20); Ticket-Plan-Persistenz. Die doppelte Migration `V16` ist behoben: `V16__app_settings.sql` und `V27__persona_email.sql` sind getrackt (geprüft 15.11.). Zugriffsschutz für Freigabe in Produktion und Zeitachse ist korrigiert (seit 14.12. auf `main`); offen: Ticket-Sichtbarkeit und Demo-Startrolle.

### ACTOR
- **Allein:** KI-Kanban als Desktop-App: Jede Spalte ein spezialisierter Agent, VCS-Anbindung, Review-Feedback.
- **Im Verbund:** Importiert `factory-spec/v1` mit Empfangsbestätigung, nimmt Prüfstand-Feedback an, liefert Merge mit `spec_ref`, konsumiert `company-brain` über MCP-Anbieter `COMPANY_BRAIN` und sendet `task.created`, `task.done`, `review.feedback`, `merge.approved` über eine transaktionale Outbox (`V9`) an `company-mcp`.
- **Offen:** Prompt-Nutzung für Skills aus `company-mcp`. Zugriffsschutz auf Task-Endpunkte ist korrigiert und gepusht (`ff65333`).

### Pontix *(entfernt 12.12.2026)*
- **Status:** Aus dem Portfolio entfernt (ADR-002, revidiert). Lokale Klone `Pontix` und das Duplikat `pons` gelöscht, die damalige Sicherung unter `C:\Develop\_archiv` existiert nicht mehr (16.12.). Der SpecLab-Validator ist entfernt. `Arnold1307/pons` ist auf GitHub archiviert, `Arnold1307/veritas` leitet dorthin weiter.

### Prüfstand (Pipeline)
- **Allein:** Read-only Review-CLI für Diffs, GitHub-PRs und GitLab-MRs, Secret-Scan, Offline-Replay bekannter Fehler (`eval/replay/out/*.json` in `.gitignore`, Baseline bleibt getrackt).
- **Im Verbund:** Prüft gegen Spec, Regeln und Tests; liefert `review.feedback` an ACTOR, `review.started`/`completed`/`failed` an `company-mcp`, Regelvorschläge opt-in an `company-mcp` (`pruefstand-submit-proposals`) sowie Diff-Prüfungen inkl. `traceparent` an `company-brain` (`pruefstand.brain_review`).
- **Offen:** Echte MRs im Live-Betrieb gegen freigegebenen Anbieter (WS-14); CI-Lauf für den aktuellen Stand auf `main`; Vertragspin der CI von 2.0.0 auf 2.2.0 heben.

### company-brain (Open Brain – konsolidierte Wissens-Plattform)
- **Allein:** Einheitliche Wissens-Plattform: zeigt Drift zwischen fachlichem Vault und Code-Projekt, bietet Code-Wiki (`/api/ref`, `/api/projects/{id}/context`, `POST/GET /api/local/pages` mit `spec_ref` und `wiki.updated`), Merge-Request-Prüfung (`POST /api/reviews/merge-request`), Code-zu-Doku-Generator (`docgen`, `/api/doc-runs*`, `/doku`), Wissens-Chat mit Context-Ring, Kontext-Zirkel, durchsuchbare PostgreSQL-Ad-hoc-Uploads (`upload_chunk` FTS + PDFBox-Extraktion, `/api/context/uploads/search`), geplante/manuelle sowie HMAC-SHA256-signierte Webhook-Agenten (`/hooks/agents/{token}`, Rotation, Rate-Limit), persönliche MCP-Server-Tokens, `POST /mcp` sowie eigenen Eval-Korpus (40 synthetische Fälle).
- **Im Verbund:** Einzige Wissens-Plattform des SDLC-Workspaces (revidierter ADR-003, 16.11.2026); ersetzt Alt-Wiki und `contextchat` unter strikter GitLab-`AccessScope`-Bindung, übernimmt Schritt 7 im Golden Path und bedient `pruefstand.brain_review` über `/api/reviews/merge-request`.
- **Offen:** Datenschutzbeschluss (WS-17) vor Eval-Export.

### Alt-Wiki *(archiviert 16.11.2026)*
- **Status:** Lesepfad in `company-brain` (Modul `wiki`) aufgegangen; Deprecation-Banner gesetzt, archiviert. Am 21.11.2026 lokal, im Golden Path, in der Observability und im Katalog entfernt.

### contextchat *(archiviert 16.11.2026)*
- **Status:** Vollständig in `company-brain` (Module `context`, `assistant`, `agent`, `mcpclient`) aufgegangen; Deprecation-Banner in `README.md` gesetzt, im Dienstkatalog als `archiviert` markiert.

### company-skill-path *(archiviert 16.11.2026)*
- **Status:** Vollständig in `company-mcp` aufgegangen: persönliche Skills (`personalskill`), Skill-Katalog mit Forks und Social (`skillcatalog`), Community-Import (`discover`), Eval Lab (`eval`), Regel-Vorschlagseingang (`ruleproposal`), AI Authoring (`ai`). `ARCHIVED.md` gesetzt, auf GitHub archiviert, lokaler Klon am 18.11.2026 entfernt.

### KANON *(archiviert 16.11.2026)*
- **Status:** Vollständig in `company-mcp` aufgegangen: Organisationshierarchie (`org`), Governance-Submissions mit Prüfkette und Vier-Augen-Freigabe, Releases, Installationen, Kill-Switch, Audit-Hash-Chain (`governance`), AI Gateway (`ai`). `ARCHIVED.md` gesetzt, auf GitHub archiviert, lokaler Klon am 18.11.2026 entfernt. Die Rolle „einzige Schreibstelle für freigegebene Skills“ (ADR-001) liegt damit bei `company-mcp`.

### company-mcp
- **Allein:** MCP-Server mit Katalog für Tools, Prompts und Resources pro Mandant, Projekt und Person, Skill-Governance (neue Skills für gemeinsame Bereiche nur mit Freigabe einer zweiten Person), KI-Gateway, Ereignisspeicher, Release-Nachweisen (inkl. `openhtmltopdf-pdfbox` und Rolle `AUDITOR`) sowie WS-11-Regressionsläufen (`tpr_regression_run`).
- **Im Verbund:** Liefert Skills, betreibt das KI-Gateway mit Ledger und Budget, nimmt Ereignisse an (mit Mandantenprüfung) inkl. `skill.publish_requested` und `alert.firing`/`alert.resolved`, baut Nachweise (inkl. Auto-Build auf `release.deployed`) und stößt WS-11-Regressionsläufe bei `model.changed`/`skill.publish_requested` an.
- **Offen:** Die technische Registry (`/admin/items`) kennt keine zweite Person; Admins und Projekt-Editoren veröffentlichen dort allein.

### ai-learning
- **Allein:** Aus Artikel, PDF oder Notizen entsteht eine Micro-Lerneinheit mit Video, Text und Fragenbank.
- **Im Verbund:** Onboarding aus freigegebenen Specs; Lerneinheit-Entwürfe aus Incidents (WS-10).
- **Erledigt 23.11.:** Spring Boot 4.1.2, Spring AI 2.0.2, Jackson 3 (`497aa66`, auf `main` über `e21d133`; Entscheidung E61).
- **Stand 16.12.:** Java 25 und Spring Boot 4.2.0, Migrationen bis V46.
- **Erledigt 16.12.:** Umstieg auf `sdlc-contracts` 2.2.0 in Maven-Profil, CI, Release und Doku (siehe `ai-learning/CHANGELOG.md`). Ein aktueller GitHub-CI-Lauf auf `main` wurde am 18.12. nicht live abgefragt.

### ReleaseProof
- **Allein:** Python-CLI (`releaseproof`) und GitHub Action. `gaps` meldet Änderungen ohne Anforderung, Freigabe oder Testbeleg, `release` baut den Nachweis, `verify` prüft ihn, `affected` findet betroffene Releases zu einer Schwachstelle.
- **Im Verbund:** Erzeugt `sdlc-evidence/v1` auch für Repos ohne company-mcp; liest unter anderem `factory-spec/v1` aus SpecLab. Sendet und empfängt keine Ereignisse.
- **Stand:** Früher Prototyp (Version 0.1.0), privates Repo `Arnold1307/ReleaseProof` (zuvor `nachweis`), 43 lokale Tests (19.12.); CI-Lauf auf dem umbenannten Repository steht noch aus.
- **Offen:** Kein externer Pilot; Owner im Katalog nicht benannt.

### Rulewright
- **Allein:** Maven-Bibliothek nach dem Vorbild von Anthropics Sprache Rattle. Ein Mensch schreibt das Interface mit Regeln (`@Rule`, `@ThrowsWhen`, `@Modifies`, `@Invariant`), die KI schreibt die Klasse. `@ContractTest` prüft sie mit erzeugten Eingaben (inkl. `@TestValueSource`) und nennt das kleinste Gegenbeispiel. Ab `0.6.0` nennen `@Rule` und `@ThrowsWhen` per `criteria` die belegten Akzeptanzkriterien und schreiben JUnit-XML nach `target/contracts`. Geänderte Verträge brauchen eine Freigabe, zu schwache Verträge werden gemeldet.
- **Im Verbund:** Ergänzt ACTOR (Umsetzung) und Prüfstand (Review) um eine Prüfung im Build und liefert ab `0.6.0` je verknüpfter Regel JUnit-XML für Crucible (`test.completed`, siehe [docs/sdlc-kette.md](docs/sdlc-kette.md), Abschnitt 3.1). Sendet und empfängt selbst keine Ereignisse. Docker Compose im Superprojekt enthält dafür den Prüflauf `rulewright-check`, keinen Dienst.
- **Stand:** Version 0.6.0, öffentlich auf GitHub (MIT-Lizenz), 56 Tests (31.12., lokal auf diesem Rechner: 38 Bibliothek, 12 `example`, 6 `existing-project`), geprüft mit Spring Boot 4.2.1 und 3.5.16. Vier Backends nutzen vorerst vendoriertes `0.5.0` unter `backend/libs/maven-repo`, bis ihre Verträge Spec-Kriterien nennen: **Lodestar** (Bewertung, Gate G0), **company-mcp** (`QualityScoreCalculator`, `ApprovalPolicyEvaluator`), **ACTOR** (`SprintService`, `TimeTrackingService`) und **ai-learning** (`LlmKostenRechner`, `VideoBudget`).
- **Grenze:** Gründliches Testen, kein mathematischer Beweis. Prüft keine Formate zwischen Diensten; das bleibt bei sdlc-contracts. Liest die Spezifikation nicht selbst: Kriterien ohne Regel meldet Crucible.
- **Offen:** als Submodul aufnehmen, Anbindung in **SpecLab** und **company-brain**, Owner.


### Phasenprojekte (Entwurf, ADR-005, 12.12.2026)

Alle zehn: nur `README.md` und `specs/01`–`04`, kein Code, kein Git-Remote, Owner offen. Gemeinsame Regeln aus [`docs/sdlc-kette.md`](docs/sdlc-kette.md): eine Aufgabe je Projekt, eine Wahrheit je Ding, integrieren vor bauen, Freigabe per PR-Review, lokal = CI.

### Lodestar
- **Allein:** Intake für Ideen, Bedarfe und Rückmeldungen mit Dublettenerkennung (Embeddings über das Gateway), Bewertung nach RICE oder WSJF, Entscheidungsprotokoll.
- **Im Verbund:** Gate G0 durch die Portfolioverantwortung; `idea.accepted` mit Receipt an SpecLab (`idea_ref` in der Spec); Folgeideen aus `incident.closed` über den Feed.
- **Grenze:** keine Specs (SpecLab), keine Aufgaben (ACTOR), keine Lern-Themenwünsche (ai-learning).

### Keystone
- **Allein:** CLI und GitHub Action für Design-Dossiers (`docs/design/DES-*.md`), MADR-ADRs, `threats.yaml` (STRIDE/LINDDUN), Structurizr-Modell, ADR-Portal und Fitness-Function-Vorlagen.
- **Im Verbund:** Gate G1a per PR mit CODEOWNERS `architektur` (+ `security` bei Hochrisiko); `design.approved`/`risk.accepted`; `register.json` für Prüfstand; Vertrag `sdlc-design/v1`.
- **Grenze:** kein Server; Artefakte liegen im Produkt-Repo. Löst `scripts/adr-register.py` ab.

### Foundry
- **Allein:** `foundry run` führt dieselbe Stufenfolge lokal und in CI aus; ein Image je Commit per Digest, CycloneDX-SBOM, SLSA-L3-Provenance über wiederverwendbare Workflows und GitHub-Attestations (keyless).
- **Im Verbund:** `build.completed` mit Digest; Grundlage für Crucible, Aegis, Slipway und den Nachweis (`PROVENANCE_MISSING`).
- **Grenze:** bewertet keine Tests und keine Schwachstellen.

### Crucible
- **Allein:** vier Teststufen (unit ohne Netz, service, contract, e2e), flüchtige Compose-Umgebung je Lauf, synthetische Testdaten mit PII-Prüfung, Flaky-Erkennung mit Quarantäne-Datei (Ablauf nach 30 Tagen).
- **Im Verbund:** Absender von `test.completed` (übernimmt von sdlc-plattform), Kriterien-Belege für Prüfstand und SpecLab, Gate-API für Slipway, Smoke-Tests nach dem Deploy.
- **Grenze:** baut keine Artefakte, prüft keine Sicherheit.

### Aegis
- **Allein:** `aegis scan` mit Gitleaks, Semgrep, OSV, Trivy, ZAP; Richtlinie als Code (OPA/Rego); Ausnahmen als OpenVEX mit höchstens 90 Tagen; Überwachung deployter Versionen über Dependency-Track mit KEV und CRA-Uhr.
- **Im Verbund:** `security.gate_evaluated` für Slipway, `vulnerability.detected` für Phoenix; Rotationsaufgabe an den Besitzer aus dem Portcullis-Inventar; übernimmt `security.yml`, Dependabot und die Lizenzprüfung des Prüfstands.
- **Grenze:** behebt nichts selbst; Prüfstand bleibt Review.

### Slipway
- **Allein:** Umgebungen als Code (`environments/<env>/<dienst>.yaml` mit Digest), Promotion per PR, Compose-over-SSH-Agent, Blue/Green über Traefik, automatischer Rollback, Feature-Flags mit Besitzer und Ablaufdatum (flagd/OpenFeature).
- **Im Verbund:** Deploy-Richtlinie fragt Foundry, Crucible, Aegis, SpecLab (Gate 3) und Sentinel (Fehlerbudget) ab, fail closed; Absender von `release.deployed`/`rolled_back`/`blocked`.
- **Grenze:** keine fachliche Freigabe (SpecLab), keine Überwachung (Sentinel).

### Sentinel
- **Allein:** SLO als Code im Sloth-Format, erzeugte Multi-Window-Multi-Burn-Rate-Alarme, Bereitschaftspläne als YAML, eigener Alarm-Router mit Quittung und Eskalation, Runbook-Prüfung, Backup-/Restore-Probe.
- **Im Verbund:** Page-Alarme mit Receipt an Phoenix; Fehlerbudget-API und `slo.budget_exhausted` für Slipway; übernimmt `observability/` aus sdlc-plattform.
- **Grenze:** keine Incident-Führung, keine Telefonie.

### Phoenix
- **Allein:** Incident-Lebenszyklus mit Schweregraden S1–S4, Incident-Commander-Rolle, automatische Zeitleiste aus dem Feed, vermuteter Auslöser-Deploy, schuldfreie Nachbetrachtung innerhalb von 5 Arbeitstagen, Meldefristen nach CRA.
- **Im Verbund:** **Quelle für den vorhandenen company-mcp-Empfänger** `POST /api/v1/incidents/closed` (Regelvorschlag, Spec-Kandidaten, Weiterleitung an ai-learning und SpecLab sind dort gebaut); Maßnahmen als ACTOR-Aufgaben; `postmortem.published` für company-brain und Lodestar.
- **Grenze:** baut den Rückkanal nicht nach; Spec-Zuordnung liegt in company-mcp.

### Tidemark
- **Allein:** DORA mit fünf Kennzahlen (inkl. Rework Rate) und K-1…K-12 (Spec-, Review-, KI-, Flaky-, Sicherheitskennzahlen), Basislinie, Konfidenzintervalle, Monatsbericht.
- **Im Verbund:** liest alles über den Feed (WS-24); Ergebnisse für Portfolio und Teams; löst `GET /api/v1/metrics/dora` in company-mcp nach einem Gleichstandstest ab.
- **Grenze:** keine Einzelpersonen; Teamebene nur ab 5 Personen und nur mit Schalter `TIDEMARK_TEAM_VIEW_ENABLED` (Mitbestimmung).

### Portcullis
- **Allein:** Spring-Starter `de.sdlc:sdlc-security`, Python-Paket `sdlc_auth`, OpenTofu-Module für Entra-App-Registrierungen, `roles.yaml` als Rollenkatalog, mock-oauth2-server für lokal.
- **Im Verbund:** eine Identität je Dienst und Pipeline (Workload Identity Federation), App-Rollen statt geteilter Tokens, Geheimnis-Inventar `secrets.yaml` mit Besitzer und Rotation, Rezertifizierung je Quartal (`access.review_completed`), Token-Austausch für Agenten (RFC 8693).
- **Grenze:** kein eigener Identity Provider; Entra bleibt Quelle.

---

## 6 Was in der SDLC-Kette noch fehlt (historische Backlog-Sichtung vom 13.11.2026)

Die nachfolgenden Vorschläge sind nicht gegen den Arbeitsstand vom 14.11.2026 neu priorisiert. Für aktuelle Blocker und Reihenfolge sind `PROJEKTSTATUS.md` und der Integrationsplan maßgeblich.

### 6.1 Neue Workstreams (ergänzt am 13.11.2026)

| WS | Titel | Warum | Erste Aufgabe |
|---|---|---|---|
| [WS-20](specs/20-architektur-und-design.md) | Architektur- und Design-Stufe | Zwischen Gate 1 und Umsetzung werden Entscheidungen und Risiken nirgends festgehalten | `## Design` im Vertrag (additiv) |
| [WS-21](specs/21-testausfuehrung.md) | Testausführung, Umgebungen, Testdaten | WS-09 liest Ergebnisse, aber niemand definiert, wo und womit getestet wird; die Prüfung vom 13.11. zeigte umgebungsabhängige Tests | Umgebungsabhängige Tests beseitigen, Teststufen trennen |
| [WS-22](specs/22-auslieferung-und-umgebungen.md) | Auslieferung und Umgebungen | `release.deployed` ist simuliert; ohne echten Deploy kein belastbarer Nachweis und keine DORA-Kennzahlen | Deploy-Workflow gegen lokale `staging` |
| [WS-23](specs/23-betrieb-slo-und-alarmierung.md) | Betrieb: Service-Ziele, Alarmierung, Bereitschaft | WS-10 beginnt nach dem Incident; die Erkennung fehlt | `slo.yaml` und Alarm „nicht erreichbar“ |

### 6.2 Offene Übergaben (Stand nach Schließung der 13.11.-Lücken)

1. ~~Absender der Ereignisse (WS-06 T3–T5)~~ → umgesetzt (`SpecApprovedEventPublisher`, `ACTOR SdlcEventPublisher`, `company-brain WikiEventHttpAdapter`, `Pipeline`, `company-mcp`).
2. ~~Consumer-Umstellung aufs Gateway (WS-03 T11–T14)~~ → umgesetzt (`check-no-provider-keys.sh` Exit 0).
3. ~~Prüfstand → Regelvorschläge an company-mcp~~ → umgesetzt (`pruefstand-submit-proposals` → `/api/v1/rule-proposals`).
4. ~~Prüfstand → company-brain MR-Review~~ → umgesetzt (`pruefstand.brain_review` + Golden Path `steps/review.py`).
5. ACTOR-Prompt-Nutzung für Skills aus `company-mcp` (McpProvider `COMPANY_BRAIN` und `COMPANY_MCP` sind vorhanden; Prompt-Integration bleibt offen).


### 6.3 Lückenprüfung über alle Projekte (12.12.2026)

Nach dem Anlegen der Phasenprojekte wurden alle bestehenden Repos gegen das Kettendokument geprüft (Code-Suche nach Überschneidungen, Ereignisregister, Katalog). Befunde und Folgen:

| # | Befund | Folge | Wo festgehalten |
|---|---|---|---|
| L-1 | company-mcp speicherte Ereignisse, hatte aber noch keinen gemeinsamen Feed. Ohne Lesestelle bräuchten Phasenprojekte Punkt-zu-Punkt-Verbindungen. | WS-24 `GET /api/v1/events` mit Cursor und `events.read`; lokal umgesetzt, noch nicht produktionsabgenommen. | `specs/24-ereignis-feed.md`, `tasks/24-ereignis-feed.md`, Kette 6.1 und 8 |
| L-2 | Der WS-10-Empfänger ist in company-mcp **schon gebaut** (`POST /api/v1/incidents/closed`, `IncidentFeedbackService`, `SpecCandidateResolver`, `confirm-spec`). Das Ereignisregister führte `incident.closed` als „ohne Empfänger-Code“. | Phoenix wird nur **Quelle** und baut den Rückkanal nicht nach; Register korrigiert (Status Entwurf, Empfänger benannt) | Phoenix 01–04, `docs/event-registry.md` |
| L-3 | company-mcp hat bereits `GET /api/v1/metrics/dora` (drei Kennzahlen, getestet). | Tidemark übernimmt die Definitionen, Gleichstandstest (Tidemark A-12), danach Abkündigung | Tidemark 01, 02, 04 |
| L-4 | ACTOR `AdrExportService` schreibt ADRs nach `docs/adrs/` ohne Produkt-ID und ohne PR. | Angleichung an Keystone: `docs/adr/ADR-<NNN>-<titel>.md`, MADR, als PR | Keystone 03, Kette 7 |
| L-5 | Prüfstand enthält Lizenzprüfung (`license_policy.py`) und SBOM-Erzeugung (`pruefstand-sbom`, `manifest_inventory.py`). | Lizenzregeln ziehen zu Aegis, SBOM zu Foundry; Prüfstand bleibt Review | Aegis 01, 04; Kette 7 |
| L-6 | Rotationsaufgaben waren als Übergabe an Portcullis beschrieben, Portcullis ist aber kein laufender Dienst. | Aegis legt Rotationsaufgaben als ACTOR-Aufgabe für den Besitzer aus `secrets.yaml` an | Aegis 01–03, Portcullis 01, 03 |
| L-7 | Gate-3-Abfrage von Slipway nutzte ein nicht katalogisiertes Token. | App-Rolle `release.gate.read`; zusätzlich `incident.close` für Phoenix | Portcullis 03 |
| L-8 | ai-learning hat eigene „Themenwünsche“ (`/api/wuensche`). | Bleiben dort; Lodestar nimmt nur Produkt- und Kettenwünsche an | Lodestar 01 |
| L-9 | Die Übersichtsseite `sdlc-plattform/site/content.py` beschreibt die „acht Open-Source-Projekte“ ohne die Phasenprojekte (Pontix ist dort bereits entfernt). | Phasenprojekte erst nach Annahme von ADR-005 und mit erstem Code auf die Seite nehmen; bis dahin ist die Seite korrekt | bewusst offen |
| L-10 | Katalog: alle 22 Einträge mit Owner „zu benennen“. | Owner je Projekt benennen, bevor ein Phasenprojekt M1 startet | `catalog.yaml` |
| L-11 | Pflichtänderungen an Bestandsprojekten: SpecLab (`idea_ref`, `design_relevant`, `design_ref`), ACTOR (Design-Sperre, Commit-Trailer, Aufgabenimport mit Receipt, K-9-Umfrage), company-brain (ADRs, Nachbetrachtungen, Runbooks indexieren), ai-learning (`postmortem.published`), sdlc-contracts (15 neue Fixtures und Payload-Schemas, `sdlc-design/v1`, neue Lückencodes in `sdlc-evidence/v1`). | als Abhängigkeiten in den Phasenprojekten und in Kette 7 aufgeführt; je Repo eigene Spec nötig | Kette 7 |
| L-12 | **Kein Ereignis-Sender nutzt eine Outbox oder Wiederholungen** (SpecLab, ACTOR, company-brain, Prüfstand). Ein Netzfehler löscht das Ereignis; der Nachweis zeigt dann falsche Lücken. `java-outbox` 0.2.0 ist vorhanden, wird aber nur für SpecLab → ACTOR genutzt. company-mcp erkennt Doppelte, Wiederholungen sind sicher. | WS-25 A-1 (Teil A, vor den Phasenprojekten) | `specs/25-anschluss-bestandsprojekte.md` |
| L-13 | **SpecLab meldet die falsche freigebende Person:** `approved_by = version.getCreatedBy()`, weil `SpecApproved` keine Person trägt. Selbstfreigaben sind im Nachweis nicht erkennbar. | WS-25 A-2 | `specs/25-anschluss-bestandsprojekte.md` |
| L-14 | **Sender, Schemas und Auswerter laufen auseinander:** Alle Payload-Schemas sind geschlossen. SpecLab sendet verbotene Felder, company-mcp wertet `threat_model_*` aus, die kein Sender setzt und das Schema verbietet; `THREAT_MODEL_MISSING` kann nie anschlagen. | Vertrag 2.2.0 (Kette 6.3), Senderprüfung (WS-25 A-3), Keystone A-14 | Kette 6.3, Keystone 02 |
| L-15 | **Stilles Überspringen** bei fehlender Konfiguration in allen Sendern (`return "skipped"` mit Warnung). | WS-25 A-4 (Health-Indikator `sdlcEvents`) | `specs/25-anschluss-bestandsprojekte.md` |
| L-16 | **WS-20 ist weiter als geführt:** `## Design` steht seit `sdlc-contracts` 2.1.0 im Vertrag, SpecLab rendert ihn, `THREAT_MODEL_MISSING` existiert. ADR-IDs folgen dem Muster `^ADR-[0-9]+$`. | Keystone baut darauf auf (A-13, A-14), ADR-IDs `ADR-<NNN>` je Repo, global `<produkt>/ADR-<NNN>`; WS-20-Aufgabenstatus korrigiert | Keystone 01–03, `tasks/20-…` |
| L-17 | **Begriffe der Phasenprojekte wichen von vorhandenen Enums ab:** `prod` statt `production`, Kriterienstatus statt Teststatus, S1–S4 statt P1–P4, `task_refs` neben vorhandenem `merged_tasks`. `release_id` ist heute `v1.4.0` ohne Dienst. | angeglichen; `release_id` mit Übergang auf `<dienst>@<semver>` | Slipway 03, Crucible 03, Phoenix 03, Kette 4 |

**Bewusst noch ohne Projekt** (geprüft, aber kein eigenes Projekt gerechtfertigt):
- **Stilllegung von Diensten:** Katalogstatus `archiviert` plus Checkliste reichen; bei Bedarf Erweiterung von Slipway (Umgebung abbauen) und Portcullis (Identität löschen).
- **Infrastrukturkosten (FinOps):** KI-Kosten deckt das Gateway-Budget; Build-Kosten Foundry A-Kostenbudget. Cloud-Kosten erst bei echtem Betrieb.
- **Endnutzer-Dokumentation:** company-brain `docgen` deckt Entwickler-Doku; Endnutzer-Doku gehört in die Produkt-Specs.
- **Barrierefreiheit:** als Testart in Crucible (axe in e2e) vorgesehen, kein eigenes Gate; WS-19.
- **Datenschutz:** WS-17 bleibt Querschnitt; Crucible (synthetische Daten) und Tidemark (Teamregel) setzen Teile um.

---

## 7 Verbesserungen (historische Empfehlungen vom 13.11.2026)

### 7.1 Sofort (Risiko, Stand 15.11.2026)
- **Arbeit sichern:** Stashes mit WIP in `Pipeline`, `SpecLab` und `company-brain` sowie zwei ungetrackte Dateien in `sdlc-plattform`. Committen oder verwerfen entscheidet der Projektverantwortliche; kein Commit ohne Freigabe. Die Angabe „uncommittete Änderungen in neun Repos“ vom 13.11. ist überholt: Alle Repos sind synchron.
- **Version veröffentlichen und vereinheitlichen:** Erledigt 23.11.: Tag `v2.0.0` für `sdlc-contracts` ist auf GitHub (Spec A-11). Ob CI-Runner `2.0.0` ohne Tag auflösen, ist nicht geprüft.
- **Erledigt, nicht mehr offen:** Doppelte Migration `V16` in SpecLab (`V27` ist getrackt); Telemetrie-Modul der Pipeline ist committet.
- **WS-12 A-1 aktualisieren:** KANON und company-brain haben inzwischen ein Remote; offen ist nur, dass alle Remotes unter `Arnold1307` mit dem angemeldeten Konto nicht erreichbar sind.

### 7.1a Befunde aus den Subagent-Läufen (13.11. — Status nachgezogen)
- ~~**Rolle `AUDITOR`** fehlt im Java-Enum `iam.Role`~~ → erledigt in `company-mcp` `iam.Role` (`AUDITOR`, `EvidenceAccess`).
- ~~**Zuordnung Release → Ereignisse** hat keinen Vertrag~~ → Payload-Schemas für `release.deployed`, `test.completed` u. a. in `sdlc-contracts/schemas/payloads/` (vorläufig) ergänzt.
- ~~**PDF-Ausgabe** braucht `openhtmltopdf-pdfbox` in der POM von company-mcp~~ → erledigt (`openhtmltopdf-pdfbox:1.0.10` + `MusterNachweisPdfTest`).
- ~~**Lücke im Nachweis-Bau** bei `release.deployed` (A-3)~~ → erledigt durch `EvidenceAutoBuildListener` in `company-mcp`.
- ~~**Namenskonflikt:** Zwei Dateien heißen `test_event_fixtures.py`~~ → umbenannt nach `sdlc-contracts/tests/test_root_event_fixtures.py`.
- **Ungeprüft:** jq-Filter in den Workflows, Action-Versionen in `security.yml` im echten GitHub-Actions-CI-Lauf (durch Account-Billing-Limit blockiert).
- **Staging-Modus** des Golden Path braucht `GOLDEN_PATH_IMAGE_DIGEST`, weil der Lauf kein Image baut.
- ~~**Outbox:** `FOR UPDATE SKIP LOCKED` fehlt~~ → erledigt in `sdlc-contracts/java-outbox` (0.2.0).
- ~~**Testartefakt** `eval/replay/out/*.json` nicht in `.gitignore`~~ → in `Pipeline/.gitignore` ignoriert (Baseline `2026-11-10.json` und `latest.json` bleiben getrackt).

### 7.2 Strukturell
- **Ein Ort für Dienst-Metadaten:** `sdlc-plattform/catalog.yaml` mit Dienst, Besitzer, Repo, Ports, Verträgen, Versionen, Runbook, Dashboard. Heute ist dieses Wissen über README-Dateien verteilt. Wird von WS-13 (App-Leiste), WS-22 (Umgebungen) und WS-23 (Runbooks) gelesen.
- **Toolchains festlegen:** Java 21 vs. 25 (sdlc-contracts, company-brain) und Spring Boot 3.5 vs. 4.1 (ai-learning) bewusst entscheiden und je Repo deklarieren (WS-21 A-4).
- **Geheimnisse:** Das Service-Token von company-mcp ist ein einzelnes geteiltes Geheimnis für alle Absender. Ziel: Dienstidentitäten pro Absender (WS-04) und Rotation; bis dahin ein Token pro Dienst.
- **Modulgrenzen in SpecLab:** `ProjectService` ist per `@NamedInterface` breit freigegeben; besser ein schmaler Port oder ein Ereignis (Regel in `SpecLab/CLAUDE.md`).
- **Tests unabhängig von der Umgebung:** Keine Log-Assertions auf globale Ausgabe, keine festen Pfade, keine stillen Abhängigkeiten von lokalen Diensten (WS-21).
- **Doku-Hygiene:** Einige READMEs nennen veraltete Teststände (SpecLab: Stand 26.10.). company-brain-README und company-mcp-Teststand am 13.11. nachgezogen.

### 7.3 Bewusst nicht
- ~~Keine portfolioweite Priorisierung oder Roadmap-Software: ACTOR-Backlog und SpecLab-Workflow reichen für den Pilot.~~ **Revidiert 12.12.2026 (ADR-005):** Nach Entfernung von Pontix fehlt jede Intake-Stelle; Lodestar übernimmt Intake und Gate G0. Weiterhin keine Roadmap-Software mit Zeitplänen.
- Kein zweites Wiki, kein zweites Budget, keine zweite Skill-Wahrheit, kein zweites Umsetzungssystem (ADR-001, ADR-002, ADR-003, WS-18).
- Keine Framework-Migration als Voraussetzung (ADR-004, WS-13).
- Keine eigenen Oberflächen für Freigaben, die ein PR-Review abdeckt (Keystone, Aegis-Ausnahmen, Slipway-Promotion); eigene Oberflächen nur für Lodestar und Phoenix (ADR-005).
- Kein Message-Broker, solange der Abruf über den Feed (WS-24) mit 30–60 s reicht.

---

## 8 Empfohlene Reihenfolge (historischer Planungsstand)

1. **Bereits erledigt:** Der 2.0.0-Quellcommit ist auf `sdlc-contracts/main`; der Tag `v2.0.0` ist seit 23.11. auf GitHub.
2. **Nachweis-Kern:** WS-06 Outbox, Zusammenbau, Endpunkte, CLI.
3. **Tests reproduzierbar:** WS-21 T2/T3 (klein, sofort wirksam), dann Teststufen.
4. **Absender anschließen:** WS-06 T4/T5 und Gateway-Umstellung WS-03.
5. **Auslieferung:** WS-22 gegen lokale `staging`, damit `release.deployed` echt wird.
6. **Betrieb:** WS-23, danach WS-10 (Rückkanal) und WS-07 (Wirkung).
7. **Design-Stufe:** WS-20, sobald der Vertrag ohnehin geändert wird.

---

## 8a Analyse nach dem Commit-Lauf (13.11.2026, Nachtrag)

**Stand:** Pipeline sendet `review.completed`, Alt-Wiki `wiki.updated` (je mit Datei-Fallback). SpecLab und ACTOR senden nichts. Das Ereignisregister zählt 18 Typen: 5 umgesetzt lokal, 9 Entwurf, 4 geplant. Alle Repos sind committet und synchron; Stashes in Pipeline, SpecLab und company-brain enthalten noch Arbeit (Stand 15.11.).

**Was fehlt, nach Gewicht:**
1. **Kein End-to-End-Nachweis.** Der Nachweis-Builder hat echte Ereignisse aus Pipeline und Alt-Wiki nie empfangen. Die Tests arbeiten mit Fixtures.
2. **SpecLab und ACTOR sind nicht angebunden.** `spec.approved`, `task.*` und `merge.approved` fehlen im Nachweis. Entscheidung offen: Outbox-Baustein als Java-Abhängigkeit (Tag oder lokaler Pfad).
3. **Rollen und Gates widersprechen sich.** Gate-3-Rolle fehlt im Code, Gate-1-Freigebende weichen ab, AUDITOR fehlt im Enum. Das sind die fünf Blocker in `docs/entscheidungsvorlage.md`.
4. **Zwei Nachweislogiken.** SpecLab (zehn Lückencodes, eigene Hash-Kette) und company-mcp (vier Codes).
5. **Keine Besitzer.** Alle 13 Dienste im Katalog sind „zu benennen“. Keine Bereitschaft, keine Rotation.
6. **Keine CI-Läufe.** Workflows, Vertragstags und Zusammenbauten sind nur lokal geprüft.

**Risiken:**
- ACTOR: Umnummerierung V3→V7 bricht Datenbanken, die V3 bereits angewendet haben.
- Zu diesem Zeitpunkt fehlten Alertmanager-Header. Am 14.11. wurden file-backed Header konfiguriert; der Laufzeitversuch scheiterte an fehlenden Secret-Dateien. Authentifizierte Alarmzustellung bleibt offen.
- Pipeline und Alt-Wiki ohne Token und Mandanten-ID landen still als Datei und nie im Nachweis.

**Verbesserungen:** End-to-End-Test mit beiden Quellen gegen company-mcp; Warnung, wenn Ereignisse nur als Datei landen; die fünf Blocker entscheiden, damit viele Konflikte aus dem Glossar wegfallen.

## 9 Änderungen gegenüber der Übersicht vom 05.11.2026

- **Entfernt:** `ki` (Spring-AI-Demo) und Flightdeck – beide nicht im Workspace (Flightdeck lokal am 21.11.2026 gelöscht); Flightdeck steuert keinen Golden Path (Produktkarte).
- **Neu:** `sdlc-contracts` und `sdlc-plattform` als Klammer; Workstreams WS-01 bis WS-23; ADR-001 bis ADR-004.
- **Präzisiert:** Prüfstand liegt im Ordner `Pipeline`; DORA-Kennzahlen kommen künftig aus Ereignissen (WS-07, WS-22) statt aus Flightdeck.
- **13.11. abends:** Pontix- und Pipeline-Feature-Branches in `main` aufgegangen und gelöscht (Pipeline über Stash gesichert). Neue Workstreams WS-20 bis WS-23 mit Specs und Aufgaben; Plattform-README verweist auf diese Übersicht. Die Übersicht wurde am 13.11. mehrfach gegen den Ist-Stand aktualisiert.
- **Erledigt seit 05.11.:** Vertragspaket und Integration in fünf Konsumenten (WS-01), Trace über vier Dienste lokal (WS-02), KI-Gateway mit Ledger, Budget, Rate-Limit, Fallback (WS-03 T1–T7), Golden Path lokal (WS-05), Ereignisspeicher und Nachweis-Schema (WS-06 T1–T2).
- **15.11.2026:** Git-Stand aller Repos neu geprüft; Vertragsversionen, Stashes und die SpecLab-Migration in den Steckbriefen und in 7.1 aktualisiert. Testzahlen unverändert, da keine Suite ausgeführt wurde.
- **23.11.2026:** Übersicht gegen Git und GitHub geprüft: alle Repos auf `origin/main`, Tag `v2.0.0` gepusht, fremde Gateway-Änderungen unverändert. Golden-Path-Prüfung für Schritt 7, Alt-Wiki-Entfernung und company-brain-Schreibpfad in den Statushinweisen oben aufgenommen. Testzahlen nur dort geändert, wo in dieser Runde gelaufen: Golden Path 40 Tests, company-brain-Build 369 Unit und 347 IT.
