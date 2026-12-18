# WS-02: Trace-ID und Observability

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 1 · Abhängigkeiten: WS-01 (Ereignis-Umschlag mit `trace_id`)

## Problem

Nur Pontix hat Micrometer/Prometheus (`jira-agent-sidecar/pom.xml`). Kein Dienst führt eine gemeinsame Kennung über Systemgrenzen. Ein Durchlauf SpecLab → ACTOR → Prüfstand → company-brain lässt sich weder verfolgen noch messen – genau das soll der Golden Path (WS-05) aber belegen.

## Ziel

Jeder Aufruf und jedes Ereignis in der Kette trägt einen W3C-Trace-Kontext und die Spec-Referenz. Ein gemeinsamer Observability-Stack zeigt den kompletten Durchlauf einer Spec als einen Trace.

## Anforderungen

- **A-1** Alle Java-Dienste (SpecLab, ACTOR, KANON, company-mcp, company-skill-path, contextchat, ai-learning, company-brain) nutzen Micrometer Tracing mit OpenTelemetry-Bridge und OTLP-Export. Abtastrate konfigurierbar (`SDLC_TRACE_SAMPLING`, Standard `1.0` in Dev, `0.1` in Prod).
- **A-2** Node-Dienste nutzen `@opentelemetry/sdk-node` mit Auto-Instrumentation für HTTP. (Seit der Stilllegung des Alt-Wikis gibt es im Golden Path keinen Node-Dienst mehr; company-brain fällt unter A-1.)
- **A-3** Pipeline (Python-CLI) erzeugt pro Lauf einen Span und übernimmt einen eingehenden Kontext aus der Umgebungsvariable `TRACEPARENT` (für CI-Aufrufe) oder erzeugt einen neuen.
- **A-4** Ausgehende HTTP-Aufrufe zwischen den Diensten senden `traceparent`. Ereignisse (`sdlc-event/v1`) tragen `trace_id`; Empfänger setzen den Kontext daraus fort.
- **A-5** Die Spec-Referenz läuft als W3C-Baggage `sdlc.spec_ref=<ref>@<version>` mit und wird als Span-Attribut `sdlc.spec_ref` gesetzt. Damit lassen sich alle Traces einer Spec filtern.
- **A-6** Logs enthalten `trace_id` und `span_id` (Logback-Pattern bzw. strukturiertes JSON-Log).
- **A-7** Metriken über `/actuator/prometheus` (Java) bzw. `/metrics` (Node) in allen Diensten; mindestens HTTP-Latenz, Fehlerquote, JVM.
- **A-8** Gemeinsamer Stack als Compose-Datei `sdlc-plattform/observability/compose.yml`: OpenTelemetry Collector, Grafana Tempo (Traces), Prometheus (Metriken), Loki (Logs), Grafana mit vorkonfigurierten Datenquellen.
- **A-9** Datenschutz: Keine Prompt-Inhalte, Spec-Texte oder personenbezogenen Daten in Span-Attributen oder Baggage. Erlaubt: IDs, Versionen, Statuswerte, Zählwerte.

## Akzeptanzkriterien

### AK-1
- **Gegeben** der Observability-Stack und SpecLab, ACTOR laufen
- **Wenn** eine Spec aus SpecLab an ACTOR übergeben wird
- **Dann** zeigt Tempo einen Trace mit Spans aus beiden Diensten und dem Attribut `sdlc.spec_ref`

### AK-2
- **Gegeben** ein Pipeline-Lauf mit gesetzter Umgebungsvariable `TRACEPARENT`
- **Wenn** Prüfstand eine Übergabe an ACTOR sendet
- **Dann** gehören Pipeline-Span und ACTOR-Span zum selben Trace

### AK-3
- **Gegeben** ein beliebiger Logeintrag während eines Requests
- **Wenn** er in Loki gesucht wird
- **Dann** enthält er `trace_id`, und über sie ist der Trace in Tempo erreichbar

### AK-4
- **Gegeben** ein Span mit einem Attribut, dessen Wert länger als 256 Zeichen ist oder ein `@` enthält
- **Wenn** der Collector ihn verarbeitet
- **Dann** entfernt der Collector-Filter das Attribut (Schutz vor versehentlich geloggten Inhalten)

## Nicht-Ziele

- Kein produktiver Betrieb des Stacks (Hosting, Aufbewahrung) – das klärt WS-12.
- Keine fachlichen Dashboards – die liefert WS-07.

## Risiken

- Spring Boot 3.5 in ai-learning hat andere Tracing-Konfigurationsnamen. Gegenmaßnahme: zuerst Upgrade auf 4.1 (WS-12).
- Abtastung kann Golden-Path-Traces verwerfen. Gegenmaßnahme: Spans mit Baggage `sdlc.spec_ref` immer abtasten (Collector-Regel `tail_sampling` mit Attribut-Policy).
