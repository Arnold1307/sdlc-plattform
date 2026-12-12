# Glossar und Rollen der SDLC-Kette

Stand: 13.11.2026, Portfolio-Stand nachgezogen 12.12.2026 · Status: Entwurf zur Abstimmung · Geltung: Projekte der Liefer-Kette (SpecLab, ACTOR, Prüfstand, company-mcp, sdlc-contracts) sowie die Stellen, an denen Wissens-, Regel- und Befähigungs-Kette übergeben.

> **Hinweis 12.12.2026:** Pontix ist aus dem Portfolio entfernt (ADR-002, revidiert), KANON und company-skill-path sind in company-mcp aufgegangen (ADR-001, revidiert). Verweise auf deren Code (`Pontix/…`, `KANON/…`) sind Teil der Bestandsaufnahme vom 13.11. und zeigen auf archivierte Stände; die Prozess- und Rollenzuordnungen unten nennen nur noch aktive Werkzeuge.

Dieses Dokument trifft keine Entscheidungen. Offene Punkte stehen in Abschnitt 7. Verantwortliche sind Rollen oder „zu benennen“. Personennamen aus den Quellen sind bewusst nicht übernommen.

**Legende**

- **K-n** = Konflikt zwischen Werkzeugen, Register in Abschnitt 9.
- **Q-n** = offene Entscheidung, Liste in Abschnitt 7.
- Status: **vorhanden** = Rolle oder Zustand in mindestens einem Werkzeug mit Funktion. **Konstante** = nur als Textkonstante, ohne Typ im Code. **fehlt** = im Code nicht vorhanden.
- Pfadkürzel (ab Workspace `C:\Develop\SDLC`): `SpecLab/…` = `SpecLab/backend/src/main/java/de/acme/speclab/`. `company-mcp/…` = `company-mcp/backend/src/main/java/de/papplic/ccr/`. `ACTOR/…` = `ACTOR/backend/src/main/java/com/actor/`. `KANON/…` = `KANON/backend/src/main/java/com/acme/kanon/`. `Pontix/…` = `Pontix/jira-agent-sidecar/src/main/java/com/company/sdlc/sidecar/`. `ai-learning/…` = `ai-learning/backend/src/main/java/de/papplic/microlearning/`. `company-skill-path/…` = `company-skill-path/backend/src/main/java/com/skillplatform/`. `contracts/…` = `sdlc-contracts/schemas/`.

**Gelesene Quellen**

- `sdlc-plattform/PROJEKTUEBERSICHT.md`: Abschnitte 2 (Projekte), 3.2 (Übergaben und Stand), 3.3 (Verträge), 4 (Abdeckung), 6 (neue WS-20 bis WS-23), 7.1a (Befunde), 7.2 (Strukturell).
- `sdlc-plattform/PRODUKTKARTE.md`.
- `sdlc-plattform/specs/06-nachweis-pro-release.md`: A-1 bis A-8, AK-1 bis AK-4, Nicht-Ziele.
- `sdlc-plattform/specs/10-betriebsrueckkanal.md`: A-1 bis A-7, AK-1 bis AK-3.
- `sdlc-plattform/specs/12-betriebsreife.md`: A-1 bis A-15, AK-1 bis AK-4.
- `sdlc-plattform/specs/18-schnitt-und-reihenfolge.md`: A-1 bis A-10.
- Ergänzend: specs 20 (A-3, Design-Review), 22 (A-3, A-4, A-6, Gate-3-Bindung), 23 (A-4, A-6, Bereitschaft).
- SpecLab: `WORKFLOW.md` („Gates“), `workflows/*.json` (vier Vorlagen), `shared/Stage.java`, `shared/Role.java`, `project/ProjectRole.java`, `persona/domain/Persona.java`, `workflow/…`, `approval/…`, `acceptance/…`, `release/…`, `spec/…`, `audit/…`.
- company-mcp: `iam/Role.java`, `iam/AppRole.java`, `evidence/EvidenceAccess.java`, `evidence/EvidenceBuilder.java`.
- `sdlc-contracts/schemas/`: `sdlc-evidence-v1.schema.json`, `sdlc-event-v1.schema.json`, `report.schema.json`, `payloads/*.json`.
- ACTOR, KANON, Pontix, company-skill-path, ai-learning: die Enums und Migrationen, die in Abschnitt 1 bis 8 zitiert sind.

**Vorab: Abweichungen zum Auftrag**

1. PRODUKTKARTE und PROJEKTUEBERSICHT Abschnitt 2 enthalten keine Zustandsliste. Abschnitt 2 ist die Projekttabelle. Die Zustände in Abschnitt 3 sind daher aus den Phasen in PROJEKTUEBERSICHT Abschnitt 4 und den Übergaben in 3.2 abgeleitet. Sie sind eine Ableitung, keine übernommene Quelle.
2. „Lernpunkt“ ist in Code, Specs und Projektdokumenten nicht belegt (K-18).
3. Die Rollen Release-Manager und Betrieb/Bereitschaft kommen im Code nicht vor. Die Suche nach `RELEASE_MANAGER`, „Release-Verantwortlicher“, `BEREITSCHAFT` und `ON_CALL` blieb ohne Treffer. Sie sind als „fehlt“ markiert.
4. Die Admin-Rolle heißt in jedem Werkzeug anders (K-20).

---

## 1. Glossar

