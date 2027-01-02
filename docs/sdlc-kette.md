# Die durchgehende SDLC-Kette

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](overview.svg)

Stand: 31.12.2026 · Status: **Entwurf zur Freigabe** · Entscheidung: [ADR-005](../adr/ADR-005-phasenprojekte.md) · Übersicht: [PROJEKTUEBERSICHT.md](../PROJEKTUEBERSICHT.md)

Dieses Dokument legt fest, wie eine Anforderung von der Idee bis zum Betrieb und zurück durch die Projekte läuft: welche Kennung sie trägt, welches Projekt an welcher Stelle führt, welches Ereignis eine Übergabe belegt und welches Gate wer entscheidet. Die zehn Phasenprojekte vom 12.12.2026 (Lodestar, Keystone, Foundry, Crucible, Aegis, Slipway, Sentinel, Phoenix, Tidemark, Portcullis) schließen die Lücken aus Abschnitt 4 der Projektübersicht. Ihre Specs verweisen auf dieses Dokument und dürfen ihm nicht widersprechen.

## 1 Grundsätze

1. **Ein Projekt, eine Aufgabe.** Jedes Projekt führt genau eine Phase oder einen Querschnitt. Ein Projekt liefert anderen Projekten nur über Verträge aus `sdlc-contracts` oder über dokumentierte APIs zu, nie über gemeinsame Datenbanken.
2. **Eine Wahrheit je Sache.** Ereignisse speichert nur company-mcp, Wissen nur company-brain, Skills nur company-mcp, Specs nur SpecLab, Aufgaben nur ACTOR. Neue Projekte bauen keinen zweiten Ereignisspeicher, kein zweites Wiki und kein zweites Budget (ADR-001, ADR-003).
3. **Integrieren vor Bauen.** Wo ein gepflegtes Open-Source-Werkzeug die Aufgabe löst (z. B. Sloth, Dependency-Track, flagd, Structurizr), wird es eingebunden. Eigenbau nur für den Klebstoff zur Kette: Kennungen, Ereignisse, Gates und Nachweis.
4. **Alles als Code, Freigabe per Review.** Entscheidungen, Ausnahmen, Umgebungszustände, Service-Ziele und Bereitschaftspläne liegen versioniert im Repo. Eine Freigabe ist ein gemergter Pull Request mit Pflicht-Reviewern (CODEOWNERS). Eine eigene Freigabe-Oberfläche entsteht nur, wo Nicht-Entwickler entscheiden (Lodestar, Phoenix).
5. **Lokal gleich CI.** Jeder Pipeline-Schritt ist ein lokal ausführbarer Befehl; die CI-Datei ruft ihn nur auf. Damit bleibt die Kette prüfbar, auch wenn GitHub Actions blockiert ist (Billing-Sperre seit 25.11.2026).
6. **Arbeitsstatus, Entscheidung und Nachweis getrennt** (Spec `20-rollenkontrollen-status-und-ereignisse.md`). Ein Agent oder Dienstkonto trifft keine menschliche Freigabe.

## 2 Die Kette auf einen Blick

