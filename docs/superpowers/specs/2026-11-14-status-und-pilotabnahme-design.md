# SDLC-Status und Pilotabnahme – Design

## Ziel und Zweck

Die SDLC-Plattform soll einen verlässlichen, aktuellen Überblick über Implementierung und Nachweise geben und den vorhandenen Integrationsfluss bis zu realen, kontrollierten Pilotproben führen. Das hilft Verantwortlichen, offene Entscheidungen und echte Blocker von bereits lokal geprüften Funktionen zu unterscheiden.

## Ausgangslage

- Der Workspace enthält Specs, Aufgaben, Integrationsplan, Übersichten sowie ausführbare Golden-Path- und Observability-Artefakte.
- Der aktuelle Plan beschreibt Implementierung und Abnahme unterschiedlich: Aufgabenüberschriften melden Task 1–3 als erledigt oder umgesetzt, während zugehörige Checklisten offen sind.
- ACTOR-Handoff und Alertmanager-Webhook sind vorbereitet, aber echte authentifizierte Zustellung/Receipts sind nicht nachgewiesen.
- Das vorhandene Staging soll als Ziel für eine Probe dienen. `deploy/environments/staging.yaml` beschreibt derzeit den lokalen Golden-Path-Compose-Stack unter `http://localhost:8081`; der wiederverwendbare GitHub-Workflow bricht ohne `deploy-command` absichtlich ab. Ein konkreter, autorisierter Deploy-/Rollback-Aufruf ist daher noch nicht festgelegt.
- Prüfstand-Durchsatz- und Gateway-Budget-Metriken sind als Verträge dokumentiert; Exporter und Laufzeit-Scrape fehlen.

## Ansätze

1. **Nur Dokumentation bereinigen.** Schnell und risikoarm, lässt aber die zentrale Frage offen, ob die Integrationskette zur Laufzeit funktioniert.
2. **Direkt Betriebsproben ausführen.** Liefert schnell Betriebsevidenz, doch die widersprüchlichen Statusangaben und fehlende Secret-/Zielkonfiguration erschweren die Abnahme.
3. **Gestuft vorgehen (gewählt).** Zuerst Status und Nachweisquellen konsolidieren; danach die Handoff-, Alarmierungs- und Staging-Proben anhand einer eindeutigen Abnahmecheckliste ausführen. Das reduziert Fehlinterpretationen und verhindert, dass ein lokaler Test als Betriebsfreigabe gilt.

## Ziele

- Statusaussagen zwischen Integrationsplan, README, Projektstatus, Verbesserungplan und betroffenen Task-Dateien angleichen.
- Für jeden relevanten Status die Quelle und Nachweisstufe kenntlich machen: geplant, implementiert, lokal geprüft, CI, E2E oder Zielumgebung.
- Die bestehenden ACTOR- und Alertmanager-Integrationen in einer kontrollierten Umgebung mit echten Receipts bzw. Events prüfen.
- Eine Deploy- und Rollback-Probe nur im bestehenden Staging ausführen und deren tatsächliches Ergebnis dokumentieren.
- Fehlende Runtime-Secrets oder Zielbefehle explizit als Blocker halten; keinen Erfolg aus Simulation, Konfigurationssyntax oder Healthcheck allein ableiten.

## Nicht-Ziele

- Kein neues Produkt-Repository und keine Ablösung der vorhandenen Event-, Receipt- oder Outbox-Verträge.
- Keine Änderung an Produktionsumgebungen, produktiven Daten oder produktiven Secrets.
- Kein Prometheus-Exporter für Prüfstand oder Gateway-Budget in diesem ersten Verbesserungsdurchlauf; die Metrikverträge bleiben bis zur fachlichen und RLS-sicheren Umsetzung als nicht exportiert gekennzeichnet.
- Keine pauschale Freigabe der Rollen-/Status-Specs; organisationsweite Freigaben bleiben bei den zuständigen Verantwortlichen.

## Technische Leitplanken