| Begriff | Definition (gilt in allen Projekten) | Heute im Code | Konflikt |
|---|---|---|---|
| **Spec** | Versionierte Anforderung mit Akzeptanzkriterien (IDs `AK-n`). Sie wird nach Gate 1 freigegeben und als `factory-spec/v1` mit Prüfsumme exportiert. Ohne Freigabe ist sie keine Grundlage für Umsetzung. | `SpecLab/spec/domain/SpecStatus.java`, `SpecLab/spec/application/FactorySpecExportService.java`, `contracts/factory-spec-v1.schema.json` | **K-1**: „Spec“ bezeichnet auch die Workstream-Beschreibungen in `sdlc-plattform/specs/` (WS-01 bis WS-23). Das sind keine Anforderungen im Sinn dieses Glossars. |
| **Gate 1 (Freigabe)** | Entscheidung, dass eine Spec-Version verbindlich gilt. Erfordert die festgelegten Freigebenden. Ergebnis: Spec-Version `APPROVED` und Nachweiseintrag `approvals[gate=1]`. | `SpecLab/approval/application/ApprovalService.java` (`checkGate1Complete`), `SpecLab/WORKFLOW.md` („Gates“), `contracts/sdlc-evidence-v1.schema.json` (`specs[].approvals`) | **K-2**: Wer gibt frei? `WORKFLOW.md`: „Reviewer, PO“. Code: RE und DEV (`ApprovalService`, Zeilen 69–70). **K-3**: Zielstufe nach Gate 1 (Abschnitt 3.2). |
| **Gate 2 (Abnahme)** | Bestätigung, dass die Umsetzung den Akzeptanzkriterien der freigegebenen Spec entspricht. | `SpecLab/acceptance/application/AcceptanceService.java`, Stufen `IN_ACCEPTANCE` → `ACCEPTED` in `SpecLab/shared/Stage.java` | **K-4**: `WORKFLOW.md`: PO. Code: QA und RE (`AcceptanceService`, Zeilen 86–87). |
| **Gate 3 (Release)** | Freigabe, dass ein Release bereitgestellt werden darf. Bindet den Deploy (WS-22 A-3). | `SpecLab/release/…` (`Release.Status`). Die Gate-3-Abfrage durch den Deploy-Job ist in WS-22 beschrieben, nicht implementiert. | **K-5**: `WORKFLOW.md` nennt „Release-Verantwortlicher“. Diese Rolle fehlt im Code. |
| **Stufe** | Benannter Abschnitt eines Ablaufs mit Eintritts- und Austrittsbedingung. Drei Begriffe sind in Gebrauch: Workflow-Stufe (Vorlage `stages[]`), Arbeitsstufe (Work Item) und Board-Spalte (ACTOR). | `SpecLab/workflow/domain/WorkflowStage.java`, `workflows/*.json`, `SpecLab/shared/Stage.java`, `ACTOR/work/task/TaskColumn.java`, `ACTOR` Migration V7 (`tasks.stage`) | **K-6**: `Stage` enthält zwei Wertelisten (DRAFT, APPROVAL, IMPLEMENTATION, DEV_TEST, STAGING, PRODUCTION und APPROVED, IN_DEMO, DEMO_DONE, IN_ACCEPTANCE, ACCEPTED, RELEASED, ARCHIVED). **K-7**: ACTOR hat `TaskColumn` und `tasks.stage` als getrennte Modelle. `tasks.stage` ist im Java-Code nicht verwendet. |
| **Aufgabe** | Umsetzbare Arbeitseinheit, die aus einer Spec-Version im Ticket-Plan entsteht und zu einem Merge Request führen kann. | `ACTOR/work/task/` (Tabelle `tasks`), `SpecLab/spec/application/FactorySpecExportService.java` (`PlanItem`), Jira-Ticket über den SpecLab-Jira-Sync | **K-8**: Task (ACTOR), Ticket (Jira) und PlanItem (SpecLab) meinen dasselbe Objekt aus drei Sichten. Ticket-Plan-Persistenz in SpecLab ist offen (PROJEKTUEBERSICHT 5). |
| **Merge-Freigabe** | Dokumentierte menschliche Entscheidung, eine Änderung in den Hauptzweig zu übernehmen. Sie ist nicht dasselbe wie der VCS-Zustand „merged“. | `contracts/sdlc-evidence-v1.schema.json` (`changes[].merge.human_approval`), Ereignis `merge.approved` (WS-06 A-2), `ACTOR/integration/vcs/VcsClient.java` (`MERGED` als VCS-Status) | **K-9**: „merged“ ist in ACTOR ein VCS-Status, im Nachweis eine Freigabe. Das Ereignis `merge.approved` wird im Code nicht gesendet (WS-06 T4 offen). Die freigebende Rolle ist nicht festgelegt (Q-14). |
| **Befund** | Einzelnes Prüfergebnis mit Schwere (critical, high, medium, low) zu einer Änderung oder Spec. | `contracts/report.schema.json` (`findings`, Schema v2), Nachweis `review_report.findings`; `SpecLab/spec/application/SpecService.java` (Einreichen nur mit Begründung bei offenen Befunden, Zeile 283); `SpecLab/retro/application/RetroAnswer.java` | **K-10**: Befund (Prüfstand, Code-Finding), Befund (SpecLab, Qualitätsbefund zur Spec), Feedback (ACTOR, `review.feedback`, `contracts/review-feedback.schema.json`) und Befund in der Retro sind vier verschiedene Objekte. |
| **Nachweis** | Hashverkettetes Dokument `sdlc-evidence/v1` je Release mit allen Stationen von Spec bis Freigabe, einschließlich Lücken. Er bewertet keine Rechtskonformität (WS-06 Nicht-Ziele). | `company-mcp/evidence/EvidenceBuilder.java`, `company-mcp/evidence/EvidenceDocument.java`, `contracts/sdlc-evidence-v1.schema.json` | **K-11**: SpecLab-Modul `audit` (`ComplianceTraceService`) erzeugt eine zweite Nachweislogik mit eigenen Lückencodes (K-12). WS-06 nennt das Audit-Log ausdrücklich als Nicht-Ersatz. |
| **Lücke** | Eine fehlende Station im Nachweis. Jede Lücke hat einen Code aus dem Schema-Enum, ein Subjekt und einen Grund. Ein Nachweis mit Lücken hat `status: with_gaps`. | `contracts/sdlc-evidence-v1.schema.json` (`gaps[].code`, vier Werte), `company-mcp/evidence/EvidenceBuilder.java` (dieselben vier Werte), `SpecLab/audit/application/ComplianceTraceService.java` (zehn `GAP_*`-Werte) | **K-12**: Zwei Vokabulare. Schema und company-mcp: `MERGE_WITHOUT_REVIEW_REPORT`, `MERGE_WITHOUT_HUMAN_APPROVAL`, `CRITERION_WITHOUT_EVIDENCE`, `SPEC_WITHOUT_APPROVAL`. SpecLab: u. a. `GAP_NO_SPEC`, `GAP_SPEC_UNAPPROVED`, `GAP_MISSING_APPROVAL`, `GAP_NO_RELEASE`, `GAP_GATE_ROLE_UNKNOWN`. **K-13**: In PROJEKTUEBERSICHT Abschnitt 4 bedeutet „Lücke“ eine Projektlücke (Workstream), nicht eine Nachweislücke. |
| **Ereignis** | Benannte, unveränderliche Übergabe zwischen Systemen im Umschlag `sdlc-event/v1`: `event_id` als Idempotenzschlüssel, `trace_id`, `event_type` im Muster `bereich.vorgang`, `payload`. | `contracts/sdlc-event-v1.schema.json`, `company-mcp/evidence/EventController.java` (`POST /api/v1/events`), `company-mcp/incidents/AlertmanagerEventMapper.java` (`alert.firing`, `alert.resolved`) | **K-14**: Drei Schreibweisen. Vertrag: `spec.approved`, `task.done`. SpecLab-Workflow (`autoTransitionOn`): `SpecSubmitted`, `ApprovedByAll`, `DeploymentTriggered`, `IncidentCreated`. SpecLab-Java-Events: `SpecApproved`. Im Code (ACTOR, SpecLab, Prüfstand) fand die Suche keinen Absender für `spec.approved`, `task.done`, `review.completed`. |
| **Release** | Ausgelieferbare Menge aus Commits und enthaltenen Specs und Aufgaben, mit Kennung und Commit-Bereich (`release.id`, `commit_range`). | `contracts/sdlc-evidence-v1.schema.json` (`release`), `contracts/payloads/release-deployed.payload.schema.json`, `SpecLab/release/domain/Release.java` | **K-15**: Das SpecLab-`Release` ist an ein Work Item gebunden und durchläuft `IN_DEMO` und `DEMO_DONE`, bevor etwas ausgeliefert wird. Im Nachweis ist ein Release eine Commit-Menge. Das Feld `release_id` im Payload ist nach PROJEKTUEBERSICHT 7.1a nur Konvention. |
| **Deploy** | Bereitstellung eines Release-Artefakts in eine Umgebung (`simulated`, `staging`, `production`). Nur nach Gate 3. Endet mit `release.deployed` oder `release.rolled_back`. | `contracts/sdlc-evidence-v1.schema.json` (`release.environment`), `contracts/payloads/release-rolled-back.payload.schema.json`, `golden-path/` (Simulation), WS-22 (Entwurf, nicht ausgeführt) | **K-16**: `release.deployed` ist heute simuliert (PROJEKTUEBERSICHT 3.2). `Release.Status.DEPLOYED` und `Stage.PRODUCTION` sind nicht gleich, und `RELEASED` steht in beiden Enums mit unterschiedlicher Bedeutung. |
| **Incident** | Betriebsstörung mit Schwere, betroffenem Dienst und Zeitraum, von der Erkennung bis zur Nachbetrachtung. Abschluss mit `incident.closed` (WS-10 A-1). | `Pontix/automation/incident/IncidentState.java` (OPEN, TRIAGED, INVESTIGATING, WAITING_APPROVAL, VERIFYING, RESOLVED, SUPPRESSED), `company-mcp/incidents/IncidentWebhookController.java`, SpecLab-Vorlage `urgent-hotfix` (Stufe „Incident“) | **K-17**: Drei Lebenszyklen für ein Wort. `incident.closed` existiert nur in den Specs, nicht im Code. |
| **Lernpunkt** | Im Auftrag genannt. Vorläufige Arbeitsdefinition: eine aus einem Incident abgeleitete Lehre (`incident.closed`, Liste „Lehren“, WS-10 A-1), die als Lerneinheit-Entwurf weiterverarbeitet wird. | Nicht vorhanden. Nächster Code-Begriff: `ai-learning/model/Lerneinheit`-Entität (`LerneinheitEntity.java`). | **K-18**: Begriff ohne Code-Entsprechung. Übernehmen, durch „Lehre“ oder „Lerneinheit“ ersetzen (Q-10). |
| **Lerneinheit** | Lernobjekt in ai-learning mit Freigabestatus. `ENTWURF` ist für Lernende unsichtbar, nur `FREIGEGEBEN` wird ausgeliefert. | `ai-learning/model/Freigabe.java` (ENTWURF, FREIGEGEBEN), `ai-learning/repository/jpa/LerneinheitEntity.java` | Keiner. Der Begriff ist im Code belegt. Vorschlag: als Ersatz für „Lernpunkt“ (Q-10). |
| **Vorschlag** | Von KI oder Mensch erzeugte Änderung (Regel, Skill, Wissenseintrag), die erst nach menschlicher Freigabe wirkt. | `company-skill-path/ruleproposal/RuleProposalInboxService.java`, `company-skill-path/…/ProposalState` (OPEN, ACCEPTED, DISMISSED), `KANON/submission/SubmissionState.java` (DRAFT … MERGED, REJECTED, WITHDRAWN), `SpecLab/knowledge/domain/KnowledgeStatus.java` (PROPOSED, ACCEPTED) | **K-19**: Drei Zustandsmodelle. Die Übergabe company-skill-path → KANON ist nach PROJEKTUEBERSICHT 3.2 nur vorbereitet, nicht Ende-zu-Ende getestet. |

