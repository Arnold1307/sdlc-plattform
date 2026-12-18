# WS-23: Betrieb – Service-Ziele, Alarmierung und Bereitschaft

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

> **Überführt (12.12.2026, ADR-005):** Diese Spec ist in das Projekt Sentinel aufgegangen; dort liegen README und Specs (`../../Sentinel/specs/`). Diese Fassung bleibt als Herkunft erhalten. Kette: `docs/sdlc-kette.md`.

Status: Entwurf · Phase 3 · Abhängigkeiten: WS-02 (Observability), WS-10 (Rückkanal), WS-22 (Auslieferung)

## Problem

WS-02 liefert Traces, Metriken und Logs in einen lokalen Stack (Collector, Tempo, Prometheus, Loki, Grafana). WS-10 beschreibt, was nach einem abgeschlossenen Incident passiert. Dazwischen fehlt, wie ein Incident überhaupt erkannt wird: Es gibt keine Service-Ziele, keine Alarmregeln, keine Weiterleitung an Bereitschaft und kein Dashboard pro Dienst. Für den Pfad „Störung → Nachbetrachtung → Regel/Lerneinheit/Spec-Hinweis“ fehlt damit der Anfang.

## Ziel

Jeder Dienst im Golden Path hat messbare Service-Ziele, Alarmregeln mit Zuständigkeit und ein Standard-Dashboard. Ein ausgelöster Alarm führt zu einem Incident, der den Rückkanal aus WS-10 speist.

## Anforderungen

- **A-1 Service-Ziele.** Pro Dienst zwei Ziele mit Messfenster 28 Tage: Verfügbarkeit (Anteil erfolgreicher Anfragen, Startwert 99,5 %) und Latenz (p95 unter einem dienstspezifischen Wert). Ziele stehen als Datei `slo.yaml` im Repo des Dienstes.
- **A-2 Standardmetriken.** Alle Java-Dienste liefern die RED-Metriken (Rate, Fehler, Dauer) nach dem Muster aus `sdlc-contracts/docs/observability-java.md`; Python- und Node-Dienste nach demselben Namensschema.
- **A-3 Alarmregeln.** Aus `slo.yaml` werden Prometheus-Regeln für Burn-Rate-Alarme (schnell und langsam) erzeugt. Zusätzlich je Dienst: nicht erreichbar, Fehlerquote über Schwelle, Gateway-Budget über 80 % (Ereignis aus WS-03).
- **A-4 Weiterleitung.** Alertmanager leitet nach Dienst und Schwere an die zuständige Bereitschaft. Bis ein Bereitschaftswerkzeug entschieden ist (WS-10 T1), geht die Meldung an einen Webhook in company-mcp, der einen offenen Incident anlegt.
- **A-5 Dashboard.** Ein Grafana-Standard-Dashboard pro Dienst (RED, Service-Ziel, Fehlerbudget, letzte Deploys aus `release.deployed`), versioniert unter `sdlc-plattform/observability/dashboards/`.
- **A-6 Bereitschaft und Runbook.** Pro Dienst eine Seite `RUNBOOK.md`: Besitzer, Bereitschaftsrotation, häufige Alarme mit Erstmaßnahmen, Link zum Dashboard. Ergänzt das Runbook aus WS-10 A-7.
- **A-7 Synthetische Prüfung.** Ein Prober ruft die Health- und einen fachlichen Endpunkt pro Dienst minütlich auf und meldet Ausfälle auch dann, wenn keine Nutzerlast anliegt.

## Akzeptanzkriterien

### AK-1
- **Gegeben** ein Dienst mit `slo.yaml`
- **Wenn** die Regeln erzeugt werden
- **Dann** enthält Prometheus je einen schnellen und einen langsamen Burn-Rate-Alarm für jedes Ziel

### AK-2
- **Gegeben** der lokale Stack aus Golden Path und Observability
- **Wenn** ein Dienst gestoppt wird
- **Dann** feuert innerhalb von zwei Minuten der Alarm „nicht erreichbar“, und in company-mcp entsteht ein offener Incident
- **Kritisch** ja

### AK-3
- **Gegeben** ein Deploy nach `staging`
- **Wenn** das Dashboard des Dienstes geöffnet wird
- **Dann** zeigt es den Deploy als Markierung auf der Zeitachse

## Nicht-Ziele

- Keine Auswahl eines kommerziellen Bereitschaftswerkzeugs in diesem Workstream (Entscheidung in WS-10 T1).
- Keine Business-KPIs; dafür ist WS-07 zuständig.

## Risiken

- **Alarmflut:** Nur Burn-Rate-Alarme und Erreichbarkeit lösen eine Benachrichtigung aus; alles andere ist Dashboard.
- **Lokal ≠ Betrieb:** Der lokale Stack belegt die Regeln, nicht die produktive Bereitschaft.
