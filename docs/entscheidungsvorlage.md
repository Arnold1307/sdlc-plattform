# Entscheidungsvorlage: offene Punkte der SDLC-Kette

## Dokumentation

[README](../README.md) · [Einführung](../INTRODUCTION.md) · [Architekturbild](overview.svg)

## 1. Kopf

**Stand:** 13.11.2026

**Statuskorrektur 14.11.2026:** Diese Vorlage ist eine Entscheidungsmomentaufnahme vom 13.11.; die Entscheidungspunkte bleiben nur dort offen, wo der aktuelle Stand es bestätigt. Der Quellcommit `sdlc-contracts` 2.0.0 wurde inzwischen nach `main` gepusht; ein `v2.0.0`-Tag fehlt. Alertmanager-Header sind inzwischen file-backed konfiguriert, aber der Laufzeitmount scheiterte an fehlenden Secret-Dateien. Für aktuellen Betriebsstatus gilt [PROJEKTSTATUS.md](../PROJEKTSTATUS.md).

**Grundlage (gelesen):**

- `GLOSSAR-UND-ROLLEN.md`, Abschnitte 1 bis 9 (Q-1 bis Q-23, K-1 bis K-23)
- `catalog.yaml` (Besitzer, Status, Remotes)
- `PROJEKTUEBERSICHT.md`, Abschnitte 3 bis 7
- `PROJEKTSTATUS.md` (Blocker, Befunde, Nachträge vom 13.11.2026)
- `templates/freigabe-datenklasse.md` (E1 bis E7)
- `docs/dienstidentitaeten.md` (O1 bis O13, Q-19)

**Umfang:**

| Teil | Anzahl |
|---|---|
| Blocker (zuerst zu treffen) | 5 (Q-1, Q-3, Q-4, Q-5, Q-7) |
| Weitere Q-Punkte | 18 |
| Datenklassen-Punkte aus dem Vorlagen-Entwurf | 7 (E1 bis E7) |
| Identitäts-Punkte aus dem Entwurf | 13 (O1 bis O13) |
| Katalog-Einträge ohne Besitzer | 13 |
| Repo-Entscheidungen | 7 (R-1 bis R-7) |
| Absender-Entscheidung Outbox | 1 |

**Hinweis zur Anzahl:** Der Auftrag nannte 14 Katalog-Einträge mit `zu benennen`. `catalog.yaml` enthält 13 Dienste, alle mit `owner: "zu benennen"`. Die Liste in Abschnitt 4 hat deshalb 13 Zeilen. Falls ein 14. Dienst fehlt, bitte den Namen und die Quelle nennen.

### So wird die Vorlage benutzt

1. Je Punkt eine Option ankreuzen (`[x]`) oder unter „Abweichend“ eine eigene Entscheidung schreiben.
2. Begründung eintragen. Bei den Blockern ins Feld „Begründung“. Bei den Tabellen hinter das Kreuz, zum Beispiel `[x] B, weil ...`.
3. Datum eintragen. Als entscheidende Rolle die Rolle nennen, nicht die Person.
4. **Nur Entscheidungen des Auftraggebers zählen.** Die Vorschläge in diesem Dokument sind Vorbereitung. Ein Punkt gilt erst als entschieden, wenn Entscheidung, Begründung und Datum ausgefüllt sind.
5. Nach einer Entscheidung folgen die Änderungen laut Abschnitt 7. Dieses Dokument setzt nichts um, es committet und pusht nichts.

### Legende

- **Fakt** steht immer mit Quelle in Klammern.
- **Vorschlag** kennzeichnet eine Empfehlung der Vorbereitung. Sie ist keine Entscheidung.
- Quellenkürzel: GLOSSAR = `GLOSSAR-UND-ROLLEN.md`, KAT = `catalog.yaml`, PÜ = `PROJEKTUEBERSICHT.md`, PS = `PROJEKTSTATUS.md`, FD = `templates/freigabe-datenklasse.md`, DI = `docs/dienstidentitaeten.md`.

---

## 2. Zuerst zu treffen (Blocker)

### Q-1: Wer gibt Gate 1 (Spec-Freigabe) frei?

**Fakten**

- Dokumentierte Vorgabe: Reviewer und PO (SpecLab `WORKFLOW.md`; GLOSSAR Abschnitt 1, K-2).
- Code: RE und DEV (`ApprovalService`, Zeilen 69 bis 70; GLOSSAR K-2).
- Die Rolle Reviewer gibt es als Mensch im Code nicht (GLOSSAR Abschnitt 2).

**Auswirkung:** Nachweisfeld `specs[].approvals`, Lücke `SPEC_WITHOUT_APPROVAL`, Prüfpunkt G1-3 (GLOSSAR 5.1). Eine freigegebene Spec ist die Grundlage für den Export an ACTOR, Pontix und ai-learning (GLOSSAR S3, S4).

| Option | Vorteile | Nachteile |
|---|---|---|
| **A** Reviewer und PO (wie `WORKFLOW.md`) | Entspricht der dokumentierten Vorgabe. Erstellende (BA, RE) und Freigebende sind getrennt. PO trägt die Fachsicht. | Rolle Reviewer muss angelegt werden. Code ändern. |
| **B** RE und DEV (wie Code heute) | Keine Codeänderung. | DEV setzt die Spec um und gibt sie zugleich frei. Dokumentation und Code widersprechen sich. PO fehlt. |
| **C** PO allein | Eine Rolle, im Code bekannt (K-23). | Keine technische Gegenprüfung. Code ändern. |

**Vorschlag: Option A.** Begründung: Die Trennung von Erstellung und Freigabe ist in der Dokumentation schon vorgesehen, und der Nachweis kann die Freigebenden benennen. Der Aufwand fällt einmal an. Ist die Reviewer-Rolle bis zum Pilot nicht besetzbar, ist B als Übergang vertretbar, wenn die Abweichung im Nachweis begründet wird.

**Konsequenz**

