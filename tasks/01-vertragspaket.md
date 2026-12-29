# WS-01 Vertragspaket – Implementierungsplan

> **Abschlussstatus (Stand 29.12.2026):** WS-01 ist **abgeschlossen**. `sdlc-contracts` liegt aktuell in Version **2.2.0** (`v2.2.0`, 32 Payload-Schemas, 559 Python-Tests, 59 Java-Tests, 22 Java-Outbox-Tests) vor; Pontix wurde am 12.12.2026 archiviert (ADR-002 revidiert). Die offenen Checkboxen unten sind der unveränderte ursprüngliche Implementierungsplan vom November 2026 (historisches Dokument).

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ein Repo `sdlc-contracts` mit Formatbeschreibung, Schemas, Konformitätsdateien sowie Java- und Python-Parser für `factory-spec/v1`; danach stellen SpecLab, ACTOR, ai-learning, Pontix und Pipeline darauf um.

**Architecture:** Konformitätsdateien sind die Wahrheit; beide Bibliotheken werden gegen dieselben Dateien getestet. Die Bibliotheken haben keine Laufzeitabhängigkeiten. Verbraucher binden sie als Maven- bzw. Python-Abhängigkeit ein und ersetzen ihre eigenen Parser.

**Tech Stack:** Java 21 (Maven, JUnit 5, Jackson nur im Testbereich), Python ≥ 3.12 (hatchling, pytest, `jsonschema` nur für Tests), JSON Schema 2020-12.

**Spec:** `C:\Develop\SDLC\sdlc-plattform\specs\01-vertragspaket.md`

## Global Constraints

- Formatkennung exakt `factory-spec/v1`.
- Prüfsumme exakt `sha256:` + 64 Kleinbuchstaben-Hex über den UTF-8-Körper nach der schließenden `---`-Zeile, `\r\n` und `\r` vorher zu `\n`.
- Maximale Eingabegröße 200 000 Byte.
- Fehlercodes exakt: `MISSING_FRONTMATTER`, `UNSUPPORTED_FORMAT`, `MISSING_FIELD`, `MISSING_CHECKSUM`, `MALFORMED_CHECKSUM`, `CHECKSUM_MISMATCH`, `MISSING_GOAL`, `MISSING_CRITERIA`, `DUPLICATE_CRITERION`, `INCOMPLETE_CRITERION`, `TOO_LARGE`, `NOT_APPROVED`.
- Keine Laufzeitabhängigkeiten in den Bibliotheken außer JDK bzw. Python-Standardbibliothek.
- Java-Paket `de.sdlc.contracts`, Maven-Koordinate `de.sdlc:sdlc-contracts:1.0.0`. Python-Paket `sdlc_contracts`, Distribution `sdlc-contracts` 1.0.0.

## Prüfreihenfolge des Parsers (beide Sprachen identisch)

1. Größe > 200 000 Byte (UTF-8) → `TOO_LARGE`.
2. Führendes BOM (U+FEFF) entfernen; Zeilenenden normalisieren.
3. Text beginnt nicht mit `---\n` oder es gibt kein schließendes `\n---\n` → `MISSING_FRONTMATTER`.
4. `format` ≠ `factory-spec/v1` → `UNSUPPORTED_FORMAT` (fehlt `format` → `MISSING_FIELD`).
5. `ref`, `title`, `version`, `state` fehlen oder sind leer → `MISSING_FIELD`. `version` keine Ganzzahl ≥ 1 oder `state` nicht `draft`/`approved` → `MISSING_FIELD`.
6. `checksum` fehlt → `MISSING_CHECKSUM`; passt nicht auf `^sha256:[0-9a-f]{64}$` → `MALFORMED_CHECKSUM`; weicht ab → `CHECKSUM_MISMATCH`.
7. Abschnitt `## Ziel` fehlt oder ist leer → `MISSING_GOAL`.
8. Kein `### AK-<n>` unter `## Akzeptanzkriterien` → `MISSING_CRITERIA`; doppelte ID → `DUPLICATE_CRITERION`; Gegeben/Wenn/Dann fehlt oder ist leer → `INCOMPLETE_CRITERION`.

