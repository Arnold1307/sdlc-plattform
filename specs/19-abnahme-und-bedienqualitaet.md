# WS-19: Abnahmefähigkeit und Bedienqualität

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: **Entwurf zur fachlichen Freigabe** · Stand: 12.11.2026 · Grundlage: [Prüfbericht](../docs/reviews/2026-11-12-produkt-technologie-ux.md).

Ergänzt WS-02/03/05/06/09/11/12/13; ersetzt deren Anforderungen nicht. WS-18 bestimmt weiterhin den Produktschnitt. Diese Spec priorisiert Qualitätslücken und definiert deren gemeinsame Abnahme; sie erklärt keine bestehende Funktion nachträglich für freigegeben.

## Problem und Nutzer

Das Portfolio hat lauffähige Teilabläufe, aber keine vollständig belegte Lieferkette. Lokale Migrationskorrekturen werden für den Demo-Start benötigt, der Trace-Nachweis ist rot und SpecLabs mobile Startseite ist bei 390 px stark eingeschränkt. Aufgabenstatus und tatsächliche Belege widersprechen sich teilweise.

PO/BA brauchen verständliche offene Entscheidungen; Entwickler brauchen eine zuverlässige Übergabe; Release-Verantwortliche brauchen nachvollziehbare Freigaben und sichtbare Lücken. Ein Pilotteam muss den Prozess mit einer klaren Zuständigkeit je Artefakt durchlaufen können.

## Gewählter Ansatz und Alternativen

Empfohlen: den bestehenden ACTOR-Golden-Path stabilisieren, SpecLabs responsive Shell korrigieren und den Nachweis pro Release nach WS-06 liefern. Das nutzt bestehende Produktgrenzen und liefert prüfbaren Nutzen.

Alternative A: zuerst alle Oberflächen vereinheitlichen. Liefert Konsistenz, verschiebt aber die Funktionsabnahme. Alternative B: zusätzliche autonome Agentenfunktionen. Vergrößert derzeit die Zahl unbelegter Übergaben. Beide werden bis zum nachgewiesenen Kernablauf zurückgestellt. Die Umsetzung beginnt erst nach fachlicher Freigabe dieses Entwurfs; die vom Nutzer angeforderte Analyse und Spec sind davon unabhängig fertigzustellen.

## Anforderungen

### A-1 — P0: Reproduzierbarer Start und Migration

SpecLab und ACTOR müssen aus einem benannten Commit mit dokumentiertem Startbefehl starten. CI prüft eindeutige Flyway-Versionen, neue Datenbanken und Upgrades einer repräsentativen Bestandsdatenbank. Bei historischer Versionskollision werden betroffene Umgebungen und ein expliziter Migrationsweg dokumentiert. Keine automatische Löschung oder stille Reparatur der Schemahistorie.

### A-2 — P0: Durchgängiger, echter Nachweis

Ein Lauf mit Demo-Daten durchläuft SpecLab → ACTOR → Prüfstand → company-brain. Export, Import, Review-Receipt, Feedback und Wissensaktualisierung müssen inhaltlich sowie technisch geprüft werden. Ein Neustart darf keinen bereits angenommenen Vorgang duplizieren. Healthchecks und vorbereitete KI-Antworten bleiben als solche gekennzeichnet; ein simuliertes Release belegt keinen produktiven Deploy.

### A-3 — P0: Beobachtbare Übergaben und belastbare Diagnose

WS-02 AK-1–AK-3 brauchen echte Belege: Trace-Spans beteiligter Dienste, Spec-Referenz, nachvollziehbare Kontextfortsetzung und Loki-Logeintrag mit Sprung nach Tempo. Der Runner unterscheidet fehlenden Export, unerreichbares Tempo, fehlenden Trace und fehlende Dienst-Spans. Fehlgeschlagene Prüfungen liefern einen Fehlerexitcode. Netzwerknamen, effektive Ports, Export-Endpoints und aktivierte Telemetrie müssen zur laufenden Compose-Konfiguration passen.

### A-4 — P1: Gateway als einheitlicher Kontrollpunkt

