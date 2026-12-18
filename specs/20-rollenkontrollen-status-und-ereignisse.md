# Gemeinsames Rollen-, Status- und Ereignismodell

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: **Vorschlag zur fachlichen Freigabe** · Stand: 13.11.2026

## Ziel

Die SDLC-Systeme sollen Arbeitsfortschritt, fachliche Entscheidungen und technische Nachweise getrennt führen. Dieser Vorschlag ordnet bestehende Rollen und Statusbegriffe ein und definiert Mindestanforderungen für systemübergreifende Übergaben. Er behauptet nicht, dass die beschriebenen Integrationen bereits umgesetzt sind.

## Rollen und Entscheidungsgrenzen

| Verantwortung | Fachliche Aufgabe | Regel |
|---|---|---|
| Portfolioverantwortung | Priorität, Finanzierung, Zurückstellung oder Abbruch | Keine technische Freigabe ableiten |
| PO | Produktwert, fachliche Kriterien und Abnahme | Gate-Entscheidung mit Begründung protokollieren |
| BA / RE | Fachregeln und prüfbare Spezifikation | Offene Annahmen und Traceability sichtbar halten |
| Reviewer | unabhängige Qualitätsprüfung | Autor darf eigene Änderung nicht allein freigeben |
| Security / Datenschutz | risikobasierte Kontrollen und Datenfreigabe | Pflicht abhängig von Datenklasse und Änderungstyp |
| DEV | Implementierung und technische Tests | Übergabe an unabhängiges Review |
| QA | unabhängiger Testnachweis | Ergebnis, Umgebung und Testumfang referenzieren |
| Release Manager | Release-Koordination | Review, Merge und Deployment bleiben getrennte Entscheidungen |
| Betrieb / SRE | Deployment, Gesundheit und Wiederherstellung | Deployment- und Rollback-Ereignisse aus realer Laufzeit liefern |
| Auditor | Nachweisprüfung | Leserechte und unveränderliche Quellen; keine Freigaberechte implizieren |

Technische Rollen in ACTOR, SpecLab und company-mcp sind auf diese Verantwortungen abzubilden, aber nicht gleichzusetzen. Agenten und Dienstkonten sind eigene Identitäten; sie erhalten keine menschlichen Freigaberechte. Fast-Track und Hotfix müssen Anlass, Umfang, Entscheider, nachzuholende Kontrollen, Frist und Eskalation protokollieren.

## Gemeinsame Statusbereiche

Arbeitsstatus, Entscheidung und Nachweis sind separate Felder. Empfohlene Übergänge:

| Bereich | Statusfolge |
|---|---|
| Portfolio | `PROPOSED → TRIAGED → PRIORITIZED → FUNDED / DEFERRED / REJECTED` |
| Anforderung | `DRAFT → CLARIFICATION → READY_FOR_SPEC → ACCEPTED / REJECTED` |
| Spezifikation | `DRAFT → IN_REVIEW → CHANGES_REQUESTED → APPROVED → HANDED_OFF → HANDOFF_ACCEPTED` |
| Umsetzung | `READY → IN_PROGRESS → IN_REVIEW → CHANGES_REQUESTED → DONE` |
| Qualität | `NOT_TESTED → TESTING → PASSED / FAILED / BLOCKED → ACCEPTED` |
| Release | `CANDIDATE → SECURITY_REVIEW → APPROVED → DEPLOYING → DEPLOYED → VERIFIED` oder `ROLLED_BACK` |
| Betrieb | `OBSERVING → HEALTHY / DEGRADED / INCIDENT → RECOVERED` |

Diese Begriffe sind ein kanonischer Zielwortschatz. Jedes Produkt darf zusätzliche lokale Status haben, muss sie aber versioniert auf diesen Wortschatz abbilden. `APPROVED` allein bedeutet weder Handoff noch Umsetzung; `DEPLOYED` allein bedeutet keine erfolgreiche Verifikation.

## Ereignisvertrag und Mindestbelege

Jeder Übergang referenziert Objekt-ID und Version, alten und neuen Status, Entscheider- oder Dienstidentität, Rolle zum Entscheidungszeitpunkt, Zeit, Grund, Nachweisreferenzen, Policy-Version und Korrelations-ID. Übergaben verwenden `sdlc-event/v1`, `event_id` als Idempotenzkennung und W3C `trace_id`. Empfänger bestätigen dauerhafte Annahme; Ablehnung und Wiederholungsfehler bleiben nachvollziehbar.

Ein Release-Nachweis enthält mindestens Artefakt-Digest, Version, Umgebung, Deployment-Ergebnis und Zeit. Rollback referenziert das zurückgerollte Artefakt sowie Auslöser und Ergebnis. Ein Demo- oder Healthcheck-Ereignis ist kein Produktionsnachweis.

### Abbildung vorhandener Ereignisse

Die vorhandene `sdlc-event/v1`-Hülle enthält bereits `event_id`, `event_type`, `occurred_at`, `trace_id`, `source`, optional `spec_ref` und `payload`. Sie ist die Transportbasis, aber noch kein vollständiger Statusübergangsvertrag. Vorhandene Namen werden so eingeordnet:

