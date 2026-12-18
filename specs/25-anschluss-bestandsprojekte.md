# WS-25: Anschluss der Bestandsprojekte an die Kette

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · 12.12.2026 · Phase 2 · Grundlage: ADR-005, `docs/sdlc-kette.md` (Abschnitte 6.3 und 7), Lückenprüfung `PROJEKTUEBERSICHT.md` 6.3 · Abhängigkeiten: WS-24 (Ereignis-Feed), sdlc-contracts 2.2.0

## Problem

Die zehn Phasenprojekte setzen Änderungen an SpecLab, ACTOR, Prüfstand, company-brain, company-mcp, ai-learning und sdlc-contracts voraus. Die Prüfung des Codes am 12.12.2026 hat außerdem Fehler gezeigt, die schon heute den Nachweis verfälschen. Sie hängen nicht an den Phasenprojekten und sollten vorher behoben werden.

1. **Ereignisse gehen verloren.** Kein Ereignis-Sender nutzt eine Outbox oder Wiederholungen (SpecLab `SpecApprovedEventPublisher`, ACTOR `SdlcEventPublisher`, company-brain `WikiEventHttpAdapter`, Prüfstand `events.py`). Ein Netzfehler beim Senden löscht das Ereignis endgültig; der Nachweis zeigt dann eine falsche Lücke (z. B. `SPEC_WITHOUT_APPROVAL`). `sdlc-contracts/java-outbox` 0.2.0 ist fertig, wird aber nur für die Übergabe SpecLab → ACTOR genutzt. company-mcp erkennt Doppelte (`EventStoreService`, Receipt `duplicate`), Wiederholungen sind also sicher.
2. **Falsche freigebende Person.** SpecLab setzt in `spec.approved` `approved_by = version.getCreatedBy()`. Das Domänenereignis `SpecApproved(workItemId, specVersionId)` trägt keine freigebende Person. Im Nachweis steht damit die Autorin statt der Freigebenden; eine Selbstfreigabe ist nicht erkennbar.
3. **Sender, Schemas und Auswerter laufen auseinander.** Alle Payload-Schemas sind geschlossen. SpecLab sendet `work_item_id` und `spec_version_id`, die das Schema verbietet. company-mcp wertet `threat_model_required`/`threat_model_present` aus, die das Schema verbietet und kein Sender setzt; `THREAT_MODEL_MISSING` kann deshalb nie anschlagen. Niemand prüft Payloads gegen Schemas.
4. **Stilles Überspringen.** Fehlt die Konfiguration, protokollieren die Sender eine Warnung und machen weiter (`return "skipped"`). Die Lehre aus 8a der Übersicht („kein stilles Überspringen“) ist im Code nicht umgesetzt.

## Ziel

Jedes Ereignis, das im Nachweis zählt, kommt sicher, richtig und schemakonform an. Danach können die Bestandsprojekte die Phasenprojekte ohne Sonderwege anschließen.

## Anforderungen

### Teil A – Zuverlässigkeit (vor den Phasenprojekten)

- **A-1 Outbox für alle Ereignis-Sender.** Java-Sender schreiben Ereignisse in derselben Transaktion wie die fachliche Änderung in eine Outbox (`sdlc-contracts/java-outbox`), ein Relay stellt mit exponentiellem Backoff zu und wertet `sdlc-receipt/v1` aus (`accepted`/`duplicate` = erledigt, `rejected` = Dead-Letter mit Alarm). Die `event_id` wird beim Schreiben in die Outbox festgelegt, nie beim Senden. Prüfstand (Python, ohne Datenbank) schreibt in eine lokale Spool-Datei je Lauf und stellt beim nächsten Lauf erneut zu; im CI-Lauf schlägt der Schritt fehl, wenn nach drei Versuchen nicht zugestellt ist.
- **A-2 Richtige freigebende Person.** `SpecApproved` trägt `approvedBy` (Persona aus `CurrentPersona` in `ApprovalService` bzw. `ReviewService`). Der Publisher setzt `approved_by` daraus. Ist sie gleich der Autorin der Version, wird zusätzlich `self_approved: true` gesendet; company-mcp kann daraus eine Lücke bilden (Entscheidung in WS-06).
- **A-3 Senderprüfung.** Jeder Sender hat einen Unit-Test, der das erzeugte Ereignis gegen Umschlag- und Payload-Schema aus dem gepinnten `sdlc-contracts`-Paket prüft. company-mcp zählt Schemaverstöße beim Empfang (`sdlc_event_schema_violations_total{type,source}`), lehnt bis 3.0.0 aber nicht ab.
- **A-4 Kein stilles Überspringen.** Fehlt die Konfiguration eines Senders, ist der Health-Indikator `sdlcEvents` `DOWN` (Readiness bleibt `UP`, damit der Dienst nutzbar bleibt) und eine Metrik zählt nicht gesendete Ereignisse. Ein Golden-Path-Schritt, der ein Ereignis erwartet, schlägt fehl.
- **A-5 Vertrag 2.2.0.** sdlc-contracts übernimmt die Liste aus `docs/sdlc-kette.md` 6.3 (alle Felder optional, neue Typen mit Fixtures). Erst danach senden die Bestandsprojekte die neuen Felder.