---

## 2. Rollenkatalog

Jede Zeile ist eine fachliche Rolle aus dem Auftrag. Die Spalten zeigen die Entsprechung im jeweiligen Werkzeug. Eine Zelle „—“ bedeutet: kein Gegenstück im Code. Rollen, die nur im Code vorkommen und nicht im Auftrag stehen, sind unter der Tabelle gelistet.

| Rolle | Bedeutung | SpecLab-Persona (`shared/Role`) | SpecLab-Projektrolle (`ProjectRole`) | company-mcp (`iam/Role`) | KANON (`shared/Role`) | Pontix (`MemberRole`, archiviert) | ACTOR (`TeamRole` / `AgentRole`) | Status |
|---|---|---|---|---|---|---|---|---|
| **PO** | Verantwortet die Fachsicht und die Abnahme (Gate 2 laut `WORKFLOW.md`). | `PO` | `PO` | — | — | `PRODUCT_OWNER` | `TeamRole.PRODUCT_OWNER` | vorhanden (SpecLab, ACTOR; archiviert: Pontix), nicht verbunden |
| **BA** | Erarbeitet Spec-Entwürfe mit KI-Rückfragen. | `BA` | `BA` | — | — | `BUSINESS_ANALYST` | `TeamRole.BUSINESS_ANALYST` | vorhanden |
| **RE** | Requirements Engineer. Im Code Gate-1- und Gate-2-Freigebender (K-2, K-4). | `RE` | `RE` | — | — | — | `AgentRole.REQUIREMENT_ENGINEER` (Agent, kein Mensch) | vorhanden (SpecLab) |
| **DEV** | Umsetzung. Im Code Gate-1-Freigebender (K-2). Die Vorlagen nennen ihn „lead-engineer“. | `DEV` | `DEV` | — | — | `SOFTWARE_ENGINEER` | `TeamRole.DEVELOPER` | vorhanden (SpecLab, ACTOR; archiviert: Pontix) |
| **QA** | Testbelege, Gate-2-Freigebender (K-4). | `QA` | `QA` | — | — | — | `AgentRole.TESTER` (Agent) | vorhanden (SpecLab) |
| **Reviewer** | Menschliche Prüfung eines Merge Requests und Gate-1-Freigabe laut `WORKFLOW.md` („Reviewer“). | — | — | — | — | — | `AgentRole.CODE_REVIEWER` (Agent) | fehlt als Mensch. Der Agent ist vorhanden. |
| **Architekt/Security** | Design-Review (WS-20 A-3: „DEV-Lead oder Architekt“). Sicherheitsfreigabe in Vorlage `security-review` (`role:security-lead`). | — | — | — | Security: `SECURITY_CHAMPION`, `SECURITY_TEAM` | `ARCHITECT` | `AgentRole.ARCHITECT` (Agent) | fehlt in SpecLab. Vorhanden in KANON (Security) und Pontix (Architekt). |
| **Release-Manager** | Gate-3-Freigabe und Auslösen des Deploys (`WORKFLOW.md`: „Release-Verantwortlicher“; WS-22). | — | — | — | — | — | — | fehlt (K-5, Q-4) |
| **Betrieb/Bereitschaft** | Erste Reaktion auf Alarme, Incident-Bearbeitung, Nachbetrachtung (WS-10 A-7, WS-23 A-4 und A-6). | — | — | — | — | — | — | fehlt. Bereitschaftswerkzeug nicht entschieden (WS-10 T1, Q-20). |
| **Kurator** | Freigabe von Skills und Regelvorschlägen (ADR-001, WS-10 A-4). | — | — | — | `CURATOR` | — | — | vorhanden (KANON) |
| **AUDITOR** | Lesezugriff auf Nachweise (WS-06 A-7). | — | — | Konstante `ROLE_AUDITOR` in `company-mcp/evidence/EvidenceAccess.java`, nicht im Enum `iam/Role` (K-22) | `AUDITOR` | — | — | Konstante (company-mcp). vorhanden (KANON). |
| **ADMIN** | Mandanten- und Projektverwaltung, Nachweis bauen (`EvidenceAccess`: `AUTHORITY_ADMIN`). | — | `PROJECT_ADMIN` (Projektebene) | `ADMIN` (Mandant) | `PLATFORM_ADMIN` | — | `UserRole.ADMIN`, `TeamRole.TEAM_ADMIN` | vorhanden, aber je Werkzeug anders benannt (K-20, Q-6) |
| **Dienst/Agent** | Technische Identität: ACTOR-Agenten, Dienste mit Token. | — | — | Dienst-Token (ein geteiltes Geheimnis für alle Absender, PROJEKTUEBERSICHT 7.2) | — | — | `AgentRole` (10 Agenten) | vorhanden als Token. Identität pro Dienst fehlt (WS-04, Q-19). |

