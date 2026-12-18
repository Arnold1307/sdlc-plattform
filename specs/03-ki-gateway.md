# WS-03: KI-Gateway in company-mcp

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 1 · Abhängigkeiten: WS-02 (Trace-Kontext), WS-04 (Dienst-Anmeldung; bis dahin Service-Token)

## Problem

Zehn Projekte binden Spring AI bzw. Anbieter-SDKs selbst an, mit unterschiedlichen Anbietern: OpenAI (ACTOR, Pontix, contextchat, company-brain), Anthropic (SpecLab, company-skill-path), Azure OpenAI (ai-learning), Google/Ollama (KANON), direkte SDKs (Alt-Wiki). Nur company-mcp hat eine mandantenbezogene Modell-Registry (`/api/v1/models`, V14), ein Vergleichsprotokoll (V15), ein Protokoll der Läufe (`/laeufe`) und Kostenerfassung (`POST /api/v1/analytics/kosten`). Andere Projekte melden Kosten bestenfalls nachträglich.

Folgen: Kein zentraler Ort für Datenschutzregeln (welche Daten an welchen Anbieter), Budgets, Modellwechsel und Nachweis, welches Modell welches Ergebnis erzeugt hat.

## Ziel

company-mcp wird der **einzige Weg zu Sprachmodellen**. Die Dienste rufen eine OpenAI-kompatible Schnittstelle auf und ändern dafür nur Konfiguration (`spring.ai.openai.base-url`). Jeder Aufruf wird mit Modell, Kosten, Datenklasse, Trace und Spec-Referenz protokolliert.

## Anforderungen

- **A-1 Schnittstelle.** `POST /llm/v1/chat/completions` (OpenAI-kompatibel, inkl. Streaming per SSE und Tool-Aufrufen), `POST /llm/v1/embeddings`, `GET /llm/v1/models`. Zusätzlich `POST /llm/v1/messages` (Anthropic-kompatibel) für Dienste, die Anthropic-spezifische Funktionen brauchen.
- **A-2 Modellaliase.** Dienste fordern **Aliase** an (`standard`, `schnell`, `gruendlich`, `embedding`), nicht Anbieter-Modell-IDs. Die Registry bildet Alias × Mandant × Datenklasse auf ein konkretes Modell ab. Ein Modellwechsel ist eine Registry-Änderung ohne Deployment der Dienste.
- **A-3 Datenklassen.** Header `X-SDLC-Data-Class` mit `oeffentlich`, `intern`, `vertraulich`, `personenbezogen`. Fehlt der Header, gilt `vertraulich`. Pro Mandant ist festgelegt, welche Anbieter für welche Klasse erlaubt sind (z. B. `personenbezogen` nur Azure OpenAI EU oder lokales Modell). Nicht erlaubt → 403 mit Code `DATA_CLASS_NOT_ALLOWED`; es gibt **keinen** stillen Ausweichweg.
- **A-4 Protokoll.** Jeder Aufruf erzeugt einen Run-Ledger-Eintrag: `run_id`, Dienst, Mandant, Alias, aufgelöstes Modell und Version, Datenklasse, Ein-/Ausgabetokens, Kosten in Euro, Dauer, Ergebnisstatus, `trace_id`, `spec_ref` (Header `X-SDLC-Spec-Ref`), `task_ref` (Header `X-SDLC-Task-Ref`). Prompt- und Antworttexte werden **nicht** im Ledger gespeichert; optional als Hash (`sha256`) zum späteren Abgleich.
- **A-5 Ereignis.** Pro Aufruf ein `sdlc-event/v1` vom Typ `llm.run` (Nutzlast = Ledger-Eintrag ohne Texte) für WS-06 und WS-07.
- **A-6 Budgets.** Budget in Euro pro Mandant und Projekt und Monat; Warnung bei 80 %, Sperre bei 100 % mit 429 und Code `BUDGET_EXCEEDED`. Löst den offenen Punkt „Budgetierung in Euro“ aus company-skill-path.
- **A-7 Begrenzung.** Rate Limit pro Dienst-Client (Anfragen und Tokens pro Minute), 429 mit `Retry-After`.
- **A-8 Anbieterschlüssel** liegen nur im Gateway (verschlüsselt, wie heute die Registry). Dienste haben keine Anbieterschlüssel mehr.
- **A-9 Ausfall.** Zeitüberschreitung pro Alias konfigurierbar; bei Anbieterfehler 502 mit Code `PROVIDER_ERROR`. Ein Ersatzmodell nur, wenn es in der Registry für dieselbe Datenklasse ausdrücklich als Ersatz eingetragen ist; der Ledger vermerkt das.
- **A-10 Prüfmodus.** Alias `test` liefert vorbereitete Antworten und ruft keinen Anbieter auf. Er ist nur aktiv, wenn `gateway.test-mode.enabled` wahr ist. Die Profile `prod`, `production` und `kubernetes` schalten ihn ab, auch wenn der Schalter gesetzt ist. Das Spring-Profil `test` schaltet ihn nicht ein. Die Antwortdateien liegen auf der Test-Classpath (`gateway/fixed-replies/`) und nicht im Laufzeit-Artefakt.

## Akzeptanzkriterien

### AK-1
- **Gegeben** SpecLab mit `spring.ai.openai.base-url` auf das Gateway und Alias `gruendlich`
- **Wenn** SpecLab eine Spec generiert
- **Dann** gibt es genau einen Ledger-Eintrag mit Dienst `speclab`, aufgelöstem Modell, Kosten > 0 und der `trace_id` des Requests

### AK-2
- **Gegeben** ein Mandant, für den `personenbezogen` nur Azure OpenAI erlaubt
- **Wenn** ein Aufruf mit `X-SDLC-Data-Class: personenbezogen` und Alias `standard` (aufgelöst auf Anthropic) kommt
- **Dann** antwortet das Gateway mit 403 `DATA_CLASS_NOT_ALLOWED` und ruft keinen Anbieter auf

### AK-3
- **Gegeben** ein Projektbudget von 10 € mit 10 € Verbrauch
- **Wenn** ein weiterer Aufruf kommt
- **Dann** antwortet das Gateway mit 429 `BUDGET_EXCEEDED`

### AK-4
- **Gegeben** die Registry ändert Alias `standard` auf ein anderes Modell
- **Wenn** der nächste Aufruf kommt
- **Dann** nutzt er das neue Modell ohne Neustart des aufrufenden Dienstes, und ein Ereignis `model.changed` wird erzeugt (Auslöser für WS-11)

### AK-5
- **Gegeben** alle Dienste sind umgestellt
- **Wenn** in ihren Konfigurationen nach Anbieterschlüsseln gesucht wird (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `AZURE_OPENAI_API_KEY`)
- **Dann** gibt es keine Treffer außer in company-mcp

## Nicht-Ziele

- Kein Prompt-Management im Gateway (Prompts bleiben in den Diensten bzw. als Skills in KANON).
- Keine Zwischenspeicherung von Antworten.
- Kein Umbau der MCP-Server-Funktion von company-mcp.

## Risiken

- **Engpass und Single Point of Failure.** Gegenmaßnahme: zustandsloses Gateway, mehrere Instanzen, Ledger-Schreiben asynchron mit Puffer; Lasttest in T9.
- **Anbieterfunktionen ohne OpenAI-Entsprechung** (z. B. Prompt-Caching von Anthropic). Gegenmaßnahme: Anthropic-kompatibler Endpunkt A-1.
- **Latenz** durch zusätzlichen Sprung. Ziel: < 30 ms Aufschlag im Median.