```mermaid
flowchart LR
  RA[Lodestar<br/>Idee & Priorität] -- idea.accepted --> SL[SpecLab<br/>Spec, Gate 1]
  SL -- spec.approved --> BP[Keystone<br/>Design, ADR, Bedrohungsmodell]
  BP -- design.approved --> AC[ACTOR<br/>Umsetzung]
  SL -- factory-spec/v1 --> AC
  AC <-- review.* --> PR[Prüfstand<br/>Review]
  AC -- merge.approved --> WB[Foundry<br/>Build & CI]
  WB -- ruft Stufen auf --> TF[Crucible<br/>Tests & Testdaten]
  WB -- ruft Scans auf --> SH[Aegis<br/>Sicherheit & Lieferkette]
  WB -- build.completed --> RP[Slipway<br/>Release & Deploy]
  TF -- test.completed --> RP
  SH -- security.gate_evaluated --> RP
  SL -- Gate 3 --> RP
  RP -- release.deployed --> LS[Sentinel<br/>SLO, Alarm, Bereitschaft]
  LS -- Fehlerbudget --> RP
  LS -- alert.firing --> EI[Phoenix<br/>Incident & Nachbetrachtung]
  SH -- vulnerability.detected --> EI
  EI -- incident.closed --> MCP[company-mcp<br/>Regelvorschlag]
  EI -- incident.closed --> AL[ai-learning<br/>Lerneinheit]
  EI -- incident.closed --> SL
  EI -- Folgeidee --> RA
  MCP[(company-mcp<br/>Ereignisspeicher & Nachweis)]
  PE[Tidemark<br/>Wirkung, DORA] -. liest Ereignisse .-> MCP
  PF[Portcullis<br/>Identität & Zugang] -. Tokens für alle .-> RA & SL & BP & AC & RP & EI
  CB[company-brain<br/>Wissen] -. Kontext .-> BP & AC & PR & EI
  RW[Rulewright<br/>Vertragsprüfung im Build] -- Vertragstests --> RA & AC & MCP & AL
  RW -. offen (main ohne src) .-> CB
  RW -- JUnit je Kriterium ab 0.6.0 --> TF
```

Alle Projekte senden ihre Ereignisse als `sdlc-event/v1` an den Ereignisspeicher von company-mcp. Daraus entstehen der Nachweis pro Release (company-mcp) und die Kennzahlen (Tidemark).

## 3 Phasen, Führung und Abgrenzung

| # | Phase | Führendes Projekt | Macht | Macht ausdrücklich nicht |
|---|---|---|---|---|
| 0 | Idee, Bedarf, Priorisierung | **Lodestar** (neu) | Ideen und Rückmeldungen annehmen, bündeln, bewerten (RICE/WSJF), an SpecLab übergeben | Keine Specs, keine Aufgaben, keine Roadmap-Software |
| 1 | Anforderung und Spec | SpecLab | Spec mit Kriterien, Gates 1–3, Export `factory-spec/v1` | Kein Design, keine Priorisierung über Projekte |
| 2 | Architektur und Design | **Keystone** (neu) | Design-Dossier, ADR-Register, C4-Modell, Bedrohungsmodell, Fitness-Funktionen, Design-Freigabe | Keine Anforderungen, kein Modellierungseditor, kein Code-Wissen (company-brain) |
| 3 | Umsetzung | ACTOR | Aufgaben, Agenten, Merge-Freigabe | Kein Build, kein Deploy |
| 4 | Code-Review | Prüfstand | Diff gegen Spec, Regeln, ADRs prüfen (read-only) | Kein blockierendes Sicherheits-Gate (Aegis), keine Testausführung |
| 5 | Build und CI | **Foundry** (neu) | Pipeline-Gerüst, Toolchains, Images, SBOM-Erzeugung, Provenance (SLSA), lokale CI | Keine Testsemantik (Crucible), keine Sicherheitsbewertung (Aegis), kein Deploy (Slipway) |
| 6 | Testausführung, Testdaten | **Crucible** (neu) | Teststufen, ephemere Testumgebungen, synthetische Testdaten, Kriterien-Belege, Flaky-Quarantäne | Keine Deploy-Umgebungen (Slipway), kein Review |
| 7 | Sicherheit und Lieferkette | **Aegis** (neu) | SAST/SCA/Secrets/Container/IaC/DAST, Richtlinien, Ausnahmen (VEX), Schwachstellen nach dem Release, CRA-Meldepflichten | Kein Bedrohungsmodell (Keystone), kein Pen-Test-Ersatz |
| 8 | Auslieferung und Umgebungen | **Slipway** (neu) | Umgebungen als Code, Promotion per Digest, Deploy-Richtlinie, Rollback, Feature-Flags, `release.deployed` | Keine fachliche Freigabe (SpecLab Gate 3), kein Nachweis (company-mcp) |
| 9 | Release-Nachweis | company-mcp | Ereignisspeicher, Nachweis `sdlc-evidence/v1` | Keine Ereignisauswertung für Kennzahlen (Tidemark) |
| 10 | Betrieb, Alarm, Bereitschaft | **Sentinel** (neu) | SLO als Code, Burn-Rate-Alarme, Dashboards, Prober, Bereitschaftsplan, Fehlerbudget, Backup-Probe | Kein Incident-Ablauf (Phoenix) |
| 11 | Incident und Lernen | **Phoenix** (neu) | Incident-Lebenszyklus, Zeitleiste, Nachbetrachtung, Maßnahmen, Rückkanal | Keine Alarmregeln (Sentinel), keine Regel-Freigabe (company-mcp) |
| 12 | Wirkung messen | **Tidemark** (neu) | DORA (5 Kennzahlen), SDLC-Kennzahlen K-1…K-9, KI-Wirkung, Monatsbericht | Kein eigener Ereignisspeicher, keine Personenbewertung |
| Q | Identität und Zugang | **Portcullis** (neu) | SSO, Dienstidentitäten, App-Rollen, CI-Föderation, Geheimnisrotation, Rezertifizierung | Kein eigener Identity Provider, keine Feinrechte in Anwendungen |
| Q | Wissen | company-brain | Code-Wiki, Fachwissen, Drift, `/mcp` | – |
| Q | Regeln, Skills, KI-Gateway | company-mcp | Skills, Gateway, Budget | – |
| Q | Befähigung | ai-learning | Lerneinheiten aus Specs und Incidents | – |
| Q | Vertragsprüfung im Code | Rulewright | Regeln am Java-Interface, erzeugte Testfälle, Freigabe geänderter Verträge; läuft im Maven-Build von Lodestar, company-mcp, ACTOR und ai-learning (SpecLab und company-brain auf `main` ohne Einbindung) | Kein Review (Prüfstand), keine Teststufen; ob ein Kriterium belegt ist, entscheidet Crucible; keine eigenen Ereignisse |
| Q | Formate, Plan | sdlc-contracts, sdlc-plattform | Verträge; übergreifende Specs, Golden Path, Katalog, Übersicht | sdlc-plattform gibt Workflows und Observability an die Phasenprojekte ab (Abschnitt 7) |