### Teil B – Anschluss an die Phasenprojekte

- **A-6 SpecLab.** Felder `idea_ref` (Annahme aus Lodestar per Übergabe mit Receipt), `design_relevant` (Vorschlag nach Keystone A-1, Mensch setzt), `design_ref` im Export; `threat_model_required`/`threat_model_present` in `spec.approved` (Keystone A-14); Gate-3-Abfrage mit App-Rolle `release.gate.read`; Hinweis „Incident nach Release“ bleibt über den vorhandenen Weg aus company-mcp.
- **A-7 ACTOR.** Aufgaben einer `design_relevant`-Spec bleiben bis `design.approved` (Feed) in `READY` gesperrt; `AdrExportService` schreibt `docs/adr/ADR-<NNN>-<titel>.md` im MADR-Format als PR statt nach `docs/adrs/`; Merge-Commits tragen die Trailer `Spec-Ref:` und `Task-Ref:` (Grundlage für Tidemark und Foundry); ein allgemeiner Aufgabenimport mit Receipt (`POST /api/v1/work/tasks/import`, App-Rolle `handoff.write`) für Maßnahmen aus Phoenix, Erinnerungen aus Keystone und Rotationen aus Aegis; Kriterientabelle aus Crucible; K-9-Kurzumfrage (Tidemark).
- **A-8 Prüfstand.** ADR-Hinweise aus Keystone `register.json`; Kriterien-Belege über die Crucible-API mit Rückfall auf die Dateisuche; Aegis-SARIF anzeigen; `license_policy.py` an Aegis übergeben, `pruefstand-sbom` und `manifest_inventory.py` durch die Foundry-SBOM ersetzen (mit Übergangszeit, in der beide laufen).
- **A-9 company-brain.** ADRs, Design-Dossiers, Nachbetrachtungen und Runbooks indexieren (Feed: `design.approved`, `postmortem.published`; Runbooks aus Sentinel); Quellenangabe mit Repo und Commit.
- **A-10 ai-learning.** `postmortem.published` über den Feed als zusätzlicher Kontext für Lerneinheit-Entwürfe; der heutige Weg über die company-mcp-Weiterleitung bleibt.
- **A-11 company-mcp.** WS-24 Ereignis-Feed; `release_id` in beiden Formen annehmen (`v1.4.0` veraltet, `<dienst>@<semver>` neu); `design.approved` vorrangig vor den Flags in `spec.approved` auswerten; neue Lückencodes; `POST /api/v1/incidents/closed` additiv erweitern (Phoenix); `GET /api/v1/metrics/dora` nach Gleichstand mit Tidemark abkündigen; `ServiceTokenGuard` durch Portcullis-App-Rollen ersetzen.

## Akzeptanzkriterien

### AK-1
- **Gegeben** company-mcp ist beim Freigeben einer Spec 10 Minuten nicht erreichbar
- **Wenn** company-mcp wieder erreichbar ist
- **Dann** liegt genau ein `spec.approved` mit der ursprünglichen `event_id` im Ereignisspeicher, und der Nachweis zeigt keine Lücke `SPEC_WITHOUT_APPROVAL`
- **Kritisch** ja

### AK-2
- **Gegeben** Persona A legt eine Spec-Version an, Persona B gibt sie im Workflow frei
- **Wenn** `spec.approved` gesendet wird
- **Dann** ist `approved_by` = B und `self_approved` fehlt oder ist `false`
- **Kritisch** ja

### AK-3
- **Gegeben** ein Sender erzeugt ein Feld, das im Payload-Schema nicht vorkommt
- **Wenn** dessen Unit-Tests laufen
- **Dann** schlägt der Schematest fehl und nennt Ereignistyp und Feld

### AK-4
- **Gegeben** SpecLab ohne `COMPANY_MCP_EVENTS_URL`
- **Wenn** `/actuator/health` abgefragt wird
- **Dann** ist `sdlcEvents` `DOWN` mit dem Namen der fehlenden Einstellung, die Readiness aber `UP`

### AK-5
- **Gegeben** eine Spec mit kritischem Kriterium ohne `## Design`-Risiken
- **Wenn** sie freigegeben und ein Release gebaut wird
- **Dann** zeigt der Nachweis `THREAT_MODEL_MISSING`
- **Kritisch** ja

## Nicht-Ziele

- Keine neuen Oberflächen in den Bestandsprojekten außer der Kriterientabelle in ACTOR.
- Kein Wechsel der Zustellung auf einen Broker (siehe WS-24).

## Reihenfolge

Teil A zuerst (A-1 bis A-5): Die Fehler verfälschen den Nachweis heute schon und sind klein. Teil B je nach Phasenprojekt in der Reihenfolge aus `docs/sdlc-kette.md` 8.

## Quellen

- Transactional Outbox: Chris Richardson, microservices.io „Pattern: Transactional outbox“; Debezium-Dokumentation „Outbox Event Router“.
- Idempotente Empfänger: microservices.io „Pattern: Idempotent Consumer“.
- Schema-Prüfung beim Sender: JSON Schema 2020-12; Consumer-Driven Contracts (Pact-Dokumentation) als Ausbaustufe.
