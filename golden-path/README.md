# Golden Path (WS-05)

Ende-zu-Ende-Lauf SpecLab → ACTOR → Prüfstand → Merge → company-brain → Release.

## Stand

| Aufgabe | Status |
|---|---|
| T1 Demo-Daten / Demo-Repo | erledigt |
| T2 Compose mit getrennten DBs | erledigt (`up --wait` healthy: SpecLab, ACTOR, company-brain) |
| T3 SpecLab KI-Schalter | erledigt (Profil `golden-path` → ScriptedLlm; mit `prod` abgelehnt) |
| T4 SpecLab→ACTOR | erledigt (`python run.py --steps-1-2`) |
| T5 Diff/Handoff/Review | erledigt (`python run.py --steps-3-5`, optional mit `--task-id`) |
| T6 Merge + Wiki-Seite mit `spec_ref` in company-brain | erledigt (`python run.py --steps-6-7`, nur Merge: `--step-6`) |
| T7 Release + Protokoll-Schema | erledigt (`python run.py --steps-8`, Schema `schema/lauf.schema.json`) |
| T8 Wiederholung | erledigt (eindeutige `ref` …-gp-<stamp>; zwei Läufe hintereinander grün) |
| T9 Trace-Check | erledigt (alle vier erwarteten Dienste in Tempo nachgewiesen) |
| T10 CI | Workflow angelegt (`.github/workflows/golden-path.yml`) |
| T11 Vorführung | erledigt (`VORFUEHRUNG.md`) |

## Schnellstart

```powershell
Copy-Item .env.example .env
docker compose --env-file .env up -d --build --wait
python run.py --check-only
# Zwischenstufe ohne SpecLab-API:
python run.py --import-demo
# Schritte 3–5 (Diff, pruefstand-change/handoff, Review-Feedback):
python run.py --import-demo --steps-3-5
# oder mit bestehender Task-UUID:
python run.py --steps-3-5 --task-id <uuid>
# Schritte 6–7 (Merge im Demo-Repo + Wiki-Seite mit spec_ref in company-brain):
python run.py --steps-6-7
# Schritt 8 + Schema-Check (mit Merge + Wiki):
python run.py --steps-6-7 --steps-8
# Trace-Prüfung (Profil obs, Tempo :3200):
$env:OTEL_EXPORTER_OTLP_ENDPOINT = "http://127.0.0.1:4318/v1/traces" # Runner läuft auf dem Host; Container verwenden den Compose-DNS-Namen.
$env:SDLC_OTEL_ENABLED = "true"
docker compose --profile obs --env-file .env up -d --wait
python -m pip install -e "../../sdlc-contracts/python" -e "../../Pipeline[otel]"
python run.py --check-trace
```

Der Golden-Path-Review über company-brain braucht einen eingerichteten Wissenskatalog.
Ohne Einrichtung wird `SETUP_REQUIRED` gemeldet; der restliche Demo-Lauf wird trotzdem
fortgesetzt, damit Import, Handoff, Wiki-Update, Release und Trace unabhängig prüfbar sind.

Für Grafana, Prometheus und Loki zusätzlich den separaten Observability-Stack starten:

```powershell
docker compose -f ..\observability\compose.yml up -d
```

Ports: SpecLab-UI `8081`, SpecLab-Backend-Health `8085` (Workspace-Compose), ACTOR `8082`,
company-brain `8083`, Tempo `3200`. `SPECLAB_URL` bleibt die UI/API-Proxy-Adresse;
`SPECLAB_HEALTH_URL` zeigt auf den Backend-Health-Endpunkt. In diesem isolierten Golden-Path-Compose
liegen beide unter `8081`; im Workspace-Compose ist `8081` das Frontend und `8085` das Backend.
Der Runner liest fehlende Werte zuerst aus `golden-path/.env`, dann aus der Workspace-`.env.local`
und `.env`; gesetzte Shell-Umgebungsvariablen haben Vorrang.
Die Compose-Projekte teilen das Netzwerk `sdlc-observability_default`.

## Tests (ohne Docker)

```powershell
cd golden-path
python -m unittest discover -s tests -v
```

Abdeckung: Protokoll-Schema, `ref`-Stamp (T8), Tempo-Service-Matching (T9), Release- und Nachweis-Schritt.

ACTOR Flush-Fix: `cd ../../ACTOR/backend; mvn "-Dtest=ReviewFeedbackServiceTest" test`

## Hinweise

- Build-Kontexte zeigen auf `../../SpecLab/backend` und `../../ACTOR/backend`.
- SpecLab/ACTOR-Images nutzen `docker/Dockerfile.*` und installieren `sdlc-contracts` aus dem lokalen Java-Modul (nicht Maven Central).
- Vorführung: [VORFUEHRUNG.md](VORFUEHRUNG.md). CI: [`.github/workflows/golden-path.yml`](../.github/workflows/golden-path.yml).
- OTLP-Endpunkt in Compose: `http://otel-collector:4318/v1/traces`. Collector-Config `otel-collector.yaml` sampelt im Demo 100 %. company-brain setzt hier `OTEL_TRACES_EXPORT_ENABLED=true`, weil das eigene Compose den Export abschaltet. OTLP-Metriken bleiben aus; Prometheus scrapt weiter.
- Der Golden-Path-Compose aktiviert SpecLab-Trace-Export ausdrücklich über `SPECLAB_OTLP_TRACES_ENABLED=true`; außerhalb dieses Compose bleibt der Export standardmäßig deaktiviert.