Frontmatter-Werte: `key: value`; Werte in einfachen Anführungszeichen sind YAML-Skalare mit `''` als Escape. Abschnitte enden an der nächsten Zeile, die mit `## ` beginnt. `non_goals` sind die Zeilen `- …` unter `## Nicht-Ziele`. `background` ist der getrimmte Rohtext unter `## Hintergrund` oder `null`. Kriterien behalten die Reihenfolge der Datei.

## Review Focus

- Datei mit BOM am Anfang (Windows-Editoren) → muss wie ohne BOM gelesen werden; Test in Task 2 und 3.
- Umlaute in Titel und Kriterien → Prüfsumme über UTF-8-Bytes, nicht über Zeichen; Fixture `valid/umlaute.md`.
- `---` als Trennlinie im Hintergrund → darf nicht als Frontmatter-Ende gelten; Fixture `valid/trennlinie-im-hintergrund.md`.
- Leerer Abschnitt `## Nicht-Ziele` (so exportiert SpecLab heute) → `non_goals: []`; Fixture `valid/speclab-export-minimal.md`.
- Wiederholte Zustellung desselben Ereignisses nach Zeitüberschreitung beim Absender → `duplicate`, kein zweiter Datensatz; Test in Task 11.

---

### Task 1: Repo, Formatbeschreibung, Schemas und Konformitätsdateien

**Files:**
- Create: `C:\Develop\SDLC\sdlc-contracts\README.md`, `.gitattributes` (Inhalt: `fixtures/** -text`)
- Create: `docs/factory-spec-v1.md` (normative Beschreibung aus Spec A-1, A-2, Prüfreihenfolge oben)
- Create: `schemas/factory-spec-v1.schema.json`
- Create: `tools/rechecksum.py` – setzt `checksum` in einer Markdown-Datei neu (nur für das Erstellen gültiger Fixtures)
- Create: `fixtures/factory-spec/valid/{speclab-export-minimal,speclab-export-full,draft-state,umlaute,trennlinie-im-hintergrund,crlf}.md` je mit `.expected.json`
- Create: `fixtures/factory-spec/invalid/*.md` je mit `.error`: `no-frontmatter`→`MISSING_FRONTMATTER`, `format-v2`→`UNSUPPORTED_FORMAT`, `missing-ref`→`MISSING_FIELD`, `no-checksum`→`MISSING_CHECKSUM`, `checksum-alias-sha256`→`MISSING_CHECKSUM`, `checksum-uppercase`→`MALFORMED_CHECKSUM`, `body-modified`→`CHECKSUM_MISMATCH`, `no-goal`→`MISSING_GOAL`, `no-criteria`→`MISSING_CRITERIA`, `bullet-criteria`→`MISSING_CRITERIA`, `duplicate-ak`→`DUPLICATE_CRITERION`, `missing-dann`→`INCOMPLETE_CRITERION`
- Test: `tests/test_fixtures_valid_against_schema.py` (läuft mit pytest im Repo-Wurzelverzeichnis)

**Interfaces:**
- Produces: Verzeichnis `fixtures/factory-spec/` und `schemas/factory-spec-v1.schema.json`, die Task 2, 3 und 6–10 lesen.

- [ ] **Step 1:** `git init` in `C:\Develop\SDLC\sdlc-contracts`; Branch `main`.
- [ ] **Step 2: Failing test schreiben**

```python
# tests/test_fixtures_valid_against_schema.py
def test_every_expected_json_matches_schema():
    for expected in VALID_DIR.glob("*.expected.json"):
        jsonschema.validate(json.loads(expected.read_text("utf-8")), SCHEMA)

def test_every_invalid_fixture_names_known_error_code():
    for err in INVALID_DIR.glob("*.error"):
        assert err.read_text("utf-8").strip() in ERROR_CODES

def test_every_md_has_partner_file():
    assert all((p.with_suffix(".expected.json")).exists() for p in VALID_DIR.glob("*.md"))
    assert all((p.with_suffix(".error")).exists() for p in INVALID_DIR.glob("*.md"))
```