### 3.1 Rulewright in der Kette

Rulewright ist keine eigene Phase. Es verbindet die Akzeptanzkriterien aus SpecLab mit den Testbelegen in Crucible, für Regeln in Spring-Diensten:

1. SpecLab liefert Kriterien wie `SPEC-7#AK-3` in `factory-spec/v1`.
2. Ein Mensch schreibt oder prüft die Regel am Interface und nennt das Kriterium: `@Rule(id = …, criteria = "SPEC-7#AK-3", …)`.
3. Die KI schreibt die Klasse dahinter (ACTOR). `mvn test` lehnt Verstöße mit Gegenbeispiel ab.
4. `@ContractTest` schreibt ab Rulewright 0.6.0 je verknüpfter Regel ein JUnit-Ergebnis nach `target/contracts`.
5. Crucible liest den Ordner (`results = "backend/target/contracts"`, Stufe `contract`) und meldet die Belege in `test.completed`. company-mcp übernimmt sie in den Release-Nachweis.
6. Geänderte Regeln fallen im Diff von `src/test/contracts` auf. Die Freigabe ist der Review an G2, nicht der Schalter `rulewright.approve`.

Rulewright sendet selbst keine Ereignisse. Es liest die Spec nicht: Ein Kriterium ohne Regel meldet Crucible (`ohne_test`), eine geänderte Kriterienformulierung meldet derzeit niemand.

Stand 31.12.2026: Die Schritte 4 und 5 sind mit dem Beispielprojekt und Crucible (Branch `claude/project-thread-dbom05`, `main` ist unvollständig) lokal geprüft, das Ereignis ist schemagültig. Die Übernahme durch company-mcp ist nur am Code gelesen. Die vier eingebundenen Backends nutzen 0.5.0 und nennen noch keine Kriterien.

## 4 Kennungen (Korrelation über die Kette)

Jede Kennung hat genau einen Erzeuger. Alle anderen Projekte übernehmen sie unverändert.

