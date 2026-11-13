# Ausnahme-Protokoll: übersprungenes Gate

Stand: 2026-11-13 · Status: Vorlage · Anlass: Workflow `urgent-hotfix` (SpecLab) oder jeder andere Fall, in dem ein Gate ohne die vorgesehene menschliche Freigabe durchlaufen wird

Ein Ausnahme-Protokoll gehört zu jedem Vorgang, bei dem ein Gate nicht wie vorgesehen besetzt ist. Es wird vor oder unmittelbar nach dem Schritt angelegt, nicht erst bei der Nachbetrachtung. Keine Namen eintragen. Es stehen Rollen und Kennungen.

---

## Warum dieses Protokoll

Der Workflow `urgent-hotfix` (SpecLab) sieht eine Freigabe durch `role:manager` vor. Nach 7200 Sekunden eskaliert die Freigabe an `role:cto`. Die Deploy-Stufe hat keine Freigebenden (`approvers: []`, `requiredApprovals: 0`) und startet über `ApprovedByAll`. Der Workflow enthält keinen ausdrücklichen Überspringen-Pfad. Ob ein Timeout ohne Freigabe weiterlaufen kann, ist im Code nicht geprüft. Dieses Protokoll macht jeden solchen Fall sichtbar.

Der Nachweis (company-mcp, `EvidenceBuilder`) erzeugt die Lücke `MERGE_WITHOUT_HUMAN_APPROVAL`, wenn kein Mensch den Merge freigegeben hat. Ein Ausnahme-Protokoll ersetzt diese Lücke nicht. Es erklärt sie.

---

## Kopf

| Feld | Eintrag |
|---|---|
| Ausnahme-ID | `AUS-JJJJ-NNN` |
| Workflow (z. B. `urgent-hotfix`) | |
| Vorgang / Release / Commit | |
| Incident-ID (falls vorhanden) | |
| Status | offen / befristet / geschlossen |

---

## Ausnahme

| Feld | Eintrag |
|---|---|
| **Gate** | [ ] Gate 1 (Spec-Freigabe, RE + DEV) [ ] Gate 2 [ ] Gate 3 (Deploy-Freigabe) [ ] Merge-Freigabe durch Mensch [ ] Prüfstand-Review [ ] anderes: ___ |
| **Grund** | (Freitext: welche Lage erzwingt die Ausnahme. Konkret, z. B. „Produktionsausfall Dienst X, Freigeber nicht erreichbar“.) |
| **Entscheidende Rolle** | (Rolle, z. B. `manager`, `cto`, `Incident-Leitung`. Keine Namen.) |
| **Zeitpunkt der Entscheidung (UTC)** | |
| **Zeitpunkt des Schritts (UTC)** | |
| **Befristung** | Die Ausnahme gilt bis: ___ (Datum oder Ereignis). Die Obergrenze ist offen (siehe unten). |
| **Kompensierende Maßnahme** | (z. B. Monitoring-Sonderbeobachtung, Rollback-Bereitschaft, Zwei-Personen-Prüfung im Nachgang) |
| **Nachbetrachtung bis** | Entscheidungsdatum + 5 Arbeitstage (WS-10 A-7): ___ |

---

## Ergebnis der Nachbetrachtung

| Feld | Eintrag |
|---|---|
| Ergebnis | [ ] bestätigt (Ausnahme war gerechtfertigt) [ ] nachgeholt (Freigabe wurde nachträglich erteilt) [ ] zurückgenommen (Änderung rückgängig gemacht) [ ] Prozessfehler (Gate hätte gehalten werden müssen) |
| Nachgeholte Freigabe durch (Rolle) | |
| Nachgeholt am (UTC) | |
| Befund für Retro (Verweis auf `retro.md`) | |

---

## Nachweis

| Feld | Eintrag |
|---|---|
| Ereignis in company-mcp (ID oder Link) | |
| Nachweis-Lücke `MERGE_WITHOUT_HUMAN_APPROVAL` im Release-Nachweis (ja / nein, Link) | |
| Pipeline- bzw. Workflow-Lauf (Link) | |
| Freigabe-Eintrag im Workflow (Stufe, Link) | |

---

## Regeln

1. Eine Ausnahme ohne Entscheidende Rolle ist keine Ausnahme, sondern ein Verstoß. Sie wird nicht im Protokoll abgelegt, sondern eskaliert.
2. Die Befristung ist Pflicht. Eine unbefristete Ausnahme gibt es nicht.
3. Die Nachbetrachtung läuft innerhalb von 5 Arbeitstagen. Ein offenes Protokoll nach dieser Frist wird in der Retro gezeigt.
4. Keine Namen, keine Tokens, keine Mail-Adressen im Protokoll.

**Offen:** Obergrenze für die Befristung einer Ausnahme (z. B. in Stunden für `urgent-hotfix`). Wird von der Projektleitung festgelegt.
