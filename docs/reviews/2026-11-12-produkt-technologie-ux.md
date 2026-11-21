# Prüfung des SDLC-Portfolios: Produkt, Technik und Bedienung

Stand: 12.11.2026. Umfang: elf Produkt-Repositories sowie `sdlc-contracts` und `sdlc-plattform`. Auftrag: Verbesserungen, Funktionsfähigkeit, Layout und offene Punkte bewerten und spezifizieren.

## Urteil und Grenzen

**Das Portfolio ist teilweise funktionsfähig; eine vollständige Betriebs- oder Releasefreigabe ist nicht belegt.** Die laufende Demo, einzelne Builds und ausgewählte Tests sind nachvollziehbar. Die durchgängige Nachweiskette, produktive Integrationen und sämtliche Oberflächen sind damit nicht abgenommen.

Das ist eine Portfolio-Prüfung mit Code-Stichproben und begrenzten Laufzeitprüfungen, kein vollständiges Audit aller Funktionen, Mandanten- und Sicherheitsgrenzen. Visuell geprüft wurden SpecLabs Login und angemeldete Startseite. ACTOR und company-mcp wurden hinsichtlich Layout-Code betrachtet; die übrigen Oberflächen wurden nicht visuell abgenommen. Es wurden keine Live-Modellanbieter, GitLab-/Jira-Instanzen oder produktiven Identitätsanbieter aufgerufen.

## Nachweise dieser Prüfung

| Prüfung | Ergebnis | Aussagegrenze |
|---|---|---|
| Repository-Status aller 13 Repos | SpecLab/ACTOR: lokale Umnummerierungen; company-mcp: uncommittierter Gateway-Ausbau | Laufender Demo-Stand ist nicht identisch mit dem veröffentlichten Stand |
| `docker ps` | SpecLab, ACTOR, Alt-Wiki und beide Datenbanken healthy; Collector/Tempo laufen | Health sagt nichts über vollständige Fachabläufe oder Export aus |
| Golden-Path-Protokoll `2026-11-12T072115Z-f18a7727` | Health 3/3; SpecLab-Anlage/Freigabe/Export angenommen; ACTOR-Import HTTP 201; Tempo-Prüfung fehlgeschlagen | Vorhandener Lauf dieser Sitzung, kein neu behaupteter Gesamt-E2E-Erfolg |
| `python -m unittest discover -s tests -v` in `golden-path` | 12/12 bestanden | Unit-Tests, einschließlich gemockter Tempo-Antwort; keine echte Dienste-Kette |
| `mvnw.cmd -q -DskipTests compile` in company-mcp/backend | erfolgreich | Implementierung kompiliert, aber nicht dadurch fachlich abgenommen |
| `mvnw.cmd -q -Dtest=GatewayEndpointsTest test` | 6 Fälle, 0 Failures, 6 Errors; Spring-Kontext startet nicht | Kein Endpunktfall erreicht seine fachlichen Assertions; kein grüner Gateway-Nachweis |
| SpecLab/frontend: `npm run build` | erfolgreich | TypeScript und Produktionsbundle gebaut; keine vollständige E2E-Abdeckung |
| SpecLab: `node scripts/check-theme-contrast.mjs` | 22 Farbpaar-Prüfungen hell/dunkel bestanden | Kein vollständiger WCAG- oder Screenreader-Nachweis |
| SpecLab: Anmeldung im Browser mit lokalem Demo-Konto | angemeldete Startseite sichtbar | Ein Konto, eine Rolle und ein Projektkontext |
| SpecLab bei 390 × 844 CSS-Pixeln | Dokumentbreite 943 px, Navigation 240 px, Hauptbereich 135 px | Reproduzierbarer responsiver Fehler auf dieser Seite |

Gateway-Ursache laut Surefire-Bericht: `TestResponseCatalog` benötigt `com.fasterxml.jackson.databind.ObjectMapper`, aber dafür ist kein Bean vorhanden. Andere Konfiguration verwendet bereits `tools.jackson.databind.json.JsonMapper`. Der Mapper-Vertrag muss gegen die Boot-4-Konfiguration bereinigt und der echte Kontextstart erneut geprüft werden. Einen isolierten Mock einzusetzen würde diesen Startfehler verdecken. Kompakter Nachweis: [Prüfbefehle und Ergebnis](2026-11-12-pruefergebnisse.txt).

## Konkrete Befunde

### F-01 — P0: Trace-Nachweis fehlt; bisherige Ursachenzuordnung korrigieren

Der Golden-Path-Runner sendet in `run.py:step_health` bereits W3C-`traceparent`. Auch ACTOR-Import und andere Schritte setzen diesen Header. Die frühere Aussage, es werde nur eine lokale ID erzeugt, ist daher als allgemeine Erklärung unzutreffend.

Im Collector stehen tatsächlich empfangene Spans sowie Exportfehler `lookup tempo on 127.0.0.11:53: no such host`. `docker port sdlc-golden-path-tempo-1` liefert in dieser Prüfung keine veröffentlichte Portzuordnung. Das belegt ein Problem des laufenden Observability-Aufbaus; die Compose-Solldatei allein beweist dessen korrekte Laufzeitkonfiguration nicht. Weitere Ursachen sind nicht ausgeschlossen.