| Kennung | Format | Erzeuger | Getragen in |
|---|---|---|---|
| `idea_ref` | `IDEA-<nr>` | Lodestar | `idea.accepted`, Spec-Metadaten in SpecLab |
| `spec_ref` | Objekt `{ref, version, checksum}` (`sdlc-event/v1`) | SpecLab | Umschlag aller Folgeereignisse |
| `design_ref` | `DES-<produkt>-<nr>@<version>` | Keystone | `design.approved`, Aufgaben in ACTOR, Nachweis |
| `adr_id` | im Repo `ADR-<NNN>` (Muster aus `factory-spec/v1` 2.1.0, `^ADR-[0-9]+$`); global `<produkt>/ADR-<NNN>` | Keystone-Register (Datei im Produkt-Repo) | Design-Dossier, Prüfstand-Hinweise |
| `task_ref` | ACTOR-Aufgaben-ID | ACTOR | `task.*`, `merge.approved` |
| `commit` | Git-SHA | Git | Build, Test, Release |
| `artifact_digest` | `sha256:<64 hex>` | Foundry | Build, Scan, Release, Deploy. **Die zentrale Artefaktkennung.** |
| `test_run_id` | UUID | Crucible | `test.completed` |
| `exception_id` | `EXC-<produkt>-<nr>` (OpenVEX-Eintrag) | Aegis | `security.gate_evaluated`, Nachweis |
| `release_id` | `<dienst>@<semver>`, z. B. `shop-backend@1.4.0` | Slipway/Deploy-Workflow | `release.*`, Nachweis. Neue Deploy-Ereignisse enthalten zusätzlich `service`. Version-only IDs bleiben während der Migration schema-valid; ihre Ablehnung erfordert eine spätere Major-Version. In URLs wird `@` als `%40` kodiert. |
| `deployment_id` | UUID | Slipway | `release.deployed`, Sentinel-Markierung |
| `slo_id` | `<dienst>/<ziel>` | Sentinel | Alarme, Fehlerbudget |
| `incident_id` | `INC-<jahr>-<nr>` | Phoenix | `incident.*`, Rückkanal |
| `trace_id` | W3C, 32 hex | erster Dienst im Ablauf | jedes Ereignis |

## 5 Gates und Entscheider

| Gate | Wo | Wer entscheidet (Rolle) | Eingaben | Ergebnisereignis |
|---|---|---|---|---|
| G0 Idee angenommen | Lodestar | Portfolioverantwortung | Bewertung, Kapazität | `idea.accepted` / `idea.rejected` |
| G1 Spec freigegeben | SpecLab | PO (+ RE) | Qualitätsampel, Review | `spec.approved` |
| G1a Design freigegeben | Keystone (PR-Review) | Architektur oder DEV-Lead; Security, wenn Bedrohungsmodell Pflicht | Dossier, ADRs, Risiken | `design.approved`, `risk.accepted` |
| G2 Merge | ACTOR | Reviewer (Mensch, nicht Autor) | Prüfstand-Bericht | `merge.approved` |
| CI-Gates | Foundry-Pipeline | automatisch | Build, Teststufen, Scans | `build.completed`, `test.completed`, `security.gate_evaluated` |
| G3 Release fachlich | SpecLab | Release Manager / PO | Spec-Abnahme | Gate-3-API (`GET /api/releases/{version}/gates/3`) |
| Deploy-Richtlinie | Slipway | automatisch; `production` zusätzlich menschliche Promotion per PR | Provenance verifiziert, Aegis-Gate, E2E grün, Gate 3, Fehlerbudget | `release.deployed` / `release.blocked` |
| Ausnahme Sicherheit | Aegis (PR auf VEX-Datei) | Security (Vier-Augen) | Befund, Begründung, Ablaufdatum | `security.exception_granted` |
| Incident abgeschlossen | Phoenix | Incident Commander | Nachbetrachtung vollständig | `incident.closed`, `postmortem.published` |

## 6 Ereignisse der Kette

### 6.1 Zustellregel

