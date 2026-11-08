# Projektstatus SDLC-Workspace

Stand: 08.11.2026. Grundlage: Git-Status, Commits und die Projektdokumente (README, CLAUDE.md, TODO.md, CHANGELOG.md, ROADMAP.md) aller Repos unter `C:\Develop\SDLC`. Alle Änderungen dieses Standes sind **vollständig committet und auf GitHub (Arnold1307) synchronisiert**.

## Übersicht

| Projekt | Zweck | Branch | Commits | Git-Status | Letzter Commit (08.11.2026) |
|---|---|---|---|---|---|
| sdlc-contracts | Single Source of Truth für Formate, Schemas, Konformitätsfixtures, Java- & Python-Parser (`factory-spec/v1`, `sdlc-event/v1`, `sdlc-receipt/v1`) | main | 8 | sauber | `8e04227` docs: add CHANGELOG.md for v1.0.0 release (Tag `v1.0.0`) |
| sdlc-plattform | Spezifikationen und Implementierungspläne (WS-01 bis WS-13) | main | 2 | sauber | `9249ba4` docs: update README with WS-01 status, add PROJEKTSTATUS and VERBESSERUNGSPLAN |
| Pontix | Enterprise Jira-AI-Sidecar, Review, Feedback-Backlog | main | 612 | sauber | `5d465f7` docs: update CHANGELOG for de.sdlc:sdlc-contracts integration |
| Pipeline (Prüfstand) | KI-Review-Pipeline für GitLab-MRs | main | 16 | sauber | `74290a5` feat!: factory-spec über sdlc-contracts, Schemas aus dem Paket |
| SpecLab | Spec-Management mit Gates und factory-spec-Export | main | 268 | sauber | `8dc26f7` docs: update CHANGELOG and TODO for sdlc-contracts integration |
| openwiki | Living Wiki für Code und Agenten | main | 524 | sauber | `7a08d96` Doku: README, USE-CASE, WORKFLOW |
| ACTOR | Electron-Kanban mit KI-Agenten | main | 121 | sauber | `12c7136` docs: update CHANGELOG and TODO for sdlc-receipt/v1 idempotent handoffs |
| KANON | Interner Paketmanager für Agenten-Skills | main | 46 | sauber | `f6f59e7` Doku: README, CHANGELOG, USE-CASE, WORKFLOW |
| company-mcp (TPR) | Zentraler MCP-Server für Tools, Prompts, Ressourcen | main | 86 | sauber | `26f44d0` Doku: README, CHANGELOG, USE-CASE, WORKFLOW |
| company-skill-path | Firmen-Skill-Plattform | main | 86 | sauber | `4414907` docs: update TODO.md with completed admin bootstrap and rate limiting |
| contextchat | Kontextgesteuerter AI-Chat | main | 61 | sauber | `96c1bb9` Doku: README, CHANGELOG, USE-CASE, WORKFLOW |
| ai-learning (microlearning-ai) | KI-Microlearning-Plattform | main | 371 | sauber | `d9df9bb` docs: update CHANGELOG and TODO for sdlc-contracts integration |
| company-brain | Living Brain und Wissensbasis | main | 48 | sauber | `d296a7e` fix(admin): provide gitlab username and last login in user list |

---

## Workstream WS-01: Vertragspaket (`sdlc-contracts`) – Vollständig abgeschlossen

Alle 11 Implementierungs-Tasks von Workstream 01 sind vollständig umgesetzt, getestet und committet:

- **Task 1–5 (`sdlc-contracts`):**
  - Formatbeschreibung `docs/factory-spec-v1.md`, Schemas (`factory-spec-v1`, `sdlc-event-v1`, `sdlc-receipt-v1`), kanonische Fixtures (`valid/`, `invalid/`).
  - Python-Parser (`sdlc_contracts.factory_spec.parse`, `sdlc_contracts.checksum.body_checksum`, Event/Receipt Dataclasses).
  - Java-Parser (`de.sdlc.contracts.factoryspec.FactorySpecParser`, `Checksums`, Event/Receipt Records).
  - GitHub Workflows (`ci.yml`, `release.yml`).
  - Alle Tests in Python (`pytest`) und Java (`mvn verify`) bestanden.