- [ ] **Step 3:** `pytest tests -v` → FAIL (Schema und Dateien fehlen).
- [ ] **Step 4:** Schema und Fixtures anlegen. `speclab-export-minimal.md` ist eine echte Ausgabe von `FactorySpecMarkdownRenderer` (z. B. aus einem SpecLab-Test mit `Files.writeString` kopiert). `crlf.md` mit CRLF speichern. Gültige Prüfsummen mit `python tools/rechecksum.py <datei>` setzen; `body-modified.md` erst nach dem Neuberechnen ändern.
- [ ] **Step 5:** `pytest tests -v` → PASS.
- [ ] **Step 6:** Commit `feat: factory-spec/v1 Formatbeschreibung, Schema und Konformitätsdateien`.

### Task 2: Python-Parser

**Files:**
- Create: `python/pyproject.toml` (hatchling; `force-include` von `../schemas` nach `sdlc_contracts/schemas`)
- Create: `python/src/sdlc_contracts/__init__.py`, `factory_spec.py`, `checksum.py`
- Test: `python/tests/test_factory_spec_conformance.py`, `python/tests/test_factory_spec_edge.py`

**Interfaces:**
- Produces:
  - `sdlc_contracts.checksum.body_checksum(markdown: str) -> str` (liefert `sha256:<hex>`)
  - `sdlc_contracts.factory_spec.parse(text: str) -> FactorySpec`
  - `FactorySpec` (frozen dataclass): `format, ref, title, version: int, state, checksum, goal, non_goals: tuple[str, ...], acceptance_criteria: tuple[AcceptanceCriterion, ...], background: str | None`; Methode `require_approved() -> FactorySpec`
  - `AcceptanceCriterion` (frozen dataclass): `id, given, when, then, critical: bool`
  - `FactorySpecError(ValueError)` mit Attribut `code: str`
  - `to_canonical_dict(spec: FactorySpec) -> dict` (Schlüssel wie im Schema)

- [ ] **Step 1: Failing tests schreiben**

```python
@pytest.mark.parametrize("md", sorted(VALID_DIR.glob("*.md")), ids=lambda p: p.stem)
def test_valid_fixture_parses_to_expected(md):
    expected = json.loads(md.with_suffix(".expected.json").read_text("utf-8"))
    assert to_canonical_dict(parse(md.read_bytes().decode("utf-8"))) == expected

@pytest.mark.parametrize("md", sorted(INVALID_DIR.glob("*.md")), ids=lambda p: p.stem)
def test_invalid_fixture_raises_code(md):
    with pytest.raises(FactorySpecError) as e:
        parse(md.read_bytes().decode("utf-8"))
    assert e.value.code == md.with_suffix(".error").read_text("utf-8").strip()

def test_too_large():
    with pytest.raises(FactorySpecError) as e:
        parse("x" * 200_001)
    assert e.value.code == "TOO_LARGE"

def test_bom_is_ignored():
    text = (VALID_DIR / "speclab-export-minimal.md").read_text("utf-8")
    assert parse("\ufeff" + text) == parse(text)

def test_require_approved_rejects_draft():
    with pytest.raises(FactorySpecError) as e:
        parse((VALID_DIR / "draft-state.md").read_text("utf-8")).require_approved()
    assert e.value.code == "NOT_APPROVED"
```

- [ ] **Step 2:** `cd python && pip install -e .[test] && pytest -v` → FAIL (`ModuleNotFoundError`).
- [ ] **Step 3:** `checksum.py` und `factory_spec.py` gemäß Prüfreihenfolge implementieren.
- [ ] **Step 4:** `pytest -v` → alle PASS.
- [ ] **Step 5:** Commit `feat(python): factory-spec/v1 Parser`.

