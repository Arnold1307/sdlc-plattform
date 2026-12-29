# Verbesserungsplan Dezember 2026

Stand 29.12.2026. Alle 19 Repos unter `C:\Develop\SDLC`. Die Änderungen aus der Dezember-Runde sind committet und auf GitHub gepusht; die 17 öffentlichen Repos sind in GitHub Actions grün (Ausnahme: private Repos `ACTOR` und `ai-learning` blockiert durch GitHub-Billing, offene Dependabot-PRs `company-mcp#25` und `sdlc-plattform#22`). Aktuelle Messwerte und offene Punkte führt [PROJEKTSTATUS.md](PROJEKTSTATUS.md).

## 1. Worum es geht

**Nutzen für Teams:** KI schreibt Code schneller, als Teams ihn nachvollziehen können. Die Projekte beantworten vier Fragen, die in Reviews, Audits und nach Ausfällen gestellt werden:

1. Warum gibt es diese Änderung, und wer hat sie freigegeben?
2. Welches Kriterium ist wirklich getestet?
3. Darf dieses Artefakt in Produktion, und warum?
4. Was lief schief, und ist es behoben?

**USP:** Jede KI-Änderung im Code lässt sich bis zur freigegebenen Anforderung zurückverfolgen, mit Beleg, Modell, Kosten und dem Menschen, der freigegeben hat. Fehlt ein Beleg, steht das im Ergebnis. Fehlende Daten gelten nirgends als „in Ordnung“.

**Einstieg:** Nicht 19 Projekte einführen. ReleaseProof zeigt am vorhandenen Repo, wo Belege fehlen. Danach das eine Werkzeug, das die größte Lücke schließt.

| Lage im Team | Erstes Werkzeug | Erster Befehl |
|---|---|---|
| Audit steht an | ReleaseProof | `releaseproof gaps` |
| Agenten arbeiten auf vagen Tickets | SpecLab | `docker compose up` |
| Reviews kommen nicht hinterher | Prüfstand | GitHub Action |
| Tests grün, trotzdem Fehler in Produktion | Crucible | `crucible evidence` |
| Drei Scanner, drei Ausnahmelisten | Aegis | `aegis gate` |
| Unsichere Workflows | Foundry | `foundry lint-ci --fix` |
| Nachbetrachtungen bleiben liegen | Phoenix | `phoenix check` |

## 2. Was die Analyse gefunden hat

| Befund | Messung | Stand |
|---|---|---|
| Neun Repos bestanden nur aus Text | 0 Zeilen Code in Keystone bis Tidemark | behoben |
| Workflows zogen Actions über bewegliche Tags | 134 Stellen (`foundry lint-ci`) | behoben, `lint-ci` meldet 0 Fehler in 19 Repos |
| Sicherheits-Workflow zeigte auf einen Tag, den es nicht gibt | `trivy-action@0.33.1`; `git ls-remote` ohne Treffer | behoben, v0.36.0 per SHA |
| Workflows ohne begrenzte Token-Rechte | ACTOR `ci.yml`, `golden-path.yml` | behoben |
| Zehn Ereignisse im Kettendokument ohne Schema | Ereignisregister: „fehlt“ | behoben |
| Kein gemeinsamer Weg zum Zustellen | jeder Sender mit eigenem Code | `sdlc-events` in sdlc-contracts |
| Übersichtsseite verlinkte private Repos | ACTOR und ai-learning ergaben 404 | behoben |
| Standardwerte für Geheimnisse in der Konfiguration | 37 Zeilen (`portcullis scan`), 21 davon im lokalen Golden Path | lokale Entwicklungs-/Demo-Ausnahmen begründet; keine unzulässigen Standardwerte in den sechs Apps und `ai-learning-demo` |
| Migrationen, nach denen ein Rollback bricht | SpecLab 5, ai-learning 6 (inkl. V52/V59), company-mcp 1; ACTOR, company-brain und Lodestar 0 (`slipway migrations`) | historische Funde bleiben bestehen; `slipway migrations --since` prüft neue Änderungen in allen sechs Apps |
| Toolchain-Versionen nicht festgelegt | `.java-version`, `.python-version` und unterprojektbezogene Node-Versionen | Pins und CI abgeglichen; `foundry doctor` ohne Befunde in 20 Arbeitsverzeichnissen |

## 3. Die Projekte

### Anwendungen und Klammer

Hier wurde in dieser Runde nur die CI geändert. Fachliche Arbeit an SpecLab, Prüfstand, company-brain und ReleaseProof läuft in eigenen Sitzungen.

| Projekt | Sinn und USP | Was fehlt | Nächste Verbesserung |
|---|---|---|---|
| **ReleaseProof** | Nachweis je Release aus vorhandenen Daten, ohne Server | fremdes Pilotteam | Testbelege aus Crucible (`test.completed`) übernehmen |
| **SpecLab** | Klärt Anforderungen, Freigabe mit Prüfsumme | Einstieg ohne Server | Kriterien direkt als Datei für Crucible ausgeben |
| **Prüfstand** | Review, das nur liest und jeden Befund belegt | gemessene Trefferquote | 20 bekannte Fehler nachprüfen |
| **ACTOR** | Aufgaben mit Agenten, Freigabe durch Menschen | öffentlich erst nach Schlüsselwechsel | `Spec-Ref:` und `Task-Ref:` in Merge-Commits, die Slipway schon liest |
| **company-mcp** | Freigegebene Skills, KI-Gateway mit Budget, Ereignisspeicher | Oberfläche für Dienst-Tokens | `incident.closed` aus dem Ereignisspeicher auswerten, damit Phoenix keinen zweiten Weg braucht |
| **company-brain** | Zeigt, wo Doku und Code auseinanderlaufen | Datenschutzbeschluss WS-17 | Nachbetrachtungen aus Phoenix als Quelle |
| **ai-learning** | Lernstoff aus echten Specs und Incidents | öffentlich erst nach Schlüsselwechsel | Lehren aus `postmortem.published` |
| **Lodestar** | Begründet, warum etwas gebaut wird | Oberfläche | Erst ausbauen, wenn ein Team den Eingang braucht |
| **sdlc-contracts** | Ein Format für alle Werkzeuge | Version 2.3.0 veröffentlichen | Release nach dem nächsten grünen Lauf |
| **sdlc-plattform** | Belegt das Zusammenspiel | grüner Golden Path in CI | `SPECLAB_SECURE_COOKIES=false` & `SPECLAB_DEMO_SEED=true` im Golden-Path-Compose ergänzt (29.12.); `chain-demo` an Slipway `gate3_ref` angepasst |