**Zusätzlich im Code gefunden, nicht im Auftrag**

- `VIEWER`: SpecLab-Projektrolle und company-mcp `iam/Role`. Im SpecLab-Persona-Enum fehlt sie (K-21).
- `SCRUM_MASTER`: ACTOR `TeamRole`.
- `SECURITY_CHAMPION`, `SECURITY_TEAM`: KANON (siehe Architekt/Security).
- `ROLE_INHALTE`: ai-learning (`security/Berechtigungen.java`). Diese Rolle übernimmt die Redaktion von Lerneinheiten. Eine Zuordnung zu Kurator oder eine eigene Rolle ist offen (Q-21).
- `role:manager`, `role:cto`, `role:qa`, `role:security-lead`: Approver-Namen in den Workflow-Vorlagen, nicht auf Katalogrollen abgebildet (K-23).

---

## 3. Status-Lebenszyklus

Ein Objekt durchläuft die Stationen von der Idee bis zur Wirkungsmessung. Die Zustände sind aus PROJEKTUEBERSICHT Abschnitt 4 (Phasen) und 3.2 (Übergaben) abgeleitet. Stationen mit „geplant“ sind noch nicht umgesetzt.

| Nr | Status | Verantwortlich | Werkzeug | Ereignis | Eingang | Ausgang | Nachweis |
|---|---|---|---|---|---|---|---|
| S0 | Idee und Bedarf | PO | ACTOR (Backlog), SpecLab (Feature) | — | Bedarf liegt vor | Work Item in SpecLab | Backlog-Eintrag bzw. Feature |
| S1 | Entwurf | BA, RE | SpecLab (Entwurf, KI-Rückfragen, Qualitätsampel) | — (intern `SpecSubmitted`) | Work Item angelegt | Spec-Version `DRAFT`; Einreichen | Qualitätsampel, Rückfragen |
| S2 | Review, Gate 1 offen | Reviewer (K-2) | SpecLab (Review) | — | Einreichung | Freigabe oder Änderungswunsch (`ChangesRequested` → zurück nach `DRAFT`) | Approval-Eintrag mit Freigebendem und Zeit |
| S3 | Freigegeben (Gate 1 erfüllt) | RE, DEV (Code) bzw. PO (Vorlage) (K-2) | SpecLab | `spec.approved` (WS-06 A-2, im Code nicht gesendet) | Anzahl Freigaben erreicht | Spec-Version `APPROVED`; Zielstufe `APPROVED` oder `IMPLEMENTATION` (K-3) | `approvals[gate=1]` (`by`, `at`), Prüfsumme `sha256` |
| S4 | Übergabe | zu benennen (Q-22) | SpecLab (Export `factory-spec/v1`, lokale Strukturprüfung) | Empfangsbestätigung `sdlc-receipt/v1` (`accepted`, `duplicate`, `rejected`) | `APPROVED` | Aufgaben bei ACTOR | Receipt, Prüfsumme |
| S5 | Umsetzung | DEV | ACTOR | `task.created`, `task.done` (WS-06 A-2, im Code nicht gesendet) | Aufgabe importiert | Merge Request | Aufgaben-ID, Commits, `spec_ref` |
| S6 | Code-Review | Reviewer; Prüfstand als Agent | Prüfstand, ACTOR (Feedback) | `review.completed` (WS-06 A-2, nicht gesendet), `review.feedback` (ACTOR) | Merge Request | Befunde, akzeptiertes oder verworfenes Feedback | `review_report` mit Hash und `findings`. Lücke `MERGE_WITHOUT_REVIEW_REPORT` |
| S7 | Merge-Freigabe | zu benennen (K-9, Q-14) | ACTOR (VCS-Merge) | `merge.approved` (WS-06 A-2, nicht gesendet) | Review-Bericht vorhanden | Merge mit Commit | `merge.human_approval` (`by`, `at`). Lücke `MERGE_WITHOUT_HUMAN_APPROVAL` |
| S8 | Testausführung (geplant, WS-21) | QA | CI der Repos, Golden Path | `test.completed` (Fixture, nicht ausgeführt) | Build | Testergebnis je Stufe | Testbeleg je AK (`criteria[].evidence`). Lücke `CRITERION_WITHOUT_EVIDENCE` |
| S9 | Abnahme, Gate 2 | QA und RE (Code) bzw. PO (Vorlage) (K-4) | SpecLab | — | Alle AK mit Testbeleg, Merges geprüft | `IN_ACCEPTANCE` → `ACCEPTED` | `Acceptance.Status` (`PENDING`, `ACCEPTED`, `RETEST_NEEDED`) |
| S10 | Release-Freigabe, Gate 3 | Release-Manager (fehlt, K-5) | SpecLab (`Release`) | — (Gate-3-Status per API geplant, WS-22 A-3) | Gate 2 abgenommen; Nachweis vollständig oder Ausnahme (Abschnitt 6) | `Release.Status` `IN_DEPLOYMENT` | Freigabeeintrag. Im Nachweisschema nicht vorgesehen (Q-18) |
| S11 | Deploy (geplant, WS-22) | Release-Manager | CI-Deploy-Workflow (`sdlc-plattform`), company-mcp | `release.deployed` oder `release.rolled_back` (Fixtures, simuliert) | Gate 3 freigegeben; Image-Digest | Umgebung `staging` oder `production` | Ereignis mit Commit-Bereich und Digest, `environment` ≠ `simulated` |
| S12 | Nachweis bauen | ADMIN (bauen), AUDITOR (lesen) | company-mcp (`POST /api/v1/evidence/releases/{id}:build`) | Auslöser `release.deployed` (A-3 nicht umgesetzt, heute manuell) | Release-Ereignis oder manueller Bau | `status`: `complete` oder `with_gaps`, neue Revision | Nachweis JSON und HTML, `integrity.hash` |
| S13 | Betrieb, Alarm (WS-23 in Arbeit) | Betrieb/Bereitschaft | Observability-Stack (lokal), Alertmanager → company-mcp-Webhook | `alert.firing`, `alert.resolved` (im Code) | Alarmregel (Service-Ziel verletzt) | Incident offen | Alarmereignis mit Zeitstempel, `RUNBOOK.md` (WS-23 A-6) |
| S14 | Incident-Abschluss und Nachbetrachtung | Betrieb/Bereitschaft (Incident); Nachbetrachtung: zu benennen (Q-16) | Incident-Werkzeug (WS-10 T1 offen); company-mcp `alert.firing`/`alert.resolved` | `incident.closed` (WS-10 A-1, nicht im Code) | Incident `RESOLVED` oder `VERIFYING` | Nachbetrachtung innerhalb 5 Arbeitstagen | Pflichtfelder aus WS-10 A-1: Schwere, Dienst, Zeitraum, Ursache, Lehren, Commits und Releases |
| S15 | Lehren und Vorschläge | Kurator (Regel), Kurator oder eigene Rolle für Lerneinheit (Q-21), RE (Hinweis an Spec) | company-skill-path → KANON, ai-learning, SpecLab | `incident.closed` (Quelle) | Lehren vorhanden | `ProposalState` `OPEN` → `ACCEPTED` oder `DISMISSED`; Lerneinheit `ENTWURF` → `FREIGEGEBEN`; Hinweis an Spec-Version | Vorschlag-Zustand, Freigabeeintrag in KANON |
| S16 | Wirkung messen (geplant, WS-07) | PO | Kennzahlen aus Ereignissen | Ereignisse aus S3 bis S12 | Release ausgeliefert | Kennzahlen | Kennzahlen, K-6 (WS-07) |