### Task 3: Java-Parser

**Files:**
- Create: `java/pom.xml` (`de.sdlc:sdlc-contracts:1.0.0`, Java 21, Ressource `../schemas` → `sdlc-contracts/schemas/`, Testressource `../fixtures`)
- Create: `java/src/main/java/de/sdlc/contracts/factoryspec/{FactorySpec,AcceptanceCriterion,FactorySpecParser,FactorySpecException,ErrorCode,Checksums}.java`
- Test: `java/src/test/java/de/sdlc/contracts/factoryspec/{FactorySpecConformanceTest,FactorySpecEdgeTest}.java`

**Interfaces:**
- Produces:
  - `record FactorySpec(String format, String ref, String title, int version, String state, String checksum, String goal, List<String> nonGoals, List<AcceptanceCriterion> acceptanceCriteria, String background)` mit `FactorySpec requireApproved()`
  - `record AcceptanceCriterion(String id, String given, String when, String then, boolean critical)`
  - `final class FactorySpecParser { static FactorySpec parse(String text) }`
  - `final class Checksums { static String bodyChecksum(String markdown) }`
  - `class FactorySpecException extends RuntimeException { ErrorCode code() }`
  - `enum ErrorCode` mit den zwölf Codes aus den Global Constraints

- [ ] **Step 1: Failing tests schreiben** – dieselben fünf Fälle wie Task 2: `validFixtureParsesToExpected` (`@ParameterizedTest` über `fixtures/factory-spec/valid`, Vergleich mit `.expected.json` über Jackson im Testbereich; Feldnamen camelCase ↔ snake_case abbilden), `invalidFixtureThrowsCode`, `tooLarge` (`"x".repeat(200_001)`), `bomIsIgnored`, `requireApprovedRejectsDraft`.
- [ ] **Step 2:** `cd java && mvn -q test` → FAIL (Kompilierfehler).
- [ ] **Step 3:** Implementieren; die Prüfsummenberechnung entspricht `SpecLab/.../FactorySpecMarkdownRenderer.withChecksum`.
- [ ] **Step 4:** `mvn -q verify` → BUILD SUCCESS.
- [ ] **Step 5:** Commit `feat(java): factory-spec/v1 Parser`.

### Task 4: Ereignis-Umschlag, Empfangsbestätigung, Pipeline-Schemas

**Files:**
- Create: `schemas/sdlc-event-v1.schema.json`, `schemas/sdlc-receipt-v1.schema.json` (Felder laut Spec A-8, A-9)
- Move: `Pipeline/schema/{agent-handoff,report,review-feedback}.schema.json` → `sdlc-contracts/schemas/` (in Pipeline erst in Task 10 entfernen)
- Create: `fixtures/events/valid/*.json`, `fixtures/events/invalid/*.json`, `fixtures/receipts/{valid,invalid}/*.json`
- Create: `java/src/main/java/de/sdlc/contracts/events/{SdlcEvent,Receipt,ReceiptStatus}.java`; `python/src/sdlc_contracts/events.py`
- Test: `tests/test_event_fixtures.py`; `java/.../events/ReceiptTest.java`; `python/tests/test_events.py`

**Interfaces:**
- Produces:
  - Java: `record SdlcEvent(UUID eventId, String eventType, Instant occurredAt, String traceId, Source source, SpecRef specRef, Map<String,Object> payload)`; `record Receipt(UUID eventId, String receiver, ReceiptStatus status, String reason, Instant receivedAt)` mit Fabriken `accepted(..)`, `duplicate(..)`, `rejected(.., String reason)`; `enum ReceiptStatus { ACCEPTED, DUPLICATE, REJECTED }` (JSON-Werte klein geschrieben)
  - Python: dieselben Namen als frozen dataclasses mit `to_dict()`/`from_dict()`

