# WS-02 Trace und Observability – Aufgaben

Spec: `specs/02-trace-und-observability.md` · Vor dem Start mit `superpowers:writing-plans` zu einem TDD-Plan verfeinern.

| # | Aufgabe | Repo / Dateien | Nachweis (Test oder Prüfung) | Deckt |
|---|---|---|---|---|
| T1 | Observability-Stack anlegen: Collector (OTLP rein, Tempo/Prometheus/Loki raus, `tail_sampling` für `sdlc.spec_ref`, Sanitize/Redaction gegen lange Werte und E-Mail-`@`), Tempo, Prometheus, Loki, Grafana mit Datenquellen | `sdlc-plattform/observability/` | `docker compose … config` OK; Stack unter `observability/` | A-8, A-9, AK-4 | ✅ |
| T2 | Gemeinsames Konfigurationsmuster für Java. Gültige Vorlage: `spring-boot-starter-opentelemetry`, `spring-boot-restclient`, `micrometer-registry-prometheus`; Endpunkt `management.opentelemetry.tracing.export.otlp.endpoint`; Baggage `sdlc.spec_ref`; Log-Pattern `%X{traceId}`. Die zuerst notierten Boot-3-Abhängigkeiten `micrometer-tracing-bridge-otel` und `opentelemetry-exporter-otlp` erzeugen unter Boot 4.1 keinen Tracer | `sdlc-contracts/docs/observability-java.md` | Review | A-1, A-6, A-7 | ✅ |
| T3 | Muster aus T2 in SpecLab und ACTOR einbauen; Filter für Baggage `sdlc.spec_ref` → Span-Attribut | `SpecLab/backend`, `ACTOR/backend` (`TracingConfig.java`) | Integrationstest je Dienst: eingehender `traceparent` wird fortgesetzt; ausgehender `RestClient`-Aufruf sendet `traceparent`; Baggage wird Attribut | A-1, A-4, A-5, AK-1 | ✅ |
| T4 | Muster in KANON, company-mcp, company-skill-path, contextchat, company-brain, Pontix einbauen | jeweilige `backend/` | derselbe Integrationstest wie T3 je Dienst | A-1, A-4–A-7 |
| T5 | ai-learning: erst nach Spring-Boot-Upgrade (WS-12 T4), dann Muster aus T2 | `ai-learning/backend` | derselbe Integrationstest | A-1 |
| T6 | openwiki hub: `@opentelemetry/sdk-node`, HTTP-Instrumentation, `/metrics`, `traceId` im Logger | `openwiki/hub/server/src/telemetry.ts` | Vitest: Request mit `traceparent` → Log enthält dessen `trace_id` | A-2, A-6, A-7 | ✅ |
| T7 | Pipeline: `opentelemetry-sdk` als optionale Abhängigkeit (`pruefstand[otel]`); Span pro CLI-Lauf; `TRACEPARENT` lesen; `traceparent` bei Übergabe an ACTOR senden; ohne Paket kein Fehler | `Pipeline/src/pruefstand/telemetry.py`, `handoff_cli.py` | pytest: mit `TRACEPARENT=00-<32hex>-<16hex>-01` trägt die ausgehende Übergabe dieselbe `trace_id`; ohne OTel-Paket läuft die CLI unverändert | A-3, A-4, AK-2 | ✅ |
| T8 | Ereignisse: Empfänger setzen Kontext aus `trace_id` des Umschlags fort, wenn kein `traceparent`-Header kommt | ACTOR `ReceiptService` (`X-SDLC-Trace-Id`) | Test: Ereignis ohne Header, mit `trace_id` → ACTOR-Span hat diese `trace_id` | A-4 | ✅ |
| T9 | Ende-zu-Ende-Prüfung AK-1 bis AK-3 manuell dokumentieren (Screenshots Tempo/Loki) | `sdlc-plattform/observability/NACHWEIS.md` | Review | AK-1–AK-3 | teilweise (Tabelle; Screenshots offen) |