- Absender: keine Vertragsänderung. Der Export `factory-spec/v1` erfolgt erst nach Freigabe.
- Specs: `specs/06-nachweis-pro-release.md` (Gate-1-Nachweis).
- Aufgaben: `tasks/06-nachweis-pro-release.md`. SpecLab-Freigabemodul (`approval/`) und Rollenmodell (`project/ProjectRole`). GLOSSAR Abschnitte 2 und 5.1 aktualisieren.

**Entscheidung**

- [ ] A  [ ] B  [ ] C  [ ] Abweichend: ______
- Begründung: ______
- Datum: ______ · Entscheidende Rolle: ______

---

### Q-3: Zielstufe nach Gate 1: `APPROVED` oder `IMPLEMENTATION`?

**Fakten**

- Das Modul `approval` (`checkGate1Complete`) setzt `APPROVED` (GLOSSAR 3.1, K-3).
- Die Module `review` und `workflow` publizieren `SpecApproved`. `SpecLifecycleListener` setzt daraufhin `IMPLEMENTATION` (GLOSSAR 3.1, K-3).
- ACTOR kennt keinen Zustand „Spec freigegeben“. Die Übergabe läuft über die Empfangsbestätigung `sdlc-receipt/v1` (GLOSSAR 3.1).
- Auswirkung laut GLOSSAR Abschnitt 7: Stufenübergang, Inbox, Start der Demo (`DemoSimulationService`).

| Option | Vorteile | Nachteile |
|---|---|---|
| **A** `APPROVED` bei Gate 1. `IMPLEMENTATION` erst bei Empfangsbestätigung `accepted`. | Die Stufe folgt einem belegten Ereignis und passt zum Nachweis (S4). | SpecLab braucht die Verknüpfung zur Empfangsbestätigung. Ob SpecLab Receipts empfängt, ist in den gelesenen Quellen nicht belegt. |
| **B** `IMPLEMENTATION` direkt bei Gate 1. | Entspricht dem heutigen Listener. Keine neue Kopplung. | Die Stufe „Umsetzung“ gilt ohne bestätigte Übergabe. Der Nachweis zeigt dann nichts zur Übergabe. |
| **C** `APPROVED` bei Gate 1. DEV setzt `IMPLEMENTATION` von Hand. | Keine Systemkopplung. | Manuelle Pflege. Die Stufe hat keinen Beleg. |

**Vorschlag: Option A.** Begründung: Die Stufe „in Umsetzung“ soll nur gelten, wenn die Übergabe belegt ist. Option B ist kürzer, behauptet aber mehr, als belegt ist. Vor der Umsetzung klären, ob SpecLab Receipts empfängt.

**Konsequenz**

- Absender: Der Empfänger (ACTOR, Pontix) erzeugt die Empfangsbestätigung. Der Vertrag `sdlc-receipt/v1` bleibt unverändert. SpecLab braucht den Empfangsweg.
- Specs: `specs/01-vertragspaket.md` (Receipt, Idempotenz).
- Aufgaben: `tasks/01-vertragspaket.md`, `tasks/15-ticketplan.md` (Ticket-Plan-Persistenz offen). In SpecLab `SpecLifecycleListener` und `approval/application` zusammenführen (K-3).

**Entscheidung**

- [ ] A  [ ] B  [ ] C  [ ] Abweichend: ______
- Begründung: ______
- Datum: ______ · Entscheidende Rolle: ______

---

### Q-4: Gate-3-Rolle: neue Rolle Release-Manager oder bestehende Rolle ADMIN?

**Fakten**

- `WORKFLOW.md` nennt „Release-Verantwortlicher“. Die Rolle fehlt im Code (K-5). Die Suche nach `RELEASE_MANAGER` blieb ohne Treffer (GLOSSAR Vorbemerkung 3).
- RACI: Release-Manager ist R und A für S10 (Gate 3), S11 (Deploy) und S12 (Nachweis bauen) (GLOSSAR Abschnitt 4).
- ADMIN darf den Nachweis bauen (`EvidenceAccess`; GLOSSAR Abschnitt 2 und S12).
- Die Gate-3-Abfrage im Deploy ist in WS-22 A-3 beschrieben, nicht umgesetzt (GLOSSAR Abschnitt 1, Gate 3).

| Option | Vorteile | Nachteile |
|---|---|---|
| **A** Neue Rolle Release-Manager | Entspricht `WORKFLOW.md` und RACI. Freigabe und Nachweisbau sind getrennt. | Neue Rolle in den Berechtigungen (company-mcp, SpecLab). |
| **B** Bestehende Rolle ADMIN | Keine neue Rolle. Schnell für den Pilot. | Wer den Nachweis baut, gibt auch frei. ADMIN heißt in jedem Werkzeug anders (K-20). |
| **C** PO gibt Gate 3 frei | Die Rolle existiert. Fachliche Verantwortung ist geklärt. | Im RACI ist der PO bei S11 nur informiert (I). Die Release-Verantwortung liegt dort nicht bei ihm. |

**Vorschlag: Option A.** Begründung: Der Deploy wird durch Gate 3 gebunden (WS-22). Wer den Nachweis baut, sollte die Freigabe nicht selbst erteilen. B ist als Übergang vertretbar, wenn der Nachweis den Zustand vermerkt.

**Konsequenz**

- Absender: Der Deploy-Workflow in sdlc-plattform (`.github/workflows/deploy.yml`) fragt den Gate-3-Status ab (WS-22 A-3). Vertragsänderung erst nach Q-18.
- Specs: `specs/22-auslieferung-und-umgebungen.md`, `specs/06-nachweis-pro-release.md`.
- Aufgaben: `tasks/22-auslieferung-und-umgebungen.md`. Rolle in company-mcp `iam/Role` oder SpecLab `ProjectRole` anlegen. GLOSSAR Abschnitte 2 und 4 aktualisieren.

**Entscheidung**