### Neun neue Werkzeuge

Alle: Python 3.12, Kommandozeile (`python -m <tool>.cli` und Console-Skript) sowie GitHub Action, Demo, zusammen **258 Tests** (gemessen 29.12.2026). Grenzen und Abweichungen von den Specs stehen im jeweiligen README.

| Projekt | USP | Am eigenen Repo gezeigt | Nächste Verbesserung, wenn jemand es braucht |
|---|---|---|---|
| **Keystone** | Akzeptierte Risiken laufen ab, dann wird die CI rot | 9 Repos geprüft, 0 Fehler; nur sdlc-plattform hat ADRs | Freigaben direkt aus Pull-Request-Reviews lesen |
| **Foundry** | Lokal gleich CI; pinnt Actions selbst | 134 Funde, behoben | Herkunft signieren statt `slsa_level: none` |
| **Crucible** | Zeigt belegte Kriterien, nicht grüne Tests | 0 echte Personendaten in den Fixtures von 9 Repos | Ergebnis als Kommentar am Pull Request |
| **Aegis** | Eine Richtlinie, ablaufende Ausnahmen | Lodestar: 29 Commits, kein Fund | Ausgelieferte Versionen täglich neu prüfen |
| **Slipway** | Ohne Beleg kein Deploy; Rollback auf die vorige Prüfsumme | echter Rollback mit Docker Compose, lokal | Erster Lauf auf einem Server |
| **Sentinel** | Fehlerbudget stoppt Releases | Regeln mit `promtool` geprüft | SLOs für die vier VPS-Anwendungen |
| **Phoenix** | Schließen nur mit Ursache, Lehre und Maßnahme | nur Demo, es gab keinen Incident | Abschluss direkt an company-mcp geben |
| **Tidemark** | Zeigt Unsicherheit, wirft Personen weg | sdlc-contracts: 4 Releases, Median 142 h | Weitere Kennzahlen aus dem Katalog |
| **Portcullis** | Findet Standardwerte, zeigt nie Werte | 37 Zeilen in 10 Repos | Rollenkatalog freigeben, Inventar mit Besitzern füllen |

Zusammenspiel: `python chain-demo/run.py` führt eine erfundene Änderung durch alle neun. Alle 26 Ereignisse bestehen die Vertragsprüfung. Slipway rollt dabei nichts aus.

## 4. Reihenfolge

| Wann | Was | Fertig, wenn |
|---|---|---|
| Erledigt (27.–29.12.) | Änderungen committet/gepusht, `sdlc-contracts` und alle 9 Werkzeuge in CI grün, Feature-PRs (`company-brain#15`, `sdlc-plattform#21`, `#23`) gemergt | 17/19 Repos auf `main` CI-grün (`ACTOR`/`ai-learning`: Billing-Blocker) |
| Behoben (29.12.) | `golden-path` HTTP-403-Cookie-Fix, `chain-demo` `gate3_ref`-Fix, `scripts/tests` Python-3.12-Fix (82/82 inkl. SemVer-Test), `check-fixtures.py` SemVer-Fix, `cli.py` `__main__`-Guard in 9 Werkzeugen, `CONTRACTS_READ_TOKEN`-Fallback für Dependabot-PRs | per PR auf `main` gemergt; CI-Läufe separat prüfen |
| Sofort | GitHub-Billing freischalten + alte Schlüssel wechseln (ACTOR, ai-learning) | beide Repos CI-grün und öffentlich |
| Januar | Eigene Änderungen mit `Spec-Ref:` führen | 80 % der neuen Änderungen haben einen Bezug |
| Januar | Eine Anwendung auf den VPS, ausgeliefert mit Slipway | erstes echtes `release.deployed` |
| Februar | ReleaseProof und ein Werkzeug bei einem fremden Team | gemessene Zeit für eine Auditfrage, vorher und nachher |
| 31.03.2027 | Werkzeuge ohne Nutzer archivieren (Vorschlag) | Entscheidung in ADR-005 |

## 5. Bewusst nicht

- Kein eigenes CI-System, kein Scanner, kein Login-Server, kein Alarmdienst.
- Keine Kennzahlen je Person.
- Keine Freigabe durch Agenten.
- Keine weiteren Projekte, bevor eines der vorhandenen einen fremden Nutzer hat.

## 6. Offen für den Betreiber

1. **Zugänge:** `GH_MULTI_REPO_TOKEN` ist in `sdlc-plattform` gesetzt; Lesezugriff auf ACTOR wurde geprüft. Offen: Provider-Schlüsselwechsel sowie VPS-Verknüpfung und Produktionsdomain.
2. **Rollenkatalog** in `Portcullis/catalog/roles.yaml` prüfen und freigeben.