WS-03 wird in der Reihenfolge T8, Vertragstests, erster Consumer, weiterer Cutover abgearbeitet. Alle unterstützten API-Formate durchlaufen Authentifizierung, Mandanten-/Datenklassenprüfung, Kostenkontrolle und Ledger. Der dateibasierte Alias `test` ist eindeutig als Demo markiert und darf in Produktionsumgebungen nicht unbemerkt echte Antworten ersetzen. Provider-Abbruch, Streaming-Abbruch und Wiederholung haben definierte Kosten-/Ledger-Semantik.

### A-5 — P1: Responsive Arbeitsoberfläche

SpecLab unterstützt 390, 768 und 1280 CSS-Pixel sowie eine Prüfung bei 200 % Zoom. Unterhalb des geeigneten Breakpoints ersetzt ein Drawer die feste Sidebar. Header, Projektwechsel, Suche, Abmelden und primäre Seitenaktion bleiben erreichbar. Karten werden lesbar umgebrochen. Horizontales Scrollen ist auf dafür ausgewiesene Tabellen-/Boardbereiche beschränkt, nicht auf die gesamte Seite.

### A-6 — P1: Zugängliche Navigation und Zustände

Drawer und Dialoge haben zugängliche Namen, Fokusführung, Escape-Schließen und Fokusrückgabe. Jede Kernaktion ist per Tastatur erreichbar. Fehler und Status werden als Text verständlich, nicht allein durch Farbe. Laden, leerer Bestand, fehlende Rechte, Netzwerkfehler und Wiederholung erhalten unterscheidbare Zustände. Rechte bleiben serverseitig geprüft.

### A-7 — P1: Nachweise bestimmen den Status

Jede Abnahme referenziert Anforderung, Commit, Umgebung, Datum, Prüfbefehl und Ergebnisartefakt. Statuswerte unterscheiden geplant, implementiert, lokal geprüft, E2E belegt und für die Zielumgebung freigegeben. Fehlende oder fehlgeschlagene Pflichtnachweise verhindern die Freigabe; ein erfolgreich gebautes Testartefakt darf nicht als bestandener E2E-Lauf erscheinen.

### A-8 — P1: Bestehende Produktgrenzen umsetzen

KANON bleibt führend für freigegebene Skills, company-mcp liefert aus und company-skill-path ist Autoren-/Vorschlagsworkflow. Vollständige Bundle-Erhaltung und Herkunft werden vor dem verbindlichen Cutover geprüft. Anmeldung wird nach WS-04 konsolidiert; Live-SSO und Rollen werden in einer dafür freigegebenen Umgebung abgenommen.

### A-9 — P1: Nachweis pro Release als Pilotfunktion

Das Modul aus WS-06 verknüpft exakte Spec-Version/Kriterien, Commit/MR, deterministische Prüfungen, akzeptierte Review-Ergebnisse, Modell-/Skill-Versionen, Kosten und menschliche Freigaben. Für fehlende Daten wird keine Vollständigkeit erfunden. Zugriff und Export folgen den Berechtigungen der Quellen; der Bericht speichert keine Prompt-Klartexte als Standardnachweis. Nachträglich geänderte/veraltete Quellen werden erkennbar.

### A-10 — P2: Pilot und Nutzenmessung

Mit einem Team und einem definierten Ablauf werden Ausgangswerte und Pilotwerte für Zeit bis zur Freigabe, Nacharbeit, akzeptierte Fehlermeldungen, Fehlalarme und Kosten pro abgeschlossener Aufgabe erhoben. Modellqualität wird auf freigegebenen, getrennten Fällen gemessen; Datenschutzbeschluss gemäß WS-17 bleibt Voraussetzung für echte Eval-Daten. Vor Pilotbeginn werden Erfolgsschwellen vereinbart; es gibt keine hier erfundenen Erfolgsquoten.

### A-11 — P2: Änderungen wirken auf Nachweise

Auf stabilen IDs basierende Auswirkungsanalyse zeigt nach einer Spec-Änderung betroffene Kriterien, Tickets, Tests und Wissensseiten. Eine Beziehung ist als belegte Verbindung, Vorschlag oder unbekannt erkennbar. Neue Spec-Versionen dürfen keine alten Freigaben stillschweigend übernehmen.

