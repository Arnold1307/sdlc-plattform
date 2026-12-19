# Eigenständiger Betrieb der SDLC-Anwendungen

Die sechs Spring-Dienste können einzeln mit `standalone` oder mit bewusst
aktivierten Schwesterintegrationen mit `integrated` gestartet werden. Jeder
Dienst behält seine eigenen Daten und Laufzeitabhängigkeiten. `integrated`
konfiguriert Integrationen, startet aber keine anderen Anwendungen; diese
müssen separat betrieben und erreichbar sein.

## Profile und Compose-Variablen

| Anwendung | Compose-Variable | `standalone` | `integrated` |
|---|---|---|---|
| ACTOR | `ACTOR_SPRING_PROFILES` | Lokales `dev`-Profil; keine Gateway- oder Event-Anbindung | company-mcp-Gateway und Event-Anbindung mit konfigurierten URLs und Zugangsdaten |
| ai-learning | `AI_LEARNING_SPRING_PROFILES` | Direkte Provider-Konfiguration; kein company-mcp nötig | KI-Aufrufe über company-mcp |
| company-brain | `OPEN_BRAIN_SPRING_PROFILES` | Eigene Datenbank; kein company-mcp-Gateway oder Event-Empfänger vorausgesetzt | Aktiviert konfigurierte company-mcp-Anbindungen |
| company-mcp | `COMPANY_MCP_SPRING_PROFILES` | Eigene Plattform; Incident-Weiterleitung aus | Incident-Weiterleitung an die konfigurierten Ziele |
| Lodestar | `LODESTAR_SPRING_PROFILES` | PostgreSQL und lokales `dev`-Login; Event-Handoff aus | Aktiviert Event-Handoff an SpecLab |
| SpecLab | `SPECLAB_SPRING_PROFILES` | Eigene Datenbank und direkter Anthropic-Zugang | KI-Aufrufe über company-mcp |

Compose verwendet pro Dienst eine eigene Variable, damit Einstellungen in
einer gemeinsamen `.env` nicht versehentlich andere Anwendungen umschalten.
Ohne abweichende Konfiguration ist `standalone` der lokale Standard.

## Produktion und Zugangsdaten

- `prod` muss ausdrücklich aktiviert werden; die Produktions-Guards bleiben
  wirksam und verlangen die jeweilige sichere Authentifizierungs- und
  Secret-Konfiguration.
- Für integrierte Produktionsdienste die Profile kombinieren, zum Beispiel
  `integrated,prod`. Gateway-URLs, Tenant-IDs und Dienst-Tokens müssen echt
  und korrekt gesetzt sein.
- `standalone` bedeutet nicht, dass KI-Aufrufe ohne Provider-Zugangsdaten
  funktionieren. ai-learning benötigt für direkte OpenAI-Aufrufe einen
  Provider-Key; SpecLab benötigt für direkte Anthropic-Aufrufe
  `ANTHROPIC_API_KEY`. Es gibt keinen simulierten Erfolgs-Fallback.
- SpecLabs Demo-Profil `golden-path` ist separat und wird nicht automatisch
  mit `standalone`, `integrated` oder `prod` aktiviert.

## Start und projektspezifische Anleitung

Im jeweiligen Repository die `.env.example` kopieren, die erforderlichen
lokalen Passwörter und optionalen Provider-Zugangsdaten setzen und dann
`docker compose up -d --build` ausführen. Die Profilvariable kann in der
`.env` gesetzt oder beim Compose-Aufruf übergeben werden. Für integrierte
Profile zusätzlich die dort genannten Dienste separat starten.

Die jeweils führende Anleitung steht im Repository:

| Anwendung | Dokumentation |
|---|---|
| ACTOR | `ACTOR/README.md` |
| ai-learning | `ai-learning/README.md` und `ai-learning/ANLEITUNG.md` |
| company-brain | `company-brain/README.md` und `company-brain/INTRODUCTION.md` |
| company-mcp | `company-mcp/README.md` |
| Lodestar | `Lodestar/README.md` |
| SpecLab | `SpecLab/README.md` und `SpecLab/docs/08-operations.md` |

Die fachlichen Zuständigkeiten und der systemübergreifende Ereignisfluss sind
in der [SDLC-Kette](sdlc-kette.md) und der
[Projektübersicht](../PROJEKTUEBERSICHT.md) beschrieben.