| Vorhandenes Ereignis | Zielbedeutung | Zusätzliche Anforderung |
|---|---|---|
| `spec.approved` | fachliche Gate-Entscheidung | Entscheider, Rolle, Policy-Version und Spec-Version |
| `task.handoff` | Absender hat Übergabe ausgelöst | Empfänger bestätigt separat; Versand gilt nicht als Annahme |
| `review.completed` | technische Prüfung abgeschlossen | Ergebnis ist kein Merge- oder Releaseentscheid |
| `review.feedback` | Rückmeldung zugestellt | Empfänger-Receipt und Bezug auf Review/Task |
| `release.deployed` | Deployment wurde ausgeführt | Quelle muss Deployment-System sein; Digest und Zielumgebung erforderlich |
| `release.rolled_back` | Rollback wurde ausgeführt | Quelle, Auslöser, alte/neue Version und Ergebnis erforderlich |

**Ist-Abgleich 14.11.2026:** Der wiederverwendbare Deploy-Workflow sendet `release.deployed` nach erfolgreichem Health-Check und `release.rolled_back` nach erfolgreichem Rollback. company-mcp verarbeitet beide Ereignisse; `sdlc-contracts` enthält Payload-Schemas und Fixtures, die noch als vorläufig gekennzeichnet sind. Ohne `COMPANY_MCP_EVENTS_URL` wird Versand absichtlich übersprungen. Der Workflow bricht ohne konfigurierten `deploy-command` vor einem echten Deployment ab. Damit ist die Funktion vorhanden, aber kein Produktivlauf nachgewiesen; Payload-Abgleich und Zielumgebungskonfiguration bleiben Abnahmepunkte.

ACTOR nimmt Spec-Importe idempotent entgegen und liefert ein Receipt. SpecLab persistiert den Export atomar mit einer JDBC-Outbox; lokale Integrationstests mit PostgreSQL und HTTP-Empfänger decken Erfolg, Retry, Ablehnung und Duplicate-Receipt ab. ACTOR-URL und Zielteam sind im lokalen Golden Path konfiguriert. Ein authentifizierter Lauf gegen den echten ACTOR-Empfänger samt dessen Receipt ist noch offen, weil das Runtime-Token fehlt. Ein synchroner Netzwerkaufruf im Exportvorgang wird nicht als Ersatz für die Outbox implementiert.

Die Empfängerbestätigung soll als `handoff.accepted` oder `handoff.rejected` versioniert werden. Sie referenziert die ursprüngliche `event_id`, die Empfängerinstanz und eine Entscheidung mit Zeit und Begründung. Wiederholte Zustellung derselben `event_id` erzeugt keinen zweiten fachlichen Vorgang. Vor der Einführung ist zu prüfen, dass Event-Namenskonvention und Empfänger-Registry diese Namen zulassen.

### Minimales Status-Mapping für Pilot

| System | Lokaler Begriff | Kanonischer Bereich / Status |
|---|---|---|
| SpecLab | `DRAFT` | Spezifikation / `DRAFT` |
| SpecLab | `APPROVED` | Entscheidung / `APPROVED` |
| SpecLab | freigegeben und exportiert | Spezifikation / `HANDED_OFF` |
| ACTOR oder anderer Empfänger | Receipt `accepted` | Spezifikation / `HANDOFF_ACCEPTED` |
| Pipeline | Review-Bericht geschrieben | Nachweis / Review abgeschlossen; Arbeitsstatus bleibt unverändert |
| CI | Tests grün | Nachweis / Qualität `PASSED`; keine fachliche Abnahme |
| Deployment-System | erfolgreich ausgerollt | Release / `DEPLOYED` |
| Betrieb | Health/Smoke bestätigt | Release / `VERIFIED` nur mit benanntem Prüfumfang |
| Deployment-System | Rücknahme abgeschlossen | Release / `ROLLED_BACK` |

Nicht vorhandene oder nicht sicher belegte Zustände werden als unbekannt/offen gemeldet, nicht aus benachbarten Ereignissen abgeleitet.

## Abnahmekriterien

1. Rollen jeder Anwendung sind auf fachliche Verantwortung und konkrete Berechtigungs-Claims abgebildet.
2. Selbstfreigabe, Stellvertretung, Vier-Augen-Regel und risikobasierte Security-/Datenschutzpflichten sind explizit geregelt.
3. Status-Mapping pro System ist versioniert und unterscheidet Fortschritt, Entscheidung und Ausführungsnachweis.
4. SpecLab-Handoff wird vom Empfänger idempotent bestätigt; Fehler und Ablehnungen sind sichtbar.
5. Deployment und Rollback erzeugen echte, korrelierbare Ereignisse mit Artefakt-Digest.
6. Lokale Tests, CI, E2E, Demo und Produktionsnachweise werden getrennt ausgewiesen.

## Umsetzungsreihenfolge

1. Fachliche Freigabe der Rollen- und Kontrollregeln, besonders Ausnahmewege und Pflichtfreigaben.
2. Status-Mapping und Ereignispayload als versionierte Contracts spezifizieren.
3. SpecLab → ACTOR/Jira Handoff mit Idempotenz und Empfangsbestätigung integrieren.
4. Release-/Betriebsereignisse für Deploy und Rollback integrieren.
5. Backup/Restore-Probe, Runbooks, SLO- und Incident-Verantwortung sowie Security-Evidenz nachweisen.

## Grenzen

Die konkreten Pflichtfreigaben für Security, Datenschutz, QA und Release hängen von Risikoklasse, Datenklasse und Release-Typ ab und benötigen eine Organisationsentscheidung. Diese Spec setzt dafür keine pauschale Freigabepflicht fest.