- [ ] A  [ ] B  [ ] C  [ ] Abweichend: ______
- Begründung: ______
- Datum: ______ · Entscheidende Rolle: ______

---

### Q-5: AUDITOR in das Rollenmodell aufnehmen?

**Fakten**

- Nur als Konstante `ROLE_AUDITOR` in `EvidenceAccess`, nicht im Enum `iam.Role` (K-22; GLOSSAR Abschnitt 2).
- Eine Bindung mit diesem Wert scheitert beim Laden (PÜ 7.1a).
- Die Änderung in `iam` braucht eine Freigabe (PÜ 7.1a).
- Ohne die Rolle braucht der Golden-Path-Schritt 8 ein ADMIN-Token (PS, Nachtrag zu den Befunden).
- KANON kennt die Rolle AUDITOR bereits (K-22). company-mcp hat VIEWER im Enum (GLOSSAR Abschnitt 2).

| Option | Vorteile | Nachteile |
|---|---|---|
| **A** AUDITOR in `iam.Role` aufnehmen | Der Name steht in WS-06 A-7 und in KANON. Golden Path ohne Admin-Token. Lesen und Bauen des Nachweises sind getrennt. | Änderung in `iam` (Freigabe nötig). Enum-Bindung muss getestet werden. |
| **B** Vorhandene Rolle VIEWER für Nachweise nutzen | Keine neue Rolle. | Ob `EvidenceAccess` VIEWER zulässt, ist in den Quellen nicht geprüft. K-22 bleibt bestehen. |
| **C** Konstante bleibt, Golden Path mit ADMIN-Token | Keine Änderung. | Lesen und Bauen nicht getrennt. Testlauf mit Admin-Rechten. Konflikt bleibt. |

**Vorschlag: Option A.** Begründung: Die Rolle ist in WS-06 A-7 vorgesehen und in KANON belegt. Option B ist erst nach einer Prüfung von `EvidenceAccess` tragbar.

**Konsequenz**

- Absender: keine Vertragsänderung. Der Golden-Path-Schritt 8 (`golden-path/steps/evidence.py`) nutzt die Rolle statt des ADMIN-Tokens.
- Specs: `specs/06-nachweis-pro-release.md` (A-7, A-8).
- Aufgaben: `tasks/06-nachweis-pro-release.md` (Zugriff, Nachweis-Oberfläche). company-mcp `iam/Role` und `EvidenceAccess`. K-22 in GLOSSAR Abschnitt 9 schließen.

**Entscheidung**

- [ ] A  [ ] B  [ ] C  [ ] Abweichend: ______
- Begründung: ______
- Datum: ______ · Entscheidende Rolle: ______

---

### Q-7: Ein Lückenvokabular für den Nachweis?

**Fakten**

- Schema `sdlc-evidence-v1` und company-mcp: vier Codes (`MERGE_WITHOUT_REVIEW_REPORT`, `MERGE_WITHOUT_HUMAN_APPROVAL`, `CRITERION_WITHOUT_EVIDENCE`, `SPEC_WITHOUT_APPROVAL`) (K-12).
- SpecLab `ComplianceTraceService`: zehn `GAP_*`-Codes (K-12).
- Das SpecLab-Modul `audit` ist eine zweite Nachweislogik (K-11). WS-06 nennt das Audit-Log ausdrücklich nicht als Ersatz (GLOSSAR Abschnitt 1, Nachweis).
- Mehrere Prüfpunkte haben heute gar keinen Code: G2-4 bis G2-7, G3-2, G3-3, G3-8 (GLOSSAR Abschnitt 5).
- Das Schema in sdlc-contracts ist laut GLOSSAR die Single Source of Truth für Formate.

| Option | Vorteile | Nachteile |
|---|---|---|
| **A** Schema-Vokabular ist die Quelle. SpecLab-Codes werden darauf abgebildet. Fehlende Fälle kommen als neue Codes ins Schema. | Ein Vokabular. Der Vertrag ist die Quelle. Der Auditor liest eine Logik. | Schema-Erweiterung und neue Version. Die Abbildung kann Feinheiten der zehn Codes verlieren. |
| **B** SpecLab-Vokabular (zehn Codes) wird Quelle. | Keine Informationsverluste. | Das Schema wächst. EvidenceBuilder muss angepasst werden. Modulspezifische Codes landen im Vertrag. |
| **C** Beide bleiben, Mapping-Tabelle. | Keine Änderung jetzt. | Zwei Logiken bleiben (K-11). Doppelte Pflege. |

**Vorschlag: Option A, zusammen mit Q-18** (Gate-2- und Gate-3-Codes). Begründung: Der Nachweis ist die Grundlage für Auditor und CLI `sdlc-evidence verify`. Ein Vokabular ist prüfbar. Vor dem Mapping eine Tabelle der zehn `GAP_*`-Codes gegen das Schema legen, damit Verluste sichtbar sind.

**Konsequenz**

- Absender: SpecLab (Export und Audit-Modul) und company-mcp (EvidenceBuilder) passen sich an. Vertrag: `sdlc-contracts/schemas/sdlc-evidence-v1.schema.json` in neuer Version, Fixtures `valid/` und `invalid/` ergänzen.
- Specs: `specs/06-nachweis-pro-release.md`.
- Aufgaben: `tasks/06-nachweis-pro-release.md` (T6, T8). Lückenregeln in `EvidenceBuilder`. SpecLab `audit/ComplianceTraceService` (K-11, K-12).

**Entscheidung**

- [ ] A  [ ] B  [ ] C  [ ] Abweichend: ______
- Begründung: ______
- Datum: ______ · Entscheidende Rolle: ______

---

## 3. Danach: weitere Punkte nach Thema

Alle Tabellen haben dieselben Spalten. Die Spalte „Empfehlung (kurz)“ enthält den Vorschlag oder den Grund, warum keiner gegeben wird. Wo eine Entscheidung im Feld „Entscheidung“ steht, gilt sie erst mit Datum und Rolle.

### 3.1 Rollen