### A-12 — P1: Produktfamilie schrittweise vereinheitlichen

Gemeinsame Farben/Statusbegriffe, Abstände und Bausteine werden nach WS-13 eingeführt. Rollenbezogene Navigation und Verweise in führende Systeme haben Vorrang vor rein dekorativen Umbauten. Die Framework-Wahl bestehender Anwendungen wird dadurch nicht geändert. Desktop-only-Anwendungen erhalten dokumentierte Mindestfenstergrößen; mobile Ziele gelten ausdrücklich für die Web-Anwendungen.

## Akzeptanzkriterien

| ID | Gegeben / Wenn | Dann / Nachweis |
|---|---|---|
| AK-1 | Frischer Checkout und leere DB; anschließend repräsentativer Bestands-Snapshot | Beide Starts gelingen ohne manuelles Reparieren; Versionen eindeutig; Daten und Schema validiert (A-1) |
| AK-2 | Derselbe freigegebene Demo-Fall läuft zweimal durch alle vier Dienste | Inhaltliche Receipts und Wiki-Referenz stimmen; Wiederholung erzeugt keine Doppelartefakte; Trace/Loki-Nachweise liegen vor (A-2/A-3) |
| AK-3 | Tempo/Collector wird gezielt unerreichbar oder ein Dienst exportiert keine Spans | Diagnose benennt die betroffene Stufe; Check endet ungleich 0; keine Erfolgsmeldung (A-3/A-7) |
| AK-4 | SpecLabs Login, Mein Tag, Board und ein Freigabedialog bei 390/768/1280 px und 200 % Zoom | Primäraktion sichtbar oder eindeutig erreichbar; keine globale horizontale Überbreite; Drawer/Tastatur bedienbar; Screenshots und axe ohne serious/critical Befunde für diese Zustände (A-5/A-6) |
| AK-5 | Ein laufender Gateway-Consumer erhält unzulässige Datenklasse, erschöpftes Budget oder Providerfehler | Vor unzulässigem Provideraufruf ablehnen; definierte Fehlerantwort; nachvollziehbarer Ledger ohne Klartext; Negativtests bestehen (A-4) |
| AK-6 | Eine Release-Abnahme verlangt ein fehlendes oder rotes Pflichtartefakt | Bericht nennt die Lücke und blockiert Freigabe; gespeicherter Status nennt Commit/Umgebung (A-7/A-9) |
| AK-7 | Eine Spec wird nach einer Freigabe geändert | Bestehende Freigabe bleibt an alter Version; Auswirkungen auf verknüpfte Kriterien/Tickets/Wissensseiten werden angezeigt, Unbekanntes bleibt sichtbar (A-11) |
| AK-8 | Pilot mit vorher vereinbarter Vergleichsmethode | Ergebnis enthält Ausgangswerte, Fallzahl, Fehler-/Kostenwerte und Grenzen; keine ungeprüfte Markt-/Qualitätsgarantie (A-10) |

## Lieferreihenfolge

1. Start-/Upgrade-Nachweis und korrekten Status sichern (A-1/A-7).
2. Trace-Export und echten Golden Path abnehmen (A-2/A-3).
3. Responsive Freigaben sowie Gateway mit einem Consumer stabilisieren (A-4/A-5/A-6).
4. Release-Nachweis und Pilot liefern (A-8/A-9/A-10).
5. Auswirkungsanalyse und Vereinheitlichung nach beobachtetem Nutzen ausbauen (A-11/A-12).

## Nicht-Ziele und Freigabefragen

Keine zusätzlichen Produkt-Repositories, keine pauschale React-/Angular-Migration und keine neue Agentenrolle in diesem Arbeitsbereich. Ein erfolgreicher Demo-Lauf ist keine Produktionsfreigabe aller elf Produkte.

Vor dem jeweiligen Pilot sind Zielteam, Zielumgebung, mobile Kernabläufe, zugelassene Anbieter/Datenklassen und die Erfolgsschwellen festzuhalten. Diese Entscheidungen blockieren weder den vorliegenden Befund noch die Ausarbeitung der Aufgaben.

Aufgaben: [WS-19 Plan](../tasks/19-abnahme-und-bedienqualitaet.md).
