# Golden Path (WS-05)

Ende-zu-Ende-Lauf SpecLab → ACTOR → Prüfstand → openwiki.

## Stand

| Aufgabe | Status |
|---|---|
| T1 Demo-Daten / Demo-Repo | in Arbeit |
| T2 Compose mit getrennten DBs | angelegt (`compose.yml`) |
| T3 SpecLab KI-Schalter | offen |
| T4–T8 `run.py` Schritte | Scaffold: Health + Protokoll + `--pause` |
| T9 Trace-Check | offen |
| T10 CI | offen |
| T11 Vorführung | offen |

## Schnellstart

```powershell
Copy-Item .env.example .env
docker compose --env-file .env up -d --build --wait
python run.py --check-only
# Zwischenstufe ohne SpecLab-API:
python run.py --import-demo
```

Mit Observability-Profil:

```powershell
$env:OTEL_EXPORTER_OTLP_ENDPOINT = "http://otel-collector:4318"
docker compose --profile obs --env-file .env up -d --build --wait
```

Ports: SpecLab `8081`, ACTOR `8082`, openwiki `8083`, Tempo (obs) `3200`.

## Hinweise

- Build-Kontexte zeigen auf `../../SpecLab/backend`, `../../ACTOR/backend`, `../../openwiki`.
- SpecLab/ACTOR-Images nutzen `docker/Dockerfile.*` und installieren `sdlc-contracts` aus dem lokalen Java-Modul (nicht Maven Central).
- openwiki braucht GitLab-Variablen beim Start; die Defaults in `.env.example` sind Platzhalter ohne Live-GitLab.
- Der volle fachliche Lauf (Spec anlegen, Import, Review, Wiki) kommt mit T4–T7.