| Nr | Frage | Empfehlung (kurz) | Entscheidung | Datum | Entscheidende Rolle |
|---|---|---|---|---|---|
| Q-2 | Wer nimmt ab (Gate 2): PO (`WORKFLOW.md`) oder QA und RE (Code)? | PO nimmt ab. QA liefert die Testbelege (G2-1). RE nimmt nicht ab, damit Gate 1 und Gate 2 von verschiedenen Rollen getragen werden. | | | zu benennen |
| Q-6 | Admin-Namen vereinheitlichen: ADMIN, PLATFORM_ADMIN, PROJECT_ADMIN, TEAM_ADMIN, ROLE_ADMIN? | Die Ebene im Namen führen (Mandant, Projekt, Team). Umbenennung je Werkzeug als eigene Aufgabe. | | | zu benennen |
| Q-13 | Architektur- und Security-Freigabe: welche Rolle? | Eine Rolle „Architekt/Security“ für Design-Review und Security-Freigabe. DEV-Lead nicht neu im Katalog anlegen. | | | zu benennen |
| Q-14 | Wer gibt die Merge-Freigabe (`merge.human_approval`) frei? | Der Reviewer (Rolle offen, siehe Q-1). Der Autor (DEV) gibt nicht selbst frei. Weicht von RACI S7 ab, dort ist DEV A. | | | zu benennen |
| Q-17 | Die Approver-Rollen `role:manager`, `role:cto`, `role:qa`, `role:security-lead` auf Katalogrollen abbilden. | `role:qa` zu QA, `role:security-lead` zu Architekt/Security. **Keine Empfehlung** für `role:manager` und `role:cto`: keine Katalogrolle vorhanden, die Zuordnung ist eine Organisationsentscheidung. | | | zu benennen |
| Q-21 | Rolle für die Freigabe von Lerneinheiten: `ROLE_INHALTE` (ai-learning) dem Kurator zuordnen oder eigene Rolle? | Dem Kurator zuordnen. Der Kurator gibt schon Skills frei (ADR-001). Eigene Rolle nur, wenn die Redaktion andere Prüfregeln braucht. | | | zu benennen |

### 3.2 Stufen

| Nr | Frage | Empfehlung (kurz) | Entscheidung | Datum | Entscheidende Rolle |
|---|---|---|---|---|---|
| Q-12 | Welches Stufenmodell gilt bei ACTOR: `TaskColumn` oder `tasks.stage`? | `TaskColumn`. `tasks.stage` (Migration V7) wird im Java-Code nicht verwendet (GLOSSAR 3.1). Entfernen nur als eigene Migration. | | | zu benennen |

### 3.3 Begriffe

| Nr | Frage | Empfehlung (kurz) | Entscheidung | Datum | Entscheidende Rolle |
|---|---|---|---|---|---|
| Q-9 | „Spec“ trennen: Anforderung (`factory-spec`) von Workstream-Beschreibung (`specs/WS-nn`)? | Trennen. Anforderung bleibt „Spec“, die Workstream-Beschreibung heißt „Workstream“. Nur das Glossar ändern, Ordner nicht umbenennen. | | | zu benennen |
| Q-10 | „Lernpunkt“ übernehmen oder ersetzen (durch „Lehre“ oder „Lerneinheit“)? | Ersetzen: „Lehre“ für die Erkenntnis aus einem Incident, „Lerneinheit“ für das Lernobjekt (im Code belegt). | | | zu benennen |
| Q-11 | Ein Begriff je Objekt: Befund, Feedback, Retro-Befund? | „Befund“ nur für Prüfergebnisse mit Schwere (Prüfstand). „Feedback“ für Rückmeldungen an ACTOR. Qualitätsbefund in SpecLab und Retro-Befund umbenennen. | | | zu benennen |
| Q-23 | Release-Begriffe zusammenführen: SpecLab-Release (Work Item) und Nachweis-Release (Commit-Menge)? | Nicht zusammenführen. Das SpecLab-Objekt heißt „Work-Item-Release“. Verknüpfung über `release.id`. | | | zu benennen |

### 3.4 Ereignisse und Übergaben

| Nr | Frage | Empfehlung (kurz) | Entscheidung | Datum | Entscheidende Rolle |
|---|---|---|---|---|---|
| Q-8 | Ereignisnamen einheitlich `bereich.vorgang` (Vertrag) oder SpecLab-Workflow-Namen (CamelCase)? | `bereich.vorgang` (Vertrag `sdlc-event/v1`). SpecLab-Workflow-Trigger intern umbenennen. | | | zu benennen |
| Q-18 | Gate-2- und Gate-3-Freigaben als Felder im Nachweisschema aufnehmen? | Ja. Sonst bleiben G2-6, G3-3 und G3-8 ohne Code. Schema-Erweiterung in sdlc-contracts. | | | zu benennen |
| Q-22 | Wer löst den Export `factory-spec/v1` aus? | RE (RACI S4: R = RE, A = PO). Der Export folgt auf Gate 1. | | | zu benennen |

### 3.5 Datenklassen

Quelle: `templates/freigabe-datenklasse.md`, Abschnitt 4. Die Nummern E1 bis E7 stammen aus der Vorlage, nicht aus Abschnitt 7 des Glossars.

