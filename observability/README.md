# WS-02 Observability-Stack

Lokaler Stack für Traces, Metriken und Logs gemäß `specs/02-trace-und-observability.md`.

## Komponenten

| Dienst | Port | Zweck |
|---|---|---|
| OpenTelemetry Collector | 4317 (gRPC), 4318 (HTTP) | OTLP-Eingang, Sanitize, Sampling, Export |
| Grafana Tempo | 3200 | Traces |
| Prometheus | 9090 | Metriken |
| Grafana Loki | 3100 | Logs |
| Grafana | 3000 | UI (anonymous Viewer) |

## Start

Aus dem Ordner `sdlc-plattform`:

```bash
docker compose -f observability/compose.yml up -d
```

Konfiguration prüfen (ohne Start):

```bash
docker compose -f observability/compose.yml config
```

Stoppen:

```bash
docker compose -f observability/compose.yml down
```

## Dienste anbinden

Java-Dienste (nach Vorlage `sdlc-contracts/docs/observability-java.md`):

```yaml
management:
  otlp:
    tracing:
      endpoint: http://localhost:4318/v1/traces
```

Oder Umgebungsvariable: `OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317`

## Testspan senden

Mit [`otel-cli`](https://github.com/equinix-labs/otel-cli) (falls installiert):

```bash
otel-cli exec --endpoint localhost:4317 --service sdlc-smoke --name smoke-span -- echo ok
```

Ohne otel-cli per OTLP/HTTP:

```bash
curl -sS -X POST http://localhost:4318/v1/traces ^
  -H "Content-Type: application/json" ^
  -d "{\"resourceSpans\":[{\"resource\":{\"attributes\":[{\"key\":\"service.name\",\"value\":{\"stringValue\":\"sdlc-smoke\"}}]},\"scopeSpans\":[{\"spans\":[{\"traceId\":\"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\",\"spanId\":\"bbbbbbbbbbbbbbbb\",\"name\":\"smoke\",\"kind\":1,\"startTimeUnixNano\":\"1000000000\",\"endTimeUnixNano\":\"2000000000\"}]}]}]}"
```

Anschließend in Grafana → Explore → Tempo nach Service `sdlc-smoke` suchen.

## Datenschutz (AK-4 / A-9)

Der Collector:

1. kürzt Attributwerte auf max. 256 Zeichen (`transform/sanitize`);
2. redigiert Werte, die länger als 256 Zeichen sind oder wie eine E-Mail aussehen (`redaction`; `ref@version` für `sdlc.spec_ref` bleibt erhalten);
3. behält Traces mit Span-Attribut `sdlc.spec_ref` immer (`tail_sampling`), alle anderen mit 10 %.

Keine Prompt-Inhalte, Spec-Texte oder personenbezogenen Daten in Span-Attributen setzen.
