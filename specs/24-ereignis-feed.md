# WS-24: Ereignis-Feed in company-mcp

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 2 · Abhängigkeiten: WS-06 (Ereignisspeicher), WS-04/Portcullis (App-Rollen) · Führend: company-mcp · Grundlage: `docs/sdlc-kette.md` Abschnitt 6.1

## Problem

company-mcp speichert alle `sdlc-event/v1`-Ereignisse, gibt sie aber nicht weiter. Die Phasenprojekte (ADR-005) brauchen Ereignisse anderer Projekte als Beobachtung: Sentinel braucht `release.deployed` für Deploy-Markierungen, Phoenix braucht Deploys und Alarme für die Zeitleiste, Lodestar braucht `incident.closed`, Tidemark braucht alle Ereignisse, Aegis braucht `release.deployed` für die Überwachung. Ohne gemeinsame Lesestelle entstehen Punkt-zu-Punkt-Verbindungen zwischen allen Projekten oder zweite Ereignisspeicher. Beides widerspricht ADR-005 und Grundsatz 2 der Kette.

## Ziel

Ein paginierter, mandantengebundener Lesezugriff auf den Ereignisspeicher, über den jedes berechtigte Projekt Ereignisse nach Typ ab einem Cursor abholt, ohne Ereignisse zu verlieren oder doppelt zu verarbeiten.

## Anforderungen

- **A-1 Endpunkt.** `GET /api/v1/events?types=<liste>&after=<cursor>&limit=<1..500>` liefert Ereignisse in Speicherreihenfolge mit `next_cursor`. Der Cursor ist eine streng monoton steigende Speichersequenz (nicht `occurred_at`), damit spät eintreffende Ereignisse nicht übersprungen werden.
- **A-2 Berechtigung.** App-Rolle `events.read` (Portcullis). Der Mandant kommt aus dem Token. Ein Konsument sieht nur Ereignisse seines Mandanten.
- **A-3 Filter.** Zusätzlich optional `service`, `environment`, `spec_ref`. Ohne `types` werden alle Typen geliefert (nur für Tidemark und Auditor vorgesehen; Rolle `events.read.all`).
- **A-4 Vollständigkeit.** Kein Ereignis, das vor einer Antwort gespeichert und bestätigt wurde, fehlt in späteren Seiten (Sequenz wird in derselben Transaktion vergeben wie das Speichern; Lücken durch abgebrochene Transaktionen sind erlaubt und werden übersprungen).
- **A-5 Aufbewahrung.** Ereignisse bleiben mindestens so lange lesbar wie der Nachweis sie braucht (Standard unbefristet). Ein Konsument kann ab `after=0` vollständig neu aufbauen (Tidemark `rebuild`).
- **A-6 Last.** p95 unter 300 ms für `limit=500` bei 1 Mio. Ereignissen; Index auf `(tenant_id, seq)` und `(tenant_id, event_type, seq)`.
- **A-7 Konsumentenleitfaden.** `sdlc-contracts/docs/feed-konsument.md`: Cursor dauerhaft speichern, Idempotenz über `event_id`, Abrufintervall 30–60 s, exponentielles Backoff bei Fehlern. Getestete Beispielclients: `sdlc-contracts/examples/feed-clients/java` und `sdlc-contracts/examples/feed-clients/python`.
- **A-8 Beobachtbarkeit.** Persistente Metrik je aktivem Konsumenten-Token: Unix-Zeit des letzten erfolgreichen Abrufs und Rückstand (höchste Mandanten-Sequenz − zuletzt zurückgegebener Cursor). Sentinel-Alarm, wenn ein Konsument länger als 15 Minuten nicht abruft; widerrufene Tokens werden aus den aktiven Metriken entfernt.

## Akzeptanzkriterien

### AK-1
- **Gegeben** 1.200 gespeicherte Ereignisse, davon 300 vom Typ `release.deployed`
- **Wenn** ein Konsument mit `types=release.deployed&limit=100` ab `after=0` blättert
- **Dann** erhält er genau 300 Ereignisse in drei Seiten ohne Doppelte (100 je Seite)
- **Kritisch** ja

### AK-2
- **Gegeben** ein Token ohne `events.read`
- **Wenn** der Feed abgerufen wird
- **Dann** antwortet company-mcp mit 403

### AK-3
- **Gegeben** zwei gleichzeitige Schreibtransaktionen, die in umgekehrter Reihenfolge bestätigt werden
- **Wenn** ein Konsument zwischen den Bestätigungen und danach abruft
- **Dann** erhält er beide Ereignisse, keines geht verloren

### AK-4
- **Gegeben** Ereignisse zweier Mandanten
- **Wenn** ein Konsument von Mandant A abruft
- **Dann** sieht er keine Ereignisse von Mandant B

## Nicht-Ziele

- Kein Message-Broker, keine Push-Zustellung, keine Abonnement-Verwaltung. Ein Broker kommt erst, wenn Abruflatenz unter 60 s nicht reicht.
- Keine Übergaben mit Annahmepflicht über den Feed (die laufen direkt mit Receipt).

## Risiken

- **Lastspitzen durch viele Konsumenten:** Abrufintervall und `limit` begrenzen; Rate-Limit je App-ID.
- **Sequenz-Lücken missverstanden:** Leitfaden erklärt, dass Lücken normal sind (A-4).