| Nr | Frage | Empfehlung (kurz) | Entscheidung | Datum | Entscheidende Rolle |
|---|---|---|---|---|---|
| E1 | Welche Modelle oder Dienste sind je Code-Klasse erlaubt? | **Keine Empfehlung:** fachliche und rechtliche Festlegung. Ohne Entscheidung ist kein Modell für eine Klasse freigegeben (FD, Hinweise). | | | zu benennen |
| E2 | Standard, wenn der Header fehlt: `CONFIDENTIAL` oder `INTERNAL`? | Vorschlag: `CONFIDENTIAL`. Der Gateway nutzt das schon. Der Standard ist der sichere Fall. Die Modellregistry nutzt `INTERNAL` und muss angeglichen werden. | | | zu benennen |
| E3 | Gleichsetzung `personenbezogen` = `RESTRICTED` = `gesperrt`? | **Keine Empfehlung:** Rechtsfrage. Auswirkung: Export-Sperre (409 `EVAL_EXPORT_NOT_APPROVED`). | | | Datenschutzverantwortlicher |
| E4 | Welche Klasse gilt für contextchat, Prüfstand-Diff und SpecLab-Eingabe? | **Keine Empfehlung:** Datenschutzfrage (WS-17 A-2). Die Quellen legen keine Klasse fest. | | | Datenschutzverantwortlicher |
| E5 | Abbildung der Quellcode-Klassen aus dem Prüfstand-Entscheid auf die Code-Klassen | Vorschlag: die Vermutungen der Vorlage übernehmen. Streng vertraulich zu `RESTRICTED`, interner Quellcode zu `CONFIDENTIAL`, Fork-MRs ohne Modellzugriff. Die Vorlage markiert die Zuordnung selbst als vermutlich. | | | zu benennen |
| E6 | Redaktionsregeln und Stichprobe für `intern-redigiert` | **Keine Empfehlung:** fachliche Regel. Die Quellen nennen keine Stichprobengröße. | | | Datenschutzverantwortlicher |
| E7 | Aufbewahrungstage für Eval-Exporte (`retention_days`) | **Keine Empfehlung:** die Quellen nennen keinen Wert. | | | zu benennen |

### 3.6 Identität und Dienstzugriff

Quelle: `docs/dienstidentitaeten.md` (Entwurf). Q-19 aus Abschnitt 7 des Glossars steht hier, weil es dieselbe Frage ist.

| Nr | Frage | Empfehlung (kurz) | Entscheidung | Datum | Entscheidende Rolle |
|---|---|---|---|---|---|
| Q-19 | Dienstidentität je Absender statt eines geteilten Tokens? | Ja. Eine Entra-App je Absender (WS-04 A-3). Umsetzung in Phasen nach DI Abschnitt 3. Hängt an O1. | | | zu benennen |
| O1 | Ist Entra ID als Identitätsanbieter bestätigt (E5)? | Vorschlag: bestätigen. Ohne Entra-Mandant ist Phase 1 nicht möglich (DI Abschnitt 4). | | | Projektleitung |
| O2 | Mandant aus dem Token (`tid`) oder aus Gruppen? | Vorschlag: `tid`-Claim. Der Header `X-SDLC-Tenant-Id` ist heute frei setzbar (DI Abschnitt 4). | | | Plattform-Owner |
| O3 | Zertifikat oder Client-Secret je Absender? | Vorschlag: Zertifikat. Client-Secret nur mit Ablaufdatum (DI 2.4). | | | Plattform-Owner, Security |
| O4 | Lebensdauer der Dienst-Token? | **Keine Empfehlung:** Abwägung zwischen Widerrufsverzögerung und Betriebsaufwand. Die Quellen enthalten keinen Wert. | | | Security |
| O5 | Rotationsintervall je Absender | **Keine Empfehlung:** Richtlinienwert, aus den Quellen nicht ableitbar. | | | Security |
| O6 | App-Rolle für den Alertmanager-Webhook (in WS-04 fehlt sie) | Vorschlag: eigene App-Rolle für Incidents (Name zu wählen). Header sind file-backed konfiguriert; Secret-Dateien/Zustellung und AK-2-Laufzeitabnahme bleiben offen (PROJEKTSTATUS, 14.11.). | | | Plattform-Owner |
| O7 | Reicht `events.write` für CI, Golden Path und Prüfstand? | Vorschlag: ja, eine Rolle für alle Ereignis-Absender. Die Herkunft wird über die App-ID unterschieden (O10). | | | Plattform-Owner |
| O8 | Zielplattform des Secret-Speichers (WS-22) | **Keine Empfehlung:** hängt an der Zielplattform für den Deploy, die in WS-22 offen ist. | | | Projektleitung |
| O9 | Dauer der Übergangszeit und Datum des Abschaltens | Vorschlag: höchstens ein Release-Zyklus (WS-04 A-6). **Kein Datum:** die Quellen nennen keinen Release-Termin. | | | Projektleitung |
| O10 | App-ID zusätzlich zur Rolle prüfen? | Vorschlag: ja. Die Audit-Zeile nennt dann die App (WS-04 A-4, AK-5). | | | Security |
| O11 | Freigabe der Code-Änderung für zwei gültige Tokenwege in `ServiceTokenGuard` | Vorschlag: freigeben. Aufrufe über den alten Weg im Audit als `legacy` markieren (DI Abschnitt 3). | | | Owner company-mcp (zu benennen) |
| O12 | Wer besitzt die Entra-App-Registrierungen je Absender? | **Keine Empfehlung:** organisatorische Zuständigkeit, nicht aus den Quellen ableitbar. | | | Plattform-Owner |
| O13 | Ersatz für den Dienst-Benutzer von company-skill-path (WS-04 A-4) | Vorschlag: Entra-App mit Rolle `rule.propose` für den Prüfstand (DI 2.1). | | | Owner company-skill-path (zu benennen) |

### 3.7 Betrieb und Ausnahmen

| Nr | Frage | Empfehlung (kurz) | Entscheidung | Datum | Entscheidende Rolle |
|---|---|---|---|---|---|
| Q-15 | Wer darf einen Gate-Override (`force`) auslösen, und wo wird das geprüft? | Vorschlag: nur die Rolle aus Q-17 (`role:manager`), Prüfung serverseitig im Controller. Die Berechtigung ist im gelesenen Ausschnitt nicht erkennbar (GLOSSAR Abschnitt 6). | | | zu benennen |
| Q-16 | Wer verantwortet die Nachbetrachtung, und was ist der Bezugspunkt der 5 Arbeitstage? | Vorschlag: Betrieb/Bereitschaft verantwortlich (RACI S14). Bezugspunkt Schließung des Incidents, damit die Frist nicht vor der Ursachenklärung läuft. | | | zu benennen |
| Q-20 | Bereitschaftswerkzeug und Bereitschaftsrotation | **Keine Empfehlung:** Werkzeugwahl und Rotation sind eine Betriebsentscheidung (WS-10 T1). Die Quellen nennen keine Option. | | | zu benennen |

