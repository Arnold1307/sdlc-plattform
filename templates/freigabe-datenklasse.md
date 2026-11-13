# Freigabe: Datenklasse und erlaubte Modelle oder Dienste

Stand: 2026-11-13 · Status: Vorlage, Entscheidung offen · Bezug: `specs/17-eval-datenschutz.md` (WS-17)

Diese Tabelle ordnet jeder Datenklasse die erlaubten Modelle und Dienste zu. Die Zuordnung ist noch nicht entschieden. Alle Felder ohne belegten Eintrag stehen auf `offen`. Es werden nur Klassen aufgeführt, die im Code vorkommen. Weitere Klassen werden erst nach einer Entscheidung ergänzt.

---

## 1. Klassen im Code

Quelle: `company-mcp/backend/src/main/java/de/papplic/ccr/models/DataClassification.java`. Die Reihenfolge ist aufsteigend. `allows(required)` prüft, ob die höchste freigegebene Stufe die verlangte Stufe abdeckt.

| Klasse (Code) | Alias im Gateway-Header `X-SDLC-Data-Class` | Bedeutung | Erlaubte Modelle / Dienste | Status |
|---|---|---|---|---|
| `PUBLIC` | `oeffentlich`, `öffentlich`, `public` | offen | offen | Entscheidung offen |
| `INTERNAL` | `intern`, `internal` | offen | offen | Entscheidung offen |
| `CONFIDENTIAL` | `vertraulich`, `confidential` | offen. WS-10 A-4 nutzt diese Stufe für Regelvorschläge aus Incidents. | offen | Entscheidung offen |
| `RESTRICTED` | `personenbezogen`, `restricted` | offen. WS-17 A-2 führt `personenbezogen` als `gesperrt`. | offen | Entscheidung offen |

Feste Regeln aus dem Code, die schon gelten:

- Fehlt der Header am Gateway, gilt `CONFIDENTIAL` (`GatewayDataClass`, `AliasRegistryService`).
- Unbekannte Werte werden abgelehnt (`DataClassification.parse`).
- Modellfreigabe pro Mandant: `maxClassification` in der Modellregistry (`PUT /models/registry`, nur ADMIN). Ein fehlender Eintrag bedeutet „nicht freigegeben“.

**Konflikt im Code:** `ModelRegistryService` nutzt für einen fehlenden Wert `INTERNAL` (`checkCompliance`, `extractClassification`). Das Gateway nutzt `CONFIDENTIAL`. Dieselbe Anfrage kann also je nach Weg eine andere Stufe erhalten. Die Entscheidung über den Standardwert ist offen.

---

## 2. Klassen aus WS-17 (Eval-Daten, nicht im Code)

WS-17 A-2 nennt je Quelle eine erlaubte Klasse. Diese Klassen existieren im Code nicht. Die Zuordnung ist offen, bis ADR-005 angenommen ist. Solange ist der Export gesperrt (409 `EVAL_EXPORT_NOT_APPROVED`).

| Klasse (WS-17) | Bedeutung laut Spec | Quelle | Erlaubt für | Status |
|---|---|---|---|---|
| `synthetisch` | synthetische Fälle, ohne reale Inhalte | Prüfstand-Smoke-Fälle, SpecLab-Strukturtests | offen | Entscheidung offen (ADR-005) |
| `intern-redigiert` | reale Inhalte nach Redaktion, nur im zugriffsbeschränkten Speicher | contextchat, Prüfstand-Diff, SpecLab-Eingabe | offen | Entscheidung offen (ADR-005) |
| `gesperrt` | `personenbezogen` und unredigierte Kundeninhalte | alle | keine Verwendung, Export verboten | festgelegt durch WS-17 A-2 |

**Konflikt:** WS-17 führt `personenbezogen` als `gesperrt`. Im Code ist `personenbezogen` der Alias für `RESTRICTED`. Die Klasse `RESTRICTED` ist also nicht gleich `gesperrt`. Eine Gleichsetzung braucht eine Entscheidung im ADR-005.

---

## 3. Klassen aus dem Prüfstand-Entscheid (Quellcode)

`Pipeline/MVP_DECISION.md`, Abschnitt 5, nutzt eine dritte Gliederung für Quellcode. Auch sie ist im Code nicht umgesetzt.

| Klasse (Entscheid) | Zielumgebung laut Entscheid | Modell-Provider laut Entscheid | Zuordnung zu Code-Klassen |
|---|---|---|---|
| Streng vertraulich / Core-IP / Kundendaten | nur On-Premise | lokales Modell | offen (vermutlich `RESTRICTED`) |
| Interner Quellcode | EU-souveräne Cloud mit DPA | EU-gehosteter Endpunkt | offen (vermutlich `INTERNAL` oder `CONFIDENTIAL`) |
| Fork-MRs / externe Kontributoren | isolierte CI | kein Modellzugriff | offen |

Die Zuordnung der Spalte rechts ist eine offene Entscheidung. Sie wird nicht stillschweigend gesetzt.

---

## 4. Zu entscheiden

| Nr. | Frage | Freigebende Rolle | Status |
|---|---|---|---|
| E1 | Welche Modelle oder Dienste sind je Code-Klasse erlaubt? | zu benennen | offen |
| E2 | Ist `CONFIDENTIAL` oder `INTERNAL` der Standard, wenn der Header fehlt? Der Code widerspricht sich. | zu benennen | offen |
| E3 | Gleichsetzung `personenbezogen` = `RESTRICTED` = `gesperrt`? | Datenschutzverantwortlicher | offen (ADR-005) |
| E4 | Welche Klasse gilt für die Quellen contextchat, Prüfstand-Diff, SpecLab-Eingabe? | Datenschutzverantwortlicher | offen (WS-17 A-2) |
| E5 | Abbildung der Quellcode-Klassen aus dem Prüfstand-Entscheid auf die Code-Klassen | zu benennen | offen |
| E6 | Redaktionsregeln und Stichprobe für `intern-redigiert` | Datenschutzverantwortlicher | offen (WS-17 A-3) |
| E7 | Aufbewahrungstage für Eval-Exporte (`retention_days`) | zu benennen | offen (WS-17 A-4) |

---

## 5. Verweise

- `specs/17-eval-datenschutz.md`: Beschluss ADR-005, Klassen je Quelle, Mindestredaktion
- `specs/11-regression-modelle-skills.md`: Regressionsläufe, die auf Eval-Daten zugreifen
- `specs/03-ki-gateway.md`: Gateway-Header und Datenklassen
- `templates/lieferant-lizenz-pruefung.md`: Prüfung je Modell, Skill und Bibliothek mit Datenklasse
- `Pipeline/MVP_DECISION.md`, Abschnitt 5: Datenfreigabe-Matrix Quellcode

---

## Hinweise

- Ohne Entscheidung zu E1 ist kein Modell für eine Datenklasse freigegeben.
- Keine Personennamen und keine Tokens in dieser Tabelle.
