---
name: plattform-golden-path
description: "Golden Path oder Ketten-Demo starten, erweitern oder reparieren – run.py, Schritte 1 bis 8, chain-demo, Compose, Trace, Ports."
---

# Golden Path und Ketten-Demo

Zwei verschiedene Läufe: `chain-demo/run.py` prüft die Werkzeuge offline und schnell, `golden-path/run.py` die laufenden Dienste mit Docker.

1. Beginne mit `python chain-demo/run.py`. Rot hier heißt: Der Fehler liegt in einem Werkzeug oder Vertrag, nicht in Docker.
2. Golden Path: in `golden-path/` die Dienste mit Compose starten, dann `python run.py --check-only`, danach die Schrittgruppen einzeln.
3. Bei einem Fehler den ersten roten Schritt im betroffenen Repo beheben. Eine Umgehung im Lauf verdeckt den Bruch der Kette.
4. Neuer Schritt: Er prüft eine Wirkung beim Empfänger und nicht nur einen HTTP-Code. Test unter `golden-path/tests/`.
5. Der CI-Lauf deckt nur einen Teil ab (ohne ACTOR). „Ganze Kette grün“ gilt nur nach einem vollständigen lokalen Lauf.

Fertig, wenn `python -m unittest discover -s tests -v` in `golden-path/` grün ist und der Bericht nennt, welche Schritte wirklich liefen.
