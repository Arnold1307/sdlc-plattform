# Retro und Incident-Nachbetrachtung

Stand: 2026-11-13 · Status: Vorlage · Quellen: `specs/10-betriebsrueckkanal.md` (A-1, A-4, A-5, A-6, A-7), SpecLab-Modul `retro`

Diese Vorlage deckt zwei Fälle ab. Teil A ist die Incident-Nachbetrachtung. Teil B ist die Spec-Retro in SpecLab. Teil C hält die drei Rückkanäle aus WS-10 fest. Alle Vorschläge bleiben bis zur menschlichen Freigabe unveröffentlicht.

Keine Personennamen eintragen. Rollen verwenden (z. B. `Incident-Leitung`, `Product Owner`, `Kurator`, `Redaktion`).

---

## Kopf

| Feld | Eintrag |
|---|---|
| Typ | `Incident-Nachbetrachtung` / `Spec-Retro` |
| Kennung | |
| Datum der Nachbetrachtung (JJJJ-MM-TT) | |
| Frist (5 Arbeitstage nach Abschluss, WS-10 A-7) | |
| Moderation (Rolle) | |
| Beteiligte (Rollen) | |
| Status | Entwurf / abgeschlossen |

---

## Teil A: Incident-Pflichtfelder (WS-10 A-1)

Diese Felder sind Pflicht. Sie bilden die Nutzlast des Ereignisses `incident.closed` (`sdlc-event/v1`).

| Feld | Pflicht | Eintrag |
|---|---|---|
| Incident-ID | ja | |
| Schwere | ja | (Schweregrade stehen im Incident-Runbook. Dieses ist noch nicht festgelegt, siehe WS-10 A-7.) |
| Betroffener Dienst | ja | (Repo- bzw. Dienstname, künftig aus `catalog.yaml`) |
| Zeitraum | ja | Beginn (UTC): ___ · Ende (UTC): ___ |
| Ursache | ja | (Freitext: was ist passiert, warum) |
| Lehren | ja, mindestens eine | 1. ___ 2. ___ 3. ___ |
| Betroffene Commits / Releases | ja | (SHAs bzw. Tags, z. B. `vX.Y.Z`) |
| `spec_ref` | optional | (Verweis auf die Spec-Version. Fehlt er, schlägt company-mcp Kandidaten vor, die ein Mensch bestätigt. WS-10 A-3, AK-2.) |

### Lehren als Liste

Jede Lehre ist eigenständig formuliert, damit sie in einem Regelvorschlag und in einer Lerneinheit verwendbar ist.

- [ ] Lehre 1: (Was ist zu ändern oder zu beachten? Warum?)
- [ ] Lehre 2: ___

---

## Teil B: Spec-Retro (SpecLab)

| Feld | Eintrag |
|---|---|
| Spec-ID / `spec_ref` | |
| Spec-Version | |
| Gate-Stand bei Retro (1, 2 oder 3) | |

### Befunde

Die Struktur entspricht dem Modell `RetroAnswer` in SpecLab: Befund, Verweise auf die Spur und optional ein Vorschlag.

| Nr. | Befund (Text) | Verweis auf Spur / Notiz | Vorschlag: Art (`kind`) | Vorschlag: Titel | Vorschlag: Text |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |

---

## Teil C: Rückkanäle (WS-10 A-4 bis A-6)

Jeder Vorschlag braucht eine Entscheidung und eine freigebende Rolle. Ein Vorschlag ohne Entscheidung wird nicht umgesetzt.

### C1. Regelvorschlag für Prüfstand (über company-skill-path → KANON)

| Feld | Eintrag |
|---|---|
| Vorschlag (Regel in einem Satz) | |
| Auslöser (Lehre Nr.) | |
| Datenklasse der Verarbeitung | `vertraulich` (WS-10 A-4, Alias für `CONFIDENTIAL`; siehe `freigabe-datenklasse.md`) |
| Entscheidung | [ ] übernehmen [ ] ändern [ ] verwerfen |
| Freigebende Rolle | **Kurator** (KANON, Vier-Augen-Freigabe) |
| Datum der Entscheidung | |
| Verweis auf KANON-Vorschlag | (ID, sobald eingereicht) |

### C2. Lerneinheit-Entwurf (ai-learning)

| Feld | Eintrag |
|---|---|
| Titel des Entwurfs | „Lehre aus Incident ___“ |
| Zielgruppe (Rolle) | |
| Entscheidung | [ ] Entwurf übernehmen [ ] überarbeiten [ ] verwerfen |
| Veröffentlichung (Pflicht: Redaktion) | [ ] freigegeben [ ] nicht freigegeben |
| Freigebende Rolle | **Redaktion** |
| Datum der Entscheidung | |

Der Entwurf bleibt bis zur Freigabe unveröffentlicht. WS-10 A-5, AK-1.

### C3. Spec-Hinweis (SpecLab, Kennzahl K-6 in WS-07)

| Feld | Eintrag |
|---|---|
| Betroffene Spec-Version | |
| Hinweistext (mit Verweis auf den Incident) | |
| Entscheidung | [ ] anzeigen [ ] nur intern vermerken [ ] verwerfen |
| Freigebende Rolle | **zu benennen** (Vorschlag: Product Owner der Spec). WS-10 nennt für diesen Kanal keine Rolle. |
| Datum der Entscheidung | |

---

## Abschluss

| Feld | Eintrag |
|---|---|
| Ereignis `incident.closed` (ID oder Link in company-mcp) | |
| Nachbetrachtung abgeschlossen am | |
| Offene Rückkanäle (C1 bis C3) | |
| Verweis auf Ausnahme-Protokoll (falls Gate übersprungen wurde) | `ausnahme-gate.md` |

---

## Hinweise

- Die Vorlage ist kein Incident-Management-Werkzeug (WS-10 Nicht-Ziel). Die Felder werden aus dem Werkzeug des Incident-Teams übernommen oder dort geführt.
- Schuldzuweisung ist nicht Zweck der Nachbetrachtung. Ursachen beschreiben Systeme und Prozesse, keine Personen.
