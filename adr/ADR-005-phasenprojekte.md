# ADR-005: Eigene Projekte für die fehlenden SDLC-Phasen

Status: Vorgeschlagen · 12.12.2026 · Spec: [`docs/sdlc-kette.md`](../docs/sdlc-kette.md) · Betrifft WS-04, WS-07, WS-10, WS-12, WS-20, WS-21, WS-22, WS-23

## Kontext

Abschnitt 4 der Projektübersicht zeigt, dass Architektur und Design, Testausführung, Sicherheit im Build, Build und CI, Auslieferung, Betrieb, Incident, Wirkungsmessung und Identität keinen führenden Projekteigentümer haben. Die Workstreams WS-20 bis WS-23 haben dafür Dateien in `sdlc-plattform` angelegt (Workflows, Observability, Umgebungen), die nie in einem echten Lauf belegt wurden. `sdlc-plattform` ist damit Planungsarchiv, Workflow-Bibliothek, Observability-Stack und Betriebshandbuch zugleich. Seit der Entfernung von Pontix (ADR-002, 12.12.2026) fehlt außerdem jede Stelle für Ideen, Rückmeldungen und Priorisierung.

## Entscheidung

Jede fehlende Phase bekommt ein eigenes Projekt mit genau einer Aufgabe, einem Besitzer und einem eigenen Repo:

| Projekt | Phase | Form |
|---|---|---|
| Radar | Idee, Bedarf, Priorisierung | Web-Anwendung (Spring Boot 4.1, React 19) |
| Bauplan | Architektur und Design | Konventionen als Code, CLI, Register-Portal |
| Werkbank | Build und CI | Wiederverwendbare Workflows, lokale Pipeline-CLI |
| Testfeld | Testausführung, Testdaten | Workflows, CLI, Ergebnisdienst |
| Schild | Sicherheit und Lieferkette | Workflows, Richtlinien als Code, Befund-Dienst, Dependency-Track |
| Rampe | Auslieferung und Umgebungen | Umgebungen als Code (GitOps), Deploy-Workflows, CLI |
| Leitstand | Betrieb, Alarmierung, Bereitschaft | Observability als Code, Bereitschafts-Router |
| Einsatz | Incident und Lernen | Web-Anwendung (Spring Boot 4.1, React 19) |
| Pegel | Wirkung messen | Auswertungsdienst, Grafana |
| Pforte | Identität und Zugang (Querschnitt) | Bibliotheken, Infrastruktur als Code, Mock-IdP |

`sdlc-plattform` gibt die betreffenden Dateien ab und bleibt Klammer (übergreifende Specs, Golden Path, Katalog, Portfolio-ADRs, Übersichtsseite).

## Begründung

- Klare Besitzerschaft: Ein Alarm, eine Ausnahme oder ein Deploy hat einen eindeutigen Ort und einen eindeutigen Besitzer im Katalog.
- Die Projekte sind überwiegend dünn (Konfiguration als Code und Klebstoff zur Kette). Eigene Oberflächen gibt es nur für Radar und Einsatz, weil dort Nicht-Entwickler entscheiden.
- Gepflegte Open-Source-Werkzeuge werden eingebunden statt nachgebaut (Abschnitt „Integrieren vor Bauen“ in `docs/sdlc-kette.md`).

## Folgen

- WS-20 → Bauplan, WS-21 → Testfeld, WS-22 → Rampe, WS-23 → Leitstand, WS-10 → Einsatz, WS-07 → Pegel, WS-04 → Pforte, WS-12 wird auf Werkbank (CI, Release-Bau) und Schild (Scans) aufgeteilt. Die Specs in `sdlc-plattform/specs/` bleiben als Herkunft bestehen und verweisen auf das Projekt.
- WS-20 sah „kein eigenes Architektur-Werkzeug“ vor. Diese Grenze bleibt: Bauplan ist kein Modellierungseditor, sondern Konvention, Prüfung und Register.
- Abschnitt 7.3 der Übersicht („keine portfolioweite Priorisierung“) wird für Radar revidiert, weil mit Pontix der einzige Eingang für Rückmeldungen entfallen ist. Radar bleibt bewusst klein und ist keine Roadmap-Software.
- Neue Ereignistypen und der Vertrag `sdlc-design/v1` kommen zuerst in `sdlc-contracts`.
- Mehr Repos bedeuten mehr Pflegeaufwand. Gegenmaßnahme: gemeinsame Werkbank-Workflows, gleiche Struktur (README, `specs/01`–`04`), und Einführung in der Reihenfolge aus `docs/sdlc-kette.md` Abschnitt 8. Kein Projekt startet die Umsetzung, bevor seine Specs freigegeben sind.

## Nachtrag 12.12.2026: Voraussetzungen aus der Code-Prüfung

Die Prüfung der Bestandsrepos gegen das Kettendokument hat zwei Voraussetzungen ergeben, ohne die die Phasenprojekte nicht verlässlich arbeiten:

- **WS-24 Ereignis-Feed** in company-mcp: Beobachtungen werden gelesen statt Punkt-zu-Punkt verteilt.
- **WS-25 Teil A:** Outbox in allen Ereignis-Sendern (heute keine), richtige freigebende Person in `spec.approved` (heute die Autorin), Senderprüfung gegen die Payload-Schemas und `sdlc-contracts` 2.2.0.

Außerdem bauen Einsatz und Pegel auf vorhandenem company-mcp-Code auf (WS-10-Empfänger `POST /api/v1/incidents/closed`, `GET /api/v1/metrics/dora`) und Bauplan auf dem `## Design`-Abschnitt aus `sdlc-contracts` 2.1.0, statt ihn neu zu bauen.

## Alternativen

- **Alles in `sdlc-plattform` lassen:** verworfen. Dateien existieren seit dem 13.11., ein echter Lauf fehlt bis heute, und es gibt keinen Besitzer.
- **Phasen in bestehende Projekte schieben** (z. B. Incident und Kennzahlen in company-mcp): verworfen. company-mcp trägt schon Skills, Gateway, Ereignisspeicher und Nachweis; ein weiterer Bereich würde die Grenze „Ereignisse speichern, nicht auswerten“ verwischen.
- **Weniger, größere Projekte** (z. B. „Delivery“ = Werkbank + Rampe, „Betrieb“ = Leitstand + Einsatz): als Rückfalloption festgehalten. Wenn sich zeigt, dass zwei Projekte immer gemeinsam geändert werden, werden sie zusammengelegt (Prüfung nach M2).
