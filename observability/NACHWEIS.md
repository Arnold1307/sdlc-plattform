# Nachweis Trace und Observability (WS-02 T9)

Stand: 10.11.2026. Belege zu AK-1 bis AK-3 aus Spec `specs/02-trace-und-observability.md`.

## Stack

- Compose: `observability/compose.yml` (Collector, Tempo, Prometheus, Loki, Grafana).
- Smoke früher in dieser Welle: OTLP-HTTP `POST /v1/traces` → 200; Tempo lieferte Span `service.name=sdlc-smoke` mit Attribut `sdlc.spec_ref=demo@1.0.0`.

## Dienste

| Dienst | Stand | Nachweis |
|---|---|---|
| SpecLab | T3 | `TracingIntegrationTest` (traceparent, Baggage, outbound RestClient) |
| ACTOR | T3 + T8 | `TracingIntegrationTest`; `ReceiptServiceTraceTest` setzt Span aus `X-SDLC-Trace-Id` ohne `traceparent` |
| openwiki hub | T6 | `telemetry.test.ts` + Hub-Suite: Request mit `traceparent` → Log mit derselben `trace_id`; `GET /metrics` |
| Pipeline | T7 | `tests/test_telemetry.py` (9) + Handoff-Regression: `TRACEPARENT` → gleiche `trace_id` outbound; Extra `pruefstand-prototype[otel]` |
| Weitere Java-Dienste | T4 | bewusst zurückgestellt (WS-18) |
| ai-learning | T5 | wartet auf Boot-4.1 |

## Noch offen für vollständige AK-1…AK-3

- Gemeinsamer Lauf SpecLab → ACTOR mit sichtbarem Trace in Tempo (Golden Path / manuell mit Stack).
- Pipeline-Übergabe mit `TRACEPARENT` und gleichem Trace in ACTOR (T7).
- Loki-Logzeile mit `trace_id` und Sprung nach Tempo (AK-3) als Screenshot, sobald der Stack beim Nachweis läuft.

Screenshots und Tempo-Links werden hier ergänzt, sobald der gemeinsame Lauf dokumentiert ist.
