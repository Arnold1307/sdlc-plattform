# WS-19: Aufgaben zur Abnahme und Bedienqualität

Stand der Aufgabenliste: 12.11.2026 · Die Tabelle bleibt das Arbeits-Backlog, nicht der aktuelle Implementierungsstatus.

Spec: [WS-19](../specs/19-abnahme-und-bedienqualitaet.md) · Begründung und Nachweise: [Prüfbericht](../docs/reviews/2026-11-12-produkt-technologie-ux.md).

Die Aufgaben koordinieren bestehende Arbeitsbereiche. Technische Umsetzung bleibt in den jeweils genannten Repositories; vorhandene Tickets werden ergänzt statt dupliziert. Umfang und Prüfbefehle sind vor jedem Implementierungsschritt gegen den dann aktuellen Checkout zu konkretisieren.

**Aktuelle Einordnung 14.11.2026:** T1 bleibt teilweise (repräsentative Datenbank-Upgrade-Abnahme fehlt). T2/T3 sind lokal teilweise belegt; Trace-/Golden-Path-Lauf ist vorhanden, GitHub-CI- und Loki-Nachweis fehlen. T4 (Statusabgleich) ist in den aktuellen Übersichten bearbeitet. T5 ist lokal umgesetzt/geprüft; Screenshots und Rollenbreitenprüfung bleiben offen. T6 ist durch lokale Gateway-Suites belegt. Diese Zusammenfassung aktualisiert keine weiteren Tasks und behauptet keinen neuen Testlauf; die Quellnachweise bleiben bei den jeweiligen Repos und im [Projektstatus](../PROJEKTSTATUS.md).

| ID | Priorität | Konkretes Ergebnis / Repo | Abhängigkeit | Abnahme |
|---|---|---|---|---|
| T1 | P0 | SpecLab/ACTOR: lokale Migrationskorrekturen gegen Historien und DB-Snapshots prüfen, Upgrade-Weg dokumentieren, Eindeutigkeitsprüfung in CI | keine | AK-1; kein Flyway repair oder Datenlöschen ohne spezifischen Plan |
| T2 | P0 | sdlc-plattform: laufendes Tempo-Netzwerk, DNS, Ports und Export-Endpoint mit effektiver Compose-Konfiguration abgleichen; Node-Telemetrie aktivieren; Exportfehler gezielt nachstellen | T1 für gesamten Lauf | AK-3; zuerst Root Cause nachweisen, keine bloße Header-Ergänzung |
| T3 | P0 | WS-02 T9/WS-05 T9: echte Übergabe samt Prüfstand-Feedback und Wiki durchführen; Tempo/Loki-Artefakte mit Commit/Trace-ID speichern | T2 | AK-2; Dienst-Spans, Spec-Attribut, Kontextfortsetzung, Logs |
| T4 | P0 | sdlc-plattform: README, Status und Aufgaben mit Nachweisen abgleichen; Simulationen und noch nicht gelaufene CI explizit markieren | vorhandene Befunde; T3 ergänzt Ergebnis | AK-6; Review jedes erledigt-Labels mit Beleg |
| T5 | P1 | SpecLab/frontend: Drawer, umbrechende Kopfzeile, einspaltige Karten; Mein Tag, Board und Freigabe prüfen | keine; vorhandene Tokens nutzen | AK-4 inkl. Tastatur, 200 % Zoom und Screenshots |
| T6 | P0/P1 | company-mcp: zuerst Mapper-Bean-Vertrag im echten Spring-Kontext korrigieren (P0); dann WS-03 T8 und Auth-/Mandanten-/Budget-/Datenklassen-/Abbruchverträge abnehmen; Demo-Alias in Produktion absichern (P1) | laufender Gateway-Stand | Kontextstart und `GatewayEndpointsTest` grün; AK-5 mit positiven/negativen Integrationstests |
| T7 | P1 | WS-03: zuerst einen Consumer umstellen; danach weitere Dienste, Schlüsselabbau, Modellwechsel-Ereignis und Latenzmessung | T6 | AK-5; Serviceaufruf vom Consumer bis Ledger; Rückfall-/Rolloutplan |
| T8 | P1 | WS-06/09: Release-Nachweis in company-mcp als vertikalen Pilotumfang implementieren | T3/T4, Gateway soweit benötigt | AK-6; exakte Versionen, fehlende Belege, Exportrechte |
| T9 | P1 | WS-08/16/04/12: Skill-Bundle-Erhaltung/Herkunft, Dienstidentitäten, Live-SSO, Backup/Restore vor jeweiligem produktiven Cutover abnehmen | freigegebene Zielumgebung | dokumentierte Integrationsfälle und Restore-Protokoll; keine Annahme aus README |
| T10 | P2 | WS-07/11/14/17: Pilotfall-Auswahl und Datenschutzfreigabe, Ausgangsmessung, Modell-/Skill-Vergleich, Ergebnisbericht | T8 und Freigaben | AK-8; Fallzahl, Methode, Kosten, Grenzen |
| T11 | P2 | SpecLab/ACTOR/Alt-Wiki: Änderungsauswirkungen aus stabilen Kriterien-/Artefakt-IDs anzeigen | T8 und geeignete Zuordnungen | AK-7; unbekannte Beziehungen explizit |
| T12 | P2 | WS-13: Design-Tokens/Statusbegriffe, Rollen-Navigation und Querverweise schrittweise vereinheitlichen | T5 und Pilotbeobachtung | Kernaufgaben über App-Grenzen auffindbar; keine Framework-Migration |

