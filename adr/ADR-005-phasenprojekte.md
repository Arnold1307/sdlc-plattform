# ADR-005: Eigene Projekte für die fehlenden SDLC-Phasen

Status: In schlanker Form umgesetzt · 22.12.2026 (vorher: zurückgestellt, 13.12.2026) · Spec: [`docs/sdlc-kette.md`](../docs/sdlc-kette.md) · Betrifft WS-04, WS-07, WS-10, WS-12, WS-20, WS-21, WS-22, WS-23

## Nachtrag 22.12.2026: schlanke Werkzeuge statt Diensten

Der Betreiber hat am 22.12.2026 beauftragt, dass jedes Projekt Code und einen eigenen Nutzen hat. Das löst die Zurückstellung vom 13.12. ab. Deren Begründung gilt als Regel weiter:

- **Nichts nachbauen.** Prometheus, Trivy, Gitleaks, Docker Compose und Git bleiben, was sie sind. Gebaut ist nur die dünne Schicht dazwischen.
- **Kein Server.** Neun Projekte (alle außer Lodestar) sind Kommandozeilen-Werkzeuge mit Dateien im Repo. Webanwendungen, Datenbanken und Dienste aus den Specs sind nicht gebaut, auch nicht für Phoenix, Crucible und Aegis.
- **Am eigenen Repo nützlich.** Jedes Werkzeug muss ohne die übrigen Projekte etwas zeigen.

Weiterhin gilt: Für keines der neun ist ein Nutzer außerhalb dieses Workspace belegt. Ausbau deshalb nur einzeln und mit belegtem Bedarf. Der Betreiber hat am 26.12.2026 den 31.03.2027 als Prüftermin für Werkzeuge ohne externen Nutzer bestätigt. Das ist ein Entscheidungstermin, keine automatische Archivierung; die tatsächliche Archivierung braucht dann eine eigene Prüfung und Umsetzung. Stand je Projekt: [Verbesserungsplan 2026-12](../VERBESSERUNGSPLAN-2026-12.md).

## Nachtrag 13.12.2026: zurückgestellt

Die zehn Phasenprojekte werden nicht gebaut. Für CI, Security, SLOs und Incidents gibt es fertige Werkzeuge, und für keinen der zehn Bausteine ist ein Nutzer belegt. Gebaut wird stattdessen ein einzelnes Werkzeug für den Release-Nachweis (lokales Repo `ReleaseProof`), das vorhandene Werkzeuge ausliest. Die Specs bleiben als Ideensammlung liegen. Wiederaufnahme nur einzeln und mit einem belegten Bedarf.

## Kontext

Abschnitt 4 der Projektübersicht zeigt, dass Architektur und Design, Testausführung, Sicherheit im Build, Build und CI, Auslieferung, Betrieb, Incident, Wirkungsmessung und Identität keinen führenden Projekteigentümer haben. Die Workstreams WS-20 bis WS-23 haben dafür Dateien in `sdlc-plattform` angelegt (Workflows, Observability, Umgebungen), die nie in einem echten Lauf belegt wurden. `sdlc-plattform` ist damit Planungsarchiv, Workflow-Bibliothek, Observability-Stack und Betriebshandbuch zugleich. Seit der Entfernung von Pontix (ADR-002, 12.12.2026) fehlt außerdem jede Stelle für Ideen, Rückmeldungen und Priorisierung.

## Entscheidung

Jede fehlende Phase bekommt ein eigenes Projekt mit genau einer Aufgabe, einem Besitzer und einem eigenen Repo:

| Projekt | Phase | Form |
|---|---|---|
| Lodestar | Idee, Bedarf, Priorisierung | Web-Anwendung (Spring Boot 4.1, React 19) |
| Keystone | Architektur und Design | Konventionen als Code, CLI, Register-Portal |
| Foundry | Build und CI | Wiederverwendbare Workflows, lokale Pipeline-CLI |
| Crucible | Testausführung, Testdaten | Workflows, CLI, Ergebnisdienst |
| Aegis | Sicherheit und Lieferkette | Workflows, Richtlinien als Code, Befund-Dienst, Dependency-Track |
| Slipway | Auslieferung und Umgebungen | Umgebungen als Code (GitOps), Deploy-Workflows, CLI |
| Sentinel | Betrieb, Alarmierung, Bereitschaft | Observability als Code, Bereitschafts-Router |
| Phoenix | Incident und Lernen | Web-Anwendung (Spring Boot 4.1, React 19) |
| Tidemark | Wirkung messen | Auswertungsdienst, Grafana |
| Portcullis | Identität und Zugang (Querschnitt) | Bibliotheken, Infrastruktur als Code, Mock-IdP |

`sdlc-plattform` gibt die betreffenden Dateien ab und bleibt Klammer (übergreifende Specs, Golden Path, Katalog, Portfolio-ADRs, Übersichtsseite).

## Begründung

**Namen (12.12.2026).** Die Projekte tragen englische Bildnamen statt deutscher Arbeitstitel. Jeder Name beschreibt die Rolle als Bild und ist in der Kette eindeutig:

