# Entwurf: Dienstidentitäten pro Absender

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](overview.svg)

Stand: 2026-11-13 · Status: Entwurf, kein Code · Bezug: `specs/04-einheitliche-anmeldung.md` (WS-04), `PROJEKTUEBERSICHT.md` 7.2

---

## 1. Problem

Die Endpunkte, die Dienste untereinander aufrufen, prüfen ein einziges gemeinsames Geheimnis. Es steht im Header `X-Company-Mcp-Token` und wird über `ServiceTokenGuard` verglichen. Der Vergleich ist konstantzeitig (`MessageDigest.isEqual`), das ist in Ordnung. Das Problem liegt bei der Identität:

- Alle Absender nutzen dasselbe Geheimnis. Ein Aufruf sagt nicht, welcher Dienst ihn gesendet hat. Der Audit-Eintrag kann den Absender nicht nennen.
- Das Geheimnis läuft nicht ab. Eine Rotation erfordert, alle Absender gleichzeitig umzustellen.
- Es wird pro Umgebung von Hand verteilt (WS-04, Problem).
- Ein Verlust betrifft alle Absender zugleich. Ein Widerruf für einen einzelnen Dienst ist nicht möglich.

Betroffen sind heute alle Endpunkte, die `ServiceTokenGuard` nutzen:

| Endpunkt | Absender (Beispiel) | Zweck |
|---|---|---|
| `POST /api/v1/events` | geplant: ACTOR, SpecLab, company-brain, Golden Path, Prüfstand (heute noch ohne Absender, WS-06 T4/T5) | Ereignisse für den Nachweis |
| `/llm/v1/*` (Chat, Embeddings, Messages, Modelle) | Dienste mit Modellaufrufen | Gateway mit Budget und Ledger |
| `POST /analytics/kosten` | Agenten-Laufzeit | Kosten je Lauf |
| `POST /api/v1/incidents/webhook` | Alertmanager | Alarm als Ereignis |
| Katalog-Sync | KANON | freigegebene Skills |
| Modellvergleich (`GET /models/comparisons`) | Absender laut Code nicht festgelegt | Vergleichslog (Lesezugriff) |

Zusätzlich nutzt company-skill-path einen Dienst-Benutzer mit eigener Kennung. Das ist ein zweiter, getrennter Weg (WS-04, Problem). Er wird mit A-4 entfernt.

---

## 2. Zielbild

### 2.1 Eine Identität je Absender

Jeder aufrufende Dienst ist eine eigene Entra-App-Registrierung (WS-04 A-3). Der Dienst holt per OAuth2 Client Credentials ein Token. Der Empfänger prüft die App-Rollen im Claim `roles`.

Vorschlag der Zuordnung, auf Basis von WS-04 A-3 und den Endpunkten oben:

Die Spalte „Empfänger“ folgt WS-04 A-3: Dort ist der Empfänger angegeben, der die Rolle prüft.

| Absender | App-Rolle (WS-04) | Empfänger (prüft die Rolle) | Ersetzt |
|---|---|---|---|
| SpecLab bzw. Quelle des Imports | `spec.import` | ACTOR, ai-learning, Pipeline | ACTOR-Service-Token Spec-Import |
| ACTOR | `handoff.write` | ACTOR | ACTOR-Service-Token Handoff und Review-Feedback |
| KANON | `catalog.sync` | company-mcp | KANON-Sync-Token |
| Agenten-Laufzeit | `ledger.write` | company-mcp | Token für `POST /analytics/kosten` |
| Gateway-Konsumenten | `llm.invoke` | company-mcp Gateway | (neu) |
| Prüfstand | `rule.propose` | company-skill-path | Service-Token und Dienst-Benutzer von company-skill-path |
| offen (ACTOR oder Prüfstand, WS-04 nennt keinen Absender) | `wiki.update` | company-brain | (neu) |
| Dienste mit Ereignissen | `events.write` | company-mcp Ereignisspeicher | (neu) |
| Alertmanager | **fehlt in WS-04** | company-mcp | Alarm-Webhook (offene Entscheidung O6) |

### 2.2 Der Empfänger prüft drei Dinge

