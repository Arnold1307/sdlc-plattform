# Schutz der Repositories

Stand: 23.12.2026. Gilt für alle öffentlichen Repos der Kette. Die Einstellungen liegen bei GitHub, nicht in Git.

## Wer darf was?

| Aktion | `Arnold1307` | Alle anderen |
|---|---|---|
| Auf `main` pushen | ja | nein |
| Pull Request nach `main` mergen | ja | nein, auch nicht mit Schreibrecht |
| Branch anlegen und Pull Request stellen | ja | ja, mit Schreibrecht im Repo, sonst über einen Fork |
| `main` löschen oder per Force-Push überschreiben | nein | nein |
| Versions-Tags (`v1.2.3`) anlegen, ändern, löschen | ja | nein |

## Regeln je Repo

| Ruleset | Inhalt | Ausnahme |
|---|---|---|
| `main: nur Arnold1307` | Updates gesperrt; Pull Request mit Freigabe durch den Code Owner, neue Commits heben Freigaben auf, offene Kommentare blockieren | nur das Konto `Arnold1307` |
| `main: kein Force-Push, kein Löschen (für alle)` | Historie von `main` bleibt erhalten | keine |
| `Versions-Tags: nur Arnold1307` | gilt für `v*.*`; bewegliche Major-Tags wie `v1` bleiben frei, weil Release-Workflows sie verschieben | nur das Konto `Arnold1307` |

Dazu sind eingeschaltet: Secret Scanning mit Push Protection, Dependabot-Warnungen, private Meldung von Sicherheitslücken
und eine Freigabepflicht für Workflows aus Forks. Das Workflow-Token hat standardmäßig nur Leserechte.

## Grenzen

- Die Ausnahme hängt am Konto. Jedes Werkzeug und jeder Agent, der mit einem Token von `Arnold1307` arbeitet, darf dasselbe wie der Inhaber.
- Der Inhaber kann die Regeln in den Einstellungen ändern. Zwei-Faktor-Anmeldung für das Konto ist deshalb Pflicht.
- Private Repos eines persönlichen Kontos bekommen Rulesets erst mit GitHub Pro. Bis dahin dort niemanden einladen.
- Secret Scanning erkennt bekannte Muster, keine beliebigen Passwörter.

## Prüfen

```bash
gh api repos/Arnold1307/<repo>/rules/branches/main --jq '[.[].type]'
# erwartet: creation, update, pull_request, deletion, non_fast_forward
```

## Wenn doch ein Geheimnis im Repo landet

1. **Zuerst beim Anbieter sperren und neu erzeugen.** Löschen aus Git reicht nicht: Klone, Forks und Pull-Request-Refs behalten den Wert.
2. Nutzung des alten Schlüssels beim Anbieter prüfen.
3. Erst danach entscheiden, ob die Historie bereinigt wird. Schutzregeln nur bei Bedarf und
   ausdrücklicher Freigabe vorübergehend ändern und anschließend wiederherstellen. Der
   [Leitfaden](git-historienbereinigung.md) beschreibt Sicherung, Prüfung und PR-Referenzen.