### 3.1 Markierte Stelle: SpecLab-Stufen und ACTOR-Zustände stimmen nicht überein

Die Übergabe von freigegebener Spec zu Umsetzung ist die Stelle mit dem größten Konflikt.

- **Gate 1 hat zwei Zielstufen in SpecLab (K-3).** Es gibt zwei Freigabepfade. Das Modul `SpecLab/approval/application/ApprovalService.java` (`checkGate1Complete`, Zeile 48 und 67) setzt bei erfüllter Freigabe `Stage.APPROVED` mit dem Text „Gate 1: RE + DEV haben freigegeben“. Die Module `review` (`ReviewService.java`, Zeile 95) und `workflow` (`workflow/application/ApprovalService.java`, Zeile 123) publizieren `SpecApproved`. Darauf setzt `SpecLab/feature/application/SpecLifecycleListener.java` die Stufe `Stage.IMPLEMENTATION` mit dem Text „Von RE und Dev freigegeben“. Welcher Pfad für Gate 1 gilt, ist nicht festgelegt.
- **ACTOR kennt keinen Zustand „Spec freigegeben“.** Die Übergabe erfolgt über die Empfangsbestätigung (`sdlc-receipt/v1`), nicht über einen Zustand. Die Spalte `tasks.stage` (Migration V7) wird im ACTOR-Java-Code nicht verwendet (Suche ohne Treffer).

| SpecLab (`shared/Stage`) | Bedeutung in SpecLab | ACTOR (`tasks.stage` V7, `TaskColumn`) | Konflikt |
|---|---|---|---|
| `APPROVED` oder `IMPLEMENTATION` | Gate 1 erfüllt | keine Entsprechung gefunden. Nächstgelegen: `PLAN` (`tasks.stage`) bzw. `REQUIREMENT_ENGINEER` (`TaskColumn`) | Zwei Ziele in SpecLab, kein Gegenstück in ACTOR (K-3, K-7) |
| `IMPLEMENTATION` („In Progress“) | Umsetzung läuft | nächstgelegen: `BUILD` (`tasks.stage`) bzw. `CODER` (`TaskColumn`) | Namen verschieden. Im Code fand die Suche keine Abbildung (K-7) |
| `DEV_TEST`, `STAGING` („In Review“) | Test- oder Umgebungsstufe | `REVIEW` | Bedeutung verschieden: Testumgebung in SpecLab, Code-Prüfung in ACTOR (K-7) |
| `IN_ACCEPTANCE`, `ACCEPTED` | Gate 2 | — | Keine Entsprechung in ACTOR. Fehlt. |
| `RELEASED`, `ARCHIVED` | Abgeschlossen | `FINISH`, `ARCHIVED` | Ähnlich, aber in SpecLab an das Work Item gebunden (K-15) |
| — | — | `tasks.status` (`WAITING_USER`, `RUNNING`, `STAGE_COMPLETE`, `ERROR`, `PAUSED`) | Keine SpecLab-Entsprechung |
| — | — | `ticket_worktrees.status` (`CREATED`, `ACTIVE`, `MERGED`, `DISCARDED`) | `MERGED` ist VCS, nicht Freigabe (K-9) |

---

## 4. RACI-Matrix je Status

Nur Rollen aus Abschnitt 2. R = verantwortlich (führt aus), A = rechenschaftspflichtig (eine Rolle), C = konsultiert, I = informiert. „zu benennen“ steht, wo der Auftrag keine Rolle festlegt. „(K-n)“ verweist auf einen Konflikt.

| Status | R | A | C | I |
|---|---|---|---|---|
| S0 Idee und Bedarf | BA | PO | RE | DEV |
| S1 Entwurf | BA, RE | PO | DEV, Architekt/Security | QA |
| S2 Review, Gate 1 offen | Reviewer | PO (K-2) | RE, DEV | BA |
| S3 Freigegeben | RE, DEV (K-2) | PO (K-2) | Architekt/Security | BA, Dienst/Agent |
| S4 Übergabe | RE | PO | DEV | Dienst/Agent (ACTOR) |
| S5 Umsetzung | DEV, Dienst/Agent | DEV | RE, Architekt/Security | QA, PO |
| S6 Code-Review | Reviewer, Dienst/Agent (Prüfstand) | Reviewer | DEV, Architekt/Security | PO |
| S7 Merge-Freigabe | Reviewer (K-9) | DEV (K-9) | Architekt/Security | PO, Release-Manager |
| S8 Testausführung | QA, Dienst/Agent (CI) | QA | DEV | RE |
| S9 Abnahme, Gate 2 | QA, RE (K-4) | PO (K-4) | DEV | BA |
| S10 Release-Freigabe, Gate 3 | Release-Manager (fehlt, K-5) | Release-Manager (fehlt, K-5) | PO, Architekt/Security, Betrieb/Bereitschaft | DEV, AUDITOR |
| S11 Deploy | Release-Manager, Dienst/Agent (CI) | Release-Manager | Betrieb/Bereitschaft | PO, Kurator |
| S12 Nachweis bauen | ADMIN, Dienst/Agent | Release-Manager | AUDITOR | PO |
| S13 Betrieb, Alarm | Betrieb/Bereitschaft, Dienst/Agent (Alertmanager) | Betrieb/Bereitschaft | DEV | Release-Manager |
| S14 Incident und Nachbetrachtung | Betrieb/Bereitschaft | Betrieb/Bereitschaft (Q-16) | DEV, Architekt/Security | PO, Kurator |
| S15 Lehren und Vorschläge | Kurator | Kurator (Q-21) | BA, RE | DEV |
| S16 Wirkung messen | PO | PO | Release-Manager | Architekt/Security |

---

## 5. Definition of Done je Gate

Jeder Punkt ist im Nachweis prüfbar (WS-06). Die Spalte „Lücke“ nennt den Code aus `contracts/sdlc-evidence-v1.schema.json`. Ein Punkt ohne Lückencode ist als „kein Code“ markiert. Er braucht eine Schema-Erweiterung oder einen Entschluss (Q-18).

### 5.1 Gate 1: Spec-Freigabe