- [ ] **Step 1: Failing tests:** Schema-Prüfung aller Event- und Receipt-Fixtures; `Receipt.rejected(...)` ohne `reason` wirft `IllegalArgumentException` bzw. `ValueError`; `trace_id` muss `^[0-9a-f]{32}$` erfüllen.
- [ ] **Step 2:** Tests laufen lassen → FAIL.
- [ ] **Step 3:** Schemas und Typen anlegen.
- [ ] **Step 4:** `pytest tests python/tests -v` und `mvn -q -f java verify` → PASS.
- [ ] **Step 5:** Commit `feat: sdlc-event/v1 und sdlc-receipt/v1`.

### Task 5: CI und Veröffentlichung

**Files:**
- Create: `.github/workflows/ci.yml` (Jobs `fixtures`, `python` mit 3.12 und 3.13, `java` mit 21 und 25)
- Create: `.github/workflows/release.yml` (bei Tag `v*`: `mvn deploy` nach GitHub Packages, Python-Wheel nach GitHub Packages bzw. als Release-Asset)
- Modify: `README.md` (Einbinden in Maven und pip)

- [ ] **Step 1:** Workflow anlegen; lokal `mvn -f java install` und `pip install ./python` → beide erfolgreich (für die Verbraucher-Tasks reicht die lokale Installation).
- [ ] **Step 2:** Repo auf GitHub anlegen und pushen **nur nach Rückfrage beim Nutzer**; erster CI-Lauf grün.
- [ ] **Step 3:** Tag `v1.0.0` nach Rückfrage.
- [ ] **Step 4:** Commit `ci: Build, Tests und Veröffentlichung`.

### Task 6: SpecLab – Export gegen das Paket prüfen

**Files:**
- Modify: `SpecLab/backend/pom.xml` (Abhängigkeit `de.sdlc:sdlc-contracts:1.0.0`, `test`-Scope)
- Modify: `SpecLab/backend/src/main/java/de/acme/speclab/spec/application/FactorySpecMarkdownRenderer.java` (Zeile `- **Kritisch** ja`, wenn ein Szenario kritisch ist – nur falls das Domänenmodell das Feld schon hat; sonst in WS-09)
- Test: `SpecLab/backend/src/test/java/de/acme/speclab/spec/application/FactorySpecContractTest.java`

- [ ] **Step 1: Failing test:** `renderedSpecParsesWithSharedParser` – Renderer mit einem Dokument mit Umlauten, zwei Anforderungen, drei Szenarien; `FactorySpecParser.parse(markdown)` liefert `state = "approved"`, drei Kriterien in Reihenfolge `AK-1..AK-3`, `checksum` gleich `Checksums.bodyChecksum(markdown)`.
- [ ] **Step 2:** `./backend/mvnw test -Dtest=FactorySpecContractTest` → FAIL, solange die Abhängigkeit fehlt.
- [ ] **Step 3:** Abhängigkeit eintragen.
- [ ] **Step 4:** Test → PASS; `./backend/mvnw verify` → SUCCESS.
- [ ] **Step 5:** Commit `test: factory-spec-Export gegen sdlc-contracts prüfen`.

### Task 7: ACTOR – strenger Import

**Files:**
- Modify: `ACTOR/backend/pom.xml` (Abhängigkeit, `compile`)
- Modify: `ACTOR/backend/src/main/java/com/actor/work/spec/FactorySpecImportService.java` (nutzt `FactorySpecParser.parse(...).requireApproved()`)
- Delete: `ACTOR/backend/src/main/java/com/actor/work/spec/FactorySpecParser.java` und `FactorySpecDocument.java`, sobald keine Verwendung mehr besteht; Abbildung auf ACTOR-Domäne in neuer Klasse `FactorySpecMapper`
- Modify: `FactorySpecController.java` – `FactorySpecException` → HTTP 400 mit Body `{"code": "<ErrorCode>", "message": "..."}`
- Test: `ACTOR/backend/src/test/java/com/actor/work/spec/FactorySpecImportContractTest.java`

