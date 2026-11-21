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
| Alt-Wiki-Hub | T6 | `telemetry.test.ts` + Hub-Suite: Request mit `traceparent` → Log mit derselben `trace_id`; `GET /metrics` |
| Pipeline | T7 | `tests/test_telemetry.py` (9) + Handoff-Regression: `TRACEPARENT` → gleiche `trace_id` outbound; Extra `pruefstand-prototype[otel]` |
| Weitere Java-Dienste | T4 | bewusst zurückgestellt (WS-18) |
| ai-learning | T5 | wartet auf Boot-4.1 |

## Noch offen für vollständige AK-1…AK-3

- Gemeinsamer Lauf SpecLab → ACTOR mit sichtbarem Trace in Tempo (Golden Path / manuell mit Stack).
- Pipeline-Übergabe mit `TRACEPARENT` und gleichem Trace in ACTOR (T7).
- Loki-Logzeile mit `trace_id` und Sprung nach Tempo (AK-3) als Screenshot, sobald der Stack beim Nachweis läuft.

Screenshots und Tempo-Links werden hier ergänzt, sobald der gemeinsame Lauf dokumentiert ist.

## Eingrenzung der Exportkette, 13.11.2026

Die Compose-Konfigurationen wurden so angepasst, dass Golden Path und Observability dasselbe Docker-Netz sdlc-observability_default verwenden. Alt-Wiki-Telemetrie ist im Golden-Path-Compose standardmäßig aktiviert. docker compose config -q wurde für beide Dateien ausgeführt. Der Docker-Daemon war in dieser Sitzung nicht erreichbar (Zugriff auf docker_engine verweigert); DNS, tatsächlicher OTLP-Export und Tempo-Abfrage konnten daher nicht live geprüft werden. WS-02 T9 und WS-19 T2 bleiben bis zu diesem Lauf offen.

## Trace-Abnahme Golden Path, 13.11.2026 (WS-02 T9 / WS-05 T9)

**Ergebnis:** Ein Golden-Path-Lauf erzeugt einen Trace, den Tempo vollständig liefert.

- Lauf: `golden-path/out/2026-11-13T185042Z-45b09a3f-lauf.json`, `trace_id=45b09a3f7d514c85936b37a1a54a46ed`
- Befehl: `./out/runtime-venv/Scripts/python.exe run.py --check-trace` (Exit 0)
- Tempo: `GET /api/traces/45b09a3f7d514c85936b37a1a54a46ed` → HTTP 200, gesichert als `golden-path/out/2026-11-13T185042Z-45b09a3f-tempo-trace.json`
- Dienste im Trace: `speclab`, `actor`, `Alt-Wiki-Hub`, `pruefstand` (`missing=[]`)

**Ursache des vorherigen Fehlens von `pruefstand`:** Der Host-Exporter des Prüfstands erhielt `OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318/v1/traces`. Der OTLP-Exporter hängt `/v1/traces` selbst an, daher ging der Export nach `…/v1/traces/v1/traces` und der Collector antwortete mit HTTP 404 (`Failed to export spans batch code: 404`). Korrektur: `golden-path/steps/review.py` übergibt nur die Basis-URL (`_otlp_base_endpoint`). Reproduktion vorher/nachher mit einem `cli_span`-Aufruf: 404 bzw. Tempo-Trace HTTP 200. Regressionstest: `tests/test_review_runtime.py::test_host_exporter_gets_base_endpoint_because_otlp_appends_the_traces_path`.

**Grenzen dieses Nachweises:**

- Lokaler Stack (Docker Desktop, Daemon erreichbar). Kein CI-Lauf.
- Das Prüfstand-Modul `Pipeline/src/pruefstand/telemetry.py` ist im lokalen Checkout von `Pipeline` (Branch `feature/sdlc-contracts-spec`) **untracked**. Der CI-Workflow holt `Arnold1307/Pruefstand` frisch aus GitHub; ohne Commit/Push dieser Dateien schlägt der CI-Lauf beim Import fehl. Auf `origin/main` (Commit `aa48a87`) ist die Telemetrie bereits enthalten; die CI holt diesen Stand. Ein Push des Feature-Branches ist nicht nötig (siehe Nachtrag unten).
- Loki-Nachweis (Logzeile mit `trace_id`, AK-3) ist nicht erbracht.
- Der Lauf endet mit `release.deployed: simulated`. Das ist kein produktiver Deployment-Nachweis.
- `review.feedback` wird über die API gesendet; eine reale menschliche Freigabe liegt nicht vor (siehe WS-06 / Verbesserungsplan).

**Nachtrag Blocker (korrigiert):** `origin/main` enthält `telemetry.py`, den `cli_span`-Aufruf in `handoff_cli.py` und den Extra `otel` (Commit `aa48a87`). Ein lokaler Commit auf dem Feature-Branch wurde deshalb verworfen (Reset auf `aff3d6f`, Arbeitsbaum unverändert). Geprüft aus einem Archiv von `origin/main`: Telemetrie-Tests 9/9, Handoff-Tests 27/27 grün. Offen bleibt ein echter CI-Lauf von `golden-path` auf GitHub.
