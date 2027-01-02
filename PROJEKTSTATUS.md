# Projektstatus SDLC-Workspace

## Arbeitsstand 01.01.2027 (Zweitfreigabe, Sicherheitskorrekturen, Repositories)

GitHub-CI abgefragt am 01.01.2027. Alle Aussagen gelten für `main`; offene Pull Requests sind nicht enthalten. Kein Produktionsnachweis.

| Repository | Commit | CI-Lauf | Tests im Lauf |
|---|---|---|---|
| company-mcp | `81c0884` | [53168303702](https://github.com/Arnold1307/company-mcp/actions/runs/53168303702) grün | Backend 637 (3 übersprungen), `data-init` 3, Playwright 8 |
| SpecLab | `2417bd5` | [53160482562](https://github.com/Arnold1307/SpecLab/actions/runs/53160482562) grün | Backend 860, Frontend 317, E2E 26 |
| ACTOR | `ea1fdc4` | [53160757745](https://github.com/Arnold1307/ACTOR/actions/runs/53160757745) grün | Backend 355, Frontend 97 |

- **company-mcp, Zweitfreigabe:** Neue Skills für gemeinsame Bereiche entstehen immer als Einreichung und brauchen die Freigabe einer zweiten Person. Das gilt für Anlegen, Import, Regelvorschlag und Team-Veröffentlichung. Die drei API-Endpunkte für Anlegen, Import und Annahme eines Regelvorschlags liefern jetzt `SkillPublicationDto` statt des fertigen Skills. Migrationen `V36` und `V37`.
- **company-mcp, Grenze:** Die technische Registry (`/admin/items`) kennt keine zweite Person. Admins und Projekt-Editoren veröffentlichen dort allein.
- **SpecLab:** SSO-Konten hängen an `iss` und `sub` (Migration `V39`). Bestehende lokale Konten können sich erst per SSO anmelden, wenn `SPECLAB_AUTH_LINK_SSO_BY_USERNAME=true` die Übernahme erlaubt. API-Tokens gesperrter Personen gelten nicht mehr. Nach einem Nachtest nehmen alle erneut ab.
- **SpecLab, Nachtrag 02.01.2027:** `docker-compose.yml` reicht die SSO-Variablen jetzt an das Backend weiter, wenn sie in der Shell oder `.env` stehen. Leere Werte verhindern den Start.
- **ACTOR:** Einladungen an bestehende Konten verlangen deren Passwort. Die Design-Freigabe gilt auf jedem Weg nach CODER. Abgeschlossene Sprints bleiben abgeschlossen. npm-Sicherheitsupdates sind mit [PR 3](https://github.com/Arnold1307/ACTOR/pull/3) gemergt.
- **Sichtbarkeit:** ACTOR und Rulewright sind öffentlich, ai-learning ist privat.
- **Rulewright:** `0.6.0` liegt unter [Arnold1307/Rulewright](https://github.com/Arnold1307/Rulewright) (Commit `bb51860`, MIT-Lizenz). Auf `main` eingebunden in Lodestar, company-mcp, ACTOR, ai-learning und seit 02.01.2027 auch in SpecLab ([PR 54](https://github.com/Arnold1307/SpecLab/pull/54)). company-brain nutzt es dort nicht; `backend/src/` liegt in company-brain wieder auf `main`. Die Angaben dazu in den Abschnitten vom 31.12. sind überholt.

## Nachtrag 31.12.2026 (Rulewright 0.6.0: Regeln belegen Akzeptanzkriterien)

- **Bibliothek:** `Rulewright/` steht lokal auf **0.6.0** (nicht committet). `@Rule` und `@ThrowsWhen` nennen mit `criteria` das Akzeptanzkriterium, `@ContractTest` schreibt dazu JUnit-XML nach `target/contracts`. Verträge ohne `criteria` und ihre Freigabedateien bleiben gültig.
- **Backends:** bleiben auf der mitgelieferten 0.5.0. Ein Wechsel lohnt sich erst, wenn ein Vertrag Kriterien aus einer Spec nennt.
- **Prüfung (nicht auf diesem Rechner):** Bibliothek 38, `example` 12, `existing-project` 6 Tests grün mit Java 21. Mit Crucible: drei Kriterien belegt, eines ohne Test erkannt; nach eingebautem Fehler `fehlgeschlagen`. `test.completed` gültig gegen `sdlc-contracts`.
- **Lokale Prüfung auf diesem Rechner (31.12.2026, JDK 25):** `mvn clean install` + `scripts/test-all.ps1 -Project Rulewright` **3/3 Suiten**, **56/56 Tests** (`testing` 38, `example` 12, `existing-project` 6); `example/target/contracts/` erzeugt JUnit-XML (`RoomContract.room.xml`) mit den 3 verknüpften Kriterien (`SPEC-7#AK-1..3`, `tests="3" failures="0" errors="0" skipped="0"`); `Foundry lint-ci` Exit 0 (0 Fehler, 0 Warnungen). Restliche Doku, Übersichtsseite, `Projektuebersicht.docx` und Präsentation auf `0.6.0` (Bibliothek) / `0.5.0` (fünf Backends) abgeglichen.
- **Rolle:** [docs/sdlc-kette.md](docs/sdlc-kette.md), Abschnitt 3.1.

## Arbeitsstand 31.12.2026 (Rulewright 0.5.0 & Vertragsprüfung in SDLC-Backends)

- **Umfang:** Lokale Einbindung von **Rulewright 0.5.0** (ohne Commits, Pushes oder Submodul-Anlage). Die Repo-Grundlagen (`LICENSE` MIT, `SECURITY.md`, `AGENTS.md`, `.github/CODEOWNERS`, SHA-gepinnter CI-Workflow) liegen lokal in `Rulewright/` bereit; ein GitHub-Repository existiert noch nicht.
- **Vendoring:** Rulewright `0.5.0` (`rulewright`, `rulewright-annotations`, `rulewright-starter`, `rulewright-test` inkl. `.sha1`) ist in **Lodestar**, **SpecLab**, **company-mcp**, **ACTOR** und **ai-learning** unter `backend/libs/maven-repo/io/github/arnold1307/` hinterlegt (Dockerfiles inkl. `sdlc-plattform/golden-path/docker/Dockerfile.company-mcp` angepasst).
- **Offene Grenze `company-brain`:** `company-brain` steht auf `main` (`c71d4e7a`) ohne `backend/src/` (der vollständige Quellstand liegt ungemergt auf `origin/claude/project-thread-dbom05`). Keine Dummy-Sourcen und kein Branch-Wechsel; die Einbindung bleibt offen.
- **Superprojekt & Dokumentation:** `tests/test_superproject.py` wiederhergestellt und um Rulewright-Assertions erweitert; `README.md`, `SUPERPROJEKT.md`, `PORTFOLIO-PLAN-2026-12-22.md`, `MASSNAHMEN-JE-PROJEKT-2026-12-22.md`, `sdlc-plattform/{PRODUKTKARTE.md,PROJEKTUEBERSICHT.md,README.md,docs/sdlc-kette.md,scripts/build-projektuebersicht.js,site/content.py,site/build.py,site/docs/}` (11 Seiten, dynamischer Footer für 3 nicht öffentliche Projekte), `Projektuebersicht.docx` (81.609 Bytes) sowie `praesentation/SDLC-Plattform-USP.{html,pptx}` (15 Folien) aktualisiert.
- **Lokale Verifikation (gemessen am 31.12.2026, strikt ohne `-Drulewright.approve=true`):**
  - `Rulewright` (`0.5.0`): `mvn clean install` + `scripts/test-all.ps1 -Project Rulewright` **3/3 Suiten** (**50/50 Tests**: Bibliothek 32, `example` 12, `existing-project` 6); `Foundry lint-ci` Exit 0 (0 Fehler, 0 Warnungen).
  - `Lodestar`: `mvn test` **28/28** (`ScoringContractTest` 3, `DecisionContractTest` 3, `ReceiptParserTest` 4, `RestClientOutboxTransportTest` 2, `SubmissionControllerIntegrationTest` 16; Testcontainers PostgreSQL 17; 4 Berichte in `backend/target/contracts/`).
  - `SpecLab`: gezielte Suite **17/17** (`StageRulesContractTest` 3, `ApprovalPolicyContractTest` 3, `StageRulesTest` 8, `ApprovalPolicyTest` 2, `ModularityTest` 1; 4 Berichte in `backend/target/contracts/`).
  - `company-mcp`: gezielte Suite **6/6** (`QualityScoreContractTest` 3, `ApprovalPolicyContractTest` 3; Checkstyle 0 Befunde; 4 Berichte in `backend/target/contracts/`).
  - `ACTOR`: gezielte Suite **34/34** (`SprintContractTest` 3, `TimeTrackingContractTest` 3, `SprintServiceTest` 25, `TimeTrackingServiceTest` 3; In-Memory-Rollback ohne Docker-Tag; 4 Berichte in `backend/target/contracts/`).
  - `ai-learning` (JDK 27.0.1.1+4): gezielte Suite **21/21** (`LlmKostenContractTest` 3, `VideoBudgetContractTest` 3, `LlmKostenRechnerTest` 8, `VideoBudgetTest` 7; 3 Berichte in `backend/target/contracts/`).
  - Superprojekt & Plattform: `tests/test_superproject.py` **5/5**, `docker compose --env-file .env.local config --quiet` Exit 0, `catalog-check.py` OK (24 Einträge, 0 Fehler, 2 offene Hinweise), `event-registry-check.py` OK (35 Typen), `check-workflows.py` OK, `sdlc-plattform/scripts/tests` **82/82**.
  - **Hinweis (unverändert vorbestehend):** Drei Tests in `sdlc-plattform/golden-path/tests/test_review_runtime.py` scheitern, weil `sdlc-contracts/python/src` im aktuellen Checkout fehlt.

## Arbeitsstand 29.12.2026 (Vollanalyse, Bugfixes & Dokumentationsabgleich)

- **Umfang:** Vollständige Prüfung aller 19 SDLC-Repositories (Tests, Builds, Governance-Gates, Compose-Dateien, GitHub-CI-Status, README/TODO/Doku und relative Markdown-Links). Die Änderungen dieser Runde werden je Repository über eigene PRs per Ruleset-Bypass in `main` übernommen; die CI-Prüfung auf GitHub erfolgt im Anschluss an den Merge.
- **Gefundene und behobene Bugs:**
  1. **HTTP-403-Login & fehlende Demo-Konten (BUG-1):** `sdlc-plattform/golden-path/compose.yml` (`speclab`: `SPECLAB_SECURE_COOKIES: "false"`, `SPECLAB_DEMO_SEED: "true"`), Root-`docker-compose.yml` (`SPECLAB_SECURE_COOKIES`, `SPECLAB_DEMO_SEED`, `COMPANY_MCP_SECURE_COOKIES`, `DEMO_COOKIE_SECURE`), `SpecLab/docker-compose.yml` und `company-mcp/docker-compose.yml` (jeweils `*_SECURE_COOKIES` Default `false` für lokales HTTP). Ursache war GitHub-Run `52263343081` (`POST /api/auth/login` HTTP 403). `compose.prod.yml` erzwingt in beiden Apps weiterhin `true`.
  2. **`chain-demo/run.py` defekt nach Slipway `6b4337f` (BUG-2):** Auf das neue `gate3_ref`-/Live-`--gate3-api`-Format umgestellt (analog `Slipway/demo/run_demo.py`, API lokal gemockt). Läuft unter Python 3.12 wieder grün (14 Schritte, 26 Ereignisse, 0 Vertragsbefunde).
  3. **`scripts/tests/*.py` crashte unter Python 3.12 (BUG-3):** In `test_adr_register.py`, `test_check_fixtures.py`, `test_check_workflows.py`, `test_event_registry.py` und `test_flaky_detect.py` fehlte `sys.modules[spec.name] = module` vor `spec.loader.exec_module(module)` (`@dataclass`-Fehler). Nach Korrektur und neuem SemVer-Regressionstest: **82/82 Tests grün** unter Python 3.12.
  4. **Veraltetes `CONTRACTS_READ_TOKEN` blockierte Dependabot-PRs (BUG-4):** `company-mcp/.github/workflows/ci.yml` und `ai-learning/.github/workflows/ci-backend.yml` nutzen nun `secrets.CONTRACTS_READ_TOKEN || github.token` samt `persist-credentials: false`, da `sdlc-contracts` seit 22.12.2026 öffentlich ist (`company-mcp#25` Run `52233956538` scheiterte zuvor mit `Input required and not supplied: token`).
  5. **Defekte Doku-Links & Workflow-Warnung (BUG-5 + Foundry-Check):** In `ai-learning/docs/archiv/TODO.md` wurden zwei relative Pfade (`../13-entra-oidc-live-test-checkliste.md`, `../12-avatar-engine-evaluation.md`) korrigiert und in `ai-learning/docs/superpowers/specs/2026-08-06-content-pagination-visuals-design.md` Syntaxbeispiele als Inline-Code formatiert. In `ReleaseProof/.github/workflows/attestation-smoke.yml` wurde `concurrency` ergänzt (`Foundry lint-ci` nun 0 Fehler, 0 Warnungen).
  6. **`company-brain/backend/mvnw.cmd` BOM & EOL-Index (BUG-6):** Versehentlicher UTF-8-BOM entfernt und per `git add --renormalize` gemäß `.gitattributes` (`*.cmd text eol=crlf`) ohne Inhaltsdiff normalisiert (`mvnw.cmd --version` → Apache Maven 3.10.3, Exit 0).
  7. **`__main__`-Guard in allen neun Phasenwerkzeugen (BUG-7):** In `src/<tool>/cli.py` aller neun Werkzeuge (`Aegis` bis `Tidemark`) wurde `if __name__ == "__main__": raise SystemExit(main())` ergänzt. `python -m <tool>.cli --help` liefert nun in allen 9 Repos echte `usage:`-Hilfe (Exit 0); pytest **258/258 grün**.
  8. **`check-fixtures.py` SemVer-False-Positive (BUG-8):** Rein numerische Endlabels (z. B. `shop-backend@3.3.0`, `sdlc-plattform@1.4.1`) werden nicht mehr als E-Mail-Adressen gemeldet (`test_service_semver_identifiers_are_not_reported_as_emails`). Auf `sdlc-contracts/fixtures` verbleibt nur das absichtliche Trailer-Fixture `noreply@anthropic.com`.
  9. **SpecLab-Trace fehlte im Golden-Path-CI (BUG-9):** SpecLab deaktiviert OTLP-Export standardmäßig per `SPECLAB_OTLP_TRACES_ENABLED=false`; das isolierte Golden-Path-Compose setzte den dokumentierten Opt-in bisher nicht. Compose aktiviert ihn nun nur in diesem Testaufbau, mit Regressionstest für die Service-Umgebung. Zusätzlich pinnt der Workflow die vollständigen Build-Kontexte auf ACTOR `0852c9d`, sdlc-contracts `ca41a60` und company-brain `ed219ce`, weil deren jeweils aktuelle `main`-Stände beim Lauf unvollständige Docker-Kontexte enthielten.
- **Lokale Verifikation (gemessen am 29.12.2026, kein GitHub-CI- oder Produktionsnachweis):**
  - **5 große Apps (Backend + Frontend):**
    - `ACTOR`: Backend `mvn verify` **316/316** (0 Fehler, 0 übersprungen) · Frontend Vitest **97/97** + `electron-vite build` OK.
    - `SpecLab`: Backend `mvn verify` **843/843** (0 Fehler, 0 übersprungen) · Frontend `oxlint` 0 Befunde (232 Dateien), Vitest **76 Dateien / 317 Tests**, Kontrastprüfung OK (22 Paare), Build OK.
    - `company-brain`: Backend `mvn verify` **482 Surefire** (1 übersprungen) + **373 Failsafe-ITs** (0 Fehler), JaCoCo über 337 Klassen erfüllt · Frontend `tsc`/`eslint` OK, Vitest **34 Dateien / 118 Tests**, Build OK.
    - `company-mcp`: Backend `mvn verify` **623 Tests** (0 Fehler, 2 übersprungen, Checkstyle OK) + `data-init` **3/3** · Frontend sequenziell/uncached **50 Suiten / 287 Tests** (`shared-types` 20, `shared-auth` 17, `shared-api` 50, `admin` 199, `shared-ui` 1), Lint & Build OK.
    - `ai-learning` (JDK 27.0.1.1+4 + `sdlc-contracts`-Fixtures): Backend `mvn verify` **1.647 Tests** (0 Fehler, 21 übersprungen) · Frontend **68 Dateien / 551 Tests** + `ng build` OK · Website `test:server` **11/11**.
  - **Weitere Dienste, Verträge & Plattform:**
    - `Lodestar`: Backend `mvn test` **20/20** · `ReleaseProof`: pytest **76/76** · `Pipeline` (Prüfstand): pytest **410 passed, 85 subtests passed**.
    - `sdlc-contracts`: pytest **559/559** · Java **59/59** · `java-outbox` **22/22**.
    - Neun Phasenwerkzeuge (pytest, gesamt **258 Tests**): `Aegis` 32, `Crucible` 27, `Foundry` 19, `Keystone` 24, `Phoenix` 22, `Portcullis` 29, `Sentinel` 27, `Slipway` 55, `Tidemark` 23.
    - `sdlc-plattform`: `scripts/tests` **82/82** (Python 3.12), `golden-path/tests` **57/57** (Python 3.12), `chain-demo/run.py` **14 Schritte / 26 Ereignisse / 0 Befunde**, `catalog-check.py` OK (23 Einträge, 0 Fehler, 1 Hinweis: offene Owner), `event-registry-check.py` OK (35 Typen), `check-workflows.py` OK, `site/build.py` (10 Seiten) OK, `deploy/vps/*.sh` `bash -n` OK.
  - **Governance- & Compose-Gates:** `Foundry doctor` & `lint-ci` **19/19 Repos 0 Fehler / 0 Warnungen** · `Portcullis scan` **6/6 Apps Exit 0** (ACTOR 7, ai-learning 21, company-brain 8, company-mcp 16, Lodestar 3, SpecLab 7 dokumentierte Geheimnisse, keine unerlaubten Defaults) · `Keystone check` auf `sdlc-plattform` **0 Fehler** (5 ADRs) · `Slipway migrations` (vollständige Historie): ACTOR 0/8, company-brain 0/28, Lodestar 0/3, company-mcp 1/35, SpecLab 5/35, **ai-learning 6/59** (inkl. `V52`, `V59`) · Compose-Validierung (`config -q`) für Root, `golden-path`, `deploy/vps` (mit Dummy-Secrets), `ACTOR` (mit Dummy-Secrets), `SpecLab`, `company-mcp`, `company-brain`, `ai-learning`, `Lodestar` Exit 0.
- **Dokumentierte Zusatzbefunde:**
  - `company-mcp` Frontend `shared-api:test` schlug einmal unter paralleler Maven-/Testcontainers-Last fehl; 3 anschließende parallele uncached Nx-Läufe liefen stabil grün (5/5 Projekte, 287/287 Tests).
  - `sdlc-plattform/scripts/check-fixtures.py` meldet nach dem SemVer-Fix nur noch `noreply@anthropic.com` im absichtlichen Trailer-Fixture `co-authored-by-claude.txt`.
  - `SpecLab` und `ai-learning` protokollieren im lokalen Test-Shutdown harmlose `OtlpMeterRegistry`-Warnungen mangels lokal laufendem Collector (`localhost:4318`); `ai-learning` Frontend meldet 1 CommonJS-Warnung (`fastdom` in `mermaid`). `company-brain` loggt `SpringDoc`-Default-Hinweis, die Pfade sind in `SecurityConfig` jedoch durch `.authenticated()` geschützt und im VPS-`Caddyfile` mit 404 geblockt.
- **GitHub-CI- & PR-Stand (Abfrage 29.12.2026):**
  - 17 der 19 Repositories (`main`) haben grüne letzte CI-/Workflow-Läufe; `sdlc-plattform` `workflow-checks` ist grün. `golden-path` scheiterte am 29.12. im `trace.tempo`-Gate, weil SpecLab nicht exportierte (BUG-9; lokaler Compose-Fix, erneute GitHub-CI-Verifikation ausstehend).
  - **Blockiert durch GitHub-Billing (private Repos):** `ACTOR` (`52492954431`, `52492954498`) und `ai-learning` (`52492965982`, `52492966178`) starten keine Jobs (`recent account payments have failed or your spending limit needs to be increased`).
  - **Weitere am 29.12. gemergte PRs (aus Vorgängerlauf):** `sdlc-plattform#23` (`b600a48`), `ACTOR#22` (`c38bd42`), `ai-learning#31` (`e8396da`), `company-brain#16` (`1266e0d`), `company-brain#17` (`939e4f8`), `sdlc-contracts#10` (`f9f651d`), `sdlc-contracts#11` (`c6a04fe`) und `company-mcp#25` (CI nach BUG-4-Fix grün). Offen bleibt `sdlc-plattform#22`; sein Gesamtlauf scheiterte im Trace-Gate (BUG-9) und muss nach diesem Fix aktualisiert und erneut geprüft werden.
- **Aktualisierte Doku/READMEs/TODOs:** Root-`README.md`, `sdlc-plattform/{PROJEKTSTATUS.md,PROJEKTUEBERSICHT.md,PRODUKTKARTE.md,README.md,VERBESSERUNGSPLAN-2026-12.md,catalog.yaml,tasks/{01,05,22,25}-*.md,site/content.py+site/docs/}`, `ACTOR/{README.md,TODO.md,backend/pom.xml}`, `company-brain/README.md`, `company-mcp/{README.md,TODO.md}`, `SpecLab/{README.md,TODO.md}`, `ai-learning/{README.md,PROJECT.md,docs/archiv/TODO.md}`, `Pipeline/{README.md,TODO.md}`, `Lodestar/README.md`, `ReleaseProof/README.md`, `sdlc-contracts/README.md`.
- **Weiterhin offen (Betreiber / Go-live):** GitHub-Billing freischalten, alte Schlüssel rotieren und `refs/pull/*` bereinigen (`ACTOR`/`ai-learning`), Produktions-Secrets/VPS-Rollout/`deploy-command`, Rollenkatalog `Portcullis/catalog/roles.yaml`, externer Pilot, Notion-Freigabe. Kein Produktionsbetrieb nachgewiesen.

## Arbeitsstand 29.12.2026 (Branch-Integration)

- **`company-brain`:** PR [#15](https://github.com/Arnold1307/company-brain/pull/15) wurde nach sechs erfolgreichen Checks per Ruleset-Bypass gemergt; Merge-Commit `d85820a85ab796f982fe39b7cc007ccbd5023bef`. Der Feature-Branch wurde lokal und auf GitHub gelöscht.
- **`sdlc-plattform`:** PR [#21](https://github.com/Arnold1307/sdlc-plattform/pull/21) wurde nach erfolgreichem Workflow-Check per Ruleset-Bypass gemergt; Merge-Commit `1d1be7f2edc3a2d02eda6c919d15a42b20376886`. Der Feature-Branch wurde lokal und auf GitHub gelöscht.
- Diese Merges belegen keinen Produktionsrollout; die offenen Go-live-Grenzen unten bleiben bestehen.

## Arbeitsstand 27.12.2026 (Go-live-Vorbereitung; kein Produktionsbetrieb)

- **Domainlose TLS-Route:** Der VPS-Stack ist lokal auf Caddy 2.11.9 mit Let's-Encrypt-IP-Zertifikaten (ACME-Profil `shortlived`, 160 Stunden) und getrennten Ports 443/8444-8446 umgestellt. Caddy- und Compose-Konfiguration validieren; echte Zertifikatsausstellung, Erneuerung und Erreichbarkeit am VPS sind nicht geprüft. Der Runbook untersagt den direkten `docker compose up --build`-Start, weil er Release-Gates umgehen würde.
- **Digestbasierter VPS-Rollout:** `deploy/vps/deploy-release.sh` verlangt sechs GHCR-Images mit vollständigem SHA256-Digest, führt ausschließlich `docker compose pull` und `up -d --no-build` aus und prüft Lodestar-Health. Fehlende oder nicht digestfeste Images stoppen vor Docker. Der Adapter besteht 4 gezielte Fail-Closed-Tests plus Bash-Syntaxprüfung; ein echter VPS-Rollout ist nicht erfolgt.
- **company-mcp OAuth-Proxy:** Nginx bewahrt nun externen HTTPS-Host und Port; der Entra-Integrationstest prüft die Redirect-URI mit `:8445`. Nginx-Konfiguration und die sechs Tests der OAuth-Integration laufen lokal grün.
- **Deploy-Gates:** `deploy.yml` blockiert `prod` von ungeschützten Refs. Alle vier Service-Repositories haben aktive `main`-Rulesets. SpecLab Gate 3 bekommt jetzt `gate3-ref` (WorkItem-Key, Release-/WorkItem-UUID oder Merge-Commit-SHA) getrennt von der SemVer und verifiziert HTTPS, Antwortreferenz, Gate-Nummer und `approved`; bisherige Übergabe der SemVer war mit dem SpecLab-Vertrag unvereinbar.
- **GitHub-Environments:** `prod` wurde in SpecLab, company-brain, company-mcp und Lodestar eingerichtet: nur geschützte Branches, Reviewer `Arnold1307`, Admin-Bypass aus. Selbstfreigabe bleibt wegen des einzigen verfügbaren Reviewers möglich. Produktions-Secrets und SSH-Zielparameter sind nicht hinterlegt.
- **Go/No-go:** Es gibt noch keinen Aufrufer des Release-Workflows, keinen vollständigen Slipway-Nachweis- und digestbasierten VPS-Aufruf; der Workflow hat weiter den absichtlichen `deploy-command`-Platzhalter. Keine Artefakte wurden publiziert und kein Produktionsdeploy durchgeführt.
- **Branches und PRs (GitHub-Abfrage 27.12.2026, 16:14 CET):**
  - Von den 19 GitHub-Repositories haben 18 ausschließlich `main`; `sdlc-plattform` hat zusätzlich den offenen PR-Branch. In `ai-learning` sind PR [#29](https://github.com/Arnold1307/ai-learning/pull/29) und PR [#30](https://github.com/Arnold1307/ai-learning/pull/30) gemergt; lokales `main` und `origin/main` stehen auf Merge-Commit `b837fb9c8f11e002530c82f9efd5a77f8a1a96cb`. Für PR #30 bestanden Backend, Compose, Frontend, Governance und E2E ([Backend-Run 52121279179](https://github.com/Arnold1307/ai-learning/actions/runs/52121279179), [Frontend-/E2E-Run 52121279243](https://github.com/Arnold1307/ai-learning/actions/runs/52121279243)).
  - Die Remote-Branches `ai-learning/feature/demo` und `ai-learning/prod` waren in `main` enthalten und wurden gelöscht; ein Produktionsrollout erfolgte nicht. Der lokale `ai-learning-demo`-Worktree enthält abweichende uncommittete Änderungen und bleibt zum Schutz dieser Arbeit erhalten.
  - `company-brain/feature/file-presumptions` ist lokal ausgecheckt, zeigt auf denselben Commit wie `main`, hat aber umfangreiche uncommittete Änderungen. Dieser Arbeitsstand wurde weder übernommen noch gelöscht.
  - `sdlc-plattform`-PR [#21](https://github.com/Arnold1307/sdlc-plattform/pull/21) bleibt offen auf `copilot/foundry-attestation-gate` (HEAD `048be095c5f03441b768e076a9d73c3ab5fa5f7f`): der Workflow-Check ist grün ([Run 52127635595](https://github.com/Arnold1307/sdlc-plattform/actions/runs/52127635595)), GitHub verlangt aber weiterhin Review (`REVIEW_REQUIRED`). Merge und Branch-Löschung bleiben bis zur Freigabe blockiert.

## Arbeitsstand 26.12.2026 (lokale Prüfungen)

- **Arbeitsverzeichnisse:** 19 eigenständige Repos plus `ai-learning-demo` als zusätzlicher Worktree (20 Verzeichnisse). Lokale Änderungen verteilen sich auf 19 Arbeitsverzeichnisse: Toolchain-Pins, Governance-Workflows, kommentierte lokale Secret-Platzhalter, Sicherheits-Regressionstests und die vorherigen Produkt-/Dokumentationsänderungen. Nichts wurde committet oder gepusht.
- **`ai-learning`-Worktree:** `main` steht lokal auf `fe8b101`, `feature/demo` auf `07b591f`; die Branches sind nicht gleichauf (`main` hat 3, `feature/demo` 6 exklusive Commits). Die Behauptung vom 25.12., beide stünden auf demselben Commit, war falsch. Es wurde keine Zusammenführungsrichtung angenommen.
- **Frische lokale Prüfungen:** Ketten-Demo unter Python 3.12 erfolgreich (26 Ereignisse, 0 Vertragsbefunde); Golden-Path-Tests 56/56; Plattform-Skripttests 98; neun Phasenwerkzeuge 245 Tests, Lodestar 2, Prüfstand 410 Tests plus 85 Subtests, ReleaseProof 75, `sdlc-contracts` Python 559, Java 59 und Outbox 22 Tests. `Foundry` 19 Tests; Toolchain-Doctor und CI-Lint ohne Befunde in allen 20 Verzeichnissen. Portcullis findet in den sechs Apps und im Demo-Worktree keine nicht erlaubten Standardwerte. Slipway prüft die geänderten Migrationen aller sechs Apps ohne Befunde. `ACTOR` Backend 314 Tests; `SpecLab` Backend 843; `company-mcp` Backend 621 (2 übersprungen). Die Frontends von `ACTOR`, `SpecLab` und `company-mcp` bestanden ihre jeweiligen Tests und Builds/Lint-Prüfungen. `ai-learning` Backend-`mvn verify`: 1.617 Tests, 0 Fehler, 21 übersprungen; Frontend 539 Tests. Der Website-Anfrage-Dienst bestand 11 Tests.
- **`company-brain`:** Die anfänglichen Integrationstestfehler kamen von Bare-Test-Repositories, die ohne explizites `--git-dir` angesprochen wurden. Test-Helfer wurden angepasst; zusätzlich behandeln Drift-Prüfung und MCP-Dateikontext fehlende Kataloge/Quellen beziehungsweise Pfad-Fallbacks. Finales Backend-`mvn verify` erfolgreich (361 Tests, JaCoCo-Schwellen erfüllt); Frontend-Check erfolgreich (TypeScript, ESLint, 112 Tests).
- **Anwendungs-Gates:** Neue Workflows in `ACTOR`, `SpecLab`, `company-brain`, `company-mcp`, `ai-learning`, `Lodestar` und im `ai-learning-demo`-Worktree rufen Foundry (`lint-ci`), Portcullis (`scan`) und Slipway (`migrations --since`) auf. Werkzeug-Repositories und Actions sind auf Commit-SHAs gepinnt. Die Werkzeuge wurden über dieselben Git-Commit-URLs installiert und an `ai-learning` ausgeführt; alle drei Gates waren grün. Die sieben Workflow-Dateien wurden geparst. Da die Änderungen nicht committet/gepusht sind, gibt es dafür noch keinen GitHub-CI-Lauf.
- **Golden-Path-Zugang:** `GH_MULTI_REPO_TOKEN` ist als Actions-Secret in `sdlc-plattform` gesetzt. Der Token konnte `Arnold1307/ACTOR` lesen; sein Berechtigungsumfang ist im GitHub-Konto hinterlegt, nicht im Secret auslesbar.
- **Passwort-Fail-Closed:** `ai-learning` verweigert nun zusätzlich ein Standard-Flyway-Passwort im Produktionsprofil; Regressionstest grün. `company-mcp`'s vorhandener Produktionsvalidator deckt den Flyway-Owner bereits ab; dafür wurde ein gezielter Regressionstest ergänzt. Bewusste Entwicklungs-/Demo-Platzhalter sind mit überprüfbarem Grund markiert und werden durch `portcullis:allow` dokumentiert.
- **Toolchain:** Versionsdateien passen zu den jeweiligen CI-Versionen. `ai-learning` hat Java 27, die Website Node 22 separat von der Frontend-Version Node 26; `sdlc-plattform` und der Kettenlauf nutzen Python 3.12. README, INTRODUCTION und PROJECT stimmen mit der Java-27-Anforderung überein. Mit Temurin 27.0.1.1 lokal verifiziert: Backend-`mvn verify` erfolgreich (3.232 Tests, 0 Fehler, 42 übersprungen).
- **GitHub Actions:** Das neueste abgerufene Ergebnis auf `main` war in allen 19 Repositories erfolgreich; darunter waren auch Pages- und Graph-Update-Workflows. Ältere Fehlläufe/Abbrüche existieren in einigen Verläufen. Diese Remote-Ergebnisse prüfen nicht die uncommitteten lokalen Änderungen.
- **Grenzen:** `sdlc-plattform`-Katalog und Ereignisregister ohne Fehler; der Katalog meldet weiterhin offene Owner-Angaben. Der Kettenlauf ist synthetisch und belegt weder produktiven Deploy noch externe Nutzung. Betreiberzugänge für Schlüsselrotation, GitHub-Referenzbereinigung und VPS/DNS sowie ein externer Pilot bleiben außerhalb der lokalen Umsetzung.

## Arbeitsstand 25.12.2026 (Git-Prüfung, Korrektur zum 23.12.)

- **Committet:** Der Stand vom 23.12. liegt als `2efc55c` auf `origin/main`. Die Angabe "lokal, nicht committet" im Abschnitt 23.12. war zum Zeitpunkt der Prüfung veraltet.
- **sdlc-contracts:** Der Commit `2b24e52` (Ereignis-Prüfung und Zustellung, Phasenwerkzeug-Schemas) liegt auf `origin/main`. Die Angabe "unveröffentlicht" aus dem Abschnitt 23.12. ist damit überholt. Am 24.12. kam `7716d75` dazu: `commons-compress` in `java-outbox` auf 1.28.0 gepinnt.
- **Arbeitsbäume:** Alle 20 Arbeitsverzeichnisse im Workspace hatten am 25.12. keine uncommitteten Änderungen.
- **Letzter Stand einzelner Anwendungen:** `ai-learning` auf `3638209` (25.12., Doku nach P0 und Landingpage). `ai-learning-demo` ist ein Git-Worktree auf Branch `feature/demo`; die damalige Annahme, beide stünden auf demselben Commit, wurde am 26.12. widerlegt.
- **Remote-Namen:** Der Ordner `Pipeline` zeigt auf das GitHub-Repo `Arnold1307/Pruefstand`. Ob das bewusst ist, ist nicht geklärt.
- **Nicht neu geprüft:** Die Testzahlen (243 Phasen-Tests, 420 Contracts-Tests) und der Kettenlauf stammen aus dem Stand vom 23.12. und wurden am 25.12. nicht erneut ausgeführt.

## Arbeitsstand 23.12.2026 (Stand bei Erstellung "lokal, nicht committet"; committet als `2efc55c`, siehe 25.12.)

- **Neun Phasenwerkzeuge haben Code** (Keystone, Foundry, Crucible, Aegis, Slipway, Sentinel, Phoenix, Portcullis, Tidemark): Kommandozeile, GitHub Action, Demo, zusammen 243 Tests lokal grün. Das löst die Zurückstellung vom 13.12. ab, siehe Nachtrag in [ADR-005](adr/ADR-005-phasenprojekte.md). Noch kein Nutzer außerhalb des Workspace.
- **Kettenlauf** `chain-demo/run.py`: eine erfundene Änderung durch alle neun Werkzeuge, 26 Ereignisse, 0 Vertragsverstöße.
- **sdlc-contracts:** zehn neue Payload-Schemas mit Fixtures und `sdlc-events check|send`; Python-Tests 420 grün, unveröffentlicht.
- **CI-Härtung:** Actions in den Repos auf Commit-SHAs gepinnt, fehlende Token-Rechte ergänzt, nicht vorhandener Tag `trivy-action@0.33.1` ersetzt.
- **Golden Path:** aufgeteilt; das Secret `GH_MULTI_REPO_TOKEN` braucht nur noch Lesezugriff auf ACTOR, die übrigen Repos sind öffentlich.
- **Plan:** [VERBESSERUNGSPLAN-2026-12.md](VERBESSERUNGSPLAN-2026-12.md)

## Stand 22.12.2026 (Security-Härtung, Open-Source-Grundlagen, VPS-Go-Live-Stack & Public-CIs)

- **Open Source & GitHub-Sicherheit:** (Lizenz überholt: Seit 31.12.2026 gilt „Alle Rechte vorbehalten“ statt MIT, siehe `LICENSE`.) Alle 19 SDLC-Repos tragen jetzt eine MIT-`LICENSE` (Arnold Krieger, 2026) und eine `SECURITY.md` mit privatem Meldeweg. Nach Historienprüfung (keine `.env`- oder Private-Key-Dateien in der Historie) wurden **17 Repos öffentlich geschaltet** und **GitHub Private Vulnerability Reporting (`PVR=ON`)** aktiviert (`SpecLab`, `company-brain`, `company-mcp`, `Lodestar`, `Pruefstand`, `ReleaseProof`, `sdlc-contracts`, `sdlc-plattform`, `Aegis`, `Crucible`, `Foundry`, `Keystone`, `Phoenix`, `Portcullis`, `Sentinel`, `Slipway`, `Tidemark`).
- **Secret-Bereinigung (`ai-learning`, `ACTOR`):** Alte `.env` / `backend/.env` wurden per `git filter-repo` aus allen Branches entfernt und lokal synchronisiert; beide Repos bleiben bewusst **privat**, bis die alten Schlüssel rotiert und GitHubs gecachte `refs/pull/*` bereinigt sind. Der `sk-ant-...`-Treffer in `company-mcp` `EmbeddingConfigTest` wurde als Test-Platzhalter bestätigt.
- **Security- & Quickstart-Härtung aller 6 Anwendungs-Repos:**
  - **`SpecLab` (`21e80bf`, `32f2c59`):** PR #36 (Triage, Zyklen, Teilaufgaben, Roadmap, Board-Spaltennamen, V34–V38) und PR #37 (`SPECLAB_SECURE_COOKIES=true`, Pflicht-`SPECLAB_DB_PASSWORD`, `SPECLAB_DEMO_SEED=false` Opt-in, HSTS, `SECURITY.md`, `LICENSE`) in `main` gemergt; Standalone-Produktions-Overlay (`compose.prod.yml`, `Caddyfile.prod`, `scripts/backup.sh`, `docs/production-deploy.md`).
  - **`company-mcp` (`bff8ba5`, `cb7e909`, `53c05c7`):** `Secure`/`SameSite=Lax` für Session- und CSRF-Cookie (`COMPANY_MCP_SECURE_COOKIES=true`), `application-prod.yml` (Swagger/OpenAPI in `prod` aus), HSTS in `frontend/nginx.conf`, Loopback-Compose-Ports, `.env.example`, Test-Isolation in `RunCostIntegrationTest`/`AuditApiIntegrationTest` sowie `npm audit --omit=dev` in CI.
  - **`company-brain` (`90d26e3`, `5229072`):** `ProductionSecurityGuard` (blockt `openbrain` & fehlenden `ENCRYPTION_KEY` in `prod`) und `Referrer-Policy`/`Permissions-Policy` in `SecurityConfig`.
  - **`Lodestar` (`ea9ee91`, `1cfc3cd`):** Pflicht-`LODESTAR_DB_PASSWORD` ohne Leer-Fallback, Loopback-Compose-Ports, `.env.example`, `LODESTAR_DEV_PASSWORD` im CI-Compose-Check.
  - **`ai-learning` (`b500bce`):** `server_tokens off` + HSTS in `frontend/nginx.conf`, `ProductionSecurityGuard` + Pflicht-Secrets in `application-prod.yml`.
  - **`ACTOR` (`228fd6a`, `d5a139a`, `6d53741`):** konfigurierbare CORS-Patterns (`ACTOR_CORS_ALLOWED_ORIGINS`), Sicherheitsheader, neutrale Mail-Defaults, getrackte `docker-compose.yml` mit Loopback-Ports, Non-Root-`USER actor` in `backend/Dockerfile` und `backend/.dockerignore`.
- **Turnkey VPS-Deployment (`sdlc-plattform/deploy/vps/`, `024592d`):** `compose.prod.yml` + `Caddyfile` (Auto-Let's-Encrypt-TLS, HSTS, Edge-Block für `/actuator/*` & Swagger), `.env.prod.example`, `backup.sh`/`restore.sh` und 5-Minuten-Runbook `README.md` für `SpecLab`, `company-brain`, `company-mcp` und `Lodestar`; lokal mit `docker compose config -q`, `caddy:2-alpine caddy validate` und `bash -n` verifiziert.
- **GitHub Actions (live nach Public-Umschaltung):** `SpecLab` (`51158990928`), `Lodestar` (`51159954828`), `Pruefstand` (`51147701403`), `ReleaseProof` (`51147708031`) und `sdlc-contracts` (`50737944130`) komplett grün; `company-mcp` (`51160151455`) Backend (614/614), Frontend und Trivy grün (Docker/E2E-Job läuft); `company-brain` (`51151278068`) läuft.

## Arbeitsstand 19.12.2026 (lokale Änderungen, nicht gepusht)

- **Transaktionale Outbox-API (`sdlc-contracts`):** `JdbcOutboxStore.enqueue(Connection, entry)` schreibt über die Transaktion des Senders; Aufrufer behalten die Verbindungshoheit. Commit-, Rollback- und Autocommit-Schutztests bestehen. `java-outbox` ist lokal auf 0.3.0 angehoben, nicht veröffentlicht.
- **Event-Verträge und IDs:** Neue Release-Events verwenden `service@semver` und `service`; version-only IDs bleiben während der Migration schema-valid. `task.handoff` verwendet nun `task_ref`. Der Deploy-Workflow prüft Service-/Versionsformat und erzeugt die dienstbezogene ID.
- **Snapshot-Synchronisierung:** `tools/sync_event_snapshots.py` aktualisierte Lodestar- und SpecLab-Snapshots auf den vorhandenen Contracts-Commit. `--check --source-commit <SHA>` ist grün; beide Verbraucheränderungen sind lokal und uncommitted.
- **Feed-Gate:** Der Service-Filter sucht nun rückwärtskompatibel in `source.system` oder `payload.service`; Integrationsprüfung `EventStoreIntegrationTest` 23/23. In `sdlc-contracts/docs/feed-konsument.md` sind Funktion/Mandantentrennung, Produktionslast, Live-Alarm und Konsumentenbetrieb als Go/No-go-Gates festgelegt. Live-Scrape und produktionsnahe Lastmessung bleiben offen, daher keine Produktionsfreigabe.
- **Governance:** Statusbelegregeln stehen in `docs/status-governance.md`; Event-Flow und Register unterscheiden lokale Implementierung, CI und Produktionsnachweis. Der Testcontainer-Benchmark bleibt ein lokaler Messwert.
- **Verifikation:** Contracts Python-Tests 385/385; `java-outbox` Maven-Tests 22/22; Plattform-Skripttests 67/67; Event-Registry-Tests 14/14; company-mcp `EventStoreIntegrationTest` 23/23; Snapshot-Synchronisierung, Workflow-Prüfung und `git diff --check` erfolgreich. GitHub-CI und Produktionszustand wurden nicht abgefragt.
- **Worktree:** Änderungen liegen lokal in `sdlc-contracts`, `sdlc-plattform`, `company-mcp`, `Lodestar` und `SpecLab`. Keine Commits oder Pushes für diesen Arbeitsstand.

## Arbeitsstand 18.12.2026 (lokal, Laufzeit-Abnahme offen)

- **WS-24 company-mcp Feed:** Cursorbasierter, mandantengebundener `GET /api/v1/events`-Endpunkt, tenant-scoped Lesescopes, persistente Poller-Metriken und zentrale Alarmregel; getestete Java-/Python-Beispiele ergänzt.
- **Nachweis:** Gezielte Feed-/Token-Tests: 32 grün. `company-mcp/backend mvn -B verify`: 610 Tests, 0 Fehlschläge, 0 Fehler, 2 übersprungen; `BUILD SUCCESS`. Separate Messung mit 1 Mio. Ereignissen/`limit=500`: p95 4,67 ms im lokalen PostgreSQL-16-Testcontainer, keine Produktionsmessung.
- **Contracts:** Java-Client 3 Tests, Python-Client 4 Tests, bestehendes Java-Paket 59 Tests, Python-Paket 252 Tests und Schema-Fixtures 104 Tests grün; neuer Client-Testjob in der lokalen CI-Konfiguration.
- **Lodestar/SpecLab-Integration (lokal):** SpecLab bietet `POST /api/integrations/lodestar/events` mit idempotentem Inbox-Ledger, projektgebundenem Scope `idea:import` und PO-Prüfung; `idea.accepted` legt Work Item plus DRAFT-Spec transaktional an, `idea.rejected` wird quittiert. SpecLab-Integrationstests: 5 grün. Lodestar erzeugt die Payload-Felder gemäß Vertrag; 13 Integrationstests grün. Vorläufige Payload-Schemas/Fixtures liegen in `sdlc-contracts` (`036bfe5`); versionierte Snapshots werden in beiden Consumer-CIs geprüft. Live-Ende-zu-Ende-Zustellung bleibt mangels `LODESTAR_HANDOFF_URL` offen; WSJF und Portcullis-Anbindung ebenfalls.
- **Dokumentation:** Feed-Konsumentenleitfaden, Metrikvertrag, Alarm-Runbook und Event-Flow-Abgleich aktualisiert; `sdlc-contracts`-Vertragsversion bleibt 2.2.0.
- **Worktree:** Die vorherigen Lodestar-, SpecLab-, Contracts- und Statusänderungen sind lokal committed; neue CI-Snapshots/-Prüfungen in Lodestar und SpecLab sind uncommittet. `sdlc-plattform/harnesses/` bleibt ungetrackt und unangetastet. Nichts wurde gepusht; GitHub-CI-Läufe wurden am 18.12. nicht live abgefragt.
- **Offen:** Live-Scrape und Alertmanager-Zustellung; GitHub-CI wurde nicht live abgefragt. Produktive Performance ist nicht nachgewiesen. Lodestar ist erst teilweise umgesetzt; Keystone, Foundry, Crucible, Aegis, Slipway, Sentinel, Phoenix, Tidemark und Portcullis bleiben überwiegend Entwürfe.

## Aktueller Stand 14.12.2026 (CI grün, Branches bereinigt, ReleaseProof veröffentlicht)

- **Branches & PRs bereinigt (13./14.12.2026):** Alle SDLC- und Portfolio-Repos synchron auf `main`, Dependabot-Updates gemergt, `drive-to-company` PR #11 gemäß Java-25-LTS-Regel geschlossen; `blog` von ungenutztem `data-init` bereinigt und Freeze-Regel auf ReleaseProof (3 bezahlte Piloten) umgestellt.
- **`SpecLab` (`5dbacb0`):** `feat/ws25-teil-a-approved-by` gemergt, `de.sdlc:sdlc-contracts:2.2.0` nach `backend/libs/maven-repo` vendoriert; GitHub Actions CI (`49233446840`) komplett grün (`backend` 779 Tests, `maven-security`, `frontend` 238 Tests, `e2e`, `docker`).
- **`ACTOR` (`9a8de2f`):** `POST /api/v1/tasks` ordnet `sprintId` zu und prüft Teammitgliedschaft (`TeamSecurity.canAccessSprint`); GitHub Actions CI (`49233271974`) komplett grün (Frontend, Backend inkl. Testcontainers-ITs, Docker Build).
- **`company-brain` (`d782f3a`):** OS-Upgrade im Runtime-Dockerfile schließt `CVE-2026-136270` (`glibc`); GitHub Actions CI (`49233304947`) komplett grün (`image-scan` 0 HIGH/CRITICAL).
- **ReleaseProof** (damaliger Repository-Name `nachweis`, privat, `2ec8575`): Eigenständiges Python-CLI & Composite GitHub Action für Lückenbericht und `sdlc-evidence/v1`-Release-Nachweis; GitHub Actions CI (`49233734069`) grün (`test` 42/42 + Demo, `action-smoke`).
- **ADR-005 (10 Phasenprojekte):** Damals zurückgestellt; seit 22.12. abgelöst, siehe oben.
- **Offen in CI:** `sdlc-plattform` `golden-path.yml` braucht ein feingranulares Read-Only-PAT im Repo-Secret `GH_MULTI_REPO_TOKEN`.

## Stand 12.12.2026 (Portfolio-Bereinigung)

- **Pontix und `pons` entfernt (ADR-002, revidiert):** `pons` war ein Duplikat von Pontix (gleicher Commit `b42a964`, Remotes `Arnold1307/pons` und `Arnold1307/veritas`). Beide lokalen Klone und ihre drei Git-Worktrees sind gelöscht. Sicherung unter `C:\Develop\_archiv`: `pontix-20261212.bundle` und `pons-20261212.bundle` (alle Branches, inkl. des ungepushten Commits `6448cce` auf `fix/sdlc-contracts-proposal`), Arbeitskopien als `.tar.gz` (mit lokaler `.env`) und der unkommittierte Pontix-Diff. **Offen:** beide GitHub-Repos archivieren.
- **SpecLab:** `PontixFactorySpecValidator`, die Properties, der Test und die Variablen `SPECLAB_PONTIX_VALIDATOR_*` (in `application.yml`, `.env.example`, `docker-compose.yml`) sind entfernt; `FactorySpecValidatorConfig` liefert nur noch die lokale Strukturprüfung.
- **Übersichtsseite:** `sdlc-overview` (lokales Repo ohne Commit und Remote) nach `sdlc-plattform/site/` verschoben; Inhalte ohne Pontix neu gebaut.
- **Doku:** ADR-001 (Skills in company-mcp) und ADR-002 (nur ACTOR) revidiert, Register neu erzeugt; Produktkarte, Projektübersicht, Glossar, Katalog (`pontix` → `archiviert`), `check-no-provider-keys.sh` sowie die laufenden Specs und Aufgaben nachgezogen. Datierte Pläne, Reviews und Changelog-Einträge bleiben als Historie unverändert.
- **Portfolio danach:** 8 Repos mit je einer Aufgabe (siehe `PRODUKTKARTE.md`).

## Aktueller Stand 02.12.2026 (Abschluss Phase 2: Restfunktionen, WS-11, Golden Path & WS-23 Live-Nachweis)

- **`company-brain` (Agenten-Webhooks & durchsuchbare Uploads inkl. PDFBox):**
  - **Migration `V22__agent_webhook_and_upload_search.sql`:** `agent_definition.webhook_secret_enc` (`TokenCipher` via `EncryptionKeyProvider`) sowie Tabelle `upload_chunk` mit generiertem `tsvector('german', content)`-Feld, GIN-Index (`upload_chunk_tsv_idx`) und Owner-Index.
  - **Signierte Agenten-Webhooks:** `POST /hooks/agents/{token}` (`AgentWebhookController`, erlaubt in `SecurityConfig` ohne Session, während Setup mit `503` durch `SetupGuardFilter` blockiert). Konstantzeit-HMAC-SHA256-Prüfung (`X-Agent-Signature-256: sha256=<hex>`), Rate-Limit (`10/min` → `429 AGENT_WEBHOOK_RATE_LIMITED`), Secret-Maskierung durch `SecretScanner`, Einmalanzeige und Rotation (`POST /api/agents/{id}/webhook-secret/rotate`) sowie UI in `AgentsPage.tsx`.
  - **Durchsuchbare Ad-hoc-Uploads & PDFBox:** `PdfBoxTextExtractor` (`org.apache.pdfbox:pdfbox:3.0.8`, max. 200 Seiten / 500 000 Zeichen), `UploadChunker` (`1200` Zeichen, `120` Überlappung), `GET /api/context/uploads/search?q=...` (strikte Owner-Isolation), Chat-Kontext-Anbindung auch für extrahierte PDFs (`ChatContext`) sowie Suchfeld & Chunk-Anzeige in `ContextPage.tsx`.
  - **Nachweis `company-brain`:** `mvn -B verify` grün — **440** Surefire-Unit-/Architekturtests (`ArchitectureTest` inkl. Spring Modulith & ArchUnit, 0 Fehler, 1 pre-existing übersprungen in `DriftEvalProfileTest`), **354** Failsafe-Integrationstests (0 Fehler, 0 übersprungen), JaCoCo `>= 85 %` Line Coverage über 325 Klassen erfüllt (`BUILD SUCCESS`). Frontend `npm run check` (`tsc -b`, `eslint --max-warnings 0`, Vitest **31 Dateien / 102 Tests**) und `npm run build` grün.
- **`sdlc-contracts` (Contract-Erweiterung & Hygiene):**
  - Neues vorläufiges Payload-Schema `schemas/payloads/skill-publish-requested.payload.schema.json`, gültiges Event-Fixture `fixtures/events/valid/skill-publish-requested.json` und Registry-Test in `python/tests/test_event_fixtures_registry.py`; `tests/test_event_fixtures.py` nach `tests/test_root_event_fixtures.py` umbenannt (keine pytest-Kollision mehr).
  - **Nachweis `sdlc-contracts`:** `python -m pytest tests python/tests -q` (**279 passed**), `python/` (`236 passed`), `mvn -B -f java/pom.xml test` (**56 passed**).
- **`company-mcp` (WS-11 `skill.publish_requested` & `tpr_regression_run`):**
  - **Migration `V29__regression_run.sql`:** Mandantenisolierte Tabelle `tpr_regression_run` (`FORCE ROW LEVEL SECURITY`, `GRANT ... TO tpr_app`).
  - **Ereigniskette & Regression:** `SubmissionService` (`SubmissionSubmitted`) → `SkillPublishRequestedPublisher` → `EventStoreService` (`model.changed` + `skill.publish_requested` → `RegressionTriggerStoredEvent`) → `RegressionTriggerListener` → `RegressionRunService` (Drop-Schwelle `0.03`, Kostenlimit `20 EUR`, `CURATOR`/`PLATFORM_ADMIN`/`ADMIN`-Override mit Pflichtbegründung und Audit-Eintrag über `RegressionController` `/api/v1/regressions*`).
  - **Nachweis `company-mcp`:** `mvn -B test` grün — **502** Tests (0 Fehler, 1 pre-existing übersprungen in `GatewayLatencyBenchmarkTest`, inkl. `RegressionRunServiceTest` 3/3 und `RegressionTriggerIntegrationTest` 2/2 gegen PostgreSQL/RLS).
- **Prüfstand (`Pipeline`) & Golden Path (`Prüfstand → company-brain`):**
  - `Pipeline/.gitignore` ignoriert tägliche Replay-Artefakte `eval/replay/out/*.json` (Baseline `2026-11-10.json` und `latest.json` bleiben getrackt); `pruefstand.brain_review` nutzt nun `cli_span("pruefstand-brain-review")` zur `TRACEPARENT`-Weitergabe (`362 passed, 72 subtests passed`, sauberes `git status`).
  - `golden-path/steps/review.py` & `run.py` verdrahten `run_brain_review` (`review.company_brain`, `test_review_runtime.py`: **45 passed**); vollständiger Live-Lauf `2026-12-02T083723Z-c35f95df` (`trace_id=c35f95dfc5d14410b9ff9675ea3fd70a`) grün inkl. `--check-trace` mit allen **5 Diensten** in Tempo (`['actor', 'company-mcp', 'open-brain', 'pruefstand', 'speclab']`, `missing=[]`) und `wiki.updated` `eventDelivery: "sent"`.
- **WS-23 Live-Nachweis Alertmanager (`observability/NACHWEIS.md`):**
  - Fehlerhafte leere Secret-Verzeichnisse unter `observability/alertmanager/secrets/` durch echte Git-ignorierte Secret-Dateien ersetzt; Alertmanager (`:9093`) stellte im gemeinsamen Stack `alert.firing` (`SLO_*` sowie `SdlcLiveProbe` um `08:36:22Z`) und nach Auflösen auch `alert.resolved` (`SdlcLiveProbe` um `08:41:22Z`, identische `trace_id=904cf9faa012edd7ce5ff5f3760cf9c0`) authentifiziert in `company-mcp` `sdlc_event` zu. Live-Event `model.changed` auf `:8084` erzeugte `tpr_regression_run` (`PASSED`).
- **Stand 02.12.2026 (Vorlauf vor Phase 2 — bereits gepusht: `company-brain` `7b8c493`, `Pipeline` `88f6d22`, `sdlc-plattform` `ad60f1d`):**

- **`company-brain` (`7b8c493` auf `origin/main`):**
  - **Einrichtungs-Assistent (Reload/Auth-Fix):** `GET /api/setup` bleibt in `GitLabConnectionFilter` erreichbar (auch nach Schritt 1 ohne persönlichen GitLab-PAT) und liefert `adminAuthenticated`. Auf `/einrichtung` (Schritte 2–4) fragt `SetupPage` beim Reload ohne Sitzung explizit über „Code übernehmen“ nach dem Einrichtungscode (`X-Setup-Code`) statt beim Tippen oder durch `403` festzulaufen.
  - **`docgen`-Modul („Doku aus Code“) & `codePaths`:** Flyway `V21__doc_run.sql` (`doc_run`, `doc_run_file`, `doc_summary`, `docgen_daily_usage`), Katalog-Erweiterung um `codePaths` inkl. `GitCliReader`-Sparse-Checkout, Multi-File-Batch-Publisher (`PublishBatchProposal`) mit `GitWriteGate`-konformer Ein-Datei-Staging-Schleife, Prompts (`docgen-{summarize,spec,tech,change}.v1.md`), Modul `dev.openbrain.docgen` (`/api/doc-runs*`), Konfliktschutz (`409 DOCGEN_CONFLICT` für manuelle Vault-Notizen ohne `generated: true`), ZIP-Export und React-Oberfläche (`/doku`, `/doku/:runId`, zweispaltiger `DocDiffView`, „Erweitert“-`Code-Pfade`-Feld im Quellen-Setup).
  - **Merge-Request-Prüfung (`review`) & OTLP-Compose:** `POST /api/reviews/merge-request` mit `X-Company-Brain-Token` (`COMPANY_BRAIN_SERVICE_TOKEN`); OTLP-Autoexport im eigenen `docker-compose.yml` abgeschaltet (`OTEL_TRACES_EXPORT_ENABLED=false`, `OTEL_METRICS_EXPORT_ENABLED=false`), im Golden Path explizit gesetzt (`golden-path/compose.yml`).
  - **Nachweis `company-brain`:** `mvn -B verify` grün — **426** Surefire-Unit-/Architekturtests (`ArchitectureTest` inkl. Spring Modulith & ArchUnit, 0 Fehler, 1 übersprungen), **351** Failsafe-Integrationstests (0 Fehler, 0 übersprungen, Testcontainers PostgreSQL 17/`pgvector`), JaCoCo `>= 85 %` Line Coverage über 317 Domain-/Application-Klassen erfüllt (`BUILD SUCCESS`). Frontend `npm run check` (`tsc -b`, `eslint --max-warnings 0`, Vitest **29 Dateien / 100 Tests**) und `npm run build` grün.
- **Prüfstand (`Pipeline` / `Arnold1307/Pruefstand`, `88f6d22` auf `origin/main`):**
  - Lokaler Klon unter `Pipeline/` wiederhergestellt. Neues Modul `src/pruefstand/brain_review.py` + CLI `pruefstand-brain-review` sowie Opt-in-Verdrahtung in `integrations.py`, `integrated_cli.py` und `action_runner.py` (`COMPANY_BRAIN_URL`, `COMPANY_BRAIN_TOKEN`, `COMPANY_BRAIN_SPEC_REFS`).
  - Fail-closed-Schranken vor jedem HTTP-Transfer: leere Diffs (`DIFF_REQUIRED`), `> 200 000` Zeichen (`DIFF_TOO_LARGE`) und Secret-Indikatoren inkl. `glpat-`-Muster (`SECRET`), kein Redirect-Token-Forwarding (`_NoRedirect`), HTTPS-Zwang (Loopback-HTTP erlaubt), Schema-v2-Konvertierung (`brain_reasons_to_findings`).
  - **Nachweis `Pipeline`:** `python -m pytest tests -q` grün — **361 bestanden, 72 Subtests** (`test_brain_review.py` + vollständige Bestandssuite).
- **Live-Docker-Start & Proben (`http://localhost:8080`):**
  - `company-brain` über `docker compose up -d --build --wait` (`company-brain-app-1`, `company-brain-db-1` healthy). `/actuator/health` meldet `UP`, `GET /api/setup` liefert `200` mit `"adminAuthenticated": false`, Container-Logs zeigen **0 OTLP/`localhost:4318`-Fehler**, `POST /api/reviews/merge-request` ohne Token liefert `401 UNAUTHENTICATED`, und `python -m pruefstand.brain_review` gegen `http://localhost:8080` liefert bei sauberem Diff die strukturierte Antwort `SETUP_REQUIRED` (Exit 2, frische DB) sowie bei Secret-Diff lokales fail-closed `SECRET` ohne Server-Aufruf (Exit 2).
- **Aufgeräumt:** Veraltete lokale Backup-Branches `wip/stash-foreign-session-2026-11-06` (`SpecLab`) und `wip/stash-drift-findingopened-2026-11-06` (`company-brain`) gelöscht. Beide Repos stehen sauber auf `main`.
- **Verifikation `sdlc-plattform`:** `scripts/tests` + `golden-path/tests` **111 bestanden**, `catalog-check.py` OK (12 Einträge, 0 Fehler), `event-registry-check.py` OK (20 Typen), `check-fixtures.py` Exit 0; `observability/runbooks/company-brain.md` aktualisiert.

## Historischer Stand 29.11.2026

- **company-brain, Merge-Request-Prüfung (lokal, nicht committet):** `POST /api/reviews/merge-request` mit Header `X-Company-Brain-Token`. Der Endpunkt bleibt während der Einrichtung offen. `ok: true` nur, wenn Specs oder Fachnotizen gefunden wurden und kein belegtes Konfliktzitat vorliegt. Sonst `ok: false` (`SPEC_CONFLICT`, `NO_MATCHING_KNOWLEDGE`, `SETUP_REQUIRED`, `AI_UNAVAILABLE`, `UNVERIFIED`, `SECRET`). Die Pipeline ruft den Endpunkt noch nicht auf. Modul `review`. Begriffe in `company-brain/CONTEXT.md`, Start und Variablen in `company-brain/README.md` und `.env.example`.
- **OTLP im eigenen company-brain-Compose (lokal, nicht committet):** Trace- und Metrik-Export sind aus (`OTEL_TRACES_EXPORT_ENABLED`, `OTEL_METRICS_EXPORT_ENABLED`). `localhost:4318` im Container ist kein Collector. `OTEL_EXPORTER_OTLP_ENDPOINT` nicht auf eine Trace-URL setzen, weil Micrometer daran `/v1/metrics` hängt. Der Golden Path setzt für company-brain `OTEL_TRACES_EXPORT_ENABLED=true` und die Trace-URL des Collectors (`golden-path/compose.yml`). Prometheus bleibt der Metrikpfad.
- **Arbeitskopie:** Geändert sind `company-brain` und `sdlc-plattform` (`golden-path/compose.yml` und die Doku dazu). Die übrigen sieben Repos sind davon unberührt. Der Git-Satz weiter unten gilt für den `data-init`-Stand davor.
- **Lokales `data-init` in allen neun Repos:** Eigenständiges Spring-Boot-Modul. Ein Start schreibt drei Benutzer, drei unterschiedliche Szenarien und die zugehörigen lokalen Sätze nach `../../data-init/<projekt>` (eigener Ordner je Projekt unter `data-init` neben den Projekten, ohne führenden Punkt). Ein zweiter Start auf dasselbe Verzeichnis behält dieselben Identitäten. Die Profile `prod`, `production` und `kubernetes` werden abgelehnt. Pipeline, sdlc-contracts und sdlc-plattform schreiben nur Dateien, ohne Datenbank. Start: `mvn -f data-init/pom.xml spring-boot:run`.
- **Keine Pipeline:** kein GitHub-Actions-Job, kein Deploy, kein Golden-Path-Dienst. `V2__seed_testdata.sql` und `DemoDatenSeeder` (Profil `demo`) bleiben unverändert.
- **Nachweis `data-init`:** je Repo Surefire `DataInitSeedTest` 3/3 und zwei Starts mit Exit 0 und denselben Identitäten. Die vollen Produktsuiten vom 26.11. wurden dafür nicht erneut gefahren.
- **Commits `data-init` auf `origin/main`:** ACTOR `b0d4d9a`, ai-learning `e03e3c5`, company-brain `5174619`, company-mcp `650e932`, Pipeline `84bdf1e` (`Arnold1307/Pruefstand`), Pontix `d572198` (Remote bleibt `Arnold1307/veritas`), sdlc-contracts `befd8e0`, sdlc-plattform `fbafeb5`, SpecLab `358ce94`.
- **Gateway-Alias `test` (company-mcp `427e881`, in `650e932` enthalten):** Das Spring-Profil `test` schaltet die vorbereiteten Antworten nicht mehr ein. Aktiv nur mit `gateway.test-mode.enabled=true`. Die Profile `prod`, `production` und `kubernetes` sperren den Alias auch dann. Die JSON-Dateien liegen unter `backend/src/test/resources/gateway/fixed-replies/` und nicht im Laufzeit-Jar. `application-test.yml` setzt den Schalter für die Testsuiten.
- **Nachweis dazu:** `TestResponseCatalogTest` 7/7, `GatewayStreamingTest` 7/7, Pipeline `GitHubActionContractTests` 4/4.
- **Unverändert gelassen:** Die Branches `wip/stash-foreign-session-2026-11-06` (SpecLab) und `wip/stash-drift-findingopened-2026-11-06` (company-brain) bleiben lokal.
- **Nur festgehalten, nicht umgesetzt:** ein gemeinsamer Gateway-Header-Client, eine gemeinsame Beschreibung von factory-spec v1, eine Registry-Schnittstelle in company-mcp. Archivierte Repos bleiben archiviert.
- **Git:** Alle neun Repos stehen auf `main` und sind mit `origin/main` gleich, einschließlich dieses Dokumentstands nach dem Push.

## Stand 26.11.2026

- **WS-03 KI-Gateway vollständig abgeschlossen (T1–T14 ✅):**
  - **T9 Lasttest bestanden (`company-mcp/perf/BERICHT.md`):** 50 parallele Clients gegen WireMock, 500 Requests, `0` Fehler, Median-Aufschlag **20,77 ms** (Ziel `< 30 ms`, Durchsatz `1232,5 req/s`). Konfigurierbare Ledger-Haltbarkeit über `gateway.ledger.warten-auf-commit` (`GATEWAY_LEDGER_WAIT_FOR_COMMIT`: `false` = asynchroner Batch für `< 30 ms`, `true` = Group-Commit mit Warten, verifiziert durch `LedgerDurabilityIntegrationTest`).
  - **Verteilter Alias-Cache (`company-mcp`):** Modell- und Aliasänderungen senden PostgreSQL-`NOTIFY`, sodass alle Instanzen den Auflösungs-Cache sofort leeren (`CacheInvalidierungTest`).
- **Golden Path live & Lernformate verifiziert:**
  - **Golden Path live:** Docker-Stack inkl. `company-mcp` + `company-brain` (`COMPANY_BRAIN_ENCRYPTION_KEY` als Base64) lief Schritte 1–8 durch; Schritt 7 meldete `eventDelivery: sent`.
  - **ai-learning Lernformate + Live-Tests:** Lernkarten, Marp-Folien-PDF, Audio, Mindmap, OpenRouter-Infografik; Backend 1100 grün, Frontend 366 grün, OpenRouter Live-LLM 19/19 grün, Playwright 4/4 grün.
- **Produktionshärtung abgeschlossen (26.11.):**
  - **ACTOR:** `DatabasePasswordGuard` verhindert Start im Profil `prod`/`production` bei leerem `DB_PASSWORD` oder Default `changeme` (`DatabasePasswordGuardTest` 6/6 grün).
  - **company-brain:** `EncryptionKeyProvider` + `SettingsConfig` erzwingen im Profil `prod`/`production` einen gültigen `ENCRYPTION_KEY` beim Start statt lokaler Schlüsseldatei (`EncryptionKeyProviderTest` + `ArchitectureTest` grün).
  - **Pontix:** `.github/workflows/deploy.yml` nutzt nun GitHub Environments (`dev`/`prod`) inkl. `workflow_dispatch`-Zielwahl.
  - **Env-Vorlagen (`env-dev.example` / `env-prod.example`):** In allen 7 Diensten vereinheitlicht.
  - **sdlc-contracts:** Commit `f7abdd8` (4 neue Event-Fixtures/Schemas) auf `origin/main` gepusht.
- **WS-21, WS-22 & WS-23 Integrationslücken geschlossen (26.11.):**
  - **WS-22 T3 (SpecLab Gate-3-API):** `GET /api/releases/{version}/gates/3` (`ReleaseGateController` / `ReleaseService.gate3Status`) löst Release-UUID, WorkItem-UUID, WorkItem-Key oder Merge-Commit-SHA auf und liefert `{"status": "approved" | "pending", "gate": 3, ...}` bzw. 404 (`ReleaseRepositoryTest`, `ReleaseGateControllerTest`, `ModularityTest` 9/9 grün). Kommentar in `sdlc-plattform/.github/workflows/deploy.yml` auf den realen Vertrag umgestellt.
  - **WS-21 T7 (`test.completed` + `E2E_NOT_PASSED`):** `E2E_NOT_PASSED` in `sdlc-contracts/schemas/sdlc-evidence-v1.schema.json` ergänzt (`pytest` 226 + 42 grün); `company-mcp` `EvidenceBuilder` + `EvidenceService` übernehmen `test.completed` (inkl. bestandener `criteria_evidence` ohne `flaky`/`skipped`/`failed`) und melden `E2E_NOT_PASSED` bei fehlender oder roter E2E-Stufe (`EvidenceBuilderTest` 18/18 + Integrationssuite 36/36 grün).
  - **WS-21 T2 (`Pipeline` Fixtures):** `sdlc-contracts/python/pyproject.toml` bündelt `fixtures/` mit im Python-Paket; `Pipeline/tests/test_spec_markdown.py` fällt automatisch auf `importlib.resources` zurück (21/21 grün).
  - **WS-21 T2/T3 (Einheitliche Toolchain-Deklaration über alle 9 Repos):** `maven-enforcer-plugin:3.7.0` (`enforce-toolchain`, Maven `>=3.9.0`) in allen 8 POMs (`Pontix` & `company-brain` `[25,)`; übrige 6 POMs `[21,)` — alle 8 bestehen `mvn -B validate`); `.nvmrc` + `"engines.node"` + `node-version-file: .nvmrc` in allen 6 Node/Frontend-Repos (`24` bzw. `22` in `ai-learning`); `.python-version` (`3.12`) in `Pipeline`, `sdlc-contracts` und `sdlc-plattform`.
  - **WS-23 Gateway-Budget-Metrik (PostgreSQL/RLS):** `ReviewEventMetricsIntegrationTest` (inkl. `gateway_budget_usage_ratio_max` gegen echtes PostgreSQL/RLS + `/actuator/prometheus`) **3/3 grün**; `IncidentWebhookIntegrationTest` + `DoraMetricsIntegrationTest` + Evidence-ITs gesamt **42/42 grün**.
- **Wissens- & Regel-Kette geschlossen (26.11.):**
  - **`company-brain` `/mcp`-Server (`dev.openbrain.mcp`):** Read-only JSON-RPC-2.0-MCP-Endpunkt (`POST /mcp`, authentifiziert unter `AccessScope`) mit den 4 Tools `brain_search`, `brain_resolve_wiki_ref`, `brain_read_document` und `brain_list_projects` (`McpServerServiceTest` + `ArchitectureTest` inkl. Spring Modulith & ArchUnit grün).
  - **Prüfstand → `company-mcp` Regelvorschläge:** Neues Opt-in-CLI `pruefstand-submit-proposals` (`Pipeline/src/pruefstand/proposal_submit.py`, `--dry-run`, prüft `status == "draft"` und `requires_human_approval == True`, sendet an `POST /api/v1/rule-proposals` mit `X-Company-Mcp-Token` / `X-Tenant-Id`; `pruefstand-rule-proposals` bleibt offline). Verifiziert durch `Pipeline` (`test_proposals.py` + `test_proposal_submit.py` 14/14 grün) und `company-mcp` (`RuleProposalIngestIntegrationTest` 2/2 grün gegen PostgreSQL/Testcontainers).
  - **WS-06 A-3 (Automatischer Nachweis-Bau bei `release.deployed` in `company-mcp`):** `EventStoreService` veröffentlicht nach Commit neu akzeptierter `release.deployed`-Ereignisse (nicht bei Duplikaten) `ReleaseDeployedStoredEvent`; `EvidenceAutoBuildListener` (`company-mcp.evidence.auto-build-on-deploy: true` als Produktionsstandard) baut automatisch Revision 1 (`built_by: "system:release.deployed"`) fehlerresilient ohne Event-Intake zu blockieren; `EvidenceService` normiert `prod` → `production` für `sdlc-evidence/v1` (`EvidenceAutoBuildListenerTest` 3/3 + `EvidenceAutoBuildIntegrationTest` 2/2 + gesamte Evidence-Suite grün).

## Stand 25.11.2026

- **Alle Arbeitsbäume bereinigt und lokal committet:**
  - **WS-03 T12, T13 & T14 abgeschlossen (AK-5 erfüllt):** Alle Consumer-Umstellungen committet; alle 24 direkten Provider-Key-Referenzen (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `AZURE_OPENAI_API_KEY`) aus `ACTOR`, `ai-learning` und `SpecLab` entfernt. `scripts/check-no-provider-keys.sh` liefert **Exit 0 (0 Treffer außerhalb von `company-mcp`)**. Offen in WS-03 bleibt nur noch T9 (Lasttest).
  - **Golden Path Schritt 7 (`sdlc-plattform` `73b4385`):** `HTTPError`-Stream-Leak in `golden-path/steps/wiki.py` behoben und Fehlerpfad-Tests ergänzt (**44/44** Python-Unit-Tests grün).
- **OpenTelemetry Tracing vereinheitlicht (WS-02):** `company-mcp`, `ai-learning` und `Pontix` binden nun ebenfalls `spring-boot-starter-opentelemetry`, `micrometer-registry-prometheus`, OTLP-Konfiguration, Trace-Log-Pattern und `TracingConfig` (`sdlc.spec_ref`-Baggage-Filter + `TracingConfigTest`) ein. Damit verfügen alle **6 Java-Backends** über einheitliches Boot-4.1.2-OTel-Tracing.
- **Event-Kette erweitert (15/20 lokal umgesetzt, WS-06/WS-03):**
  - `sdlc-contracts`: 4 neue Fixtures + vorläufige Payload-Schemas (`task.created`, `task.done`, `review.feedback`, `merge.approved`); Python **42 + 225**, Java **56/56**, `check-fixtures.py` **OK**.
  - `company-mcp` (`09618d4`): `LedgerWriter` (`llm.run`) und `BudgetGuard` (`budget.warning`) persistieren nun direkt über `EventStoreService.submit` im Ereignisspeicher (zusätzlich zum Puffer); NPE-Fix bei optionalen `null`-Feldern in `LlmRunEvent.asEnvelope()`. Gateway-Unit-Suite **35/35 grün**.
  - `SpecLab` (`c193d73`): `SpecApprovedEventPublisher` sendet `spec.approved` (`sdlc-event/v1`) nach Commit an `COMPANY_MCP_EVENTS_URL` (`X-Company-Mcp-Token`, `X-SDLC-Tenant-Id`, `traceparent`; überspringt mit Warnlog ohne Konfiguration). `ModularityTest` + `SpecApprovedEventPublisherTest` **5/5 grün**.
  - `ACTOR`: `SdlcEventPublisher` sendet `task.created`, `task.done`, `review.feedback` und `merge.approved` (inkl. `POST /api/v1/tasks/{taskId}/approve-merge`) an `COMPANY_MCP_EVENTS_URL`.
- **WS-03 T14 Prüfskript:** `scripts/check-no-provider-keys.sh` + Unit-Tests (`test_check_no_provider_keys.py`) angelegt und bestanden (**Exit 0**, keine direkten Anbieterschlüssel außerhalb von `company-mcp`).
- **Katalog & Ereignisregister synchronisiert:** `catalog.yaml` (ai-learning auf Spring Boot 4.1; produzierte/konsumierte Ereignisse für `speclab`, `actor`, `pruefstand`, `company-brain`, `company-mcp` nachgezogen; `catalog-check.py` 0 Fehler) und `docs/event-registry.md` (Stand 25.11., **15/20 lokal umgesetzt**; `event-registry-check.py` OK).
- **CI-Blocker auf GitHub (`Arnold1307`):** GitHub Actions startet derzeit keine Jobs wegen fehlgeschlagener Zahlung / überschrittenem Spending-Limit (`Billing & plans`). Alle lokalen Commits vom 25.11. liegen sauber auf `main` bereit zum Push, sobald GitHub Billing freigeschaltet ist.

## Stand 21.11.2026

- **Alt-Wiki entfernt (überall):** company-brain indexiert `wiki/**/*.md` statt des alten Ordners; Referenzen `[projekt/]wiki/<seite>.md`, Archiv-Header `x-wiki-sha` (Formatbruch). ACTOR: MCP-Anbieter `COMPANY_BRAIN` mit `brain_search`, `brain_resolve_wiki_ref`, `brain_read_document`, `brain_list_projects`; Flyway `V8` stellt Alt-Verbindungen um. Prüfstand: `load_wiki_context`/`PRUEFSTAND_WIKI_DIR`. SpecLab: Testdaten auf `wiki/`. company-mcp: `V28` setzt `source_system` der Alt-Regelvorschläge auf `company-brain`. sdlc-contracts: `wiki.updated` nennt company-brain als Absender.
- **Golden Path & company-brain Schritt 7:** Alt-Wiki-Dienst entfernt und durch `company-brain` ersetzt. `company-brain` stellt `POST/GET /api/local/pages` (Dienst-Token `X-Company-Brain-Token`), `spec_ref`-Frontmatter, `changedSince`-Vergleich, Versand von `wiki.updated` (`WikiEventHttpAdapter` an `company-mcp` `POST /api/v1/events`) und OpenTelemetry-Tracing (`spring-boot-starter-opentelemetry`) bereit. `--steps-6-7` (`steps/wiki.py`) prüft Merge + Wiki-Aktualisierung in `company-brain`; Trace-Prüfung erwartet `speclab`, `actor`, `company-brain` (`open-brain`) (+ optional `pruefstand`). Python-Unit-Tests 37/37.
- **Observability:** SLO/Regeln/Dashboard/Runbook des Alt-Wikis durch `company-brain` ersetzt (Micrometer, Host-Port 8083 via `OPEN_BRAIN_HTTP_PORT`). company-brain exportiert `/actuator/prometheus` (nur Rolle `ADMIN`, `ActuatorAccessIT`); authentifizierter Scrape offen wie bei SpecLab.
- **Korrektur:** company-brain hat kein `docgen`-Modul und keinen `/mcp`-Server; die Einträge vom 16.11. unten waren in diesem Punkt falsch.
- **company-brain CI:** `.github/workflows/ci.yml` (Backend `verify`, Frontend `check`, Trivy). Zwei reihenfolgeabhängige IT-Fehler (`WikiIT`, `SetupGitLabIT`) behoben. Lokal: 360 Unit, 346 IT, Frontend 93 grün.
- **Workspace:** Ordner `Flightdeck` und `pons` gelöscht (sauber, nichts ungepusht laut lokalen Refs).
- **Weitere Läufe 21.11.:** ACTOR Backend 177, Frontend Typecheck + 55 (TS-7-`baseUrl` entfernt, `PlaybookPanel`-ReferenceError behoben); SpecLab Backend 759; company-mcp 451; Prüfstand 348; sdlc-contracts Python 37 + 211, Java grün.
- **WS-03 T10:** `PUT /api/v1/models/registry` mit `alias` setzt den Alias auf das neue Modell und speichert `model.changed` (altes und neues Modell) im Ereignisspeicher. Der nächste Alias-Aufruf nutzt das neue Modell ohne Neustart. WS-11 hängt noch nicht an diesem Ereignis. T8 (`embeddings`, `models`, `messages`, Alias `test`) war bereits im Code und ist in der Aufgabenliste nachgezogen. T9 (Lasttest) und T14 bleiben offen. T12 und der bisher umgesetzte Teil von T13 sind lokal und nicht committet.
- **WS-03 T11:** SpecLab kann `SPECLAB_AI_PROVIDER=gateway` auf company-mcp `POST /llm/v1/chat/completions` legen (Alias als Modellname, Header `X-SDLC-Data-Class`, `X-SDLC-Tenant-Id`, `traceparent`, Dienst-Token). Fehlende Basis-URL, Token oder Mandanten-UUID stoppt den Start. `golden-path` bleibt bei `ScriptedLlmGateway`. Nachweis: `AiConfigFailFastTest` 7/7, `GatewayLlmGatewayTest` 1/1, `ModelSelectionTest` 5/5. Standard bleibt Anthropic, bis die übrigen Dienste umgestellt sind.
- **WS-03 T13, ai-learning:** Opt-in über `AI_LEARNING_AI_GATEWAY_TOKEN`. `OPENAI_BASE_URL` endet auf `/llm` (die Anwendung hängt `/v1` an), `EMBEDDUNG_BASE_URL` auf `/llm/v1`. Chat-Anbieter-IDs werden zum Alias `standard`, Embeddings zum Alias `embedding`. Header `X-SDLC-Data-Class`, `traceparent` und Quelle `ai-learning` hängen am OkHttp-Customizer des Spring-AI-Clients, am `RestClientCustomizer` und am Embedding-`RestTemplate`. Im Gateway-Modus fällt `Authorization` weg; ein gesetztes Token macht Embeddings auch ohne Embedding-Schlüssel verfügbar. Nachweis: `LlmGatewayHeadersTest` 4/4, dazu `EinbettungsServiceTest` 7/7, `OpenRouterImageModelTest` 3/3, `ImageModelConfigTest` 2/2. Nicht committet.
- **WS-03 T13, company-skill-path:** Das Repo ist seit 16.11.2026 in company-mcp aufgegangen, der lokale Klon seit 18.11.2026 weg. Opt-in über `KANON_AI_GATEWAY_TOKEN` am gemeinsamen Client (`ProviderFactory` / `ModelRegistry`) für Skill-Katalog, persönliche Skills und Eval. `KANON_AI_GATEWAY_BASE_URL` endet auf `/llm`, der Client hängt `/v1` an. Anbieter-IDs mit `/` oder `:` werden zum Alias `standard`, ein schlichter Name bleibt. Embeddings nutzen den Alias `embedding`. Anthropic-Chat und Anthropic-Embeddings laufen im Gateway-Modus über den OpenAI-kompatiblen Pfad. SCRIPT bleibt lokal. Quelle `kanon`. Header über OkHttp-Customizer und `RestClientCustomizer`; im Gateway-Modus Dienst-Token und Mandanten-UUID, ohne `Authorization`. `search.EmbeddingService` und die Admin-Anbieterliste bleiben unverändert. Nachweis: `InternalAiGatewayHeadersTest` 7/7. Die KANON-Oberfläche (Anbieterauswahl) und T14 sind offen. Alt-Wiki hat kein eigenes SDK-Repo mehr. Nicht committet. AK-5 offen.
- **WS-03 T12, ACTOR, Pontix und company-brain:** ACTOR sendet mit `ACTOR_AI_GATEWAY_TOKEN` Chat und Embeddings an `OPENAI_BASE_URL` (Basis endet auf `/llm`), Alias `standard` bzw. `embedding`, Header `X-SDLC-Data-Class`, `traceparent`, Quelle `actor`. Pontix und company-brain hängen dieselben Header über `OpenAiHttpClientBuilderCustomizer` und `RestClientCustomizer` an. Die Gateway-Basis endet auf `/llm/v1`. Anbieter-Modellnamen werden zum Alias `standard`, Embeddings zum Alias `embedding`. company-brain schaltet mit `OPEN_BRAIN_AI_GATEWAY_TOKEN` um, Quelle `company-brain`; der Einrichtungs-Probe sendet dieselben Header. contextchat liegt in company-brain und hat kein eigenes Repo mehr. Ohne Token bleiben die Dienste beim bisherigen Anbieterpfad. Nachweis: `OpenAiLlmClientTest` 1/1, `CoderAgentServiceTest` 5/5, `PontixGatewayHeadersTest` 3/3 plus 44 bestehende Pontix-Tests, `OpenBrainGatewayHeadersTest` 3/3, `ProbeAiTest` 4/4. AK-5 bleibt offen, bis T13 und T14 die übrigen Schlüssel entfernen. Nichts davon ist committet.

## Stand 16.11.2026

Dies ist der Stand vom 16.11.2026. Führend ist der Abschnitt „Aktueller Stand 29.11.2026“ oben. Die detaillierten Einträge ab „Stand: 09.11.2026“ sind chronologische Arbeitsnotizen; sie sind keine aktuelle Statusquelle, sofern ein späterer Nachtrag sie nicht ausdrücklich bestätigt. Der ausführbare Arbeitsplan ist [SDLC Integrationsreife nächste Schritte](docs/superpowers/plans/2026-11-14-sdlc-naechste-schritte.md). Die aggregierte Portfolio-Beschreibung steht in [PROJEKTUEBERSICHT.md](PROJEKTUEBERSICHT.md).

### Konsolidierung Wissens-Plattform (`company-brain`, 16.11.2026 – ADR-003 / Plan 5 abgeschlossen)

- **Vollintegration in `company-brain` (`main`):** Alt-Wiki und `contextchat` sind vollständig in `company-brain` aufgegangen:
  - **Migration `V20__context_circles_uploads_agents.sql`:** Tabellen `context_circle`, `context_item`, `context_template`, `upload` (`bytea`), `agent_definition`, `agent_execution` und `mcp_user_token` (verschlüsselt über `TokenCipher`).
  - **Module `context`, `assistant`, `agent`, `mcpclient` (aus `contextchat`):** Zirkel-CRUD (`/api/circles`), PostgreSQL-Uploads mit Secret-Maskierung (`/api/uploads`), erweiterter Wissens-Chat mit Context-Ring, `circleId`, `uploadIds` und optionaler SearXNG-Websuche (`SearxngWebSearch`), Agenten mit Cron-/manueller Ausführung unter Nutzer-`AccessScope` (`/api/agents`) sowie SSRF-geprüfte, verschlüsselte persönliche MCP-Tokens (`/api/mcp-tokens`). `TerminalService` und `FileCreationTool` wurden aus Sicherheitsgründen bewusst nicht übernommen.
  - **Module `wiki`, `docgen`, `mcp` (aus Alt-Wiki):** Commit-genaue Wiki-Referenzauflösung (`/api/ref`, `/api/projects/{id}/ref`), deterministische `.tar.gz`-Kontext-Bundles (`/api/projects/{id}/context?sha=…`), Indexierung von `wiki/**/*.md` in `GitCliReader`, Code-zu-Doku-Generator (`docgen`) über MR-Vorschläge sowie `/mcp`-Server.
  - **Frontend (`React 19`):** Neue Ansichten `/chat` (inkl. `ContextRing`), `/context`, `/agents`, `/wiki` in `AppShell` und `router.tsx`.
  - **Nachweis (16.11.2026):** Backend 347 Unit-/Architekturtests (`ArchitectureTest` inkl. `domainIsPure` & Spring Modulith) + 18 Plan-5-Integrationstests (`V20ContextCirclesUploadsAgentsIT`, `ContextAccessIT`, `ChatContextIT`, `AgentIT`, `McpTokenIT`, `WikiIT`) grün, JaCoCo-Gate (`>= 85 %` Line Coverage über alle 248 Domain-/Application-Klassen) erfüllt; Frontend `npm run check` (`tsc -b`, `eslint --max-warnings 0`, Vitest 27 Dateien / 88 Tests) grün.
  - **Stilllegung & Katalog:** Alt-Wiki und `contextchat` sind mit Deprecation-Bannern gepusht, auf GitHub schreibgeschützt archiviert (`gh repo archive` → `isArchived: true`), in `catalog.yaml` auf `archiviert` gesetzt; `contextchat` ist lokal entfernt; Alt-Wiki liegt lokal noch vor, weil der Golden Path Schritt 7 dagegen baut (siehe PROJEKTUEBERSICHT, Abschnitt Wissens-Plattform) (`company-brain` ist `aktiv` und übernimmt SLO/Runbook/Dashboard).

| Bereich | Implementierungsstand | Nachweisstand und offene Grenze |
|---|---|---|
| Wissens-Plattform (`company-brain`, ADR-003) | Alt-Wiki + `company-brain` + `contextchat` in einem Spring-Boot-4.1.2-Modulith + React 19 + PostgreSQL 17 (`pgvector`) vereint. | 347 Unit-Tests + Testcontainers-ITs + JaCoCo >= 85 % + 88 Frontend-Tests lokal grün (16.11.); das Alt-Wiki-Repo und `Arnold1307/contextchat` auf GitHub schreibgeschützt archiviert (`isArchived: true`); Alt-Wiki lokal noch für den Golden Path vorhanden. |
| SpecLab → ACTOR | PostgreSQL-Outbox und HTTP-Empfänger sind im Quellstand; ACTOR-Ziel/Team sind im lokalen Golden Path konfiguriert. | PostgreSQL-/HTTP-Integration prüft Erfolg, Retry, Ablehnung und Duplicate-Receipt. Echte ACTOR-Zustellung samt Runtime-Secret und Receipt fehlt. |
| Release-/Rollback-Ereignisse | Wiederverwendbarer Deploy-Workflow enthält `release.deployed` und `release.rolled_back`; Golden Path unterstützt einen Staging-Ereignismodus. | Der Workflow führt ohne `deploy-command` keinen Deploy aus. Kein tatsächlicher Staging-Deploy oder Rollback ist belegt. |
| Incident-Weiterleitung | company-mcp-Webhook und Alertmanager-Dateiheader mit Compose-Secrets sind implementiert; `resolved` verwendet `endsAt`. | Compose-/Alertmanager-Konfiguration ist geprüft. Secret-Dateien fehlten beim Lauf; authentifizierte Zustellung und Recovery sind offen. |
| Metriken | Alt-Wiki-RED und Pruefstand-Lifecycle-Zaehler sind statisch abgeglichen; PostgreSQL/RLS und `/actuator/prometheus` fuer den tenant-gebundenen Exporter sind im Integrationstest belegt. | Gateway-Budget-Gauge und RLS-gefilterter Aggregatpfad sind implementiert und mit JDK 25 kompilierbar; der PostgreSQL/RLS-Integrationstest konnte mangels Docker nicht laufen. Laufender Prometheus-Scrape und Runtime-Tenantkonfiguration bleiben offen. Eventzaehler sind keine Verfuegbarkeitsmessung. |
| Rollen, Freigaben und Umgebungen | Specs WS-20 bis WS-23 und lokale Konfigurationsartefakte sind vorhanden. | WS-20 wartet auf fachliche Freigabe. `staging` ist der lokale Compose-Stack; konkrete Deploy-/Rollback-Befehle und Zielumgebungs-Secrets sind noch nicht konfiguriert. GitHub-hosted Runner können die lokale `localhost`-URL nicht erreichen. |

**Repository-Nachweis (Stand 16.11.2026):** 9 aktive Repositories laut `catalog.yaml` (`company-brain` und `sdlc-plattform` auf `origin/main` gepusht) + 4 archivierte (Alt-Wiki, `contextchat`, `company-skill-path`, `KANON`); Alt-Wiki liegt lokal noch für den Golden Path vor. Die Tabelle vom 09.11. unten ist historisch.

## Arbeitsstand 15.11.2026

- **Golden Path lokal (CI-Schritte nachgestellt):** Unit-Tests 36/36 grün; Compose `--profile obs --build --wait` alle Dienste healthy; Lauf `2026-11-15T115626Z-87a5f482` mit `--steps-1-2 --steps-3-5 --steps-6-7 --steps-8 --check-trace` Exit 0. Tempo liefert `actor`, `Alt-Wiki-Hub`, `pruefstand`, `speclab` ohne fehlende Dienste; Protokoll besteht die Schema-Prüfung. `release.deployed` ist **simuliert**. Dies ist ein lokaler Lauf, **kein GitHub-Actions-Lauf**; der CI-Nachweis bleibt offen, bis das GitHub-Konto Zugriff hat.

Umsetzung der Punkte aus der Statusbewertung vom 15.11.:

- **Stashes:** Die Stashes von SpecLab (`foreign-session-wip`) und company-brain (`wip-other-run-task34`) enthielten Arbeit, die nicht in HEAD steckt. Sie wurden als lokale Branches erhalten: `wip/stash-foreign-session-2026-11-06` (SpecLab) und `wip/stash-drift-findingopened-2026-11-06` (company-brain). Die Stash-Einträge sind entfernt, die Commits bleiben erreichbar.
- **Pipeline-Stash:** Die drei eindeutigen Teile (CI-Checkout von `sdlc-contracts` in `pruefstand.yml` und `release.yml`, Ticket-Plan-Tests) wurden als Commit `eba7b27` auf `main` übernommen. Konflikte in `handoff_cli.py` und `pyproject.toml` wurden zugunsten von `main` aufgelöst, weil `main` dort neuer ist. Unit-Tests nach CI-Befehl: 348 bestanden. Der Stash ist entfernt.
- **Vertragsversion:** Lokaler Tag `v2.0.0` in `sdlc-contracts` auf Commit `9bf158a` (Quelle der Version 2.0.0). Geprüft im temporären Worktree: Python-Tests (`pytest tests` 15, `python/` 63) grün, `mvn verify` Exit 0. **Der Tag ist nicht gepusht.**
- **company-mcp:** `sdlc-contracts` in `backend/pom.xml` von `1.0.0` auf `2.0.0`; CI-Checkout auf Tag `v2.0.0`. Installation des Tags in den lokalen Maven-Cache erfolgt; Backend-Lauf: 420 Tests, 0 Fehler, BUILD SUCCESS (15.11.).
- **Ungetrackte Dateien in `sdlc-plattform`:** Die beiden Dateien `a1a1a1a1-…` und `validation-only-not-a-real-token` enthielten nur den Pfad `observability\alertmanager\secrets\…` (fehlgeleitete Umleitung) und wurden entfernt.
- **Verifizierte Stände:** Die Alertmanager-Secret-Pfade `observability/alertmanager/secrets/tenant-id` und `…/company-mcp-token` existieren als **leere Verzeichnisse**, nicht als Dateien. Das erklärt sehr wahrscheinlich die fehlenden Secret-Dateien beim Containerlauf (Docker legt bei fehlender Bind-Mount-Quelle ein Verzeichnis an; nicht im Container-Log geprüft). Echte Werte fehlen; sie müssen vom Betreiber bereitgestellt werden.
- **GitHub-Zugang (Blocker):** `gh` ist als `Arnold-Papplic` angemeldet. Repositories unter `Arnold1307/*` (`sdlc-plattform`, `sdlc-contracts`, `Pipeline` usw.) liefern HTTP 404. Damit sind Push, Tag-Push und ein GitHub-Actions-Lauf des Golden Path nicht möglich. Zu klären: Konto mit Zugriff auf `Arnold1307` bereitstellen oder Repositories unter dem aktiven Konto anlegen.

## Ergänzung 13.11.2026 – Rollen-, Status- und Ereignismodell

Die fachliche Bestandsaufnahme ist in [Spec 20](specs/20-rollenkontrollen-status-und-ereignisse.md) festgehalten und in [der Projektübersicht](PROJEKTUEBERSICHT.md) zusammengefasst. Das Modell trennt Arbeitsstatus, fachliche Entscheidung und Ausführungsnachweis. Es bleibt ein Vorschlag zur fachlichen Freigabe; organisationsweite Pflichtfreigaben und Ausnahmeregeln sind offen.

Vorhandene `sdlc-event/v1`-Hülle unterstützt Event-ID und Trace-ID, bildet aber allein noch keine vollständige Statuswechselkette ab. Insbesondere ist Versand (`task.handoff`) nicht gleich Empfängerannahme. Die Outbox- und Deploy-Ereignisbausteine sind inzwischen implementiert; echte ACTOR-Zustellung und Zielumgebungs-Deployment-/Rollback-Nachweise bleiben offen.

### Historische Momentaufnahme: 09.11.2026

Die folgende Tabelle bewahrt die damaligen Commit-Zahlen und Statusangaben auf. Sie ist kein aktueller Git- oder Abnahmenachweis.

## Übersicht

| Projekt | Zweck | Branch | Commits | Git-Status | Letzter Commit (09.11.2026) |
|---|---|---|---|---|---|
| sdlc-contracts | Single Source of Truth für Formate, Schemas, Konformitätsfixtures, Java- & Python-Parser (`factory-spec/v1`, `sdlc-event/v1`, `sdlc-receipt/v1`) | main | 10 | sauber | `cbce98e` docs: align observability-java.md with Spring Boot 4.1 OTel starter |
| sdlc-plattform | Spezifikationen und Implementierungspläne (WS-01 bis WS-13) | main | 6 | sauber | `00e592c` docs: sync PROJEKTSTATUS and VERBESSERUNGSPLAN after WS-02 T1-T3 |
| Pontix | Enterprise Jira-AI-Sidecar, Review, Feedback-Backlog | main | 612 | sauber | `5d465f7` docs: update CHANGELOG for de.sdlc:sdlc-contracts integration |
| Pipeline (Prüfstand) | KI-Review-Pipeline für GitLab-MRs | main | 69 | sauber | `74290a5` feat!: factory-spec über sdlc-contracts, Schemas aus dem Paket |
| SpecLab | Spec-Management mit Gates und factory-spec-Export | main | 269 | sauber | `18c62a9` feat(observability): add Micrometer OTel tracing (WS-02 T3) |
| Alt-Wiki | Living Wiki für Code und Agenten | main | 524 | sauber | `7a08d96` Doku: README, USE-CASE, WORKFLOW |
| ACTOR | Electron-Kanban mit KI-Agenten | main | 122 | sauber | `27e5a8a` feat(observability): add Micrometer OTel tracing (WS-02 T3) |
| KANON | Interner Paketmanager für Agenten-Skills | main | 46 | sauber | `f6f59e7` Doku: README, CHANGELOG, USE-CASE, WORKFLOW |
| company-mcp (TPR) | Zentraler MCP-Server für Tools, Prompts, Ressourcen | main | 86 | sauber | `26f44d0` Doku: README, CHANGELOG, USE-CASE, WORKFLOW |
| company-skill-path | Firmen-Skill-Plattform | main | 86 | sauber | `4414907` docs: update TODO.md with completed admin bootstrap and rate limiting |
| contextchat | Kontextgesteuerter AI-Chat | main | 61 | sauber | `96c1bb9` Doku: README, CHANGELOG, USE-CASE, WORKFLOW |
| ai-learning (microlearning-ai) | KI-Microlearning-Plattform | main | 371 | sauber | `d9df9bb` docs: update CHANGELOG and TODO for sdlc-contracts integration |
| company-brain | Living Brain und Wissensbasis | main | 65 | sauber | `d296a7e` fix(admin): provide gitlab username and last login in user list |

---

## Workstream WS-01: Vertragspaket (`sdlc-contracts`) – Vollständig abgeschlossen

Alle 11 Implementierungs-Tasks von Workstream 01 sind vollständig umgesetzt, getestet und committet:

- **Task 1–5 (`sdlc-contracts`):**
  - Formatbeschreibung `docs/factory-spec-v1.md`, Schemas (`factory-spec-v1`, `sdlc-event-v1`, `sdlc-receipt-v1`), kanonische Fixtures (`valid/`, `invalid/`).
  - Python-Parser (`sdlc_contracts.factory_spec.parse`, `sdlc_contracts.checksum.body_checksum`, Event/Receipt Dataclasses).
  - Java-Parser (`de.sdlc.contracts.factoryspec.FactorySpecParser`, `Checksums`, Event/Receipt Records).
  - GitHub Workflows (`ci.yml`, `release.yml`).
  - Alle Tests in Python (`pytest`) und Java (`mvn verify`) bestanden.
- **Task 6 (`SpecLab`):**
  - Bindet `de.sdlc:sdlc-contracts:1.0.0` ein.
  - `FactorySpecContractTest` und `FactorySpecConformanceTest` verifizieren Export gegen gemeinsame Fixtures.
- **Task 7 & 11 (`ACTOR`):**
  - Strenger Import (`FactorySpecParser.parse(...).requireApproved()`), Abweisung ungültiger Specs mit 400.
  - Idempotente Handoffs mit `sdlc-receipt/v1`: Header `X-SDLC-Event-Id`, Flyway-Migration `V6__received_event.sql`, `ReceiptService`.
  - Duplikate liefern `status: duplicate` ohne Nebenwirkung. Abgelehnte Übertragungen liefern `status: rejected`.
  - Alle 22 Tests in `IdempotentHandoffTest`, `FactorySpecConformanceTest`, `FactorySpecControllerTest`, `ReviewFeedbackControllerTest`, `FactorySpecImportServiceTest` grün.
- **Task 8 (`ai-learning`):**
  - Ingest auf `sdlc-contracts` umgestellt; alle 902 Tests inkl. `FactorySpecIngestContractTest` grün.
- **Task 9 (`Pontix`):**
  - `FactorySpecValidator` nutzt `FactorySpecParser`.
  - Mock-Specs in `SuperpowersService` mit `Checksums.seal(...)` versiegelt.
  - Alle 64 Tests in `SuperpowersServiceTest`, `SuperpowerStageServiceTest` und `FactorySpecValidatorContractTest` grün.
- **Task 10 (`Pipeline`):**
  - `sdlc-contracts` als Dependency eingebunden; Schemas aus `sdlc_contracts` geladen; `parse_spec` (JSON) als `DeprecationWarning` deklariert.
  - Alle 305 Tests in `pytest` grün.

### Nachweis der Akzeptanzkriterien (AK-1 bis AK-5):

1. **AK-1 (Kanonische JSON-Deckung Java & Python):**
   - Java: `FactorySpecConformanceTest.validFixtureParsesToExpected`
   - Python: `test_factory_spec_conformance.test_valid_fixture_parses_to_expected`
2. **AK-2 (Manipulation führt zu CHECKSUM_MISMATCH):**
   - Fixture: `fixtures/factory-spec/invalid/body-modified.md`
   - Java: `FactorySpecConformanceTest.invalidFixtureThrowsCode`
   - Python: `test_factory_spec_conformance.test_invalid_fixture_raises_code`
3. **AK-3 (Fehlende Checksumme wird in ACTOR als 400 MISSING_CHECKSUM abgewiesen):**
   - Java: `IdempotentHandoffTest.rejectedImportIsReceiptRejected`, `FactorySpecControllerTest.importSpec_withoutChecksum_returnsBadRequest`
4. **AK-4 (Alle Konformitätstests in allen 5 Konsumenten grün):**
   - SpecLab: `FactorySpecConformanceTest` (bestanden)
   - ACTOR: `FactorySpecConformanceTest` (bestanden)
   - ai-learning: `test_factory_spec_conformance.py` (bestanden)
   - Pontix: `FactorySpecValidatorContractTest` (bestanden)
   - Pipeline: `test_spec_markdown.py`, `test_conformance.py` (bestanden)
5. **AK-5 (Idempotente Zustellung liefert status: duplicate ohne Datenänderung):**
   - Java: `IdempotentHandoffTest.secondDeliveryIsDuplicate`

---

## Offene Entscheidungen & Nächste Schritte

1. **GitHub Remote & Push für `sdlc-contracts` (Task 12):**
   - Stand 15.11.: Tag `v2.0.0` lokal gesetzt (auf `9bf158a`). Der Push ist nach Spezifikation A-11 nur mit Bestätigung des Benutzers zulässig und scheitert derzeit am GitHub-Zugriff (siehe oben).
2. **Merge der Feature-Branches:**
   - Die Feature-Branches (`feature/sdlc-contracts-*`) in den Repos liegen sauber committet vor und können in die jeweiligen Hauptbranches gemergt werden.
3. **Nächste Workstreams (WS-02 bis WS-13):**
   - Gemäß Roadmap stehen die nächsten Pakete (z. B. WS-02 Prüfstand-Härtung, WS-03 Multi-Tenant-Isolation etc.) zur Umsetzung bereit.
## Arbeitsstand 13.11.2026

> Historisch: Die Einträge dieses Abschnitts stammen vom 13.11. und sind teils überholt. Der aktuelle Stand steht oben unter „Arbeitsstand 15.11.2026“.

- **WS-19 T1 (Migrationen):** Die lokalen Umnummerierungen sind im Checkout vorhanden (SpecLab `V16` → `V27`, ACTOR `V3` → `V7`) und uncommittet. In beiden CI-Workflows ist eine Prüfung auf doppelte Flyway-Versionen ergänzt. In den Repositories wurden keine repräsentativen DB-Snapshots gefunden; Upgrade-Abnahme und CI-Lauf sind offen. Die lokalen Migrationen wurden nicht verändert.
- *(Historischer Befund vom 13.11.2026, überholt durch den Nachtrag „Trace-Abnahme“ weiter unten.)* **WS-19 T2 / WS-02 T9 (Trace-Export):** Golden Path und Observability verwenden nun den Compose-Netznamen `sdlc-observability_default`; Alt-Wiki-Telemetrie ist im Golden-Path-Compose standardmäßig aktiviert. `docker compose config -q` war für beide Compose-Dateien erfolgreich. Live-DNS, Export und Tempo-Abfrage sind offen, da der Docker-Daemon in dieser Sitzung nicht erreichbar war.
- **WS-15 T5 (Ticket-Plan):** Vertragsprüfungen in ai-learning und Pontix gegen die neuen Fixtures ergänzt; Maven-Läufe stehen aus. Details: [WS-15](tasks/15-ticketplan.md).
- **WS-19 T6 (Gateway):** Der bestehende Gateway-Integrationstest konnte nicht ausgeführt werden. `mvnw.cmd` scheiterte im Wrapper-PowerShell-Skript; der direkte Maven-Aufruf scheiterte an fehlender Schreibberechtigung für `C:\.m2\repository`. Im aktuellen `TestResponseCatalog` ist keine injizierte `ObjectMapper`-Abhängigkeit vorhanden; der frühere Fehlerbericht ist daher für diesen Quellstand nicht bestätigt.

Diese Punkte sind Teilergebnisse, keine E2E- oder Releasefreigabe. Details und Grenzen: [`observability/NACHWEIS.md`](observability/NACHWEIS.md) sowie [WS-19 Aufgaben](tasks/19-abnahme-und-bedienqualitaet.md).
- *(Historisch, überholt durch den Nachtrag „Gateway T6“ weiter unten.)* **WS-19 T6 Nachprüfung:** `mvn -B -Dtest=GatewayEndpointsTest test` erreichte die Testausführung, brach aber in `BaseIntegrationTest` vor dem Spring-Kontext ab, weil Testcontainers keine Docker-Umgebung findet. Der Mapper-Befund bleibt unbestätigt; Kontextstart und Endpunktfälle sind weiterhin offen.


### Checkout-Abgleich 13.11.2026 (historisch)

- Pipeline stand damals lokal auf `feature/sdlc-contracts-spec`; Pontix auf `fix/main-build-ticket-plan`. Beide Befunde sind historische Checkout-Angaben und sagen nichts über den heutigen Branchstand aus.

- **WS-02 T6 Nachprüfung:** Alt-Wiki-Hub/server`: `npm test -- test/telemetry.test.ts` nach `npm rebuild better-sqlite3` erfolgreich, 9/9 Tests. Dies belegt die lokale Node-Telemetrie, nicht den OTLP-Liveexport.

## Arbeitsstand 13.11.2026, Trace-Abnahme (Nachtrag)

- **WS-02 T9 / WS-05 T9 (lokal belegt):** Golden-Path-Lauf `2026-11-13T185042Z-45b09a3f` mit `--check-trace`: Tempo liefert `speclab`, `actor`, `Alt-Wiki-Hub`, `pruefstand` (Exit 0). Ursache des fehlenden Prüfstand-Spans war ein doppelter OTLP-Pfad (`/v1/traces/v1/traces`, HTTP 404); behoben in `golden-path/steps/review.py`, Regressionstest ergänzt. Details: [Nachweis](observability/NACHWEIS.md).
- **Golden-Path-Unit-Tests:** 20 grün (`python -m unittest discover -s tests`).
- **Offen vor CI-Abnahme:** `Pipeline/src/pruefstand/telemetry.py` und die Änderungen in `handoff_cli.py` sind im lokalen Checkout nicht committet; der CI-Workflow holt das Repo frisch. Loki-Nachweis (AK-3) fehlt. Der Lauf meldet `release.deployed: simulated`; ein Deployment-Nachweis ist damit nicht erbracht.
- Nicht gecommittet: alle Änderungen dieses Standes liegen im Arbeitsbaum; es wurde nichts gepusht.

## Nachtrag 13.11.2026 (Gateway T6, company-mcp)

- **Frühere Blockade überholt:** Mit laufendem Docker-Daemon startet `GatewayEndpointsTest` den Spring-Kontext und besteht 6/6 (`target/surefire-reports`, 19:52). Die frühere Meldung „kein qualifizierender ObjectMapper-Bean“ tritt im aktuellen Quellstand nicht mehr auf.
- **Gesamte Gateway-Suite:** `mvn -B "-Dtest=de.papplic.ccr.gateway.**.*Test" test` → 58 Tests, 0 Fehler, BUILD SUCCESS. Die SSE-Fälle aus WS-19 Task 2 (Usage, Abbruch, Fehler nach Payload ohne Fallback-Replay, Fallback vor Payload, UTF-8 über Puffergrenzen, vorzeitiges Complete) sind darin enthalten.
- **Demo-Alias `test` (Stand 13.11., Schaltung seit 29.11. enger):** Produktionsprofile (`prod`, `production`, `kubernetes`) sperren ihn auch bei explizitem Schalter (`TestResponseCatalogTest`). Seit `427e881` schaltet das Spring-Profil `test` den Alias nicht mehr ein. Maßgeblich ist der Abschnitt vom 29.11. oben.
- **Nicht gecommittet:** Die Änderungen in `company-mcp/backend` (Gateway, Migration `V19`, neue Controller) sind untracked bzw. modifiziert. Nicht gepusht.
- **Weiter offen:** Consumer-Umstellung (WS-03 T7), Lastmessung, Registry-Ereignis, Schlüsselabbau.

## Nachtrag 13.11.2026, Pontix Task 3 (Navigation und Rollen)

- Pontix `platform-frontend` (Branch `fix/main-build-ticket-plan`, uncommitted): `vitest run` → 74 Dateien, 533 Tests grün; `npm run build` → Exit 0.
- Die Teständerungen (`App.test.tsx`, `Navbar.test.tsx`, `roles.test.ts`) ergänzen den Reiter „Feedback & Backlog“ und die Rollenmatrix. Die Matrix stimmt mit `SecurityConfig.java` (`/api/platform/backlog-feedback/**`) überein; Erwartungen wurden nicht gelockert, nur um den neuen Reiter erweitert.
- Offen: Änderungen sind nicht committet; Branch weicht von `main` ab.

## Nachtrag 13.11.2026, WS-19 T5 (SpecLab responsive)

- Auf HEAD (ohne die uncommitteten Änderungen in `SpecLab/frontend/src/app`) scheitern die neuen Tests `e2e/responsive.spec.ts`: Seite 705 px breit bei 390 px Viewport, Navigation sichtbar. Mit den Änderungen: grün.
- Änderungen (uncommitted): Drawer-Navigation unter 768 px (`Sheet`), umbrechender Header, Hauptinhalt `min-w-0`, `h-dvh`.
- Belege: `npm run build` Exit 0; `vitest run` 63 Dateien, 238 Tests grün; Playwright gesamt 18/18 grün; Kontrast-Skript grün.
- Ergänzt: Reflow bei 320 CSS-px (deckt 200 %-Zoom ab) und Escape-Fokusrückgabe im Drawer; 5/5 Responsive-Tests grün. Offen: Screenshots, Rollen-Breitenprüfung.

## Nachtrag 13.11.2026, Pipeline-Telemetrie (korrigiert)

- `origin/main` der Pipeline (`aa48a87`) enthält Telemetrie, `cli_span` im Handoff-CLI und den Extra `otel`. Die CI holt diesen Stand; der Blocker aus dem Feature-Checkout ist damit für die CI aufgehoben.
- Ein lokal angelegter Commit `f9896c7` war redundant und wurde verworfen (Reset auf `aff3d6f`, Arbeitsbaum unverändert). Nichts gepusht.
- Geprüft aus Archiv von `origin/main`: Telemetrie-Tests 9/9, Handoff-Tests 27/27.
- Offen: echter CI-Lauf von `golden-path` auf GitHub; `sdlc-contracts`-Versionsfrage (`>=1,<2` auf main, Integrationsplan verlangt `>=2`); Loki-Nachweis.

## Arbeitsstand 13.11.2026, Abend: Gesamtprüfung und Umsetzung

Dieser Abschnitt ersetzt die Einzelstände dieses Tages, soweit sie unten widersprechen. Alle Angaben sind lokal ausgeführte Läufe, keine CI-Läufe.

### Testergebnisse (lokal, Stand 13.11. ca. 20:30)

| Komponente | Suite | Ergebnis |
|---|---|---|
| sdlc-contracts | Python `pytest` | 79 bestanden (davon 16 neu: Evidence-Schema) |
| sdlc-contracts | Java `mvn verify` | Exit 0 |
| Pipeline (`main` lokal, `ed18fc9`) | Python `pytest` | 325 bestanden (`SDLC_CONTRACTS_FIXTURES` gesetzt) |
| sdlc-plattform/golden-path | `unittest discover` | 20 bestanden |
| SpecLab | Frontend Vitest | 63 Dateien, 238 Tests bestanden |
| SpecLab | Backend Maven | 743 bestanden, 0 Fehler (Lauf nach den Korrekturen; erster Lauf: 2 Fehlschläge durch globale Log-Assertions, siehe unten) |
| ACTOR | Backend Maven | 167 bestanden |
| ai-learning | Backend Maven | 907 bestanden, 19 übersprungen |
| Pontix | Frontend Vitest | 74 Dateien, 533 Tests bestanden |
| Pontix | Backend Maven (JDK 25 nötig) | 1441 bestanden, 1 übersprungen |
| company-mcp | Backend Maven | 367 bestanden, 0 Fehler (nach Phase 1, Mandantenprüfung) |

### Änderungen dieses Tages

- **company-mcp, WS-06 T2 (Ereignisspeicher):** Migration `V20__sdlc_event_store.sql` (append-only, RLS, Trigger gegen UPDATE/DELETE/TRUNCATE), `EventStoreService`, `EventController` (`POST /api/v1/events`), Freigabe in `SecurityConfig`, Abhängigkeit `de.sdlc:sdlc-contracts:1.0.0`, CI-Checkout des Tags `v1.0.0`, Integrationstest mit 8 Fällen (grün). Nur lokal, nicht committet.
- **sdlc-contracts, WS-06 T1 (Schema):** `sdlc-evidence-v1.schema.json`, Fixtures `valid/` (vollständig, mit Lücken, Hash-Kette) und `invalid/` (6 Fälle), Tests `test_evidence.py`. Nur lokal, nicht committet.
- **Merges (lokal):** Pontix `main` per Fast-Forward auf `949b644`; Pipeline `main` mit Merge-Commit `ed18fc9` aus `feature/sdlc-contracts-spec`.
- **SpecLab:** `ProjectService` per `@NamedInterface` für das Modul `identity` freigegeben (`ModularityTest` grün). `WorkflowEventListenerTest`: Die Prüfung `doesNotContain("ERROR")` las die gemeinsame Ausgabe und fing in der vollen Suite Exporter-Fehler anderer Kontexte und den absichtlichen ERROR-Fall eines Nachbartests ein. Die Assertions prüfen jetzt nur die Ids des eigenen Szenarios; zusätzlich `management.tracing.enabled=false` für diese Klasse. Volle Suite danach 743/0.
- **Worktrees:** Temporäre Merge-Worktrees entfernt. Verwaister Eintrag `Alt-Wiki-upstream` mit `git worktree prune` entfernt; sein Commit `305599f` ist von `main` erreichbar.

### Historischer Stand nach dem zweiten Subagent-Durchlauf (13.11.2026, spät)

Die Tabelle und Befunde darunter halten den damaligen Zwischenstand fest. Sie wurden durch den aktuellen Status oben und die späteren Nachträge überholt, soweit diese widersprechen.

| Aufgabe | Stand | Nachweis |
|---|---|---|
| WS-06 T7, Endpunkte JSON, HTML, PDF, `:build`, Revisionen (V21) | lokal fertig | 36 Tests in den Nachweis- und Webhook-Klassen grün |
| WS-06 T7, PDF-Renderer | Korrektur läuft | Renderer liefert kein wohlgeformtes XHTML; Umgehung `toXhtml()` im Controller |
| WS-06 T10, Golden-Path-Schritt 8 | lokal fertig | 8 neue Tests, Golden-Path-Suite 36/36; nur Modus `staging` |
| WS-23 T4, Alertmanager-Webhook (damaliger Stand 13.11.) | Endpunkt fertig | 5 Tests; Header und Secret-Mount noch offen (am 14.11. konfiguriert, Laufzeitprobe weiterhin offen) |
| WS-06 T11, Muster-PDF | läuft im Subagent | — |
| WS-22 T8 und WS-07, DORA-Kennzahlen | läuft im Subagent | — |

**Neue Befunde**
- `alertmanager.yml` braucht einen Weg für das Token. Eine Entscheidung ist nötig, ohne Klartext-Geheimnis in der Datei.
- Rolle `AUDITOR` fehlt im Enum `iam.Role`. Ohne sie braucht der Golden-Path-Schritt ein ADMIN-PAT.
- `resolved`-Alarme nutzen `startsAt` als Zeitstempel, `endsAt` wäre passender.
- `EvidenceHtmlRenderer` muss wohlgeformtes XHTML liefern. Die Umgehung im Controller ist technische Schuld.

### Subagent-Läufe und Branch-Aufräumen (13.11.2026, Nachtrag)

Alle Ergebnisse lokal, nichts committet, nichts gepusht. Jede Aufgabe wurde zuerst rot getestet, soweit Tests existieren.

| Bereich | Ergebnis | Tests / Nachweis |
|---|---|---|
| WS-06 T3, JDBC-Outbox (`sdlc-contracts/java-outbox`) | Tabelle `sdlc_outbox`, Relay gegen Postgres | 16 grün (mvn verify, Testcontainers) |
| WS-06 T6, EvidenceBuilder (`company-mcp`) | AK-1, AK-2, AK-4, Lückenregeln, Hash | 11 grün; Hash gleich `complete.json` |
| WS-06 T8, CLI `sdlc-evidence verify` | Hash, Kette, Status | 8 grün |
| WS-20 T6, ADR-Register | `adr/REGISTER.md`, 4 ADRs | 11 grün |
| WS-21 T1/T8, Teststufen und Flaky-Erkennung | `test-stages.yml`, `flaky-detect.py` | 8 grün |
| WS-21 T5, Fixture-Scan | `scripts/check-fixtures.py`, echte Adresse ersetzt | 4 grün |
| WS-22 T1/T2/T7, Umgebungen, Deploy, Rollback-Vorlage | `deploy.yml` mit Gate-3-Abfrage, nicht ausgeführt | YAML geparst |
| WS-23 T1/T3–T7, Observability | SLO-Dateien, Regeln, Alertmanager, Dashboards, Runbooks, Prober | 30 grün; `compose config` ok |

**Branches und Worktrees**
- Worktrees: keine zusätzlichen offen.
- Pontix: `fix/main-build-ticket-plan` war identisch mit `main` (`949b644`) und ist gelöscht. Die vier uncommitteten Dateien sind unverändert.
- Pipeline: `feature/sdlc-contracts-spec` war vollständig in `main` enthalten, aber ausgecheckt, mit uncommitteten Änderungen, die sich mit `main` überschnitten. Vorgehen: Patch (210 Zeilen) und Archiv aller 10 unversionierten Dateien in den Scratchpad gesichert, dann `git stash push -u` (Stash `stash@{0}`: 5 geänderte und 10 unversionierte Dateien), Wechsel auf `main` (`ed18fc9`), `git branch -d` (gelöscht, war `aff3d6f`). Die Arbeit ist **im Stash**, nicht im Arbeitsbaum. Wiederherstellen: `git stash show -p stash@{0}` prüfen, dann gezielt anwenden (`git stash pop` kann mit den in `main` neueren Dateien konflikten). Entscheidung offen: committen oder verwerfen.

**Offene Entscheidungen**
1. Merge-Lücke: subject `TASK-x / <commit>` (Fixture) oder nur Commit (Spec)?
2. Belegquelle für `with-gaps.json` klären (Belege ohne Review).
3. ADR-Format: „Spec WS-08“ auf `specs/NN-…md` abbilden?
4. Gate 3 auch für `staging`?
5. Gate-3-Route in SpecLab mit SpecLab abstimmen.
6. Outbox: `FOR UPDATE SKIP LOCKED` für parallele Relays.
7. Pipeline-Branch: Commit der uncommitteten Dateien oder gezielter Stash.
8. Webhook `/api/v1/incidents/webhook` in company-mcp (AK-2 WS-23).

### Schnelle Punkte (13.11.2026, spät)

- `sdlc-evidence verify` (WS-06 T8) mit 8 Tests; sdlc-contracts-Python-Suite jetzt gegen den Quellstand: 87/87.
- Prüfskript `sdlc-plattform/scripts/check-fixtures.py` (WS-21 T5); echte E-Mail-Adresse in `sdlc-contracts/fixtures/events/valid/spec-approved.json` durch `freigabe@example.org` ersetzt; Vertragstests Java und Python grün.
- `company-brain/README.md` neu; Teststand in `company-mcp/README.md` aktualisiert.
- WS-06 T3 teilweise: Outbox-Modul `sdlc-contracts/java-outbox` (Relay, Backoff, Dead-Letter, In-Memory-Speicher), 5 Tests grün. JDBC-Speicher und Absender-Anbindung offen.
- Korrektur: KANON und company-brain haben ein Remote (`Arnold1307/...`); WS-12 A-1 ist in diesem Punkt veraltet.

### Blocker

1. **Push-Problem vom 13.11. (überholt):** Ein Konto-Konflikt verhinderte damals den Push. `sdlc-contracts` Commit `9bf158a` liegt inzwischen auf `main`; der Tag `v2.0.0` wurde nicht angelegt.
2. **`sdlc-contracts 2.0.0`-Release:** Der Quellcommit ist auf GitHub verfügbar und die Konsumenten pinnen ihn. Eine veröffentlichte Tag-/Paketfreigabe `v2.0.0` ist weiterhin offen.
3. ~~**Uncommittete Arbeit** in fast allen Repos~~ — **überholt (15.11.):** Alle Repos sind sauber; die offenen Punkte sind die Stashes (siehe „Arbeitsstand 15.11.2026“).
4. ~~**SpecLab-Migration:** doppelte `V16`~~ — **erledigt (15.11.):** `V16__app_settings.sql` und `V27__persona_email.sql` sind getrackt.

### Offen (technisch)

- WS-06 T2: Fall „gleiche `event_id` in fremdem Mandanten“ getestet (409, keine zweite Zeile). Mandantenprüfung umgesetzt (Phase 1 des Plans): Fremdschlüssel `sdlc_event.tenant_id → tenant(id)`, unbekannter Mandant liefert 400 `TENANT_UNKNOWN` ohne gespeicherte Zeile. `EventStoreIntegrationTest` 10/10, company-mcp gesamt 367/0. Offen: CI-Lauf mit Checkout des Tags `sdlc-contracts@v1.0.0`.
- WS-06 T3–T11 nicht begonnen (Outbox, Absender, Zusammenbau, Endpunkte JSON/HTML/PDF, CLI `sdlc-evidence verify`, Oberfläche, Golden-Path-Schritt, Muster-Nachweis).
- company-mcp-CI: Checkout von `sdlc-contracts@v1.0.0` nicht in GitHub Actions ausprobiert.
- Golden Path: Loki-Nachweis (AK-3) und realer CI-Lauf fehlen; `release.deployed` ist simuliert.
- WS-19 T1: Upgrade-Nachweis für Flyway mit DB-Snapshot fehlt. T5 (SpecLab responsive): Screenshots und Rollenbreiten-Prüfung fehlen.
- WS-03 Gateway: Tarif- und Auth-Abgleich mit Spec ungeprüft; Consumer-Umstellung T12–T14 offen. T11 (SpecLab → Gateway) ist lokal umgesetzt. Euro-Budget und Embeddings/Messages sind seit T5/T8 im Code.
- Außerhalb des technischen Scopes: company-brain Spec-Freigabe, WS-17 Datenschutz, ADR E1 (WS-08), WS-14 Replay (GitLab-Testinstanz und Modell-Schlüssel).