| Nr | Prüfpunkt | Nachweisfeld | Lücke |
|---|---|---|---|
| G1-1 | Jedes Akzeptanzkriterium hat eine ID im Muster `AK-n`. | `specs[].criteria[].id` | Schemafehler, kein Lückencode |
| G1-2 | Die Spec-Version hat eine Prüfsumme `sha256` über den Export. | `specs[].checksum` | Schemafehler, kein Lückencode |
| G1-3 | Die Freigabe erfolgt durch die nach Q-1 festgelegten Rollen, mit Zeitpunkt. Die Anzahl erfüllt `requiredApprovals` der Vorlage. | `specs[].approvals[]` (`gate` 1, `by`, `at`) | `SPEC_WITHOUT_APPROVAL` |
| G1-4 | Offene Befunde bei der Einreichung sind mit Begründung dokumentiert (`SpecService.java`, Zeile 283). | kein Feld | kein Code. Die Begründung fehlt im Schema. |
| G1-5 | Der Export `factory-spec/v1` ist empfangen, Antwort `accepted` (`sdlc-receipt/v1`). | Receipt, nicht im Nachweisschema | kein Code |
| G1-6 | Der Ticket-Plan zu den AK ist im Export enthalten (`factory-spec` 2.0.0). | Ticket-Plan, nicht im Nachweisschema | kein Code |

### 5.2 Gate 2: Abnahme

| Nr | Prüfpunkt | Nachweisfeld | Lücke |
|---|---|---|---|
| G2-1 | Jedes Akzeptanzkriterium hat mindestens einen Testbeleg. | `specs[].criteria[].evidence` (nicht leer) | `CRITERION_WITHOUT_EVIDENCE` |
| G2-2 | Jede Änderung hat einen Prüfstand-Bericht mit Hash und Befund-Zählern. | `changes[].review_report` ≠ `null` | `MERGE_WITHOUT_REVIEW_REPORT` |
| G2-3 | Jede Änderung hat eine menschliche Merge-Freigabe mit `by` und `at`. | `changes[].merge.human_approval` ≠ `null` | `MERGE_WITHOUT_HUMAN_APPROVAL` |
| G2-4 | Im Prüfstand-Bericht ist jedes AK `covered`. | `review_report.criterion_coverage[].status` | kein Code. `not_covered` erzeugt heute keine Lücke. |
| G2-5 | Jedes Review-Feedback hat eine Entscheidung (`accepted` oder `rejected`) und einen Verantwortlichen. | `changes[].review_feedback[]` | kein Code |
| G2-6 | Die Abnahme durch die nach Q-2 festgelegten Rollen ist dokumentiert. Status `ACCEPTED`. | SpecLab-Abnahme, nicht im Nachweisschema | kein Code (Q-18) |
| G2-7 | Keine Befunde der Schwere `critical` oder `high` ohne dokumentierte Ausnahme. | `review_report.findings.critical`, `.high` | kein Code (Vorschlag, Q-18) |

### 5.3 Gate 3: Release

| Nr | Prüfpunkt | Nachweisfeld | Lücke |
|---|---|---|---|
| G3-1 | Das Release hat eine Kennung und einen Commit-Bereich (`from`, `to`). | `release.id`, `release.commit_range` | Schemafehler, kein Lückencode |
| G3-2 | Die Umgebung ist `staging` oder `production`, nicht `simulated`. | `release.environment` | kein Code. Simulationen müssen aus dem Gate-Lauf ausgeschlossen sein. |
| G3-3 | Die Gate-3-Freigabe liegt vor dem Ereignis `release.deployed` vor (WS-22 A-3). | Feld fehlt im Schema | kein Code (Q-18) |
| G3-4 | Keine Merge-Lücken im Release. | `gaps[]` ohne `MERGE_*` | `MERGE_WITHOUT_REVIEW_REPORT`, `MERGE_WITHOUT_HUMAN_APPROVAL` |
| G3-5 | Nachweis `status: complete`. Bei `with_gaps` sind alle Lücken begründet und durch den Release-Manager bestätigt (Vorschlag). | `status`, `gaps[]` | alle vier Codes |
| G3-6 | Die KI-Nutzung ist vollständig, Kosten je Spec summiert. | `ai_usage[]` (`cost_eur`) | kein Code |
| G3-7 | `sdlc-evidence verify` ist ohne Fehler, `previous_hash` ist gesetzt außer beim ersten Nachweis. | `integrity.hash`, `integrity.previous_hash` | CLI-Ergebnis `HASH_MISMATCH` (WS-06 AK-3), kein Schema-Code |
| G3-8 | Eine Rollback-Probe in `staging` ist vor dem ersten Produktiv-Release protokolliert (WS-22 A-6). | Feld fehlt im Schema | kein Code |
| G3-9 | Wiki-Seiten zur Änderung sind mit Revision im Nachweis (company-brain). | `knowledge[]` | kein Code |

---

## 6. Ausnahmeprozess

**Wann darf ein Gate übersprungen werden?**

- Nur über die Workflow-Vorlage `urgent-hotfix` (`SpecLab/backend/src/main/resources/workflows/urgent-hotfix.json`). Sie ist für Produktionsstörungen gedacht.
- Die Vorlage hat drei Stufen: `draft` („Incident“, Auslöser `IncidentCreated`), `approval` („Manager Approval“, eine Freigabe, Timeout 7200 Sekunden, Eskalation an `role:cto`), `deploy` (Auslöser `ApprovedByAll`). Gate 1 und Gate 2 kommen in dieser Vorlage nicht vor.
- Nach `SpecLab/WORKFLOW.md` („Gates“): „urgent-hotfix: Notfälle; Gates werden nachgeholt“. Die Frist für die Nachholung ist nicht festgelegt (Q-16).
- Technische Übersteuerung: `SpecLab/workflow/application/WorkflowService.java` (`force`, Ereignis `GateOverridden`). Nach Zeile 72 ist die Übersteuerung nur für den Auslöser `USER` zulässig. Die Berechtigung für `force` ist im Controller (`WorkflowController.java`, Zeile 98) im gelesenen Ausschnitt nicht erkennbar (Q-15).

**Wer entscheidet?**

- Die Vorlage nennt `role:manager` (Freigabe) und `role:cto` (Eskalation). Beide sind nicht auf eine Katalogrolle abgebildet. Die Zuordnung in `ApprovalService` kennt nur DEV und PO. Ohne Zuordnung ist die Freigabe nicht ausführbar (fail-closed laut Kommentar). Das muss vor dem ersten Einsatz geklärt sein (K-23, Q-17).
- Wer die Entscheidung trägt: zu benennen (Q-17).

**Dokumentation der Ausnahme**

- Ausnahmen werden im Nachweis als Lücke sichtbar, etwa `SPEC_WITHOUT_APPROVAL`, wenn eine Spec ohne Freigabe in den Release kommt. Der Nachweis mit Lücken braucht eine Begründung (G3-5).
- Vorlage: `templates/ausnahme-gate.md`. Die Datei existiert im Workspace noch nicht und wird von einem anderen Vorgang angelegt. Dieses Dokument verweist nur darauf und legt sie nicht an.

**Nachbetrachtung**

- Innerhalb von 5 Arbeitstagen nach dem Incident (WS-10 A-7). Der Bezugspunkt (Erkennung oder Schließung) ist nicht festgelegt.
- Pflichtfelder für `incident.closed` (WS-10 A-1): Incident-ID, Schwere, betroffener Dienst, Zeitraum, Ursache, Lehren, betroffene Commits oder Releases. `spec_ref` ist optional.
- Verantwortlich: zu benennen (Q-16).