---

## 4. Besitzer-Liste (13 Katalog-Einträge)

Alle 13 Einträge haben in `catalog.yaml` `owner: "zu benennen"` (KAT). Hier keine Namen eintragen, nur Rollen aus GLOSSAR Abschnitt 2. Die Spalte „Bereitschaft“ hängt an Q-20.

| Dienst (Kette, Status laut KAT) | Besitzer (Rolle) | Vertretung | Bereitschaft ja/nein |
|---|---|---|---|
| sdlc-contracts (Klammer, aktiv) | | | |
| sdlc-plattform (Klammer, aktiv) | | | |
| SpecLab (liefern, aktiv) | | | |
| ACTOR (liefern, aktiv) | | | |
| Pontix (liefern, aktiv) | | | |
| Prüfstand, Ordner Pipeline (liefern, aktiv) | | | |
| company-brain (wissen, Entwurf) | | | |
| contextchat (wissen, lokal) | | | |
| company-skill-path (regel-modell, lokal) | | | |
| KANON (regel-modell, lokal) | | | |
| company-mcp (regel-modell, aktiv) | | | |
| ai-learning (befähigung, aktiv) | | | |

---

## 5. Repo-Entscheidungen

Die Fakten stammen aus `catalog.yaml` und `PROJEKTSTATUS.md`. Die Remotes liegen im Namensraum `Arnold1307`, wie im Auftrag benannt.

| Nr | Punkt | Fakt (Quelle) | Vorschlag | Entscheidung | Datum | Entscheidende Rolle |
|---|---|---|---|---|---|---|
| R-1 | **Alt-Wiki**: Ziel-Remote *(erledigt: Repo archiviert, aus Katalog und Workspace entfernt, 21.11.2026)* | Zwei Remotes: `origin` (Upstream) und `fork` (eigener Fork). Im Katalog stand „unbekannt“. Ein Upstream-Worktree wurde bereinigt (PS, Nachtrag). | Fork als Push-Ziel festlegen, `origin` als Upstream für den Abgleich. Danach den Katalog-Eintrag eindeutig setzen. | | | zu benennen |
| R-2 | **Pontix**: Remote bestätigen | Ordner `Pontix`, Remote `Arnold1307/veritas`. Der Katalog-Kommentar lautet „Bitte bestätigen“ (KAT Pontix). | Bestätigen, dass `veritas` das Repo ist. Katalog anpassen. | | | zu benennen |
| R-3 | **Zugang zu `Arnold1307` (historischer Blocker)** | Zum Stand 13.11. scheiterten Pushes zu `Pruefstand`, `veritas` und `sdlc-contracts`. Der Quellcommit `sdlc-contracts` 2.0.0 ist inzwischen auf `main`; die anderen zwei Ziele wurden hier nicht erneut geprüft. | Remote-URLs nicht ungeprüft ändern. `v2.0.0`-Tag-Strategie separat entscheiden. | | | zu benennen (Zugang zum Konto) |
| R-4 | **ACTOR**: Commit-Freigabe | 5 uncommittete Dateien (PS Blocker 3). Backend-Teststand lokal 167 grün (PÜ 2). | Commit auf einen Branch, Tests laufen lassen, dann Merge. Nicht direkt auf `main`. | | | zu benennen |
| R-5 | **ai-learning**: Commit-Freigabe | 5 uncommittete Dateien (PS Blocker 3). Backend-Teststand lokal 907 grün, 19 übersprungen (PÜ 2). | Wie R-4. | | | zu benennen |
| R-6 | **contextchat**: Commit-Freigabe | 10 uncommittete Dateien. Status lokal, nicht neu geprüft (KAT, PÜ 2). | Vor dem Commit Tests laufen lassen, weil kein aktueller Teststand vorliegt. Commit auf einen Branch. | | | zu benennen |
| R-7 | **Pipeline-Stash**: committen oder verwerfen | Arbeit in `stash@{0}` (5 geänderte, 10 unversionierte Dateien). Patch und Archiv sind gesichert, der Feature-Branch ist gelöscht (PÜ 7.1, PS Abend). Lokaler `main` (`ed18fc9`) und `origin/main` (`aa48a87`) werden in PS unterschiedlich beschrieben. Das ist nicht geklärt. | Den Stash nicht direkt auf `main` anwenden. Zuerst auf einem Branch wiederherstellen und prüfen, dann committen oder verwerfen. Vorher den Stand von `main` und `origin/main` abgleichen. | | | zu benennen |

**Nicht beauftragt, aber blockierend:** Auch andere Repos haben uncommittete Arbeit: SpecLab (9), company-mcp (25 plus neue Dateien), sdlc-plattform (20), sdlc-contracts (3), Pontix (4) (PS Blocker 3). In SpecLab startet HEAD wegen der doppelten Migration `V16` nicht. Die Korrektur `V27` liegt nur im Arbeitsbaum (PS Blocker 4). Dieser Punkt sollte vor R-4 bis R-6 entschieden werden.

---

## 6. Absender-Entscheidung: Outbox-Baustein

**Frage:** Wird der Outbox-Baustein (`sdlc-contracts/java-outbox`) als veröffentlichter Tag eingebunden oder über einen lokalen Pfad?

**Fakten**

