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
curl -sS -X POST http://localhost:4318/v1/traces \
  -H "Content-Type: application/json" \
  -d "{\"resourceSpans\":[{\"resource\":{\"attributes\":[{\"key\":\"service.name\",\"value\":{\"stringValue\":\"sdlc-smoke\"}}]},\"scopeSpans\":[{\"spans\":[{\"traceId\":\"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\",\"spanId\":\"bbbbbbbbbbbbbbbb\",\"name\":\"smoke\",\"kind\":1,\"startTimeUnixNano\":\"1000000000\",\"endTimeUnixNano\":\"2000000000\"}]}]}]}"
```

Anschließend in Grafana → Explore → Tempo nach Service `sdlc-smoke` suchen.

## Datenschutz (AK-4 / A-9)

Der Collector:

1. kürzt Attributwerte auf max. 256 Zeichen (`transform/sanitize`);
2. redigiert Werte, die länger als 256 Zeichen sind oder wie eine E-Mail aussehen (`redaction`; `ref@version` für `sdlc.spec_ref` bleibt erhalten);
3. behält Traces mit Span-Attribut `sdlc.spec_ref` immer (`tail_sampling`), alle anderen mit 10 %.

Keine Prompt-Inhalte, Spec-Texte oder personenbezogenen Daten in Span-Attributen setzen.

## WS-23 Betrieb: Service-Ziele, Alarmierung, Bereitschaft

| Datei | Zweck |
|---|---|
| `slo/<dienst>.yaml` | Service-Ziele je Golden-Path-Dienst (Vorschlag, nicht vereinbart) |
| `scripts/slo-rules.py` | erzeugt `alerting/rules/slo-<dienst>.yml` (Burn-Rate schnell und langsam, Erreichbarkeit, Fehlerquote) |
| `alertmanager/alertmanager.yml` | Weiterleitung nach Schwere an authentifizierten company-mcp-Incident-Webhook |
| `alerting/rules/sdlc-event-feed.yml` | Alarm je aktivem Feed-Konsumenten-Token, wenn seit mehr als 15 Minuten kein erfolgreicher Abruf erfolgt |
| `compose.alerting.yml` | Overlay: Alertmanager, Prometheus mit Regeln, Grafana-Dashboards |
| `dashboards/sdlc-slo-<dienst>.json` | Grafana-Standard-Dashboard je Dienst (RED, Service-Ziel, Fehlerbudget, Deploy-Annotation) |
| `runbooks/` | `RUNBOOK-TEMPLATE.md` und je Dienst eine Seite (Besitzer als Platzhalter) |
| `scripts/probe.py` | synthetischer Prober (Health und fachlicher Endpunkt), `--once` für einen Lauf |
| `scripts/slo_yaml.py` | enger YAML-Parser für `slo/*.yaml` (nur Mappings und Skalare), von `slo-rules.py` genutzt |
| `scripts/tests/` | 30 Tests für Prober und Regelgenerator (`test_probe.py`, `test_slo_rules.py`) |

Regeln erzeugen und Tests ausführen (aus `sdlc-plattform/observability`):

```bash
python scripts/slo-rules.py
python -m unittest discover -s scripts/tests -v
```

Stack mit Alerting (Konfiguration prüfen, ohne Start):

```bash
docker compose -f observability/compose.yml -f observability/compose.alerting.yml config -q
```

Für den Incident-Webhook erwartet Alertmanager die Header `X-Company-Mcp-Token` und
`X-SDLC-Tenant-Id`. Alertmanager 0.35 liest beide Werte aus Dateien; das Overlay stellt
sie als Compose-Secrets bereit. Vor dem Start die Dateien lokal anlegen (Token ohne
Anführungszeichen, Tenant als UUID, jeweils eine Zeile):

```powershell
New-Item -ItemType Directory -Force observability/alertmanager/secrets | Out-Null
Set-Content -NoNewline -Path observability/alertmanager/secrets/company-mcp-token -Value '<lokales-service-token>'
Set-Content -NoNewline -Path observability/alertmanager/secrets/tenant-id -Value '<tenant-uuid>'
```

Alternativ können `COMPANY_MCP_TOKEN_FILE` und `COMPANY_MCP_TENANT_ID_FILE` auf
verwaltete Secret-Dateien zeigen. Die Standarddateien sind durch `.gitignore`
ausgeschlossen. `config -q` prüft die Compose-Konfiguration; der echte Webhook-Nachweis
erfordert laufenden Alertmanager, erreichbares company-mcp und gültige Werte.

**Abweichungen von `specs/23-betrieb-slo-und-alarmierung.md`:**

- A-1: `slo.yaml` liegt zentral in `observability/slo/` und nicht im Repo jedes Dienstes. Damit bleiben die uncommitteten Repos unberührt. Die Dateien lassen sich bei Bedarf in die Repos verschieben.
- A-6: `RUNBOOK.md` liegt zentral unter `observability/runbooks/` und nicht im Repo jedes Dienstes. Dasselbe Vorgehen wie bei A-1.
- `slo-rules.py` liest die YAML-Dateien mit einem engen Parser (`scripts/slo_yaml.py`), weil PyYAML nicht installiert ist. Der Parser kann nur Mappings und Skalare. Listen und Flow-Syntax werden abgelehnt.
- Die bestehende `prometheus.yml` bleibt unverändert. Das Overlay bindet `alerting/prometheus.alerting.yml` ein, eine Kopie mit `rule_files`, `alerting` und `service`-Labels. Bei Änderungen an `prometheus.yml` diese Kopie mitziehen.

**Offen:** Zielwerte und Schwellen sind Vorschläge. Compose- und Alertmanager-Syntax sind geprüft; Docker meldete beim Containerlauf fehlende Secret-Dateien, der Secret-Mount und die lokale Incident-Zustellung sind nicht abgenommen. Der Gateway-Budget-Alarm ist aus dem Metrikvertrag generiert. Gauge und RLS-gefilterter Aggregatpfad sind implementiert, aber der PostgreSQL/RLS-Integrationstest konnte mangels Docker nicht laufen; ein Live-Scrape ist offen. Der Prüfstand hat keinen Endpunkt und daher keine HTTP-Metriken oder Probe.