---

## 7. Offene Entscheidungen

Keine Entscheidung ist in diesem Dokument getroffen. Jede Frage braucht einen Namen in der Spalte „Verantwortlich“.

| Nr | Frage | Auswirkung | Verantwortlich |
|---|---|---|---|
| Q-1 | Wer gibt Gate 1 frei: Reviewer und PO (`WORKFLOW.md`) oder RE und DEV (Code)? | Nachweisfeld `approvals`, Lücke `SPEC_WITHOUT_APPROVAL`, `ApprovalService` | zu benennen |
| Q-2 | Wer nimmt ab (Gate 2): PO (`WORKFLOW.md`) oder QA und RE (Code)? | `AcceptanceService`, Nachweis G2-6 | zu benennen |
| Q-3 | Zielstufe nach Gate 1: `APPROVED` oder `IMPLEMENTATION`? | Stufenübergang, Inbox, Start der Demo (`DemoSimulationService`) | zu benennen |
| Q-4 | Gate-3-Rolle: neue Rolle Release-Manager einführen oder eine bestehende nutzen (ADMIN)? | Gate-3-Freigabe, Deploy-Abfrage (WS-22 A-3) | zu benennen |
| Q-5 | Rolle AUDITOR in `company-mcp/iam/Role` aufnehmen? Laut PROJEKTUEBERSICHT 7.1a braucht die Änderung in `iam` eine Freigabe. | Lesezugriff auf Nachweise, K-22 | zu benennen |
| Q-6 | Admin-Namen vereinheitlichen: ADMIN, PLATFORM_ADMIN, PROJECT_ADMIN, TEAM_ADMIN, ROLE_ADMIN? | Rechteprüfung über alle Werkzeuge (K-20) | zu benennen |
| Q-7 | Ein Lückenvokabular für den Nachweis: Schema mit vier Codes oder SpecLab mit zehn `GAP_*`-Codes? | Konsistenz des Nachweises (K-12) | zu benennen |
| Q-8 | Ereignisnamen einheitlich `bereich.vorgang` (Vertrag) oder SpecLab-Workflow-Namen (CamelCase)? | Übergaben SpecLab → company-mcp (K-14) | zu benennen |
| Q-9 | „Spec“ trennen: Anforderung (`factory-spec`) von Workstream-Beschreibung (`specs/WS-nn`)? | Dokumentation und Suche (K-1) | zu benennen |
| Q-10 | „Lernpunkt“ übernehmen oder durch „Lehre“ oder „Lerneinheit“ ersetzen? | Glossar, WS-10 A-5 (K-18) | zu benennen |
| Q-11 | Ein Begriff je Objekt: Befund, Feedback, Retro-Befund? | Glossar, Schemanamen (K-10) | zu benennen |
| Q-12 | Welches Stufenmodell gilt bei ACTOR: `TaskColumn` oder `tasks.stage` (IDEA … ARCHIVED)? | Übergabe SpecLab ↔ ACTOR (K-7) | zu benennen |
| Q-13 | Architektur- und Security-Freigabe: welche Rolle? WS-20 A-3 nennt „DEV-Lead oder Architekt“. Die Vorlage `security-review` nennt `role:security-lead`. DEV-Lead ist nicht im Katalog. | Design-Review-Stufe, Vorlage `security-review` | zu benennen |
| Q-14 | Wer gibt die Merge-Freigabe (`merge.human_approval`) frei? | Lücke `MERGE_WITHOUT_HUMAN_APPROVAL` (K-9) | zu benennen |
| Q-15 | Wer darf einen Gate-Override (`force`) auslösen, und wo wird das geprüft? | Ausnahmeprozess (Abschnitt 6) | zu benennen |
| Q-16 | Wer ist für die Nachbetrachtung verantwortlich, und was ist der Bezugspunkt der 5 Arbeitstage? | WS-10 A-7, S14 | zu benennen |
| Q-17 | Die Approver-Rollen `role:manager`, `role:cto`, `role:qa`, `role:security-lead` werden auf Katalogrollen abgebildet. | Ausführbarkeit der Vorlagen (K-23) | zu benennen |
| Q-18 | Gate-2- und Gate-3-Freigaben als Felder im Nachweisschema aufnehmen (Schema-Erweiterung in `sdlc-contracts`). | Abschnitt 5, Punkte ohne Lücke | zu benennen |
| Q-19 | Dienstidentität je Absender statt eines geteilten Tokens (WS-04; PROJEKTUEBERSICHT 7.2). | Herkunft der Ereignisse, Rotation | zu benennen |
| Q-20 | Bereitschaftswerkzeug und Bereitschaftsrotation (WS-10 T1, WS-23 A-4 und A-6). | Rolle Betrieb/Bereitschaft, Alarmweg | zu benennen |
| Q-21 | Rolle für die Freigabe von Lerneinheiten: `ROLE_INHALTE` (ai-learning) dem Kurator zuordnen oder eine eigene Rolle? | S15, Lerneinheit-Veröffentlichung | zu benennen |
| Q-22 | Wer löst den Export `factory-spec/v1` aus? | S4 | zu benennen |
| Q-23 | Release-Begriffe zusammenführen: SpecLab-Release (Work Item) und Nachweis-Release (Commit-Menge)? | Zuordnung in WS-10 A-3 (K-15) | zu benennen |

---

## 8. Onboarding je Rolle

Lerneinheiten werden nur benannt, wenn sie in ai-learning existieren. Heute existiert keine: Die Migrationen enthalten keine Lerneinheit-Seeds, und `V13__entferne_beispiel_einheit.sql` entfernt die Beispieleinheit. Deshalb steht für jede menschliche Rolle „zu erstellen“.

Der Generator `ai-learning/service/FactorySpecOnboardingMapper.java` erzeugt einen Entwickler-Onboarding-Text aus einer freigegebenen Spec. Das ist kein Lerneinheit-Eintrag und ersetzt keine Lerneinheit.

Die Zielgruppe-Spalte ist ein Vorschlag auf Basis von `ai-learning/model/Zielgruppe.java` (ENTWICKLUNG, PROJEKTLEITUNG, FACHBEREICH). Sie muss bestätigt werden.