1. Signatur und Ablauf des Tokens (Standard).
2. App-Rolle im Claim `roles` für den jeweiligen Endpunkt (WS-04 AK-2).
3. Die App-ID (Vorschlag, zusätzlich zur Rolle): Die Audit-Zeile nennt die App und nicht einen künstlichen Benutzer (WS-04 A-4, AK-5).

### 2.3 Ablauf

1. Der Absender holt beim Start oder bei Bedarf ein Token per Client Credentials.
2. Er sendet das Token im `Authorization`-Header.
3. Ist das Token abgelaufen, antwortet der Empfänger mit 401. Der Absender holt ein neues Token und wiederholt den Aufruf genau einmal (WS-04 AK-3).
4. Ein Aufruf ohne passende App-Rolle antwortet mit 403 (WS-04 AK-2).

Die Lebensdauer des Tokens ist offen (O4). Sie bestimmt, wie schnell ein Widerruf wirkt.

### 2.4 Speicherort der Geheimnisse

- Entra-Zugangsdaten liegen im Secret-Speicher der Zielplattform. Vorschlag: Zertifikat bevorzugen, Client-Secret nur mit Ablaufdatum (siehe O3).
- Die Zielplattform ist offen (WS-22: keine Zielplattform entschieden). Bis dahin liegen sie im Secret-Speicher der jeweiligen CI (GitHub Actions, GitLab CI).
- Keine Geheimnisse im Repo, in `.env`-Dateien oder im Klartext in Specs. Der Secret-Scan (`gitleaks`, WS-12 A-5) prüft das.
- Für Prüfstand in CI gilt WS-04 A-5: Client Credentials mit einem CI-Secret. Später Workload Identity Federation, ohne Secret.

### 2.5 Rotation

- Entra erlaubt mehrere Zugangsdaten pro App-Registrierung. Eine Rotation legt das neue Zertifikat oder Secret an, stellt den Absender um, und entfernt danach das alte.
- Während der Umstellung sind beide gültig (siehe Migrationspfad).
- Rotationsintervall je Absender: offen (O5).

### 2.6 Widerruf

- Ein Absender wird widerrufen, indem seine Zugangsdaten in Entra deaktiviert oder entfernt werden. Der Empfänger lehnt danach neue Token ab.
- Bereits ausgestellte Token gelten bis zu ihrer Ablaufzeit. Die maximale Wirkungsverzögerung ist die Lebensdauer des Tokens (O4).
- Bei Verdacht auf Missbrauch wird der Absender sofort deaktiviert. Der Vorfall geht über den Incident-Prozess (WS-10 A-7).

---

## 3. Migrationspfad

Ziel: Kein Dienst fällt aus, und das gemeinsame Geheimnis verschwindet am Ende.

| Phase | Inhalt | Ergebnis |
|---|---|---|
| **0. Inventar** | Alle Aufrufer der `ServiceTokenGuard`-Endpunkte erfassen (Absender, Endpunkt, Häufigkeit). | Liste aller Absender |
| **1. Entra-Apps** | Je Absender eine App-Registrierung mit App-Rolle anlegen. Noch keine Umstellung. | Identitäten existieren |
| **2. Empfänger lernt beide Wege** | Empfänger akzeptiert Entra-Token und das alte Token parallel. Pro Endpunkt abschaltbar (`SDLC_LEGACY_SERVICE_TOKEN_ENABLED`, WS-04 A-6). | Übergangszeit mit zwei gültigen Wegen |
| **3. Umstellung je Absender** | Absender für Absender auf Entra-Token umstellen. Jeder Absender wird einzeln geprüft (Ereignisse ankommen, Receipt, Audit zeigt die App). | Alle Absender nutzen Entra |
| **4. Abschalten** | Altes Token für alle Endpunkte deaktivieren. Standard `false` ab Version x.0. Höchstens ein Release-Zyklus parallel (WS-04 A-6). | Kein gemeinsames Geheimnis mehr |
| **5. Entfernen** | Konfiguration `company-mcp.service-token` und Code-Pfad entfernen. | Nur noch Entra |

### Übergangszeit mit zwei gültigen Tokens