## Fertig-Kriterium

Jede umgesetzte Aufgabe referenziert ihre Spec-Kriterien, Commit, Prüfumgebung, ausgeführten Befehl und Ergebnis. Fehlende externe Zugänge erhalten einen konkreten Status mit Umfang der nicht geprüften Fälle. Der aktuelle Bericht ist eine Analyse, kein Nachweis, dass diese Umsetzung bereits erfolgt ist.
## Arbeitsstand 13.11.2026

- **T1 teilweise:** CI-Vorprüfung auf doppelte Flyway-Versionen in SpecLab und ACTOR ergänzt. Die vorhandenen lokalen Umnummerierungen `V16` → `V27` und `V3` → `V7` sind uncommittet; keine repräsentativen Datenbank-Snapshots gefunden. Upgrade-Abnahme und CI-Lauf fehlen.
- *(Historisch; überholt durch Nachtrag T2 unten.)* **T2 teilweise:** Compose-Dateien teilen jetzt `sdlc-observability_default`; Alt-Wiki-Telemetrie ist standardmäßig aktiv. Beide `docker compose ... config -q` Aufrufe waren erfolgreich. Laufende Netz/DNS-/Exportprüfung mangels Zugriff auf `docker_engine` nicht möglich.
- **T6 offen:** Gateway-Testausführung durch Maven-Wrapper-/lokales Repository-Problem verhindert. Der alte Jackson-Bean-Befund wurde im aktuellen Quelltext nicht reproduziert.
- *(Historisch; überholt durch Nachtrag T6 unten.)* **T6 Nachprüfung 13.11.2026:** `company-mcp/backend`: `mvn -B -Dtest=GatewayEndpointsTest test` kompiliert die vorhandenen Quellen und startet den Test, Testcontainers bricht jedoch in `BaseIntegrationTest` vor dem Spring-Kontext ab, da kein Docker-Daemon erreichbar ist. Kein Gateway-Endpunkt und kein Mapper-Bean-Vertrag wurde damit abgenommen.

- **T4 teilweise, 13.11.2026:** WS-05 T9 wurde auf teilweise/offen korrigiert; T10 behauptet keinen ungeprüften grünen CI-Lauf mehr. Pipeline-/Pontix-Branchabweichungen stehen in `PROJEKTSTATUS.md`. WS-02 T6 ist in Alt-Wiki mit `npm test -- test/telemetry.test.ts` (9/9) lokal belegt; WS-02 T7 liegt auf Pipeline-`main`, aber nicht im aktuellen Feature-Checkout.
## Arbeitsstand 13.11.2026, Nachtrag Trace

- **T2 (Exportkette):** Root Cause belegt und behoben (doppelter OTLP-Pfad im Host-Exporter, `golden-path/steps/review.py`). Tempo-Abfrage nach Lauf: HTTP 200 mit vier Diensten. Nachweis: [observability/NACHWEIS.md](../observability/NACHWEIS.md).
- **T3 (teilweise):** Übergabe, Prüfstand-Feedback und Wiki-Merge im Lauf akzeptiert; Tempo-Artefakt gesichert. Loki-Artefakt mit Trace-ID fehlt; Feedback ist eine API-Zustellung, keine menschliche Freigabe.

## Nachtrag 13.11.2026, T6 Gateway

- Mapper-/Kontextbefund: Mit laufendem Docker-Daemon besteht `GatewayEndpointsTest` 6/6; Gateway-Suite gesamt 58/58 grün. Der frühere Befund „fehlender ObjectMapper-Bean“ ist für den aktuellen Stand nicht reproduzierbar.
- Demo-Alias `test` ist in Produktionsprofilen gesperrt (getestet). Offen: Consumer-Umstellung und Registry/Latenz (WS-03).
- **Nachtrag 29.11.2026:** Der Alias hängt nicht am Spring-Profil `test`. Er geht nur an, wenn `gateway.test-mode.enabled` wahr ist. Die Antwortdateien liegen unter `company-mcp/backend/src/test/resources/gateway/fixed-replies/`. Consumer-Umstellung und Lasttest sind seit dem 26.11. abgeschlossen.

- **T5 (lokal belegt):** Mobil-Drawer und umbrechender Header. Nachweis: E2E-Test `SpecLab/frontend/e2e/responsive.spec.ts` (auf HEAD rot, im Arbeitsbaum grün). Ergänzt: Reflow 320 CSS-px und Escape-Fokus (5/5 grün). Offen: Screenshots, Rollen-Breitenprüfung.
