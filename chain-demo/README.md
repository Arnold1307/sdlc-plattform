# Kettenlauf: eine Änderung, neun Werkzeuge

```bash
pip install pyyaml jsonschema
python chain-demo/run.py
```

Der Lauf erwartet die Repos der Werkzeuge und `sdlc-contracts` neben `sdlc-plattform` (sonst `--tools <ordner>`). Er
braucht Git, aber weder Docker noch Netz und dauert unter einer Minute. Ergebnis in `chain-demo/out/`: `events.jsonl` und
`report/report.html`.

| Schritt | Was er zeigt |
|---|---|
| Portcullis, Keystone | Kein Standardpasswort; ohne Security keine Design-Freigabe |
| Foundry, Crucible, Aegis | Artefakt mit Prüfsumme, belegte Kriterien, Gate erst mit begründeter Ausnahme offen |
| Slipway, Sentinel | Ohne Gate 3 abgelehnt; Fehlerbudget fließt in die Entscheidung ein |
| Phoenix | Alarm wird dem letzten Release zugeordnet; Schließen erst mit Ursache und Maßnahme |
| Tidemark, sdlc-contracts | 2 Auslieferungen, 1 Incident, 50 % Fehlerrate; alle Ereignisse passen zum Vertrag |

**Echt:** Werkzeuge, Prüfungen und ihre Ereignisse. **Erfunden:** Shop, Scan-Bericht und Prometheus-Antworten. `spec.approved`
und `llm.run` kommen aus den Fixtures des Vertrags, weil SpecLab und company-mcp hier nicht laufen. Ausgerollt wird nichts.
Den Lauf mit den echten Anwendungen macht der [Golden Path](../golden-path/README.md).
