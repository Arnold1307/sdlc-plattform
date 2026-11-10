# WS-16 Skill-Herkunft – Aufgaben

Spec: `specs/16-skill-herkunft.md`. Liegt vor WS-08 T6. Der Prüfstand-Adapter (A-6) startet erst nach ADR-001.

| # | Aufgabe | Repo / Dateien | Nachweis | Deckt |
|---|---|---|---|---|
| T1 | Herkunftssatz und Status `draft` ohne vollständige Herkunft | `KANON` Importmodell | Test: fehlender Commit bleibt Entwurf | A-1 |
| T2 | Mandanten-Allowlist, Ablehnung fremder Hosts, IPs und Redirects | `KANON` | AK-1 | A-2, AK-1 |
| T3 | Inhalt gegen den genannten Commit prüfen | `KANON` | AK-2 | A-3, A-4 |
| T4 | Sync-Payload um Herkunft erweitern, ohne Geheimnisse | `KANON` `McpSyncPublisher`, company-mcp Sync-Receiver | AK-3 | A-5, AK-3 |
| T5 | Altbestand `provenance: missing`, neue Version ohne Satz abgelehnt | `KANON` | AK-4 | A-7 |
| T6 | Nach ADR-001: Prüfstand liest Regeln nur aus dem company-mcp-Katalog | `Pipeline` Kontextadapter | Vertragstest gegen Fixture, kein Live-Dienst | A-6 |
