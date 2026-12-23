---
name: plattform-workflow
description: "Wiederverwendbaren GitHub-Workflow ändern – test-stages, security, deploy, Rechte, SHA-Pinning, Gate 3, Aufruf aus anderen Repos."
---

# Gemeinsamer Workflow

1. Aufrufer finden: `rg "sdlc-plattform/.github/workflows"` über alle Nachbar-Repos. Eingaben bleiben für sie gültig; neue Eingaben haben einen Standardwert.
2. Actions auf den vollen Commit pinnen, `permissions` so eng wie möglich, je Job ein Zeitlimit.
3. Fremde Werte über `env:` in Skripte geben, nie direkt in `run:` einsetzen.
4. Produktion läuft nur mit Freigabe an der geschützten Umgebung.
5. Prüfen mit `python scripts/check-workflows.py` (braucht Node und js-yaml) und `foundry lint-ci`.

Aufrufer pinnen auf einen Commit: Eine Änderung wirkt erst nach deren Anhebung. Fertig, wenn mindestens ein Aufrufer mit dem neuen Commit grün gelaufen ist oder du klar sagst, dass das fehlt.
