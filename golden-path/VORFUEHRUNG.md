# Golden Path – Vorführung (ca. 5 Minuten)

Kurzablauf SpecLab → ACTOR → Prüfstand → Merge → Release mit Empfangsbestätigungen.

## Vorbereitung (einmal)

```powershell
cd C:\Develop\SDLC\sdlc-plattform\golden-path
Copy-Item .env.example .env -ErrorAction SilentlyContinue
docker compose --env-file .env up -d --build --wait
python run.py --check-only
```

Optional mit Tempo (Trace-Nachweis):

```powershell
$env:OTEL_EXPORTER_OTLP_ENDPOINT = "http://otel-collector:4318/v1/traces"
$env:SDLC_OTEL_ENABLED = "true"
docker compose --profile obs --env-file .env up -d --wait
```

Ports: SpecLab `8081`, ACTOR `8082`, company-brain `8083`, Tempo `3200`.

## Vorführlauf mit Pause

Nach jedem Schritt URL zeigen und Enter drücken:

```powershell
python run.py --import-demo --steps-3-5 --steps-6-7 --steps-8 --pause
```

Was der Zuschauer sieht:

1. **Health** – drei Dienste erreichbar (SpecLab, ACTOR, company-brain)  
2. **Import** – factory-spec nach ACTOR, Receipt `ACCEPTED`, eindeutige `ref` (`…-gp-<stamp>`)  
3. **Review** – Diff/Scan ohne Befunde, Handoff `delivered`, Review-Feedback `accepted`
4. **Merge + Wiki** – Feature im Demo-Repo nach `main` gemergt und Wiki-Seite mit `spec_ref` in company-brain (`POST/GET /api/local/pages`, Ereignis `wiki.updated`) aktualisiert  
5. **Release** – simuliertes `release.deployed`, Protokoll gegen Schema ok  

Der company-brain-Review meldet bis zur Einrichtung eines Wissenskatalogs `SETUP_REQUIRED`;
der Demo-Lauf setzt die übrigen unabhängigen Schritte fort.

Protokoll: `out/latest-lauf.json`.

## Trace (optional, +1 Minute)

```powershell
python run.py --check-trace
```

In Tempo (`http://localhost:3200`) den `trace_id` aus der Konsolenausgabe suchen: Spans von `speclab`, `actor`, `open-brain` (`company-brain`) und, falls instrumentiert, `pruefstand`.

## Abbruch zeigen (AK-3)

```powershell
docker compose stop actor
python run.py --import-demo
# erwartet Exit ≠ 0 und Meldung „Schritt 2 (ACTOR): nicht erreichbar“
docker compose start actor
```
