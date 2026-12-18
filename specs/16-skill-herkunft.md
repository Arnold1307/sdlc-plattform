# WS-16: Herkunft importierter Skills

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 1, vor der Skill-Migration aus WS-08 · Abhängigkeiten: keine · Entscheidung E1 bleibt gültig

## Problem

KANON soll die einzige Schreibstelle für Skills werden (WS-08, ADR-001). Die Lizenzprüfung läuft (`LicenseCheck`). Die Herkunft eines aus GitHub oder GitLab importierten Skills ist nicht geprüft (`KANON/TODO.md`, Abschnitt 3).

Ohne Herkunft kann eine übernommene Datei die Quelle der Wahrheit werden, obwohl Repo, Commit und Lizenz nicht zusammenpassen. company-mcp liefert bereits per Sync aus. Drei Speicher bleiben parallel beschreibbar, bis WS-08 T6–T8 läuft. Diese Spec ändert die Speicherrollen nicht. Sie setzt die Prüfung davor.

Der Prüfstand kann Team-Regeln aus company-skill-path, company-mcp und einem lokalen Code-Wiki-Ordner (`wiki/`, `PRUEFSTAND_WIKI_DIR`) lesen. Welche Quelle verbindlich ist, ist offen (`company-mcp/TODO.md`, `Pipeline/TODO.md`).

## Ziel

Ein Import nach KANON nennt Repo, Commit und Lizenz und lehnt Herkunft ab, die nicht zur Allowlist passt. Erst danach darf die Migration aus WS-08 Schreibwege abschalten. Der Prüfstand liest Regeln nur aus freigegebenen KANON-Skills, die company-mcp ausliefert.

## Anforderungen

- **A-1 Herkunftssatz.** Jeder Import speichert `source_host`, `source_path`, `commit_sha` (40 Hexzeichen) und die bereits ermittelte Lizenz. Fehlt eines, bleibt der Skill im Status `draft` und ist nicht veröffentlichbar.
- **A-2 Allowlist.** Pro Mandant eine Liste erlaubter Hosts und Pfadpräfixe (zum Beispiel `github.com/Arnold1307/`). Hosts außerhalb der Liste, IP-Adressen und Weiterleitungen werden abgelehnt. Fehlercode `PROVENANCE_DENIED`.
- **A-3 Commit bindet den Inhalt.** Die importierten Dateien werden zum genannten Commit gelesen. Der SHA-256 der gespeicherten Nutzlast muss zum erneut gelesenen Baum passen. Abweichung → `PROVENANCE_MISMATCH`, keine Veröffentlichung.
- **A-4 Lizenz bleibt davor.** `LicenseCheck` läuft weiter. Copyleft und unerkannte Lizenzen blockieren wie heute. Herkunft ersetzt die Lizenzprüfung nicht.
- **A-5 Kein Token im Skill.** PATs und Deploy-Keys liegen nur in der Server-Konfiguration. Der Herkunftssatz und die API-Antwort enthalten keine Geheimnisse.
- **A-6 Regelquelle.** Solange ADR-001 nicht umgesetzt ist, ändert diese Spec den Prüfstand-Adapter nicht. Nach der Umsetzung liest der Prüfstand Regeln nur über den company-mcp-Katalog (KANON-Sync). company-skill-path bleibt der Vorschlagseingang, nicht die Regelquelle.
- **A-7 Altbestand.** Bereits veröffentlichte Skills ohne Herkunftssatz werden mit `provenance: missing` markiert. Sie bleiben lesbar. Eine neue Veröffentlichung derselben Linie verlangt A-1.

## Akzeptanzkriterien

### AK-1
- **Gegeben** eine Allowlist `github.com/Arnold1307/`
- **Wenn** ein Import von `gitlab.com/fremd/skill` bei Commit `abc…` angefordert wird
- **Dann** ist der Status nicht veröffentlicht und der Code ist `PROVENANCE_DENIED`

### AK-2
- **Gegeben** ein erlaubtes Repo und ein Commit, dessen Baum vom gespeicherten Paket abweicht
- **Wenn** die Prüfung läuft
- **Dann** ist der Code `PROVENANCE_MISMATCH` und es gibt kein Veröffentlichungsereignis

### AK-3
- **Gegeben** Host, Pfad, Commit und Lizenz passen
- **Wenn** der Kurator veröffentlicht
- **Dann** enthält das Sync-Ereignis an company-mcp den Herkunftssatz ohne Token

### AK-4
- **Gegeben** ein schon veröffentlichter Skill ohne Herkunft
- **Wenn** die Markierung gelaufen ist
- **Dann** ist er weiterhin abrufbar und eine neue Version derselben Linie ohne Herkunftssatz wird abgelehnt

## Nicht-Ziele

- Keine Migration der drei Speicher (WS-08 T6–T8).
- Kein Abschalten der Schreib-APIs in company-mcp oder company-skill-path.
- Keine Euro-Budgetierung. Die bleibt WS-03 A-6.

## Risiken

- **Allowlist zu eng für bestehende Importe.** Gegenmaßnahme: zuerst markieren (A-7), Allowlist mit dem Kurator füllen, dann sperren.
- **Commit nachträglich force-gepusht.** Der gespeicherte SHA-256 der Nutzlast bleibt der Maßstab, nicht der Zweigname.