- [ ] **Step 1: Failing tests:** `importWithoutChecksumIsRejected` (Fixture `no-checksum.md` → 400, `code = MISSING_CHECKSUM`, keine neue Zeile in der Spec-Tabelle); `importOfDraftIsRejected` (→ 400 `NOT_APPROVED`); `importOfSpeclabExportCreatesTasks` (Fixture `speclab-export-full.md` → 2xx, Kriterien-IDs übernommen).
- [ ] **Step 2:** `cd backend && ./mvnw test -Dtest=FactorySpecImportContractTest` → FAIL (ACTOR nimmt heute Specs ohne Prüfsumme an).
- [ ] **Step 3:** Umstellen wie oben.
- [ ] **Step 4:** Test und `./mvnw verify` → PASS. Bestehende Tests, die das Ersatzverhalten (`sha256`, `hash`, Aufzählungspunkte) erwarten, werden gelöscht und im CHANGELOG unter „Geändert“ genannt.
- [ ] **Step 5:** Commit `feat!: factory-spec-Import nutzt sdlc-contracts und verlangt Prüfsumme`.

### Task 8: ai-learning – Ingest umstellen

**Files:**
- Modify: `ai-learning/backend/pom.xml`
- Modify: `ai-learning/backend/src/main/java/de/papplic/microlearning/service/IngestService.java`; `FactorySpecParser.java` wird zu einem Mapper `FactorySpecOnboardingMapper` (`FactorySpec` → Onboarding-Text, Logik aus `buildOnboardingText`)
- Test: `ai-learning/backend/src/test/java/de/papplic/microlearning/service/FactorySpecIngestContractTest.java`

- [ ] **Step 1: Failing tests:** `ingestRejectsModifiedBody` (`body-modified.md` → `IngestException` mit Status 400 und Code `CHECKSUM_MISMATCH`); `ingestBuildsOnboardingText` (`speclab-export-full.md` → Text enthält `## Ziel & Fachlicher Überblick` und alle `AK-`-IDs).
- [ ] **Step 2:** Test → FAIL.
- [ ] **Step 3:** Umstellen; Abschnittsalias `abgrenzung` entfällt.
- [ ] **Step 4:** Test und `./mvnw verify` → PASS.
- [ ] **Step 5:** Commit `feat!: factory-spec-Ingest nutzt sdlc-contracts`.

### Task 9: Pontix – Prüfer auf das Paket stützen *(entfällt: Pontix entfernt 12.12.2026, SpecLab-Validator ausgebaut)*

**Files:**
- Modify: `Pontix/jira-agent-sidecar/pom.xml`
- Modify: `Pontix/jira-agent-sidecar/src/main/java/com/company/sdlc/sidecar/superpowers/FactorySpecValidator.java` (Strukturprüfung über `FactorySpecParser`; Pontix-eigene fachliche Regeln bleiben)
- Test: `.../superpowers/FactorySpecValidatorContractTest.java`

- [ ] **Step 1: Failing test:** `@ParameterizedTest` über alle `invalid`-Fixtures: Antwort von `FactorySpecValidator` enthält genau den Code aus `.error`.
- [ ] **Step 2:** Test → FAIL.
- [ ] **Step 3:** Umstellen.
- [ ] **Step 4:** Test und `mvn verify` → PASS; SpecLab-Aufruf (`PontixFactorySpecValidator`) unverändert kompatibel (bestehende Tests grün).
- [ ] **Step 5:** Commit `refactor: FactorySpecValidator nutzt sdlc-contracts`.

### Task 10: Pipeline – Markdown über das Paket, JSON als veraltet