company-mcp **speichert** Ereignisse und bietet einen mandantengebundenen Feed mit Cursor, Scopes, Metriken und Alarmregel. Der lokale PostgreSQL-Testcontainer-Benchmark meldet p95 4,67 ms bei 1 Mio. Ereignissen und `limit=500`; das ist kein Produktionsnachweis. Live-Scrape, Alertmanager-Zustellung und produktionsnahe Lastmessung bleiben offen. Damit nicht jedes Projekt mit jedem eine Punkt-zu-Punkt-Verbindung braucht, gilt:

| Art | Beispiel | Weg |
|---|---|---|
| **Übergabe mit Annahmepflicht** (der Empfänger übernimmt Verantwortung) | `idea.accepted` → SpecLab, `factory-spec/v1` → ACTOR, Maßnahme → ACTOR | Direkt per HTTP mit Outbox beim Absender und `sdlc-receipt/v1` vom Empfänger |
| **Beobachtung** (der Empfänger reagiert, übernimmt aber nichts) | `release.deployed` → Sentinel, `incident.closed` → Lodestar, alles → Tidemark | Absender schreibt nur an company-mcp. Empfänger holen ab über `GET /api/v1/events?types=…&after=<cursor>` (lokal implementiert, paginiert, mandantengebunden). `events.read` verlangt einen Ereignistypfilter; `events.read.all` erlaubt alle Typen. Bis Portcullis M1 werden die Scopes tenant-scoped Dienst-Tokens zugewiesen. |
| **Gate-Abfrage zum Zeitpunkt einer Entscheidung** | Slipway fragt Aegis, Crucible, SpecLab, Sentinel | Synchroner API-Aufruf beim Eigentümer der Information; das Ergebnis wird im Ereignis der Entscheidung mitgeschrieben |

Der Feed ist eine Lesestelle, kein Message-Broker. Ein Broker (z. B. NATS, Kafka) wird erst eingeführt, wenn die Latenz des Abrufs (Ziel: unter 60 s) nicht reicht. Vor produktiver Nutzung sind der 15-Minuten-Inaktivitätsalarm und der Lastnachweis p95 < 300 ms bei 1 Mio. Ereignissen zu erbringen.

### 6.2 Neue Ereignistypen

Bestehende Typen stehen in [`event-registry.md`](event-registry.md). Neu vorgeschlagen (Status **geplant**, Fixture und Payload-Schema zuerst in `sdlc-contracts`, additive Minor-Version):

| Typ | Absender | Hauptempfänger | Pflichtfelder (Payload, Auszug) |
|---|---|---|---|
| `idea.accepted` | Lodestar | SpecLab, company-mcp | `idea_ref`, Titel, Problem, Bewertung, Entscheider |
| `idea.rejected` | Lodestar | company-mcp | `idea_ref`, Grund |
| `design.approved` | Keystone | ACTOR, Prüfstand, company-mcp | `design_ref`, `spec_ref`, `adr_ids[]`, `threat_model` (vorhanden/Pflicht), Freigebende |
| `risk.accepted` | Keystone | company-mcp, Aegis | `design_ref`, STRIDE-Kategorie, Risiko, Akzeptiert von, Prüfdatum |
| `build.completed` | Foundry | Slipway, Aegis, company-mcp | `artifact_digest`, `commit`, Image, SBOM-Ort, Provenance-Ort, SLSA-Stufe |
| `test.completed` | Crucible (übernimmt von sdlc-plattform) | Slipway, Prüfstand, company-mcp | besteht |
| `test.flaky_detected` | Crucible | ACTOR, Tidemark | Test, Repo, Rate, Quarantäne bis |
| `security.gate_evaluated` | Aegis | Slipway, company-mcp | `artifact_digest`, Ergebnis `pass/fail`, Befunde je Schwere, `exception_ids[]` |
| `security.exception_granted` | Aegis | company-mcp | `exception_id`, CVE/Regel, VEX-Status, Ablauf, Freigebende |
| `vulnerability.detected` | Aegis | Phoenix, Slipway, company-mcp | CVE, betroffene `release_id`s, Schwere, aktiv ausgenutzt (KEV) ja/nein |
| `release.deployed` / `release.rolled_back` | Slipway (übernimmt von sdlc-plattform) | Sentinel, company-mcp | besteht |
| `release.blocked` | Slipway | company-mcp, ACTOR | `release_id`, Umgebung, verletzte Regel |
| `slo.budget_exhausted` | Sentinel | Slipway, Phoenix | `slo_id`, verbleibendes Budget, Fenster |
| `alert.firing` / `alert.resolved` | Sentinel (Alertmanager) | Phoenix, company-mcp | besteht (Empfänger wechselt, Abschnitt 7) |
| `incident.opened` / `incident.resolved` | Phoenix | Sentinel, Tidemark, company-mcp | `incident_id`, Schwere, Dienst, Start, betroffene `deployment_id` |
| `incident.closed` | company-mcp (aus der Übergabe von Phoenix an den vorhandenen Empfänger `POST /api/v1/incidents/closed`) | Regelvorschlag, ai-learning, SpecLab (Weiterleitung vorhanden), Lodestar (Feed) | besteht als Entwurf (WS-10 A-1); Empfänger gebaut, Quelle fehlte |
| `postmortem.published` | Phoenix | company-brain, ai-learning | `incident_id`, Link, Lehren, Maßnahmen |
| `access.review_completed` | Portcullis | company-mcp | Anwendung, Zeitraum, entzogene Rechte |

