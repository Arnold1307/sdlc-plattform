---
name: sdlc-implementation-workflow
description: Use when implementing a feature, bug fix, or requested behavior change in an SDLC workspace repository.
---

# Implementierungsablauf

1. Lies die Anweisungen des Ziel-Repositories, den passenden Engineering-Leitfaden und vorhandene Tests. Prüfe den Arbeitsbaum und erhalte fremde Änderungen.
2. Formuliere das beobachtbare Sollverhalten, Akzeptanzkriterien und Nicht-Ziele. Verfolge Eingaben, Zustandsübergänge und Zuständigkeiten bis zur Schicht, die die Invariante besitzt.
3. Suche nach bestehenden Mustern und passenden Helfern. Ändere die kleinste verantwortliche Stelle; halte Verträge, Kompatibilität und angrenzende Aufrufer konsistent.
4. Ergänze gezielte Regressionstests für das neue oder korrigierte Verhalten. Aktualisiere direkt betroffene Dokumentation und Schnittstellenverträge.
5. Führe zuerst die engsten relevanten Tests, danach den nächsten dokumentierten Prüf-Gate aus. Untersuche Fehler, statt sie zu überspringen oder als Erfolg zu melden.
6. Berichte die Änderung, konkrete Prüfergebnisse und nicht verifizierte Bereiche. Behaupte weder Produktionsbetrieb noch vollständige Abnahme ohne Beleg.

Keine sachfremden Refactorings, zusätzlichen Abstraktionen oder Änderungen an Branch-Schutz, Git-Historie und Remote-Branches ohne ausdrücklichen Auftrag.
