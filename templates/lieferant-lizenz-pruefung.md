# Checkliste: Lieferant, Lizenz und Sicherheit vor produktivem Einsatz

Stand: 2026-11-13 · Status: Vorlage · Gilt für Modelle, Skills und Bibliotheken, bevor sie produktiv eingesetzt werden.

Eine Checkliste je Gegenstand (Modell, Skill oder Bibliothek, jeweils mit fester Version). Jeder Punkt ist ausgefüllt oder ausdrücklich mit `offen` markiert. Ein Punkt ohne Eintrag gilt als nicht geprüft.

---

## 1. Gegenstand

| Feld | Eintrag |
|---|---|
| Art | [ ] Modell [ ] Skill (KANON) [ ] Bibliothek |
| Name und feste Version (kein `latest`, kein Bereich) | |
| Quelle (Registry, URL, Repo) | |
| Verwendet in (Repo, Dienst) | |
| Geplanter Einsatz (Zweck, Nutzergruppe) | |

---

## 2. Anbieter und Datenfluss

| Feld | Eintrag |
|---|---|
| Anbieter (Organisation) | |
| Hosting und Region | (z. B. EU-Region, On-Premise, lokaler Loopback) |
| Datenklasse der Nutzung | (Stufe aus `freigabe-datenklasse.md`: `PUBLIC`, `INTERNAL`, `CONFIDENTIAL` oder `RESTRICTED`. Quellcode-Stufe aus `Pipeline/MVP_DECISION.md` 5 ggf. zusätzlich.) |
| Erlaubte Zielumgebung laut Matrix | (`MVP_DECISION.md` Abschnitt 5) |
| Vertrag zur Verarbeitung (DPA) vorhanden | [ ] ja [ ] nein [ ] offen |
| Zero-Data-Retention beim Anbieter zugesagt | [ ] ja [ ] nein [ ] offen |
| Eintrag in der Modellregistry | [ ] ja, `maxClassification`: ___ [ ] nein (`PUT /models/registry`, nur ADMIN) |

Ohne Datenklasse und ohne Eintrag in der Modellregistry ist ein Modell nicht freigegeben, auch wenn die Lizenz passt. Eine nicht gesetzte Freigabe gilt als „nicht erlaubt“.

---

## 3. Lizenz

| Feld | Eintrag |
|---|---|
| Lizenz (SPDX-Kennung, z. B. `MIT`, `Apache-2.0`) | |
| Lizenztext im Repo oder Verweis | |
| Lizenz mit Copyleft oder Nutzungsbeschränkung | [ ] nein [ ] ja, Bewertung: ___ |
| Lizenzprüfung in der KANON-Prüfkette bestanden (nur Skills) | [ ] ja [ ] nein [ ] nicht zutreffend |
| Gewerbliche Nutzung und Weitergabe geprüft | [ ] ja [ ] nein [ ] offen |

---

## 4. SBOM-Eintrag

| Feld | Eintrag |
|---|---|
| Eintrag im CycloneDX-SBOM (Job `sbom`, Artefakt `sbom-cyclonedx`) | [ ] enthalten [ ] fehlt |
| Lauf, aus dem die SBOM stammt (Link) | |
| Hinweis: Die SBOM wird über `anchore/sbom-action` mit syft erzeugt. Sie gilt nur, wenn der Job tatsächlich läuft. | |

---

## 5. Sicherheitsscan

Grundlage ist der wiederverwendbare Workflow `sdlc-plattform/.github/workflows/security.yml` (Jobs `gitleaks`, `trivy`, `semgrep`, `sbom`).

| Feld | Eintrag |
|---|---|
| Gitleaks (Geheimnisse) | [ ] bestanden [ ] nicht bestanden [ ] nicht gelaufen |
| Trivy (Abhängigkeiten, Abbruch bei CRITICAL mit Fix) | [ ] bestanden [ ] nicht bestanden [ ] nicht gelaufen |
| Semgrep (SAST) | [ ] bestanden [ ] nicht bestanden [ ] nicht gelaufen |
| Lauf-Link (GitHub Actions) | |
| Befunde mit Begründung (Ausnahme nur mit `# nosemgrep` und Grund im Code) | |

**Offen:** Die Vorlage `security.yml` ist noch nicht in den Repos eingebunden, und ihr erster Lauf ist nicht belegt. Action-Versionen sind nicht auf SHA gepinnt. `security.yml` läuft Semgrep mit `p/default`, WS-12 A-5 verlangt `p/java`, `p/typescript`, `p/python`. Der Pipeline-Entscheid D5 verlangt außerdem Bandit und OSV-Scanner, beides fehlt in `security.yml`. Bis diese Punkte geklärt sind, zählt ein Scan nur als Nachweis mit dem jeweiligen Lauf-Link.

---

## 6. Freigabe

| Feld | Eintrag |
|---|---|
| Freigebende Rolle | |
| Entscheidung | [ ] freigegeben [ ] mit Auflage: ___ [ ] abgelehnt |
| Auflagen (mit Frist) | |
| Datum (JJJJ-MM-TT) | |
| Wiedervorlage (Datum, z. B. bei neuer Version) | |

Für Modelle gilt zusätzlich die Anbieterfreigabe nach Muster `Pipeline/MVP_DECISION.md`, Entscheid D4: explizite Provider-Freigabe, getrennte Freigabe über ein Environment mit Reviewer-Gate. Die Freigabe steht im Entscheidungsregister des Prüfstands.

Eine Freigabe gilt nur für die eingetragene feste Version. Jede neue Version startet die Checkliste neu.

---

## Pflegeregeln

1. Keine Personennamen, keine Mail-Adressen, keine Tokens.
2. Der Verfasser trägt keine Freigabe ein. Freigabe trägt nur die freigebende Rolle.
3. Bei Änderung der Version, der Datenklasse oder des Anbieters wird die Checkliste neu geprüft.
