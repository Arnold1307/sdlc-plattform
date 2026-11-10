# Platzhalter: SpecLab-Entwurf (Golden Path)

> Hinweis: WS-05 T3 baut den Schalter für vorbereitete KI-Antworten.
> Diese Datei ist nur Demo-Inhalt für den deterministischen Lauf.

## Titel

Passwort zurücksetzen

## Ziel

Registrierte Nutzer können ihr Passwort per E-Mail-Link selbst zurücksetzen, ohne Support zu kontaktieren.

## Nicht-Ziele

- Keine SMS- oder App-basierte Verifikation
- Keine Änderung der Session-Verwaltung

## Akzeptanzkriterien (Entwurf)

1. **AK-1 (kritisch):** Reset-Link wird nach Anforderung per E-Mail simuliert versendet.
2. **AK-2:** Gültiger Token aktualisiert das Passwort und wird ungültig.
3. **AK-3:** Abgelaufener oder verbrauchter Link wird mit Fehlermeldung abgelehnt.