### 6.3 Vertragsstand und Konformitätslücken

Geprüft gegen den Stand `sdlc-contracts` 2.1.0 am 12.12.2026. Alle 20 Payload-Schemas sind geschlossen (`additionalProperties: false`). Jedes neue Feld braucht deshalb eine Schemaänderung, bevor ein Sender es nutzt. Eine Minor-Version reicht, solange nur optionale Felder und neue Typen hinzukommen.

| Vertrag | Änderung | Grund |
|---|---|---|
| `factory-spec/v1` | optional `idea_ref`, `design_relevant`, `design_ref` | Lodestar, Keystone; `## Design` (2.1.0) bleibt die Kurzfassung |
| `spec-approved.payload` | optional `work_item_id`, `spec_version_id` (sendet SpecLab schon, Schema verbietet sie), `threat_model_required`, `threat_model_present` (wertet company-mcp schon aus) | Sender, Auswerter und Schema sind auseinandergelaufen |
| `test-completed.payload` | optional `test_run_id`, `artifact_digest`, `counts.quarantined` | Crucible |
| `release-deployed.payload` | optional `deployment_id`, `policy`, `flags_active[]`, `spec_refs[]` | Slipway; Aufgaben bleiben in `merged_tasks` |
| `release-rolled-back.payload` | optional `trigger`, `from_digest`, `to_digest`, `deployment_id` | Slipway |
| `incident-closed.payload` | optional `follow_up_ideas[]`, `caused_by_deployment`, `deployment_id` | Phoenix, Lodestar |
| neue Payload-Schemas | die 15 Typen aus 6.2, jeweils mit gültiger und ungültiger Fixture | Katalog- und Registerregel |
| neu `sdlc-design/v1` | maschinenlesbares freigegebenes Dossier | Keystone |
| `sdlc-evidence/v1` | Lückencodes `DESIGN_NOT_APPROVED`, `PROVENANCE_MISSING`, `SECURITY_GATE_FAILED`, `EXCEPTION_EXPIRED`, `DEPLOYED_WITHOUT_GATE3` | neue Gates |
| Werte | Umgebungen `dev`/`staging`/`production` (nicht `prod`); Schwere `P1`–`P4`; Teststatus je Test `passed`/`failed`/`skipped`/`flaky` | vorhandene Enums gelten, Phasenprojekte bilden intern ab |