| Rolle | Lerneinheit (ai-learning) | Zielgruppe (Vorschlag) | Werkzeug | Berechtigung heute | Hinweis |
|---|---|---|---|---|---|
| PO | zu erstellen | FACHBEREICH | SpecLab, ACTOR (Backlog) | Projektrolle `PO` (Board nur lesbar, `StageRules`) | Gate-2-Zuständigkeit offen (Q-2) |
| BA | zu erstellen | FACHBEREICH | SpecLab (Entwurf) | Projektrolle `BA` | — |
| RE | zu erstellen | FACHBEREICH | SpecLab | Projektrolle `RE` | Gate 1 und Gate 2 (Q-1, Q-2) |
| DEV | zu erstellen | ENTWICKLUNG | ACTOR (Aufgaben), SpecLab (Export) | Projektrolle `DEV`, ACTOR `TeamRole.DEVELOPER` | Gate-1-Freigabe im Code (Q-1) |
| QA | zu erstellen | ENTWICKLUNG | SpecLab (Abnahme), CI | Projektrolle `QA` | Gate 2 (Q-2) |
| Reviewer | zu erstellen | ENTWICKLUNG | Prüfstand (Review-CLI), ACTOR (Feedback) | keine Rolle im Code (fehlt) | Rolle erst festlegen |
| Architekt/Security | zu erstellen | ENTWICKLUNG | SpecLab (Vorlage `security-review`), company-mcp (Governance) | company-mcp Governance (aus KANON: `SECURITY_CHAMPION`, `SECURITY_TEAM`) | In SpecLab fehlt die Rolle (Q-13) |
| Release-Manager | zu erstellen | PROJEKTLEITUNG | SpecLab (`Release`), Deploy-Workflow (WS-22) | fehlt (K-5) | Q-4 |
| Betrieb/Bereitschaft | zu erstellen | PROJEKTLEITUNG | Observability-Stack (Grafana, Alertmanager), `RUNBOOK.md` (WS-23 A-6) | fehlt | Q-20 |
| Kurator | zu erstellen | zu entscheiden | KANON (Skill-Freigabe), company-skill-path (Vorschläge) | KANON `CURATOR` | Q-21 |
| AUDITOR | zu erstellen | zu entscheiden | company-mcp Nachweis-Seite (WS-06 A-8), CLI `sdlc-evidence verify` | Konstante `ROLE_AUDITOR` (company-mcp), `AUDITOR` (KANON) | Q-5 |
| ADMIN | zu erstellen | zu entscheiden | company-mcp (Mandant und Projekte), SpecLab (Bootstrap) | company-mcp `ADMIN`; ai-learning `ROLE_ADMIN` | Q-6 |
| Dienst/Agent | nicht zutreffend (technische Identität) | — | ACTOR-Agenten, Gateway `/llm/v1` | Dienst-Token (geteilt) | Q-19 |

---

## 9. Konfliktregister

| Nr | Konflikt | Quelle A | Quelle B | Klärung in |
|---|---|---|---|---|
| K-1 | „Spec“ bezeichnet Anforderung und Workstream | `contracts/factory-spec-v1.schema.json` | `sdlc-plattform/specs/WS-nn` | Q-9 |
| K-2 | Gate-1-Freigebende | `SpecLab/WORKFLOW.md`: Reviewer, PO | `SpecLab/approval/…/ApprovalService` (RE, DEV) | Q-1 |
| K-3 | Zielstufe nach Gate 1 | Modul `approval` (`checkGate1Complete`) → `APPROVED` | Modul `review`/`workflow` publiziert `SpecApproved` → `SpecLifecycleListener` → `IMPLEMENTATION` | Q-3 |
| K-4 | Gate-2-Abnahme | `WORKFLOW.md`: PO | `AcceptanceService`: QA, RE | Q-2 |
| K-5 | Gate-3-Rolle | `WORKFLOW.md`: Release-Verantwortlicher | Im Code nicht vorhanden | Q-4 |
| K-6 | Zwei Wertelisten in `SpecLab/shared/Stage` | Alte Werte: DRAFT, APPROVAL, IMPLEMENTATION, DEV_TEST, STAGING, PRODUCTION | Neue Werte: APPROVED, IN_DEMO, DEMO_DONE, IN_ACCEPTANCE, ACCEPTED, RELEASED, ARCHIVED | Q-3 |
| K-7 | ACTOR-Stufenmodelle | `TaskColumn` (REQUIREMENT_ENGINEER … FINISH) | `tasks.stage` (IDEA … ARCHIVED, Migration V7) | Q-12 |
| K-8 | Aufgabe in drei Sichten | ACTOR `tasks` | Jira-Ticket (SpecLab-Jira-Sync), SpecLab `PlanItem` | Q-8 (Begriff) |
| K-9 | „Merge“ als VCS-Zustand oder Freigabe | ACTOR `VcsClient` (`MERGED`) | Nachweis `merge.human_approval`, WS-06 `merge.approved` | Q-14 |
| K-10 | Befund, Feedback, Retro-Befund | `report.schema.json` (Prüfstand) | SpecLab `SpecService` (offene Befunde), ACTOR `review.feedback`, `RetroAnswer` | Q-11 |
| K-11 | Zweite Nachweislogik | `company-mcp/evidence` (sdlc-evidence/v1) | `SpecLab/audit/ComplianceTraceService` (Hash-Kette, GAP_*) | Q-7 |
| K-12 | Zwei Lückenvokabulare | `sdlc-evidence-v1.schema.json`: vier Codes | `ComplianceTraceService`: zehn `GAP_*`-Codes | Q-7 |
| K-13 | „Lücke“ als Projektlücke | PROJEKTUEBERSICHT Abschnitt 4 (Workstream) | Nachweislücke (Schema) | Glossar (Begriff getrennt führen) |
| K-14 | Drei Ereignis-Schreibweisen | Vertrag: `spec.approved` | SpecLab-Workflow: `SpecSubmitted`, `ApprovedByAll`; Java-Events `SpecApproved` | Q-8 |
| K-15 | Release im Work Item und im Nachweis | `SpecLab/release/Release` (IN_DEMO, DEMO_DONE) | Nachweis `release.id` (Commit-Menge) | Q-23 |
| K-16 | DEPLOYED, RELEASED, PRODUCTION | `Release.Status.DEPLOYED` | `Stage.PRODUCTION`, `Stage.RELEASED`; `release.deployed` ist simuliert | Glossar „Deploy“ |
| K-17 | Incident in mehreren Lebenszyklen | SpecLab-Vorlage `urgent-hotfix` (archiviert: Pontix `IncidentState`) | company-mcp `alert.firing` / `alert.resolved`; `incident.closed` (WS-10, nicht im Code) | Q-20 |
| K-18 | „Lernpunkt“ ohne Code | Auftrag | Code: `Lerneinheit` | Q-10 |
| K-19 | Drei Vorschlag-Modelle | company-skill-path `ProposalState` (OPEN, ACCEPTED, DISMISSED) | KANON `SubmissionState`; SpecLab `KnowledgeStatus` (PROPOSED, ACCEPTED) | Glossar (Begriff je Modell) |
| K-20 | Admin-Rolle in fünf Namen | company-mcp `ADMIN` | KANON `PLATFORM_ADMIN`; SpecLab `PROJECT_ADMIN`; ACTOR `ADMIN` und `TEAM_ADMIN`; ai-learning `ROLE_ADMIN` | Q-6 |
| K-21 | Persona-Rolle ohne VIEWER und PROJECT_ADMIN | SpecLab `shared/Role` (RE, BA, DEV, QA, PO) | SpecLab `project/ProjectRole` (plus VIEWER, PROJECT_ADMIN) | Q-6 |
| K-22 | AUDITOR nur teilweise im Code | KANON `shared/Role.AUDITOR` | company-mcp: Konstante `ROLE_AUDITOR`, nicht in `iam/Role` (PROJEKTUEBERSICHT 7.1a) | Q-5 |
| K-23 | Approver-Rollen der Vorlagen nicht abgebildet | Vorlagen: `role:manager`, `role:cto`, `role:security-lead` | `ApprovalService` kennt DEV und PO; `role:qa` nur in `ComplianceTraceService` | Q-17 |
