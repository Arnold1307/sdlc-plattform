# ADR-003: Konsolidierte Wissens-Plattform (`company-brain`)

Status: Angenommen · 16.11.2026 · Entscheidung E3 · Spec specs/08-portfolio-bereinigung.md (revidiert die Fassung vom 10.11.2026)

## Kontext

In der Erstfassung vom 10.11.2026 waren drei getrennte Werkzeuge vorgesehen: `openwiki` (Code-Wiki + CLI), `company-brain` (Abweichungsprüfung Vault ↔ Projekt und Go-live-Status) und `contextchat` (Chat-Oberfläche mit Ad-hoc-Uploads, Kontext-Zirkeln und Agenten). Der Betrieb von drei getrennten Backends, Frontends und Vektor-/SQLite-Datenbanken erzeugte jedoch doppelte Datenhaltung, getrennte Berechtigungsmodelle und unnötige Integrationsbrüche zwischen Wiki, Drift und Chat.

## Entscheidung

`company-brain` (Open Brain) ist die **einzige** Wissens-Plattform des SDLC-Workspaces und vereint alle Funktionen in einem Spring-Boot-Modulith-Backend (Java 25, React 19, PostgreSQL 17 mit `pgvector`):

1. **Code-Wiki & Schnittstellen (`wiki`):** Übernimmt die API-Verträge und Tools von `openwiki/hub` (`/api/projects/{id}/context`, `/api/ref`, `/api/local/pages`, `/mcp` und das Ereignis `wiki.updated`) sowie die bestehende `openwiki/`- und `.claims/`-Indexierung.
2. **Code-zu-Doku (`docgen`):** Ersetzt die eigenständige `openwiki`-CLI direkt im Backend.
3. **Abweichungsprüfung & Go-live (`drift`, `changes`, `proposals`):** Bleibt unverändert das führende Modul für Vault-vs.-Code-Drift und MR-basierte Vault-Vorschläge.
4. **Wissens-Chat, Kontext-Zirkel, Ad-hoc-Uploads & Agenten (`context`, `chat`, `agent`, `mcpclient`):** Übernimmt die Funktionen aus `contextchat` inkl. Context-Ring, PostgreSQL-gestütztem `UploadBlobStore` (kein MinIO/SeaweedFS) und optionaler `SearXNG`-Websuche.
5. **Berechtigungen:** Alle Lese-, Chat-, Agenten- und `/mcp`-Zugriffe auf GitLab-Quellen sind strikt über `AccessScope` an die GitLab-Rechte des angemeldeten Nutzers bzw. PATs gebunden; Nutzerobjekte (Chats, Uploads, Zirkel, Agenten, persönliche MCP-Tokens) sind nach `owner_id` isoliert.
6. **Stilllegung:** `openwiki` (Hub & CLI) und `contextchat` werden auf `company-brain` konsolidiert, lokal bereinigt (ohne Alt-Daten-ETL, sauberer Neustart) und auf GitHub schreibgeschützt archiviert. Das Portfolio konsolidiert sich damit auf **11 aktive Repositories**.

## Folgen

- Ein gemeinsames UI, eine PostgreSQL-Datenbank und ein einheitliches Berechtigungsmodell (`AccessScope`).
- `Prüfstand`, `SpecLab`, `ACTOR` und der Golden Path sprechen künftig ausschließlich `company-brain` an.
- `openwiki` und `contextchat` erhalten ein Deprecation-Banner und werden gemäß `specs/08-portfolio-bereinigung.md` auf GitHub archiviert.
- Eval-Exporte aus dem Chat/Eval-Modul bleiben weiterhin bis zum Datenschutzbeschluss (WS-17 / ADR-005) gesperrt.

## Alternativen

- **Drei getrennte Dienste wie am 10.11.2026 beschlossen (`openwiki`, verkleinertes `company-brain`, `contextchat` als MCP-Client):** verworfen, da drei Datenbanken, doppelte Embedding-Pipelines und komplexe Cross-Service-Auth mehr Pflegeaufwand als Nutzen verursachen.
- **Erweiterung von `contextchat` als führende Plattform:** verworfen, da `company-brain` bereits die GitLab-`AccessScope`-Durchsetzung, Drift-Analyse, Evidence-Validierung und Modulith-Architektur mitbringt.