**Files:**
- Modify: `Pipeline/pyproject.toml` (Abhängigkeit `sdlc-contracts>=1.0,<2`)
- Modify: `Pipeline/src/pruefstand/spec.py`: `parse_markdown_spec` ruft `sdlc_contracts.factory_spec.parse(text).require_approved()` und bildet auf `Spec` ab (`ticket_id = ref`, `intent = goal`, `Criterion(id, description=f"Gegeben {given}; wenn {when}; dann {then}", critical)`); `parse_spec` (JSON) gibt `DeprecationWarning` aus
- Modify: alle Leser von `Pipeline/schema/*.json` auf `importlib.resources.files("sdlc_contracts") / "schemas"`; danach `Pipeline/schema/` löschen
- Test: `Pipeline/tests/test_spec_markdown.py` (erweitern)

- [ ] **Step 1: Failing tests:** `test_markdown_uses_shared_parser_codes` (`body-modified.md` → `SpecError`, Meldung enthält `CHECKSUM_MISMATCH`); `test_critical_line_sets_critical` (`speclab-export-full.md` mit `- **Kritisch** ja` → `criteria[0].critical is True`); `test_json_spec_warns_deprecated` (`pytest.warns(DeprecationWarning)`).
- [ ] **Step 2:** `pytest -W error::DeprecationWarning:pruefstand tests/test_spec_markdown.py` → FAIL. Hinweis: Pipeline läuft mit „Warnungen als Fehler“; die Deprecation-Warnung im JSON-Pfad wird in `pyproject.toml` für die Tests des JSON-Pfads gezielt erlaubt.
- [ ] **Step 3:** Umstellen.
- [ ] **Step 4:** Ganze Suite `pytest` → alle (bisher 210) grün.
- [ ] **Step 5:** Commit `feat!: factory-spec über sdlc-contracts, Schemas aus dem Paket`.

### Task 11: ACTOR – idempotente Übergaben mit Empfangsbestätigung

**Files:**
- Create: Flyway-Migration in ACTOR (nächste freie Nummer) für Tabelle `received_event(event_id uuid primary key, endpoint text not null, status text not null, received_at timestamptz not null)`
- Create: `ACTOR/backend/src/main/java/com/actor/work/receipt/{ReceivedEvent,ReceivedEventRepository,ReceiptService}.java`
- Modify: Controller für `POST /api/v1/work/specs/import`, `/api/v1/work/agent-handoff`, `/api/v1/work/tasks/{taskId}/review-feedback`
- Test: `ACTOR/backend/src/test/java/com/actor/work/receipt/IdempotentHandoffTest.java`

**Interfaces:**
- Consumes: `de.sdlc.contracts.events.Receipt`, `ReceiptStatus`
- Produces: Header `X-SDLC-Event-Id` (UUID, optional in v1); Antwortkörper bekommt zusätzlich das Feld `receipt` (`sdlc-receipt/v1`). `ReceiptService.receive(UUID eventId, String endpoint, Supplier<T> action) -> Received<T>`; der Eintrag in `received_event` und die Aktion laufen in **einer** Transaktion.

- [ ] **Step 1: Failing tests:** `secondDeliveryIsDuplicate` (zweimal derselbe Import mit gleicher `X-SDLC-Event-Id` → zweite Antwort `receipt.status = "duplicate"`, Spec-Tabelle hat eine Zeile); `rejectedImportIsReceiptRejected` (`no-checksum.md` → `receipt.status = "rejected"`, `reason` enthält `MISSING_CHECKSUM`); `missingEventIdStillWorks` (ohne Header → 2xx, kein Eintrag in `received_event`, Warnung im Log).
- [ ] **Step 2:** Test → FAIL.
- [ ] **Step 3:** Implementieren; ein abgelehnter Import wird als `rejected` gespeichert, damit eine Wiederholung dieselbe Antwort erhält.
- [ ] **Step 4:** Test und `./mvnw verify` → PASS.
- [ ] **Step 5:** Commit `feat: idempotente Übergaben mit sdlc-receipt/v1`.

## Abschluss

- [ ] AK-1 bis AK-5 aus der Spec einzeln nachweisen (Testnamen im PR-Text auflisten).
- [ ] `PROJEKTSTATUS.md` um `sdlc-contracts` ergänzen.
