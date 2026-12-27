# ADR-Register

Automatisch erzeugt von `scripts/adr-register.py` (WS-20 T6, A-4). Nicht von Hand bearbeiten, sondern das Skript neu laufen lassen.

## Aufruf

    python scripts/adr-register.py                    # liest adr/ von sdlc-plattform
    python scripts/adr-register.py --dir <ordner>     # weitere ADR-Ordner, mehrfach möglich
    python scripts/adr-register.py --output <datei>   # Ziel, Standard adr/REGISTER.md

Repos ohne ADR-Ordner erscheinen erst, wenn ihr Ordner per `--dir` angegeben wird. Fehlende Ordner stehen unter Hinweise.

## Quellen

- `adr`

## ADRs

| ID | Titel | Status | Datum | Betroffene Specs |
|---|---|---|---|---|
| ADR-001 | Quelle der Wahrheit für Skills | Angenommen | 16.11.2026 | – |
| ADR-002 | Umsetzungssystem und Golden Path | Angenommen | 12.12.2026 | – |
| ADR-003 | Konsolidierte Wissens-Plattform (`company-brain`) | Angenommen | 16.11.2026 | specs/08-portfolio-bereinigung.md |
| ADR-004 | Frontend-Standard | Angenommen | 10.11.2026 | – |
| ADR-005 | Eigene Projekte für die fehlenden SDLC-Phasen | In schlanker Form umgesetzt | 22.12.2026 | – |

## Hinweise

- keine