- Bestehende Dateien und Produktgrenzen in `sdlc-plattform`, SpecLab, ACTOR und company-mcp weiterverwenden.
- Die bereits gewählte Testbasis PostgreSQL plus lokaler HTTP-Empfänger bleibt die reproduzierbare Integrationsprobe für die Outbox.
- Für die Betriebsproben wird das bestehende lokale Compose-Staging verwendet. Ein Deploy-/Rollback-Kommando darf nur nach Prüfung von Ziel, Reichweite, persistenter Daten und Rückfallweg ausgeführt werden; diese Kommandos sind derzeit nicht in der Konfiguration hinterlegt.
- Tokens bleiben außerhalb des Repositories in den Runtime-Secrets der jeweiligen Zielumgebung (GitHub Environment bzw. lokale Secret-Dateien/Secret-Store). Der zuständige Betreiber stellt sie bereit. Fehlende Secrets stoppen die authentifizierte Probe, nicht die Dokumentations- oder Konfigurationsvorbereitung.
- Wiederholte Zustellung muss anhand der originalen Event-ID idempotent sein; `accepted`, `duplicate`, `rejected`, Timeout und Retry sind getrennte Ergebnisse.
- Jede Abnahme referenziert Commit, Umgebung, Prüfbefehl und Belegartefakt. Kein Lauf wird als bestanden markiert, wenn die Laufzeitprobe nicht tatsächlich stattgefunden hat.

## Vorgesehene Arbeitseinheiten

### Phase 1 – Status und Nachweis konsolidieren

- Integrationsplan und Aufgabenstatus anhand aktueller Commits, Task-Dateien und vorhandener Logs abstimmen.
- Status von Implementierung und Abnahme trennen; erledigte Teilaufgaben nur dann abhaken, wenn ihr definierter Nachweis vorhanden ist.
- README, `PROJEKTSTATUS.md`, `PROJEKTUEBERSICHT.md`, `VERBESSERUNGSPLAN.md` und WS-06/19/21/22/23-Aufgaben synchronisieren.
- Doppelte oder überholte Einträge als historische Befunde markieren und fehlerhafte Steuerzeichen in Statuszeilen entfernen.

### Phase 2 – Pilotproben

- SpecLab → ACTOR Handoff mit bestehender Ziel-/Teamkonfiguration ausführen, wenn ein Runtime-Service-Token verfügbar ist; Receipt für Annahme, Duplikat und Ablehnung dokumentieren.
- Alertmanager-Secret-Mount in der lokalen Umgebung prüfen und firing/resolved authentifiziert an company-mcp zustellen; Incident-ID, Zeitstempel und Wiederherstellung belegen.
- Vorhandenes Staging anhand `deploy/environments/staging.yaml` und Deploy-Workflow verifizieren; bei eindeutigem Ziel und verfügbarem Rollback-Weg Deploy, Healthcheck und Rollback tatsächlich ausführen.
- Falls ein Secret, ein externer Zugang oder ein sicherer Rollback-Weg fehlt, die Vorbereitung abschließen, den fehlenden Wert exakt benennen und die Probe nicht als erfolgreich markieren.

## Abnahmekriterien

1. Es gibt eine führende aktuelle Statusübersicht, deren Angaben mit den einzelnen Tasks und dem Integrationsplan übereinstimmen.
2. Jeder als erledigt markierte Abnahmeschritt verweist auf einen konkreten Beleg mit Prüfebene und Datum.
3. ACTOR-Handoff-Ergebnisse unterscheiden Erfolg, Duplikat, Ablehnung und Transportfehler; die gleiche Event-ID erzeugt keine doppelte fachliche Aktion.
4. Alertmanager firing und resolved erreichen company-mcp authentifiziert und mit konsistentem Ereignis-/Incident-Bezug.
5. Eine Staging-Abnahme weist Ziel, Commit/Digest, Health-Ergebnis und gegebenenfalls Rollback-Ergebnis nach; ohne diese Belege bleibt sie offen.
6. Nicht verfügbare Runtime-Secrets oder Zielkonfigurationen werden als konkrete Blocker dokumentiert; es werden keine Geheimnisse committet.

## Offene Zuständigkeit

Vor einer echten ACTOR- oder Alertmanager-Zustellung muss der Betreiber den Runtime-Secret-Speicher und die Bereitstellung der benötigten Tokens sowie Tenant-ID bestätigen. Vor dem Staging-Deploy muss der vorhandene Befehl samt Ziel und Rückfallweg eindeutig bestätigt sein; die aktuellen Dateien enthalten keinen Deploy-/Rollback-Aufruf. Der Implementierer darf keine realen Zugangsdaten erfinden oder in Git ablegen.
