---
name: sdlc-verification-workflow
description: Use when verifying an implementation, acceptance criteria, build, test, or release claim in an SDLC workspace repository.
---

# Verifikationsablauf

1. Schreibe die konkrete Behauptung auf, die geprüft werden soll, und mappe jedes Akzeptanzkriterium auf einen Test, ein ausführbares Prüfwerkzeug oder einen nachvollziehbaren Beleg.
2. Lies die lokalen Anweisungen und verwende den kleinsten aktuellen Befehl, der das Verhalten tatsächlich abdeckt. Ein Build allein belegt keine Laufzeitwirkung; ein Teil-Lauf belegt nicht die ganze Kette.
3. Führe die Prüfung aus und lies den vollständigen relevanten Ausgang. Unterscheide exakt zwischen bestanden, fehlgeschlagen, blockiert und nicht verfügbar.
4. Bei Fehlern nenne den ersten reproduzierbaren Fehler und seine Grenze. Verschweige keinen Fehler durch Fallbacks, übersprungene Tests oder Erfolgsmeldungen ohne Beleg.
5. Ändere bei einem reinen Verifikationsauftrag keinen Produktcode. Wenn eine Reparatur beauftragt ist, wechsle zum Implementierungsablauf und prüfe die Regression anschließend erneut.
6. Stoppe, wenn die geforderten Belege vorliegen. Nenne verbleibende Unsicherheit, nicht ausgeführte Prüfungen und deren Grund.