Diese Phase braucht eine Code-Änderung, die noch nicht erfolgt ist. `ServiceTokenGuard` liest genau einen konfigurierten Wert (`company-mcp.service-token`). Für zwei gültige Wege muss der Empfänger zwei Prüfungen unterstützen: das alte Geheimnis und die Entra-Prüfung. Die Änderung liegt in `company-mcp` und braucht eine Freigabe (O11).

Regeln für die Übergangszeit:

- Höchstens ein Release-Zyklus, danach wird das alte Geheimnis abgeschaltet (WS-04 A-6).
- Jeder Aufruf über den alten Weg wird im Audit als `legacy` markiert, damit die Umstellung messbar ist.
- Das alte Geheimnis wird erst nach Phase 3 rotiert, damit keine Umstellung zugleich passiert.

---

## 4. Bezug zu WS-04 (Entra-Dienstidentitäten)

| WS-04 | Inhalt | Bezug in diesem Entwurf |
|---|---|---|
| A-3 | Client Credentials, App-Rollen, eigene App je Absender | Zielbild 2.1 |
| A-4 | Dienst-Identität im Audit (App-ID, Anzeigename) | Zielbild 2.2, Punkt 3 |
| A-5 | Prüfstand in CI mit Client Credentials | Abschnitt 2.4 |
| A-6 | Übergangszeit, abschaltbar, höchstens ein Release-Zyklus | Migrationspfad |
| A-7 | Mock-OIDC im Golden Path mit Dienst-Tokens | Test der Phasen 1 bis 3 ohne Entra |
| A-8 | Gemeinsame Bibliothek `sdlc-security` | Empfänger-Prüfung an einer Stelle statt zehnfach |
| Abhängigkeit | Entscheidung E5 (Entra ID), Entra-Mandant nötig | Ohne Mandant keine Phase 1 |
| Risiko | Mandant aus `tid`-Claim oder Gruppen | Offene Entscheidung O2 |

Hinweis: Der Mandanten-Header `X-SDLC-Tenant-Id` des Ereignisempfangs ist heute frei setzbar. Mit Entra sollte der Mandant aus dem Token kommen (O2).

---

## 5. Offene Entscheidungen

| Nr. | Frage | Freigebende Rolle | Status |
|---|---|---|---|
| O1 | Ist Entra ID als Identitätsanbieter für die Dienste bestätigt (E5)? | Projektleitung | offen |
| O2 | Mandant aus dem Token (`tid`) oder aus Gruppen? Wie wird der Header `X-SDLC-Tenant-Id` ersetzt? | Plattform-Owner | offen (WS-04 T1) |
| O3 | Zertifikat oder Client-Secret je Absender? | Plattform-Owner, Security | offen |
| O4 | Lebensdauer der Dienst-Token und daraus folgende Widerrufsverzögerung | Security | offen |
| O5 | Rotationsintervall je Absender | Security | offen |
| O6 | App-Rolle für den Alertmanager-Webhook (`incidents`), die in WS-04 fehlt | Plattform-Owner | offen |
| O7 | App-Rolle für Ereignisse aus CI und Golden Path (Release, Test) und aus Prüfstand. Reicht `events.write`? | Plattform-Owner | offen |
| O8 | Zielplattform des Secret-Speichers (WS-22) | Projektleitung | offen |
| O9 | Dauer der Übergangszeit und Datum des Abschaltens | Projektleitung | offen (WS-04 A-6) |
| O10 | Zusätzliche Prüfung der App-ID neben der Rolle (Vorschlag 2.2, Punkt 3) | Security | offen |
| O11 | Freigabe der Code-Änderung für zwei gültige Wege in `ServiceTokenGuard` | Owner company-mcp | offen |
| O12 | Wer besitzt die Entra-App-Registrierungen je Absender? | Plattform-Owner | offen |
| O13 | Ersatz für den Dienst-Benutzer von company-skill-path (WS-04 A-4) | Owner company-skill-path | offen |

---

## 6. Nicht Teil dieses Entwurfs

- Keine Feinrechte je Datensatz. Die bleiben in den Anwendungen (WS-04 Nicht-Ziel).
- Kein eigenes Benutzerverzeichnis und kein Keycloak (WS-04 Nicht-Ziel).
- Keine Umsetzung. Dieses Dokument legt nur fest, was entschieden werden muss.