**Senderprüfung (teilweise umgesetzt).** ACTOR, SpecLab, Pipeline, company-brain und company-mcp haben senderbezogene Tests oder Fixture-Prüfungen; Lodestar und SpecLab prüfen versionierte Contract-Snapshots. Die zentrale Contracts-CI validiert Fixtures gegen Umschlag- und Payload-Schemas. Das ist keine vollständige, gemeinsame Sender-CI und belegt keine Laufzeitzustellung. Für neue Sender bleibt ein CI-Test des tatsächlich erzeugten Payloads gegen den gepinnten Umschlag- und Payload-Vertrag Pflicht. Die Snapshot-Dateien in Lodestar und SpecLab können mit `sdlc-contracts/tools/sync_event_snapshots.py` gemeinsam abgeglichen werden. Payload-Verstöße werden beim Empfang nicht pauschal abgelehnt; inkompatible Ablehnung braucht eine Major-Version.

## 7 Was sich in bestehenden Projekten ändert

| Projekt | Änderung | Grund |
|---|---|---|
| sdlc-plattform | `.github/workflows/test-stages.yml` → Crucible; `security.yml`, `dependabot/` → Aegis; `deploy.yml`, `deploy/environments/`, `docs/rollback-probe.md` → Slipway; `observability/` → Sentinel; `scripts/adr-register.py` → Keystone; `docs/dienstidentitaeten.md` → Portcullis. Golden Path, Katalog, übergreifende Specs, ADRs des Portfolios und Übersichtsseite bleiben. | Klare Zuständigkeit; sdlc-plattform wird reine Klammer |
| sdlc-contracts | Neue Ereignis-Fixtures und Payload-Schemas (Abschnitt 6); Vertrag `sdlc-design/v1` (Design-Dossier); neue Lückencodes im Nachweis: `DESIGN_NOT_APPROVED`, `PROVENANCE_MISSING`, `SECURITY_GATE_FAILED`, `EXCEPTION_EXPIRED`, `DEPLOYED_WITHOUT_GATE3` | Neue Übergaben brauchen Verträge |
| SpecLab | Feld `idea_ref` an der Anforderung; Flag `design_relevant` je Spec (steuert G1a); Hinweis „Incident nach Release“ (WS-10 A-6) | Anschluss Lodestar, Keystone, Phoenix |
| ACTOR | Aufgaben tragen `design_ref`; Übernahme in Umsetzung erst nach `design.approved`, wenn die Spec `design_relevant` ist; `AdrExportService` schreibt nach `docs/adr/` (statt `docs/adrs/`) im MADR-Format als PR; Merge-Commits mit Trailern `Spec-Ref:`/`Task-Ref:`; Aufgabenimport mit Receipt für Maßnahmen (Phoenix), Erinnerungen (Keystone) und Rotationen (Aegis); Kriterientabelle aus Crucible; K-9-Kurzumfrage (Tidemark) | Anschluss Keystone, Foundry, Crucible, Phoenix, Tidemark |
| Prüfstand | Hinweis bei verletzten oder abgelösten ADRs (WS-20 A-5) über `register.json` von Keystone; Kriterien-Belege über Crucible-API statt Dateisuche; Aegis-SARIF anzeigen; `license_policy.py` zieht zu Aegis, `pruefstand-sbom`/`manifest_inventory.py` werden durch die Foundry-SBOM abgelöst | Keine eigene Test- und Lizenzauswertung |
| company-mcp | **Ereignis-Feed** `GET /api/v1/events` (WS-24, Voraussetzung für fast alle Phasenprojekte); Alertmanager-Pfad `POST /api/v1/incidents/webhook` geht über Sentinel-Router an Phoenix (Übergangszeit: beide); der **vorhandene WS-10-Empfänger** `POST /api/v1/incidents/closed` (Regelvorschlag, Weiterleitung, Spec-Kandidaten) bleibt und bekommt Phoenix als Quelle; `GET /api/v1/metrics/dora` dient Tidemark als Referenz und wird danach abgekündigt; `ServiceTokenGuard` → Portcullis-App-Rollen; neue Lückencodes im Nachweis | Ereignisspeicher, Nachweis und Rückkanal bleiben; Führung und Auswertung ziehen um |
| company-brain | Indiziert ADRs, Design-Dossiers, Runbooks und Nachbetrachtungen als Wissen (lesend) | Wissen bleibt an einer Stelle |
| ai-learning | Konsumiert `postmortem.published` statt nur `incident.closed` | Lehren mit Kontext |

## 8 Reihenfolge der Einführung

