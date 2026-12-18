# WS-18: Schnitt und Reihenfolge

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](../docs/overview.svg)

Status: **Angenommen** 10.11.2026 · Abhängigkeiten: keine · Ersetzt keine Spec 01–17, sondern die Reihenfolge, in der sie starten

## Problem

Das Zielbild steht: jede KI-Änderung lässt sich bis zur freigegebenen Anforderung zurückverfolgen, mit Beleg, Modell, Kosten und dem Menschen, der freigegeben hat. Sichtbares Produkt ist der Nachweis pro Release (WS-06).

Gemessen daran ist der Stand:

- WS-01 ist abgeschlossen und getaggt (`sdlc-contracts` 1.0.0).
- WS-02 hat den lokalen Stack und Tracing in SpecLab und ACTOR (T1–T3). T4–T9 sind offen. Die Aufgabenzeile T2 nennt noch die Boot-3-Abhängigkeiten; die gültige Vorlage ist `sdlc-contracts/docs/observability-java.md` (`spring-boot-starter-opentelemetry`).
- Der Golden Path ist nie gelaufen (WS-05).
- Der Ticket-Plan kommt in ACTOR nicht an (WS-15).
- Der Prüfstand ist lokal gehärtet und nicht an bekannten echten Fehlern belegt (WS-14). Live-GitLab, Modellschlüssel und Anbieterfreigabe fehlen.
- E1–E5 sind im README beschlossen und nicht als angenommene ADRs abgelegt. Drei Skill-Speicher sind weiter beschreibbar.
- company-skill-path hat Admin-Bootstrap und Aufrufgrenzen. Die Euro-Grenze fehlt und ist bereits WS-03 A-6. Ein zweites Budget wäre doppelte Arbeit.
- company-brain bleibt ein Entwurf. contextchat-Eval ist technisch exportierbar und fachlich nicht freigegeben.
- WS-12 beschreibt CI und Scans auf dem Stand vom 08.11.2026 (fehlende Remotes, abweichende Branches). Die 13 Repos liegen seit dem 09.11.2026 auf `main` und sind gepusht. Die Prozesslücke (ein Security-Workflow, Boot 4.1 in ai-learning, Rollback) ist geblieben.
- Offene Produkt-TODOs, die das Zielbild nicht näher bringen: Refresh-Token in company-skill-path, Avatar-Video in ai-learning, Incident-Lehren aus Flightdeck, `publish_output` und MR-Schreibwege im Prüfstand, Angular-Vereinheitlichung (WS-13).

Weitere Features auf dieser Breite machen das Portfolio vollständiger und den Nachweis nicht wahrer.

## Ziel

Ein Schnitt: nur Arbeit, die den einen Satz belegt. Alles andere bleibt im Backlog, bis der Golden Path einmal grün ist und ein Nachweis dafür existiert.

## Anforderungen

- **A-1 Entscheidungen zuerst.** WS-08 T1–T4 (ADR-001 bis ADR-004 und Produktkarte) werden angenommen, bevor eine weitere Integration zwischen den überlappenden Produkten startet. E1–E5 aus dem README sind der Vorschlag, nicht der Ersatz für das ADR.
- **A-2 Spur nur für den Pfad.** Von WS-02 werden als Nächstes T7 (Pipeline), T6 (Alt-Wiki), T8 (ACTOR-Ereignis ohne `traceparent`) und T9 (Nachweisakte) umgesetzt. T4 (weitere Java-Dienste) und T5 (ai-learning) warten, bis der jeweilige Dienst im Golden Path oder im Gateway liegt.
- **A-3 Vertragslücke vor der Demo.** WS-15 ist vor WS-05 fertig. Ein Golden Path, der eine Spec auf eine einzelne Karte ohne Arbeitspakete drückt, belegt den falschen Ablauf.
- **A-4 Zwei Nachweise, dann die Bühne.** WS-14 AK-1 (Offline-Replay) und danach WS-05 AK-1 bis AK-4. Der Live-GitLab-Job (WS-14 T5) startet nicht, solange Instanz und Anbieterfreigabe fehlen.
- **A-5 Ein Weg zum Modell.** WS-03 startet nach dem grünen Golden Path. Alias `test` (A-10) ist die erste Scheibe, damit der Pfad deterministisch bleibt. Euro-Budget (A-6) ist Teil derselben Scheibe und ersetzt die offene Budgetzeile in company-skill-path. Kein zweites Budget dort.
- **A-6 Dann der USP.** WS-06 baut den Nachweis aus den Ereignissen dieses einen Laufs. Wirkungsmessung (WS-07), Spec-Abdeckungsausbau (WS-09) und Frontend (WS-13) starten danach.
- **A-7 Herkunft vor der Umschaltung.** WS-16 T1–T5 sind fertig, bevor WS-08 T6–T8 Schreib-APIs abschaltet. company-brain wird nicht verkleinert, solange seine Spec den Status Entwurf hat.
- **A-8 Eval-Daten.** WS-11 startet für contextchat und echte Diffs erst nach angenommenem ADR-005 (WS-17). Synthetische Strukturtests und der Offline-Replay warten nicht darauf.
- **A-9 Betriebsreife, schmal.** Sofort nur ein Gitleaks-Job in den Repos, die noch keinen Secret-Scan haben. Trivy, Semgrep, Dependabot, Release und Rollback bleiben WS-12 und starten nach WS-05. ai-learning bleibt auf Spring Boot 3.5, bis T5 von WS-02 an der Reihe ist.
- **A-10 Ruhendes Backlog.** Bis WS-06 AK-1 grün ist, werden nicht umgesetzt: MR-Kommentare, Webhooks, Labels, Changelog-Commits, Refresh-Tokens, Avatar-Render, Flightdeck-Incident-Import, offene Wiki-Abstimmung als eigenes Projekt (sie wird ein Schritt in WS-05), Vereinheitlichung der Angular-Frontends.

## Akzeptanzkriterien

### AK-1
- **Gegeben** diese Empfehlung ist angenommen
- **Wenn** die nächsten Aufgaben gewählt werden
- **Dann** sind es WS-08 T1–T4, danach WS-02 T6–T9, parallel dazu WS-14 T1–T2 und WS-15 T1

### AK-2
- **Gegeben** WS-05 ist nicht grün
- **Wenn** eine Aufgabe aus A-10 vorgeschlagen wird
- **Dann** bleibt sie im Backlog und bekommt keine eigene Umsetzungsspec

### AK-3
- **Gegeben** der erste Golden-Path-Lauf ist grün
- **Wenn** der Nachweis (WS-06) für genau diesen Lauf gebaut wird
- **Dann** nennt er Spec-Referenz, Prüfsumme, Prüfstand-Bericht, menschliche Freigabe und die Lücken, die noch offen sind

## Nicht-Ziele

- Kein Neubau der Specs 01–13.
- Kein Löschen eines Repos.
- Keine neue Produktidee.

## Risiken

- **Der Schnitt fühlt sich nach Stillstand an**, weil viele TODOs liegen bleiben. Gegenmaßnahme: AK-3 ist das sichtbare Ergebnis, nicht die Zahl geschlossener TODO-Zeilen.
- **ADR-002 trifft die falsche Zielgruppe.** WS-08 T1 stellt die Jira-Frage, bevor der Pfad fest verdrahtet wird. Erledigt 12.12.2026: Pontix ist entfernt, ACTOR bleibt einziger Pfad (ADR-002, revidiert).