**Änderung:** effektive Compose-Konfiguration, Container-Netzwerk/DNS, Tempo-Erreichbarkeit, aktivierte Node-Telemetrie und Exportkette kontrolliert prüfen. Health, Trace-Fortsetzung und Loki-Korrelation getrennt nachweisen. Gemeinsame Trace-ID allein beweist noch keine korrekte Eltern-Kind-Beziehung oder eine echte Service-zu-Service-Übergabe.

Quellen: `golden-path/run.py`, `golden-path/steps/actor_import.py`, `golden-path/steps/trace.py`, `golden-path/compose.yml`, `observability/NACHWEIS.md`; Collector-Logs vom 12.11.2026.

### F-02 — P0: Migrationen blockieren unveränderte Checkouts

SpecLab enthält im Git-Stand zwei V16-Migrationen; ACTOR zwei V3-Migrationen. Die lokalen Umnummerierungen nach V27 beziehungsweise V7 ermöglichten den Demo-Start. Diese Änderungen sind nicht committiert. Vor einer Integration müssen angewendete Migrationsstände bestehender Umgebungen geprüft werden; ein erfolgreicher Start einer Demo-Datenbank ist kein Upgrade-Nachweis.

**Änderung:** frische Installation und Upgrade einer repräsentativen Bestandsdatenbank in CI prüfen; doppelte Versionsnummern vor dem Build ablehnen. Keine automatische Reparatur produktiver Flyway-Historien und kein Löschen von Daten als Standardlösung.

### F-03 — P0: Gateway-Testkontext startet im aktuellen Arbeitsstand nicht

T1–T7 sind im Plan erledigt; T8 ist im Arbeitsbaum vorhanden. `GatewayEndpointsTest.java` existiert tatsächlich unter `src/test/java` — die frühere Aussage, die Datei fehle, entstand durch Lesen des falschen `src/main`-Pfads. Kompilierung ist erfolgreich, der neue Integrationstest scheitert aber vor der Endpunktprüfung am fehlenden Mapper-Bean (siehe Nachweistabelle). Deshalb ist dieser Arbeitsstand nicht integrationsfähig abgenommen. Consumer-Cutover, Modellwechsel-Ereignisse, Lastmessung und Entfernen dezentraler Provider-Schlüssel sind im Plan weiter offen.

**Änderung:** T8 einschließlich Negativfällen abschließen, danach einen Consumer mit Rückfallstrategie migrieren. Budget und Datenklassen müssen auch für Streaming, Embeddings und alternative API-Formate gelten. Freigaben brauchen Tests für Zugriff, Abbruch, Kosten und Fehlerweitergabe.

Quellen: `tasks/03-ki-gateway.md`, company-mcp `gateway/`, `GatewayEndpointsTest.java`.

### F-04 — P1: SpecLab ist am Desktop brauchbar, mobil deutlich eingeschränkt

Positiv: ruhige Flächen, klare aktive Navigation, verständliche nächste Schritte, konsistente Statuskarten. Labels, Skip-Link und Rollenfilter sind vorhanden; Farbpaar-Prüfungen bestehen. Das spricht für eine brauchbare Grundlage.

Bei 390 px bleibt die linke Navigation 240 px breit. Für den Hauptbereich bleiben gemessen 135 px; Texte und Karten brechen stark um, die Kopfzeile überläuft und der Benutzer muss horizontal scrollen. Für Freigaben unterwegs ist das nicht ausreichend. Die Desktop-Seitenleiste bietet viele gleichrangige Ziele; nach Rollen und Nutzungshäufigkeit gruppierte Navigation würde die Orientierung verbessern. Das ist eine Designempfehlung, kein gemessener Usability-Befund.

**Änderung:** auf kleinen Breiten Navigation als zugänglichen Drawer anbieten, Kopfzeile umbrechen, Karten auf eine Spalte setzen, Hauptaktionen sichtbar halten. Tabellen/Boards dürfen begrenzt innerhalb ihres Bereichs scrollen. Vor einem visuellen Komplettumbau die bestehenden Tokens und Komponenten weiterverwenden.

Desktop-Beleg: [SpecLab 1280 × 800](assets/2026-11-12-speclab-desktop.png). Mobil-Beleg: [SpecLab 390 × 844](assets/2026-11-12-speclab-mobile.png).

Quellen: SpecLab `frontend/src/app/AppLayout.tsx`, `Sidebar.tsx`, `index.css`. ACTOR hat im Layout-Code bereits eine umschaltbare Sidebar; company-mcp einen Drawer-Breakpoint. Daraus folgt keine visuelle Abnahme dieser beiden Produkte.

### F-05 — P1: Statusdokumente überschätzen teilweise die Abnahme

README/Aufgaben nennen WS-05 T1–T11 erledigt, während der konkrete Trace-Lauf rot ist und `observability/NACHWEIS.md` gemeinsame Nachweise offen lässt. Simulationen wie `release.deployed` müssen als solche erkennbar bleiben. Ein CI-Workflow im Repository ist kein Beleg für einen erfolgreichen CI-Lauf.

