# Golden Path (WS-05)

Ende-zu-Ende-Lauf SpecLab → ACTOR → Prüfstand → Merge → Release.

> **Schritt 7 (Wiki-Seite mit `spec_ref`) ist offen.** Das frühere Code-Wiki ist in company-brain aufgegangen und aus dem Golden Path entfernt. company-brain braucht dafür noch einen Schreib-Endpunkt für Wiki-Seiten mit `spec_ref`, ein Dienst-Token für den Lauf, OTel-Tracing und den Absender von `wiki.updated`. Bis dahin endet die Wissens-Kette im Lauf beim Merge; AK-1 meldet im Modus `staging` die fehlende Wiki-Seite (`knowledge`).

## Stand

| Aufgabe | Status |
|---|---|
| T1 Demo-Daten / Demo-Repo | erledigt |
| T2 Compose mit getrennten DBs | erledigt (`up --wait` healthy) |
| T3 SpecLab KI-Schalter | erledigt (Profil `golden-path` → ScriptedLlm; mit `prod` abgelehnt) |
| T4 SpecLab→ACTOR | erledigt (`python run.py --steps-1-2`) |
| T5 Diff/Handoff/Review | erledigt (`python run.py --steps-3-5`, optional mit `--task-id`) |
| T6 Merge | erledigt (`python run.py --step-6`) |
| T6b Wiki-Seite mit `spec_ref` in company-brain | offen (Schreib-Endpunkt, Dienst-Token, Tracing, `wiki.updated` fehlen in company-brain) |
| T7 Release + Protokoll-Schema | erledigt (`python run.py --steps-8`, Schema `schema/lauf.schema.json`) |
| T8 Wiederholung | erledigt (eindeutige `ref` …-gp-<stamp>; zwei Läufe hintereinander grün) |
| T9 Trace-Check | teilweise; Tempo-Export im belegten Lauf fehlgeschlagen (12.11.); neuer Live-Lauf aus dieser Sitzung nicht möglich |
| T10 CI | Workflow angelegt (`.github/workflows/golden-path.yml`; erster grüner CI-Lauf nach Push der Repo-Patches) |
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
# Schritt 6 (Merge im Demo-Repo):
python run.py --step-6
# Schritt 8 + Schema-Check (mit Merge):
python run.py --step-6 --steps-8
# Trace-Prüfung (Profil obs, Tempo :3200):
$env:OTEL_EXPORTER_OTLP_ENDPOINT = "http://127.0.0.1:4318/v1/traces" # Runner läuft auf dem Host; Container verwenden den Compose-DNS-Namen.
$env:SDLC_OTEL_ENABLED = "true"
docker compose --profile obs --env-file .env up -d --wait
python -m pip install -e "../../sdlc-contracts/python" -e "../../Pipeline[otel]"
python run.py --check-trace
```

Für Grafana, Prometheus und Loki zusätzlich den separaten Observability-Stack starten:

```powershell
docker compose -f ..\observability\compose.yml up -d
```

Ports: SpecLab `8081`, ACTOR `8082`, Tempo `3200`. Die Compose-Projekte teilen das Netzwerk `sdlc-observability_default`.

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
- OTLP-Endpunkt in Compose: `http://otel-collector:4318/v1/traces`. Collector-Config `otel-collector.yaml` sampelt im Demo 100 %.
