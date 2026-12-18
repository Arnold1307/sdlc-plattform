# WS-04: Einheitliche Anmeldung mit Entra ID

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

> **Überführt (12.12.2026, ADR-005):** Diese Spec ist in das Projekt Portcullis aufgegangen; dort liegen README und Specs (`../../Portcullis/specs/`). Diese Fassung bleibt als Herkunft erhalten. Kette: `docs/sdlc-kette.md`.

Status: Entwurf · Phase 1 · Abhängigkeiten: Entscheidung E5 (Entra ID)

## Problem

Vier Verfahren laufen nebeneinander:

| Verfahren | Projekte |
|---|---|
| Entra ID | ACTOR, company-mcp |
| OAuth2-Client/Resource-Server (Anbieter je Projekt) | SpecLab (zusätzlich lokale Konten + Spring Session), KANON, ai-learning |
| Eigene JWT-Lösung | company-skill-path (Cookie-Sessions, CSRF), contextchat |
| Eigene Benutzerdatenbank, Entra optional | company-brain |

Dazu hat jede Übergabe einen eigenen statischen Service-Token (ACTOR Spec-Import und Handoff, KANON-Sync, company-mcp-Kosten, company-skill-path mit Dienst-Benutzer `skill-path-service@skillplatform.local`). Statische Tokens laufen nicht ab, sind nicht einer Anwendung zugeordnet und werden pro Umgebung von Hand verteilt.

## Ziel

Ein Login für alle Oberflächen (Single Sign-on über Entra ID) und zeitlich begrenzte Dienst-Tokens per OAuth2 Client Credentials mit App-Rollen für jede Übergabe. Rollen werden über Entra-Gruppen gesteuert, nicht pro Anwendung gepflegt.

## Anforderungen

- **A-1 Benutzer.** Alle Web-Oberflächen melden über OIDC Authorization Code + PKCE bei Entra ID an. Lokale Konten bleiben nur im Spring-Profil `dev` bzw. mit `SDLC_LOCAL_LOGIN=true` und sind in Produktion beim Start abgelehnt (Fail-fast).
- **A-2 Rollen aus Gruppen.** Jede Anwendung bildet Entra-Gruppen auf ihre fachlichen Rollen ab (z. B. SpecLab: PO/BA/RE/DEV/QA/VIEWER; KANON: `CURATOR`, `PLATFORM_ADMIN`). Die Abbildung ist Konfiguration. SpecLab hat dafür schon „IdP group mappings“ im Modul `project`.
- **A-3 Dienste.** Jede Übergabe nutzt Client Credentials. Jeder aufrufende Dienst ist eine eigene Entra-App-Registrierung. Empfänger prüfen App-Rollen im Token (`roles`-Claim):

| App-Rolle | Empfänger | Ersetzt |
|---|---|---|
| `spec.import` | ACTOR, ai-learning, Pipeline (Lesen aus SpecLab) | ACTOR-Service-Token Spec-Import |
| `handoff.write` | ACTOR | ACTOR-Service-Token Handoff/Review-Feedback |
| `catalog.sync` | company-mcp | KANON-Sync-Token |
| `ledger.write` | company-mcp | Token für `POST /api/v1/analytics/kosten` |
| `llm.invoke` | company-mcp Gateway (WS-03) | – |
| `rule.propose` | company-skill-path | Service-Token + Dienst-Benutzer |
| `wiki.update` | company-brain | – |
| `events.write` | company-mcp Ereignisspeicher (WS-06) | – |

- **A-4 Dienst-Identität im Audit.** Audit-Einträge nennen bei Dienstaufrufen die App-ID und den Anzeigenamen der App, nicht einen künstlichen Benutzer. Damit entfällt `SKILL_PATH_SERVICE_USER_EMAIL`.
- **A-5 Pipeline in CI.** Prüfstand holt Tokens per Client Credentials mit einem Secret aus der CI (später Workload Identity Federation für GitLab/GitHub ohne Secret).
- **A-6 Übergangszeit.** Statische Tokens bleiben pro Endpunkt abschaltbar (`SDLC_LEGACY_SERVICE_TOKEN_ENABLED`, Standard `false` ab Version x.0). Beide Wege parallel höchstens einen Release-Zyklus.
- **A-7 Lokale Entwicklung und Golden Path** ohne Entra: ein Mock-OIDC-Server (`ghcr.io/navikt/mock-oauth2-server`) im Golden-Path-Compose gibt Benutzer- und Dienst-Tokens mit denselben Claims aus.
- **A-8 Gemeinsame Bausteine.** Eine kleine Spring-Bibliothek `de.sdlc:sdlc-security` (im Repo `sdlc-contracts` oder eigenes Modul) mit Auto-Konfiguration: Resource-Server-Konfiguration für Entra, `@RequiresAppRole("spec.import")`, Gruppen-zu-Rollen-Abbildung, Fail-fast für lokales Login. Verhindert zehnfache Einzelkonfiguration.

## Akzeptanzkriterien

### AK-1
- **Gegeben** ein Benutzer ist in SpecLab angemeldet
- **Wenn** er ACTOR, KANON oder company-brain öffnet
- **Dann** ist er ohne erneute Passworteingabe angemeldet und hat die Rollen aus seinen Entra-Gruppen

### AK-2
- **Gegeben** ein Dienst-Token ohne App-Rolle `spec.import`
- **Wenn** damit `POST /api/v1/work/specs/import` in ACTOR aufgerufen wird
- **Dann** antwortet ACTOR mit 403

### AK-3
- **Gegeben** ein abgelaufener Dienst-Token
- **Wenn** damit eine Übergabe gesendet wird
- **Dann** antwortet der Empfänger mit 401, und der Absender holt einen neuen Token und wiederholt einmal

### AK-4
- **Gegeben** eine Produktionskonfiguration mit `SDLC_LOCAL_LOGIN=true`
- **Wenn** der Dienst startet
- **Dann** bricht der Start mit einer klaren Fehlermeldung ab

### AK-5
- **Gegeben** company-skill-path empfängt einen Regelvorschlag von Prüfstand
- **Wenn** der Vorschlag im Audit angezeigt wird
- **Dann** steht dort die App „Prüfstand“, kein Dienst-Benutzer

## Nicht-Ziele

- Kein eigenes Benutzerverzeichnis und kein Keycloak.
- Keine Feinrechte auf Datensatzebene über Entra – die bleiben in den Anwendungen (z. B. `AccessScope` in company-brain, Projektrollen in SpecLab).

## Risiken

- company-brain liest GitLab-Inhalte mit dem PAT der Person; Anmeldung über Entra ändert daran nichts. Die GitLab-Verbindung bleibt eigener Schritt.
- Mandantenfähigkeit (company-mcp hat Mandanten): Mandant aus dem `tid`-Claim oder aus Gruppen – Entscheidung in T1.