| Name | Früher | Bedeutung |
|---|---|---|
| **Lodestar** | Radar | Leitstern der Seefahrer: zeigt, was als Nächstes gebaut wird. |
| **Keystone** | Bauplan | Schlussstein im Bogen: hält Architektur und Design zusammen. |
| **Foundry** | Werkbank | Gießerei: aus Quellcode werden belegte, signierte Artefakte gegossen. |
| **Crucible** | Testfeld | Schmelztiegel und Feuerprobe: hier muss jedes Artefakt bestehen. |
| **Aegis** | Schild | Schild der Athene: schützt Code und Lieferkette. |
| **Slipway** | Rampe | Helling: von hier läuft das Schiff vom Stapel, kontrolliert und umkehrbar. |
| **Sentinel** | Leitstand | Wache: beobachtet SLOs und schlägt Alarm. |
| **Phoenix** | Einsatz | Phönix: aus jedem Vorfall entsteht etwas Stärkeres (Lehren, Folgeideen). |
| **Tidemark** | Pegel | Flutmarke am Pegel: zeigt, wie hoch die Wirkung wirklich steht. |
| **Portcullis** | Pforte | Fallgatter der Burg: entscheidet, wer und was hereinkommt. |


- Klare Besitzerschaft: Ein Alarm, eine Ausnahme oder ein Deploy hat einen eindeutigen Ort und einen eindeutigen Besitzer im Katalog.
- Die Projekte sind überwiegend dünn (Konfiguration als Code und Klebstoff zur Kette). Eigene Oberflächen gibt es nur für Lodestar und Phoenix, weil dort Nicht-Entwickler entscheiden.
- Gepflegte Open-Source-Werkzeuge werden eingebunden statt nachgebaut (Abschnitt „Integrieren vor Bauen“ in `docs/sdlc-kette.md`).

## Folgen

- WS-20 → Keystone, WS-21 → Crucible, WS-22 → Slipway, WS-23 → Sentinel, WS-10 → Phoenix, WS-07 → Tidemark, WS-04 → Portcullis, WS-12 wird auf Foundry (CI, Release-Bau) und Aegis (Scans) aufgeteilt. Die Specs in `sdlc-plattform/specs/` bleiben als Herkunft bestehen und verweisen auf das Projekt.
- WS-20 sah „kein eigenes Architektur-Werkzeug“ vor. Diese Grenze bleibt: Keystone ist kein Modellierungseditor, sondern Konvention, Prüfung und Register.
- Abschnitt 7.3 der Übersicht („keine portfolioweite Priorisierung“) wird für Lodestar revidiert, weil mit Pontix der einzige Eingang für Rückmeldungen entfallen ist. Lodestar bleibt bewusst klein und ist keine Roadmap-Software.
- Neue Ereignistypen und der Vertrag `sdlc-design/v1` kommen zuerst in `sdlc-contracts`.
- Mehr Repos bedeuten mehr Pflegeaufwand. Gegenmaßnahme: gemeinsame Foundry-Workflows, gleiche Struktur (README, `specs/01`–`04`), und Einführung in der Reihenfolge aus `docs/sdlc-kette.md` Abschnitt 8. Kein Projekt startet die Umsetzung, bevor seine Specs freigegeben sind.

## Nachtrag 12.12.2026: Voraussetzungen aus der Code-Prüfung

Die Prüfung der Bestandsrepos gegen das Kettendokument hat zwei Voraussetzungen ergeben, ohne die die Phasenprojekte nicht verlässlich arbeiten:

- **WS-24 Ereignis-Feed** in company-mcp: Beobachtungen werden gelesen statt Punkt-zu-Punkt verteilt.
- **WS-25 Teil A:** Outbox in allen Ereignis-Sendern (heute keine), richtige freigebende Person in `spec.approved` (heute die Autorin), Senderprüfung gegen die Payload-Schemas und `sdlc-contracts` 2.2.0.

Außerdem bauen Phoenix und Tidemark auf vorhandenem company-mcp-Code auf (WS-10-Empfänger `POST /api/v1/incidents/closed`, `GET /api/v1/metrics/dora`) und Keystone auf dem `## Design`-Abschnitt aus `sdlc-contracts` 2.1.0, statt ihn neu zu bauen.

## Alternativen

- **Alles in `sdlc-plattform` lassen:** verworfen. Dateien existieren seit dem 13.11., ein echter Lauf fehlt bis heute, und es gibt keinen Besitzer.
- **Phasen in bestehende Projekte schieben** (z. B. Incident und Kennzahlen in company-mcp): verworfen. company-mcp trägt schon Skills, Gateway, Ereignisspeicher und Nachweis; ein weiterer Bereich würde die Grenze „Ereignisse speichern, nicht auswerten“ verwischen.
- **Weniger, größere Projekte** (z. B. „Delivery“ = Foundry + Slipway, „Betrieb“ = Sentinel + Phoenix): als Rückfalloption festgehalten. Wenn sich zeigt, dass zwei Projekte immer gemeinsam geändert werden, werden sie zusammengelegt (Prüfung nach M2).
