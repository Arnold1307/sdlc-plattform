# WS-03 KI-Gateway – Aufgaben

Spec: `specs/03-ki-gateway.md` · TDD-Plan: `company-mcp/docs/superpowers/plans/2026-11-10-ws03-ki-gateway.md`. Neues Modul in company-mcp: `backend/src/main/java/.../gateway/` (Paketwurzel wie `models`, `analytics`).

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt | Status |
|---|---|---|---|---|---|
| T1 | Registry erweitern: Alias, Datenklasse, erlaubte Anbieter je Datenklasse und Mandant, Ersatzmodell, Zeitüberschreitung. Flyway-Migration V16 | company-mcp `gateway/` + `V16__gateway_alias_registry.sql` | Repository- und Service-Tests: Auflösung Alias × Mandant × Datenklasse; unbekannter Alias → `UNKNOWN_ALIAS` | A-2, A-3 | ✅ `AliasRegistryServiceTest`+`GatewayDataClassTest` 13/13; Flyway-Duplikat V12→V12_1 behoben |
| T2 | Endpunkt `POST /llm/v1/chat/completions` ohne Streaming: Auflösung, Datenklassenprüfung, Weiterleitung OpenAI-kompatibel (WebClient/`ProviderClient`), Antwort im OpenAI-Format | company-mcp `gateway/ChatCompletionsController.java`, `GatewayService.java`, `ProviderClient.java` | WireMock-Tests; AK-2 `personalDataToDisallowedProviderIs403` (0 Provider-Aufrufe) | A-1, A-3, AK-2 | ✅ `ChatCompletionsControllerTest` 2/2 |
| T3 | Streaming (SSE) und Tool-Aufrufe durchreichen | `gateway/` (`ProviderClient.streamChatCompletions`, Tools in Request/Response) | Test: SSE-Chunks kommen in Reihenfolge an; Tool-Aufruf-Antwort hat OpenAI-Struktur | A-1 | ✅ `stream_returnsSseChunksInOrder`, `toolCallResponse_hasOpenAiStructure`; Suite 18/18 |
| T4 | Ledger-Eintrag pro Aufruf (vorhandenes Run-Ledger erweitern um `data_class`, `alias`, `trace_id`, `spec_ref`, `task_ref`, `prompt_sha256`); asynchron mit Puffer; Ereignis `llm.run` | `analytics/`, `gateway/LedgerWriter.java` | Test: ein Aufruf → ein Eintrag mit allen Feldern, kein Klartext; AK-1 als Integrationstest mit WireMock | A-4, A-5, AK-1 |
| T5 | Budgets: Tabelle, Prüfung vor Aufruf, Warnereignis bei 80 %, 429 bei 100 % | `gateway/BudgetGuard.java` | AK-3 als Test `exhaustedBudgetIs429` | A-6, AK-3 |
| T6 | Rate Limit pro Client (Bucket4j o. ä.), `Retry-After` | `gateway/RateLimitFilter.java` | Test: n+1. Aufruf in der Minute → 429 mit Header | A-7 |
| T7 | Ausfallverhalten: Zeitüberschreitung, `PROVIDER_ERROR`, Ersatzmodell nur laut Registry; Ledger-Vermerk `fallback_used` | `gateway/GatewayService.java` | Tests: WireMock-Verzögerung → 502; mit Ersatz → 200 und Vermerk | A-9 |
| T8 | `embeddings`, `models`, Anthropic-kompatibles `messages`; Alias `test` mit Antwortdateien | `gateway/` | je ein Controller-Test; `test` liefert Datei-Antwort ohne Anbieteraufruf | A-1, A-10 |
| T9 | Lasttest: 50 parallele Clients gegen WireMock; Median-Aufschlag messen | `company-mcp/perf/` (k6 oder Postman Performance) | Bericht: Median-Aufschlag < 30 ms | Risiko Latenz |
| T10 | `model.changed`-Ereignis bei Registry-Änderung | `models/` | Test: PUT `/api/v1/models/registry` → Ereignis mit altem und neuem Modell | AK-4 |
| T11 | Umstellung SpecLab (Anthropic → Endpunkt `messages` oder OpenAI-kompatibel), Fail-fast-Regel anpassen (`SPECLAB_AI_PROVIDER=gateway`) | SpecLab `ai/`, `application.yml` | `AiConfigFailFastTest` angepasst; ScriptedLlmGateway bleibt für Tests | AK-1, AK-5 |
| T12 | Umstellung ACTOR, Pontix, contextchat, company-brain (OpenAI-Starter → nur `base-url`, Alias als Modellname, Header über `RestClientCustomizer`) | jeweilige `application.yml`, `config/` | je ein Test, dass ausgehende Aufrufe `X-SDLC-Data-Class` und `traceparent` tragen | AK-5 |
| T13 | Umstellung ai-learning (Azure), company-skill-path (Anthropic/OpenAI + pgvector-Embeddings), KANON (vier Anbieter), openwiki (SDKs mit `baseURL`) | jeweilige Konfiguration | wie T12; KANON: Anbieterauswahl im UI entfällt oder wird zu Aliasauswahl | AK-5 |
| T14 | Schlüssel aus allen Diensten entfernen; Prüfskript | `sdlc-plattform/scripts/check-no-provider-keys.sh` | Skript findet nur Treffer in company-mcp | AK-5 |