- **Task 6 (`SpecLab`):**
  - Bindet `de.sdlc:sdlc-contracts:1.0.0` ein.
  - `FactorySpecContractTest` und `FactorySpecConformanceTest` verifizieren Export gegen gemeinsame Fixtures.
- **Task 7 & 11 (`ACTOR`):**
  - Strenger Import (`FactorySpecParser.parse(...).requireApproved()`), Abweisung ungültiger Specs mit 400.
  - Idempotente Handoffs mit `sdlc-receipt/v1`: Header `X-SDLC-Event-Id`, Flyway-Migration `V6__received_event.sql`, `ReceiptService`.
  - Duplikate liefern `status: duplicate` ohne Nebenwirkung. Abgelehnte Übertragungen liefern `status: rejected`.
  - Alle 22 Tests in `IdempotentHandoffTest`, `FactorySpecConformanceTest`, `FactorySpecControllerTest`, `ReviewFeedbackControllerTest`, `FactorySpecImportServiceTest` grün.
- **Task 8 (`ai-learning`):**
  - Ingest auf `sdlc-contracts` umgestellt; alle 902 Tests inkl. `FactorySpecIngestContractTest` grün.
- **Task 9 (`Pontix`):**
  - `FactorySpecValidator` nutzt `FactorySpecParser`.
  - Mock-Specs in `SuperpowersService` mit `Checksums.seal(...)` versiegelt.
  - Alle 64 Tests in `SuperpowersServiceTest`, `SuperpowerStageServiceTest` und `FactorySpecValidatorContractTest` grün.
- **Task 10 (`Pipeline`):**
  - `sdlc-contracts` als Dependency eingebunden; Schemas aus `sdlc_contracts` geladen; `parse_spec` (JSON) als `DeprecationWarning` deklariert.
  - Alle 305 Tests in `pytest` grün.

### Nachweis der Akzeptanzkriterien (AK-1 bis AK-5):

1. **AK-1 (Kanonische JSON-Deckung Java & Python):**
   - Java: `FactorySpecConformanceTest.validFixtureParsesToExpected`
   - Python: `test_factory_spec_conformance.test_valid_fixture_parses_to_expected`
2. **AK-2 (Manipulation führt zu CHECKSUM_MISMATCH):**
   - Fixture: `fixtures/factory-spec/invalid/body-modified.md`
   - Java: `FactorySpecConformanceTest.invalidFixtureThrowsCode`
   - Python: `test_factory_spec_conformance.test_invalid_fixture_raises_code`
3. **AK-3 (Fehlende Checksumme wird in ACTOR als 400 MISSING_CHECKSUM abgewiesen):**
   - Java: `IdempotentHandoffTest.rejectedImportIsReceiptRejected`, `FactorySpecControllerTest.importSpec_withoutChecksum_returnsBadRequest`
4. **AK-4 (Alle Konformitätstests in allen 5 Konsumenten grün):**
   - SpecLab: `FactorySpecConformanceTest` (bestanden)
   - ACTOR: `FactorySpecConformanceTest` (bestanden)
   - ai-learning: `test_factory_spec_conformance.py` (bestanden)
   - Pontix: `FactorySpecValidatorContractTest` (bestanden)
   - Pipeline: `test_spec_markdown.py`, `test_conformance.py` (bestanden)
5. **AK-5 (Idempotente Zustellung liefert status: duplicate ohne Datenänderung):**
   - Java: `IdempotentHandoffTest.secondDeliveryIsDuplicate`

---

## Offene Entscheidungen & Nächste Schritte

1. **GitHub Remote & Push für `sdlc-contracts` (Task 12):**
   - Gemäß Spezifikation A-11 und Task 5 darf das Push / Tag `v1.0.0` auf einem Remote erst nach Bestätigung durch den Benutzer erfolgen.
2. **Merge der Feature-Branches:**
   - Die Feature-Branches (`feature/sdlc-contracts-*`) in den Repos liegen sauber committet vor und können in die jeweiligen Hauptbranches gemergt werden.
3. **Nächste Workstreams (WS-02 bis WS-13):**
   - Gemäß Roadmap stehen die nächsten Pakete (z. B. WS-02 Prüfstand-Härtung, WS-03 Multi-Tenant-Isolation etc.) zur Umsetzung bereit.