- Der Baustein enthält Relay, Backoff, Dead-Letter und JDBC-Speicher. Die Tests mit Testcontainers sind laut Subagent-Lauf grün (16). Der Quellcommit ist gepusht; der `v2.0.0`-Tag fehlt.
- Widerspruch in PS: Die Angabe „JDBC-Speicher offen“ (Abschnitt „Schnelle Punkte“) steht neben „JDBC-Outbox 16 grün“ (Subagent-Läufe). Die spätere Angabe ist hier übernommen.
- Offen: `FOR UPDATE SKIP LOCKED` fehlt. Bei parallelen Relays ist eine Doppelzustellung möglich. Der Empfänger muss über `event_id` idempotent sein (PÜ 7.1a).
- Versionslage: Commit `9bf158a` mit `sdlc-contracts` 2.0.0 ist auf `main`; die Pipeline-CI pinnt diesen Commit. Ein `v2.0.0`-Tag ist nicht vorhanden. company-mcp hängt laut POM an `de.sdlc:sdlc-contracts:1.0.0`; ein neuer CI-Lauf ist separat nachzuweisen.
- Der frühere Push-Blocker für `sdlc-contracts` ist behoben; R-3 ist für `Pruefstand` und `veritas` nicht erneut geprüft.

**Auswirkung auf die CI-Pins**

- **Tag:** Ein Tag würde eine gemeinsame Release-Version liefern; die Konsumenten pinnen derzeit teils den Commit. Ein Tag und die dazu passende Verbraucherumstellung bleiben eine offene Release-Entscheidung, kein Push-Blocker für den aktuellen Commit-Pin.
- **Lokaler Pfad:** GitHub-Actions-Läufe können keinen lokalen Pfad lesen. Die CI bricht, sobald der Baustein im Build gebraucht wird. Ein Repo-Checkout mit festem Commit wäre der Ausweg, das ist aber ein Pin wie ein Tag, nur ohne Version.

| Option | Vorteile | Nachteile |
|---|---|---|
| **A** Als Tag veröffentlichen (Teil von sdlc-contracts 2.x) | CI ist reproduzierbar. Alle Konsumenten nutzen dieselbe Version. | Tag und Verbraucher-Pins müssen noch zusammen veröffentlicht/umgestellt werden. |
| **B** Über einen lokalen Pfad einbinden | Sofort nutzbar, kein Release nötig. | Nicht CI-tauglich. Ohne Commit-Pin ist der Stand nicht nachvollziehbar. |
| **C** Zurückstellen: Outbox nur lokal nutzen, CI ohne Outbox-Abhängigkeit, bis R-3 gelöst ist | Keine Entscheidung nötig. CI bleibt grün. | WS-06 T3 und T4 verzögern sich. Der Nachweis bleibt leer (PÜ 6.2, Punkt 1). |

**Vorschlag: Option A, sobald R-3 gelöst ist. Bis dahin Option C.** Begründung: Die CI-Pins sind der Punkt, an dem die Konsumenten zueinander passen. Ein Tag ist der einzige Weg, den GitHub-Läufe lesen können. Option C verhindert, dass der Nachweis von einem lokalen Pfad abhängt.

**Entscheidung**

- [ ] A  [ ] B  [ ] C  [ ] Abweichend: ______
- Begründung: ______
- Datum: ______ · Entscheidende Rolle: zu benennen

---

## 7. Was danach automatisch folgt

Diese Liste beschreibt nur, was sich nach einer Entscheidung ändern würde. Umgesetzt wird nichts durch dieses Dokument. Jede Änderung braucht eine eigene Aufgabe.

### 7.1 Blocker

| Punkt | Gewählte Option (Beispiel A) | Dateien und Aufgaben, die sich ändern |
|---|---|---|
| Q-1 | Reviewer und PO | SpecLab `approval/`, `project/ProjectRole`. `tasks/06-nachweis-pro-release.md`. GLOSSAR 2, 5.1 |
| Q-3 | `APPROVED` bei Gate 1, `IMPLEMENTATION` bei Empfang | SpecLab `SpecLifecycleListener`, `approval/application`. Empfangsweg in SpecLab. `specs/01-vertragspaket.md`, `tasks/01-vertragspaket.md`, `tasks/15-ticketplan.md` |
| Q-4 | Neue Rolle Release-Manager | company-mcp `iam/Role` oder SpecLab `ProjectRole`. Deploy-Workflow in `sdlc-plattform/.github/workflows/deploy.yml` (Gate-3-Abfrage). `specs/22`, `tasks/22` |
| Q-5 | AUDITOR in `iam.Role` | company-mcp `iam/Role` (Freigabe nötig) und `EvidenceAccess`. `golden-path/steps/evidence.py`. `tasks/06` (T9). K-22 schließen |
| Q-7 | Schema-Vokabular als Quelle | `sdlc-contracts/schemas/sdlc-evidence-v1.schema.json` (neue Version) und Fixtures. company-mcp `EvidenceBuilder`. SpecLab `audit/ComplianceTraceService`. `tasks/06` (T6, T8) |

### 7.2 Weitere Q-Punkte