0. **Event-Verlässlichkeit und Feed-Abnahme:** Die company-mcp-Feed-Implementierung ist lokal vorhanden. Vor produktiver Nutzung sind Laufzeitabnahme und produktionsnahe Lastmessung offen. Sender müssen je nach Zustellweg transaktionale Outbox, Retry-Verhalten und Schema-Konformität nachweisen; eine einzelne gemeinsame Outbox-Integration ist noch nicht vorhanden.
1. **Portcullis M1 und Foundry M1:** Ohne Dienstidentitäten und lokal laufende Pipeline kann keines der anderen Projekte belastbar senden.
2. **Crucible M1, Aegis M1:** übernehmen die vorhandenen Workflows aus sdlc-plattform und machen sie lauffähig.
3. **Slipway M1:** echter `staging`-Deploy per Digest; damit wird `release.deployed` echt (Blocker seit 13.11.).
4. **Sentinel M1, Phoenix M1:** Übernahme Observability und Incident-Webhook; danach Rückkanal (WS-10).
5. **Keystone M1:** Design-Dossier und ADR-Register, sobald `sdlc-contracts` ohnehin erweitert wird.
6. **Tidemark M1:** sobald `release.deployed` und `incident.*` echt sind (sonst misst Tidemark Simulationen).
7. **Lodestar M1:** zuletzt; bis dahin nimmt SpecLab Anforderungen direkt an.

## 9 Quellen der Recherche (Dezember 2026)

- SLSA und Attestations: [GitHub Docs – Artifact attestations und SLSA Build Level 3 mit wiederverwendbaren Workflows](https://docs.github.com/en/actions/concepts/security/artifact-attestations), [GitHub Blog](https://github.blog/enterprise-software/devsecops/enhance-build-security-and-reach-slsa-level-3-with-github-artifact-attestations/)
- SLO als Code: [Google SRE Workbook – Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/), [Sloth](https://github.com/slok/sloth)
- Bereitschaft: [Grafana OnCall OSS, archiviert am 24.03.2026](https://github.com/grafana/oncall); Incident-Orchestrierung: [Netflix Dispatch, archiviert am 03.09.2025](https://github.com/Netflix/dispatch); Nachbetrachtung: [Atlassian Incident Handbook](https://www.atlassian.com/incident-management/handbook/postmortems)
- Lieferkette: [OWASP Dependency-Track](https://owasp.org/dependencytrack), [DefectDojo](https://github.com/defectdojo/django-defectdojo), [OpenSSF Scorecard](https://github.com/ossf/scorecard)
- Feature-Flags: [OpenFeature / OFREP](https://openfeature.dev/docs/reference/other-technologies/ofrep/), [OpenFeature Mid-2026 Update](https://openfeature.dev/blog/openfeature-mid-2026-update)
- Kennzahlen: [DORA 2025 – State of AI-assisted Software Development](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf), [RedMonk zu DORA 2025](https://redmonk.com/rstephens/2025/12/18/dora2025/), [Apache DevLake DORA](https://devlake.apache.org/docs/DORA)
- Identität: [OWASP Workload Identity Federation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.html), [IETF WIMSE Workload Identity Practices](https://datatracker.ietf.org/doc/html/draft-ietf-wimse-workload-identity-practices-07)
- Architektur: [Structurizr – Architektur als Code](https://docs.structurizr.com/as-code), [arc42 + C4 Beispiel (docToolchain)](https://github.com/docToolchain/arc42-c4-software-architecture-documentation-example), [Fitness Functions (InfoQ)](https://www.infoq.com/articles/fitness-functions-architecture/), [ArchUnit (Thoughtworks Radar)](https://thoughtworks.com/radar/tools/archunit)
- Tests: [GitLab Handbook – Flaky tests](https://handbook.gitlab.com/handbook/engineering/testing/flaky-tests), [Trunk Flaky Tests](https://docs.trunk.io/flaky-tests/overview.md)
- Priorisierung: [Atlassian Product Discovery – Prioritization](https://www.atlassian.com/software/jira/product-discovery/resources/handbook/prioritization)
