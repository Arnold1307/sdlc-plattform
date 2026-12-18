# WS-14: Prüfstand-Replay bekannter Fehler

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: Entwurf · Phase 2 · Abhängigkeiten: keine (WS-02 T7 verbessert die Spur, ist keine Voraussetzung) · Verbesserungsplan Punkt 1

## Problem

Der Prüfstand prüft Diffs lokal und besteht seine Tests auf gepinnten Python-Images. Ob er **bekannte Fehler in echten Änderungen** findet, ist nicht belegt. `Pipeline/TODO.md` lässt den Anschluss an echte Merge Requests offen. Dafür fehlen eine GitLab-Testinstanz, Modellschlüssel und die Anbieterfreigabe aus `MVP_DECISION.md`.

WS-05 schließt echte GitLab-Instanzen ausdrücklich aus. Solange der Replay an diesen drei Blockern hängt, bleibt der zentrale Nutzen des Prüfstands eine Hypothese. `publish_output`, Webhooks, Labels und Changelog-Commits bleiben laut TODO hinter einem Security-Review und gehören nicht in diesen Nachweis.

## Ziel

Ein fester Satz aufgezeichneter Änderungen mit bekannten Fehlern läuft offline durch den Prüfstand. Der Lauf nennt pro Fall, ob der erwartete Befund getroffen wurde. Ein Live-Lauf gegen GitLab ist ein zweiter, ausdrücklich freigegebener Schritt und blockiert den ersten Nachweis nicht.

## Ausgangslage

- Read-only-Diffclient, Record/Replay und der Scorer sind vorhanden (`Pipeline/TODO.md`, Kapitel 8 und PR-Agent).
- Im Repository liegen zehn synthetische Smoke-Fälle. Ein unabhängig gelabelter Holdout fehlt (`Pipeline/TODO.md`, Abschnitt 4).
- Secret-Scan, Größen- und Seitengrenzen und SHA-Prüfung vor der Übergabe sind lokal gehärtet.

## Anforderungen

- **A-1 Fixture-Satz.** Mindestens 20 Fälle unter `Pipeline/eval/replay/`, jeder Fall eine aufgezeichnete Diff-Datei plus `expected.toml`: Dateipfad, erwartete `rule_id` oder „kein Befund“, Schwere. Mindestens 8 Fälle sind echte, bereits gemergte Änderungen mit einem damals bekannten Fehler. Die übrigen dürfen synthetisch sein, müssen aber denselben Vertrag erfüllen. Keine Zugangsdaten, keine Bearer-Token, keine Kundennamen im Klartext.
- **A-2 Herkunft.** Jeder echte Fall hat `source` (`gitlab` oder `github`), Projekt, MR- oder PR-Nummer, Commit-SHA und das Datum der Aufzeichnung. Die Diff-Datei ist die Aufzeichnung, nicht ein Live-Abruf.
- **A-3 Offline-Lauf.** `pruefstand-replay --dir eval/replay --engine local` bewertet nur die aufgezeichneten Diffs. Er ruft kein GitLab, kein GitHub und kein Modell auf. Exit-Code 0 nur, wenn jeder Fall den erwarteten Befund auf demselben Dateipfad trifft und kein Fall einen zusätzlichen Befund der Schwere `critical` erzeugt.
- **A-4 Bericht.** Der Lauf schreibt `eval/replay/out/<datum>.json` mit Fall-ID, getroffen ja/nein, Präzision und Trefferquote über den Satz. Das Format bleibt das vorhandene Regressionsergebnis; es entsteht kein zweites Scorer-Schema.
- **A-5 Modell-Lauf, opt-in.** `pruefstand-replay --engine agent` ist nur mit gesetztem Schlüssel und dem Alias aus der Provider-Matrix erlaubt. Ohne Schlüssel endet der Befehl mit Exit-Code 2 und der Meldung `provider_not_approved`. Ergebnisse landen in `model.jsonl` und ersetzen den Offline-Lauf nicht.
- **A-6 Live-GitLab, opt-in.** Ein CI-Job in einem isolierten GitLab-Testprojekt ist eine eigene Aufgabe. Er startet nur, wenn Instanz-URL, Token und Anbieterfreigabe gesetzt sind. Fehlt eines davon, wird der Job übersprungen und der Fixture-Lauf bleibt grün.
- **A-7 Grenzen.** Der Replay nutzt die vorhandenen CLIs. Er ändert `publish_output`, Webhook-Betrieb, MR-Labels und Changelog-Commits nicht.

## Akzeptanzkriterien

### AK-1
- **Gegeben** der Fixture-Satz und keine Netzwerkverbindung
- **Wenn** `pruefstand-replay --dir eval/replay --engine local` läuft
- **Dann** ist der Exit-Code 0 und der Bericht nennt für jeden Fall `getroffen: true`

### AK-2
- **Gegeben** ein Fall, dessen erwartete `rule_id` im Diff nicht mehr vorkommt
- **Wenn** der Offline-Lauf läuft
- **Dann** ist der Exit-Code ungleich 0 und der Bericht nennt die Fall-ID

### AK-3
- **Gegeben** kein Modellschlüssel
- **Wenn** `--engine agent` aufgerufen wird
- **Dann** ist der Exit-Code 2 und es wurde kein HTTP-Aufruf an einen Modellanbieter gesendet

### AK-4
- **Gegeben** GitLab-URL oder Anbieterfreigabe fehlen
- **Wenn** der CI-Job für den Live-Lauf startet
- **Dann** endet er als übersprungen und der Fixture-Job bleibt der erforderliche Check

## Nicht-Ziele

- Kein Schreiben in Merge Requests.
- Kein Ersatz für WS-11. Der Replay belegt die heutige Erkennung; die Sperre bei Modellwechsel bleibt WS-11.
- Keine neuen synthetischen Fälle über den Satz hinaus, solange AK-1 nicht grün ist.

## Risiken

- **Echte Diffs enthalten Geheimnisse.** Gegenmaßnahme: Aufzeichnung nur nach Secret-Scan, Ablage der echten Fälle in einem zugriffsbeschränkten Speicher, im Repo nur synthetische Stellvertreter plus ein Prüfsummenmanifest.
- **Zu kleine Stichprobe.** 20 Fälle belegen den Mechanismus, nicht die Produktreife. Die Spec nennt das im Bericht als Stichprobengröße.