| Punkt | Dateien und Aufgaben, die sich ändern |
|---|---|
| Q-2 | SpecLab `acceptance/application/AcceptanceService` (Berechtigung). GLOSSAR 4 (RACI S9), 5.2 (G2-6) |
| Q-6 | Rollen in company-mcp `iam/Role`, KANON `shared/Role`, SpecLab `project/ProjectRole`, ACTOR `UserRole` und `TeamRole`, ai-learning `security/Berechtigungen.java`. Eigene Umbenennungsaufgabe |
| Q-8 | sdlc-contracts Schemas und Fixtures für Ereignisse. SpecLab `workflows/*.json` (`autoTransitionOn`) und Java-Events. `tasks/01-vertragspaket.md` |
| Q-9 | Nur GLOSSAR Abschnitt 1 (kein Ordner wird umbenannt) |
| Q-10 | GLOSSAR Abschnitt 1. `specs/10-betriebsrueckkanal.md` (A-5) |
| Q-11 | GLOSSAR Abschnitt 1. sdlc-contracts `report.schema.json` und `review-feedback.schema.json` (Namen). SpecLab `SpecService` (Begriff) |
| Q-12 | ACTOR `work/task/TaskColumn`. Entfernen von `tasks.stage` nur als eigene Flyway-Migration, bestehende Migrationen nicht ändern |
| Q-13 | SpecLab Vorlage `security-review.json` (`role:security-lead`). `specs/20-architektur-und-design.md` (A-3), `tasks/20-architektur-und-design.md` |
| Q-14 | ACTOR `VcsClient` und Merge-Ablauf. sdlc-contracts Nachweis `merge.human_approval`. `specs/06` (A-2), `tasks/06` (T4) |
| Q-15 | SpecLab `workflow/application/WorkflowService` (Zeile 72), `WorkflowController` (Zeile 98). GLOSSAR Abschnitt 6 |
| Q-16 | `specs/10-betriebsrueckkanal.md` (A-7, Frist), `tasks/10-betriebsrueckkanal.md`. `specs/12-betriebsreife.md` |
| Q-17 | SpecLab Vorlagen `workflows/*.json` (`role:manager`, `role:cto`, `role:qa`, `role:security-lead`), `ApprovalService`. GLOSSAR K-23 |
| Q-18 | sdlc-contracts `sdlc-evidence-v1.schema.json` (Felder für Gate 2 und 3, Lückencodes). company-mcp `EvidenceBuilder`. `tasks/06` (T6, T8) |
| Q-19 | `docs/dienstidentitaeten.md` (Abschnitte 2 und 3, nach Entscheidung in Status „entschieden“ setzen). `specs/04-einheitliche-anmeldung.md`, `tasks/04-einheitliche-anmeldung.md` |
| Q-20 | `specs/12-betriebsreife.md`, `specs/23-betrieb-slo-und-alarmierung.md` (A-4, A-6), `tasks/23-betrieb-slo-und-alarmierung.md`. `observability/runbooks/*.md` |
| Q-21 | ai-learning `security/Berechtigungen.java` (`ROLE_INHALTE`). KANON-Rolle `CURATOR` |
| Q-22 | SpecLab `FactorySpecExportService` (Auslöser). `specs/01-vertragspaket.md` |
| Q-23 | GLOSSAR K-15. SpecLab `release/domain/Release.java`. Nachweis-Feld `release.id`. `specs/10-betriebsrueckkanal.md` (A-3) |

### 7.3 Datenklassen und Identität

| Punkt | Dateien und Aufgaben, die sich ändern |
|---|---|
| E1, E2, E5 | company-mcp Modellregistry (`maxClassification`, `PUT /models/registry`) und Gateway `GatewayDataClass`. `templates/freigabe-datenklasse.md` (Status „entschieden“). `specs/03-ki-gateway.md` |
| E3, E4, E6, E7 | `specs/17-eval-datenschutz.md` (ADR-005). `tasks/17-eval-datenschutz.md`. Export-Sperre (409) bleibt, bis ADR-005 steht |
| O1 bis O13 | `docs/dienstidentitaeten.md`. company-mcp `ServiceTokenGuard` (O11, Umstellung in Phasen). Konsumenten: ACTOR, SpecLab, ai-learning, Pipeline, Pontix, KANON. `specs/04`, `tasks/04`. `catalog.yaml` (Besitzer nach Abschnitt 4) |

### 7.4 Repos und Outbox

| Punkt | Dateien und Aufgaben, die sich ändern |
|---|---|
| R-1, R-2 | `catalog.yaml` (`repo_remote` für Pontix; Alt-Wiki entfällt). Git-Remotes nur nach Freigabe |
| R-3 | Keine Datei. Ursache klären, danach Push `sdlc-contracts`, Tag, dann Pontix-`main` |
| R-4 bis R-6 | Commit auf Branch in ACTOR, ai-learning, contextchat. Kein Merge ohne Test |
| R-7 | Pipeline-Stash: Wiederherstellung auf Branch, dann Commit oder Verwerfen. Keine Änderung an `main` |
| Outbox | `sdlc-contracts/java-outbox` (Tag oder Pfad). CI-Pins in company-mcp (`sdlc-contracts@1.0.0`), Pipeline (`9bf158a`), Pontix, ACTOR, SpecLab, ai-learning. Aufgabe WS-06 T3 und T4 |

### 7.5 Glossar und Katalog nach jeder Entscheidung

- GLOSSAR Abschnitt 7 (Q-Status) und Abschnitt 9 (K-Status) auf „entschieden“ setzen, mit Datum und Rolle.
- `catalog.yaml`: Besitzer und Bereitschaft aus Abschnitt 4 übertragen, sobald sie festgelegt sind.
- `PROJEKTSTATUS.md`: Blocker aus Abschnitt 2 und Abschnitt 5 nach Entscheidung streichen oder ergänzen.

## Getroffene Entscheidungen (13.11.2026)

| Nr | Frage | Entscheidung | Folge |
|---|---|---|---|
| Q-1 | Wer gibt Gate 1 frei? | **A: Reviewer und PO** | Rolle Reviewer anlegen; SpecLab-Code (`ApprovalService`) an WORKFLOW.md angleichen |
| Q-3 | Zielstufe nach Gate 1 | **A: APPROVED; IMPLEMENTATION erst mit Empfangsbestätigung `accepted`** | Verknüpfung Gate 1 zur Empfangsbestätigung in SpecLab |
| Q-4 | Gate-3-Rolle | **A: neue Rolle Release-Manager** | Rolle in company-mcp und SpecLab; Nachweisbau getrennt von Freigabe |
| Q-5 | AUDITOR im Rollenmodell | **A: in `iam.Role` aufnehmen** | Enum-Erweiterung in company-mcp; Golden Path ohne ADMIN-Token |
| Q-7 | Ein Lückenvokabular | **A: Schema-Vokabular ist die Quelle** | SpecLab-Codes auf Schema abbilden; fehlende Fälle als neue Schema-Codes |

Umsetzung: siehe Aufgabenlisten; die Entscheidungen sind verbindlich, bis sie ausdrücklich geändert werden.
