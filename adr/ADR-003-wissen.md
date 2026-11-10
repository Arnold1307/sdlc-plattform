# ADR-003: Wissen aus Code, Abweichung und Chat

Status: Angenommen · 10.11.2026 · Entscheidung E3 · Spec WS-08

## Kontext

openwiki erzeugt Wiki aus Code. company-brain vergleicht Vault und Projekt und kennt Go-live-Status. contextchat ist Chat mit eigenem Index. Drei Wege zu Antworten aus Doku und Code erzeugen doppelte Pflege und widersprüchliche Quellenangaben.

## Entscheidung

openwiki erzeugt und pflegt Wissen aus Code. company-brain wird auf die Abweichungsprüfung (Vault ↔ Projekt, Go-live-Status) reduziert; die Verkleinerung startet erst, wenn die company-brain-Spec freigegeben ist. contextchat ist die Chat-Oberfläche über beide und spricht sie per MCP an. Ein eigener Dokumentenindex in contextchat bleibt nur für Ad-hoc-Uploads des Nutzers.

## Folgen

- contextchat-Antworten nennen die Quelle (`openwiki` oder `company-brain`).
- Kein zweiter Wiki-Generator und kein zweiter Drift-Checker.
- Eval-Exporte aus contextchat brauchen vor Realdaten den Datenschutzbeschluss (WS-17 / ADR-005).

## Alternativen

- company-brain als führendes Wissenssystem: vermischt Drift-Prüfung mit Wiki-Erzeugung.
- contextchat mit eigenem Vollindex: verdoppelt openwiki und macht Quellenangaben unklar.