**Änderung:** pro Kriterium Implementierung, Unit-Test, Dienstetest, E2E-Nachweis und Produktionsnachweis unterscheiden. Datum, Commit, Umgebung und Artefakt verknüpfen. Ein fehlender Beleg darf keinen grünen Freigabestatus ergeben.

### F-06 — P1: Betriebs- und Integrationsfreigaben bleiben offen

| Produkt | Offene Punkte aus aktuellem Repo-Stand | Einordnung |
|---|---|---|
| SpecLab | Migration, tatsächlicher Übergabe-/Trace-Nachweis, responsive Shell | Teile der Demo nachgewiesen |
| ACTOR | Migration, Integration mit Wissen/Gateway, vollständiger Review-Rückweg | Import nachgewiesen; weitere Abläufe nicht vollständig abgenommen |
| Pipeline | isolierter Live-GitLab-/Modelltest, Anbieterfreigabe, unabhängiger Eval-Datensatz | Offline-Review kann sinnvoll sein; Live-Nutzen noch zu belegen |
| company-mcp | Gateway T8–T14, Modell-/Skill-Regression, Consumer-Cutover | Build erfolgreich; nicht als Gesamtplattform freigegeben |
| company-skill-path | vollständiger Bundle-Erhalt, atomare Veröffentlichung, sichtbare Sync-Fehler, CI/Backup, Sitzungen | Aus TODO abgeleitet, nicht alles erneut reproduziert |
| KANON | Herkunftsprüfung importierter Skills | Lizenzprüfung ersetzt keine Herkunftsprüfung |
| contextchat | fachliche/Datenschutzfreigabe des Eval-Exports | Technischer Export ist keine Freigabe zur Datennutzung |
| ai-learning | OIDC mit Live-Mandant und Rollen | Medien-/Lernabläufe nicht neu vollständig geprüft |
| Alt-Wiki | ACTOR-Kontextvertrag und beobachtbare Aktualisierung | Health bestätigt; Kontextintegration nicht abgenommen |
| company-brain | auf Drift-Prüfung begrenzter Lieferumfang und eigene Abnahme | Produktgrenze laut Produktkarte; keine neue Laufzeitabnahme |
| Pontix | Jira-Sidecar im eigenen Integrationspfad abnehmen | ACTOR-Golden-Path belegt Pontix nicht |

Die Grundsatzentscheidung zu Skills ist bereits getroffen: KANON führt, company-mcp liefert aus, company-skill-path bearbeitet Vorschläge. Sie erneut zu diskutieren wäre doppelte Arbeit; die Umsetzung und Migration müssen nachgewiesen werden.

## Fachlicher Ausbau und möglicher USP

**Empfehlung: einen nachprüfbaren Release-Nachweis zum ersten gemeinsamen Produkt machen.** Ein Reviewer soll aus einem Release zur freigegebenen Spec, den Änderungen, den geprüften Kriterien, verwendeten Modellen/Skills, Kosten und Freigaben navigieren können. Fehlende oder veraltete Belege werden sichtbar. Das baut auf WS-06 und WS-09 auf und ist kein zusätzliches Parallelprodukt.

Ein Alleinstellungsmerkmal ist damit eine zu validierende Produkthypothese, keine hier belegte Marktbehauptung. Differenzierung entsteht durch die Qualität der Beweiskette und den gemessenen Kundennutzen.

Sinnvolle Erweiterungen nach Stabilisierung:

1. **Auswirkungsanalyse bei Spec-Änderungen:** betroffene Kriterien, Tickets, Tests und Wiki-Seiten nennen; unbekannte Beziehungen sichtbar lassen. Erfordert stabile IDs und belegte Verknüpfungen.
2. **Vergleich von Modell-/Skill-Versionen vor Freigabe:** akzeptierte Fehlerfunde, Fehlalarme, Latenz und Kosten auf freigegebenen Fällen vergleichen. An WS-11/WS-14 anschließen.
3. **Arbeitsplatz nach Rolle:** PO sieht offene Entscheidungen, Entwickler die nächste Aufgabe, Release-Verantwortliche fehlende Nachweise. Zuerst Nutzerbeobachtung, dann Navigation vereinfachen.
4. **Kontrollierter Lernkreislauf:** aus bestätigten Review-/Incident-Befunden Regelvorschläge erzeugen, nach menschlicher Triage über KANON veröffentlichen. Keine automatische Regelveröffentlichung aus ungeprüften Modellantworten.

Priorität: erst Startbarkeit und E2E-Belege, dann mobile Freigaben und Gateway-Cutover, danach Release-Nachweis und gemessener Pilot. Neue Agentenrollen, eine weitere Chat-Oberfläche oder Framework-Migrationen haben aktuell keinen belegten Vorrang.

Umsetzung: [WS-19 Spec](../../specs/19-abnahme-und-bedienqualitaet.md) und [Aufgaben](../../tasks/19-abnahme-und-bedienqualitaet.md).
