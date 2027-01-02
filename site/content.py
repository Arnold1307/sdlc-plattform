"""Inhalte der SDLC-Übersicht.

Alles, was auf den Seiten steht, kommt aus dieser Datei. build.py setzt daraus die
HTML-Seiten in docs/ zusammen. Text in `Backticks` wird als Code dargestellt.

Repo-Links stehen nur hier (Feld "repo"). Werden Repos umbenannt, reicht eine Änderung hier.
"""

SITE = {
    "title": "SDLC-Werkzeugkette",
    "lead": (
        "Zehn Kernprojekte und neun Werkzeuge, die zusammen eine Frage beantworten: "
        "Wie lässt sich Software, an der KI mitschreibt, so bauen, dass man jede Änderung "
        "bis zur ursprünglichen Anforderung zurückverfolgen kann?"
    ),
    "stand": "Januar 2027",
    "author": "Arnold Krieger",
}

PAGE_HELP = {
    "index": (
        "Hilfe zur Übersicht",
        "Folge oben den fünf Stationen, um den Weg einer Anforderung kennenzulernen. "
        "Darunter findest du die Projekte nach Aufgabe geordnet und ein Beispiel vom Anfang bis zum Ende. "
        "Die Begriffe am Seitenende erklären Fachwörter. Ein Status beschreibt den dokumentierten Stand, "
        "nicht automatisch einen produktiven Betrieb.",
    ),
    "speclab": (
        "Hilfe zu SpecLab",
        "SpecLab hilft dabei, einen Wunsch zu klären, bevor jemand ihn umsetzt. "
        "Lies zuerst, für wen das Werkzeug gedacht ist und welches Problem es löst. "
        "Die Abschnitte darunter zeigen seine Fähigkeiten, Übergaben und Grenzen.",
    ),
    "actor": (
        "Hilfe zu ACTOR",
        "ACTOR hilft einem Entwicklungsteam, Aufgaben und KI-Agenten in einem Ablauf zu koordinieren. "
        "Die Seite erklärt, wie eine freigegebene Spezifikation ins Board kommt und wie daraus geprüfter Code wird. "
        "Achte besonders auf die beschriebenen menschlichen Freigaben.",
    ),
    "pruefstand": (
        "Hilfe zu Prüfstand",
        "Prüfstand untersucht Code-Änderungen und meldet belegte Risiken, statt den Code selbst zu verändern. "
        "Hier kannst du nachlesen, was geprüft wird und wann eine KI-Prüfung überhaupt erlaubt ist. "
        "Die Seite beschreibt ein Prüfwerkzeug, keine grafische Anwendung.",
    ),
    "company-brain": (
        "Hilfe zu company-brain",
        "company-brain hält Projektwissen fest und hilft, Abweichungen zwischen Dokumentation und Code zu finden. "
        "Die Abschnitte erklären, welche Informationen es aufnimmt und wie es Wissen an andere Werkzeuge weitergibt. "
        "Der angezeigte Status ist lokal geprüft und keine allgemeine Betriebszusage.",
    ),
    "company-mcp": (
        "Hilfe zu company-mcp",
        "company-mcp stellt geprüfte Regeln und KI-Funktionen bereit und sammelt Ereignisse für einen Nachweis. "
        "Nutze die Abschnitte zu Fähigkeiten und Übergaben, um zu sehen, wo es in der Kette hilft. "
        "Die Seite unterscheidet den lokalen Stand von einer produktiven Freigabe.",
    ),
    "ai-learning": (
        "Hilfe zu ai-learning",
        "ai-learning macht aus Texten und freigegebenen Spezifikationen kurze Lerneinheiten. "
        "Die Seite zeigt, welche Lernformate entstehen und was Lernende damit tun können. "
        "Einige Medien benötigen externe KI-Dienste; die Grenzen stehen am Seitenende.",
    ),
    "sdlc-contracts": (
        "Hilfe zu sdlc-contracts",
        "sdlc-contracts legt gemeinsame Datenformate fest, damit die Werkzeuge Informationen zuverlässig austauschen. "
        "Hier findest du die Formate, Bibliotheken und Prüfwerkzeuge, die andere Projekte verwenden. "
        "Das Paket ist eine technische Grundlage, keine eigenständige Nutzeranwendung.",
    ),
    "releaseproof": (
        "Hilfe zu ReleaseProof",
        "ReleaseProof erstellt eigenständige Release-Belege und Lückenberichte aus vorhandenen Repository-Daten. "
        "Die Seite erklärt, welche Quellen und Freigaben einfließen und was Signaturen tatsächlich belegen. "
        "Ein Bericht ist kein Qualitäts- oder Sicherheitsurteil.",
    ),
    "rulewright": (
        "Hilfe zu Rulewright",
        "Rulewright prüft Spring-Code gegen Regeln, die ein Mensch am Interface festlegt. "
        "Die Seite erklärt, was die Bibliothek prüft und wie sie in ein bestehendes Projekt kommt. "
        "Sie testet gründlich, beweist aber nichts mathematisch.",
    ),
    "sdlc-plattform": (
        "Hilfe zu sdlc-plattform",
        "sdlc-plattform beschreibt den Gesamtplan und enthält lokale Prüfwerkzeuge für den Ablauf zwischen Projekten. "
        "Diese Detailseite stellt vor allem Specs, Entscheidungen und den Golden Path vor. "
        "Sie ist keine interaktive Produktanwendung; die Übersichtsseite selbst ist statisch.",
    ),
}

# Die vier Ketten plus Klammer. Farben stehen in assets/style.css (--chain-<id>).
CHAINS = [
    {
        "id": "liefer",
        "name": "Liefer-Kette",
        "summary": "Der eigentliche Weg einer Änderung: von der Anforderung über den Code und die Prüfung bis zum Release.",
    },
    {
        "id": "wissen",
        "name": "Wissens-Kette",
        "summary": "Hält fest, was ein Projekt weiß, und merkt, wenn Doku und Code auseinanderlaufen.",
    },
    {
        "id": "regeln",
        "name": "Regel- und Modell-Kette",
        "summary": "Verwaltet, welche Regeln und KI-Modelle die Agenten nutzen dürfen, und was das kostet.",
    },
    {
        "id": "lernen",
        "name": "Lernen",
        "summary": "Macht aus freigegebenem Wissen Lerneinheiten für das Team.",
    },
    {
        "id": "klammer",
        "name": "Klammer",
        "summary": "Gemeinsame Formate und der Gesamtplan. Ohne sie sprächen die Projekte keine gemeinsame Sprache.",
    },
]

# Der Weg einer Anforderung. Diese Reihenfolge ist echt, deshalb ist sie nummeriert.
ROUTE = [
    {"step": "Anforderung klären", "slug": "speclab", "text": "Aus einem Wunsch wird eine geprüfte, freigegebene Spezifikation."},
    {"step": "Umsetzen", "slug": "actor", "text": "KI-Agenten und Menschen setzen die Spec in Aufgaben und Code um."},
    {"step": "Prüfen", "slug": "pruefstand", "text": "Jede Code-Änderung wird gegen Spec, Regeln und Geheimnisse geprüft."},
    {"step": "Wissen festhalten", "slug": "company-brain", "text": "Was sich geändert hat, landet im Projektwissen, mit Verweis auf die Spec."},
    {"step": "Belegen", "slug": "company-mcp", "text": "Am Ende steht ein Nachweis: welche Spec, welches Modell, welche Kosten, wer freigegeben hat."},
]

# Ein durchgehendes Beispiel für die Startseite.
STORY = [
    ("Der Wunsch", "Ein Online-Shop möchte, dass Kundinnen ihre Bestellung bis zum Versand selbst stornieren können."),
    ("SpecLab", "Die Produktverantwortliche beschreibt den Wunsch. Die KI fragt nach: Was passiert mit bereits bezahlten Bestellungen? Gilt das auch für Gutscheine? Am Ende steht eine Spec mit nummerierten Akzeptanzkriterien, etwa „AK-3: Nach dem Versand ist keine Stornierung mehr möglich“. Ein Mensch gibt sie frei."),
    ("ACTOR", "Die freigegebene Spec kommt als Paket mit Prüfsumme bei ACTOR an und wird zu Aufgaben auf einem Kanban-Board. Ein Architektur-Agent schlägt das Vorgehen vor, ein Coder-Agent schreibt den Code und öffnet einen Pull Request."),
    ("Prüfstand", "Bevor jemand den Code übernimmt, prüft Prüfstand die Änderung: Steckt ein Passwort im Code? Ist AK-3 durch einen Test abgedeckt? Jeder Befund zeigt auf eine konkrete Zeile. Prüfstand ändert selbst nichts, er meldet nur."),
    ("company-brain", "Nach dem Merge entsteht eine Wiki-Seite zur Änderung, die auf die Spec verweist. Weicht die fachliche Doku später vom Code ab, meldet company-brain das mit wörtlichem Zitat."),
    ("company-mcp", "Jeder Schritt hat ein Ereignis hinterlassen. company-mcp sammelt sie und baut daraus den Nachweis für das Release: Spec, Prüfergebnisse, eingesetzte KI-Modelle, Kosten und die Namen derer, die freigegeben haben."),
    ("ai-learning", "Neue Teammitglieder bekommen aus der freigegebenen Spec eine kurze Lerneinheit mit Video, Text und Quiz."),
]

# Begriffe, die auf den Seiten vorkommen. Reihenfolge = Reihenfolge auf der Seite.
GLOSSARY = [
    ("Spec (Spezifikation)", "Die schriftliche, geprüfte Beschreibung dessen, was gebaut werden soll und woran man erkennt, dass es fertig ist. In dieser Werkzeugkette ist die Spec die verbindliche Grundlage, nicht der Prompt an eine KI."),
    ("Akzeptanzkriterium", "Ein prüfbarer Satz in der Spec, nummeriert als `AK-1`, `AK-2` und so weiter. Er sagt, wann eine Anforderung erfüllt ist."),
    ("Spec-Driven Development", "Arbeitsweise, bei der erst die Spec geklärt und freigegeben wird und Menschen wie KI-Agenten danach gegen diese Spec arbeiten."),
    ("KI-Agent", "Ein Programm, das mit einem Sprachmodell selbstständig Teilaufgaben erledigt, etwa Code schreiben oder Tests vorschlagen. Hier arbeitet ein Agent immer unter Aufsicht: Ein Mensch gibt frei."),
    ("Diff", "Die Liste der Zeilen, die eine Änderung im Code hinzufügt oder entfernt."),
    ("Pull Request / Merge Request", "Der Vorschlag, eine Änderung in den Hauptstand des Codes zu übernehmen. GitHub nennt das Pull Request, GitLab Merge Request (MR)."),
    ("Review", "Die Prüfung einer Änderung, bevor sie übernommen wird."),
    ("Gate", "Ein Kontrollpunkt, an dem ein Mensch ausdrücklich zustimmen muss. SpecLab kennt drei: Freigabe, Abnahme, Release."),
    ("Prüfsumme (Hash)", "Ein kurzer Fingerabdruck eines Dokuments, zum Beispiel `sha256:…`. Ändert sich auch nur ein Zeichen, ändert sich die Prüfsumme. So merkt jeder Empfänger, ob eine Spec unterwegs verändert wurde."),
    ("Hash-Kette", "Jeder Eintrag enthält die Prüfsumme des vorigen. Wird ein alter Eintrag nachträglich geändert, passt die Kette nicht mehr. So wird ein Protokoll manipulationssicher."),
    ("Ereignis (Event)", "Eine kurze, standardisierte Meldung wie „Spec freigegeben“ oder „Review abgeschlossen“. Aus den Ereignissen entsteht später der Nachweis."),
    ("Empfangsbestätigung (Receipt)", "Die Antwort eines Empfängers auf eine Übergabe: angenommen, schon bekannt oder abgelehnt. So geht keine Übergabe still verloren."),
    ("MCP (Model Context Protocol)", "Ein offenes Protokoll, über das KI-Werkzeuge wie Claude Code oder Cursor Daten und Werkzeuge abrufen. Hier liefern company-mcp und company-brain darüber Regeln und Wissen an die Agenten."),
    ("Skill", "Eine geprüfte, versionierte Anleitung für einen KI-Agenten, etwa „So schreiben wir bei uns Datenbank-Migrationen“."),
    ("RAG", "Retrieval-Augmented Generation: Die KI sucht vor der Antwort passende Dokumente heraus und stützt sich auf sie, statt nur aus dem Gedächtnis zu antworten."),
    ("Drift", "Das Auseinanderlaufen von fachlicher Doku und tatsächlichem Code."),
    ("Golden Path", "Ein vorgezeichneter, getesteter Weg durch alle Werkzeuge, hier der Ende-zu-Ende-Lauf von der Spec bis zum Release."),
    ("Trace", "Eine Spur, die eine Anfrage über mehrere Dienste hinweg verfolgt. So sieht man, welcher Schritt wie lange gedauert hat und wo etwas schiefging."),
    ("Ledger", "Ein fortlaufendes Buch, hier für KI-Aufrufe: welches Modell, wie viele Tokens, welche Kosten, für welche Aufgabe."),
    ("Mandant", "Eine abgegrenzte Organisation in einem gemeinsam genutzten System. Daten eines Mandanten sind für andere unsichtbar."),
]

# Status-Stufen. Die ehrliche Einordnung ist Teil des Konzepts.
STATUS_LEVELS = {
    "stabil": "Stabil und versioniert",
    "lokal": "Funktionsfähig, lokal geprüft",
    "prototyp": "Technikprototyp",
    "plan": "Planung und Referenz",
}

# Noch nicht öffentliche Repos: Die Seite verlinkt sie nicht, sonst landen Besucher auf 404.
PRIVATE = {"ai-learning"}

# Einzeln nutzbare Kommandozeilen-Werkzeuge: Name, Frage, Antwort, erster Befehl.
TOOLS = [
    ("Keystone", "Gilt dieses Risiko noch?", "Prüft Entscheidungen und Bedrohungsmodelle im Repo. Akzeptierte Risiken laufen ab.", "keystone check ."),
    ("Foundry", "Sind unsere Workflows sicher?", "Baut lokal wie in der CI und pinnt Actions auf Commits.", "foundry lint-ci . --fix"),
    ("Crucible", "Welches Kriterium ist wirklich getestet?", "Hält Testergebnisse gegen die Akzeptanzkriterien. Wackelige Tests zählen nicht.", "crucible evidence build/test-results --spec docs/spec.md"),
    ("Aegis", "Dürfen wir mit diesen Funden ausliefern?", "Eine Richtlinie über alle Scanner, mit Ausnahmen, die ablaufen.", "aegis gate security-reports"),
    ("Slipway", "Darf das in Produktion?", "Liefert nur aus, was belegt ist, und rollt bei Fehlern zurück.", "slipway check environments/production/shop.yaml --events events.jsonl"),
    ("Sentinel", "Haben wir noch Fehlerbudget?", "Erzeugt Alarmregeln aus SLO-Dateien und stoppt Releases ohne Budget.", "sentinel lint slo/shop.yaml"),
    ("Phoenix", "Was haben wir aus dem Ausfall gelernt?", "Führt Incidents als Dateien. Schließen geht nur mit Ursache und Maßnahme.", "phoenix list"),
    ("Tidemark", "Werden wir besser?", "Berechnet DORA- und KI-Kennzahlen je Dienst, nie je Person.", "tidemark git . --from 2026-10-01 --to 2026-12-31"),
    ("Portcullis", "Wo stehen noch Standardpasswörter?", "Findet benötigte Geheimnisse und überfällige Rotationen, ohne Werte zu zeigen.", "portcullis scan ."),
]

PROJECTS = [
    # ------------------------------------------------------------------ SpecLab
    {
        "slug": "speclab",
        "name": "SpecLab",
        "folder": "SpecLab",
        "repo": "https://github.com/Arnold1307/SpecLab",
        "chain": "liefer",
        "tagline": "Die Werkstatt, in der aus einem Wunsch eine geprüfte Spezifikation wird.",
        "intro": "In SpecLab beschreiben Produktverantwortliche, was gebaut werden soll. Die KI stellt Rückfragen, deckt Lücken und Widersprüche auf und bewertet die Qualität. Erst wenn ein Mensch freigibt, verlässt die Spec das Haus.",
        "problem": "Die meisten Fehler in Software entstehen nicht beim Programmieren, sondern weil vorher unklar war, was eigentlich gebaut werden soll. Mit KI-Agenten verschärft sich das: Ein Agent setzt eine vage Anforderung schnell und selbstbewusst falsch um. SpecLab sorgt dafür, dass die Anforderung geklärt ist, bevor jemand Code schreibt.",
        "audience": ["Product Owner und Business-Analysten", "Requirements Engineers", "Fachbereiche, die in Workshops mitarbeiten", "Qualitätssicherung und Audit"],
        "example": "Eine Product Ownerin legt das Feature „Bestellung stornieren“ an. SpecLab fragt nach: Was gilt nach dem Versand? Was passiert mit Gutscheinen? Die Antworten fließen in die Spec, die Qualitätsampel springt von Gelb auf Grün. Ein Reviewer gibt frei (Gate 1). Die Spec geht mit Prüfsumme an das Umsetzungsteam. Nach der Umsetzung nimmt die Product Ownerin ab (Gate 2), danach wird veröffentlicht (Gate 3).",
        "capabilities": [
            ("KI-Rückfragen", "Die KI „grillt“ die Anforderung: Sie sucht Lücken, Widersprüche und unklare Begriffe und fragt gezielt nach."),
            ("Qualitätsampel", "Jede Spec bekommt eine Bewertung mit erklärten Befunden. Wer trotz offener Befunde einreicht, muss das begründen."),
            ("Workshops", "Fachbereiche arbeiten in KI-moderierten Workshops mit. Die Ergebnisse landen nachvollziehbar in der Spec."),
            ("Drei Gates", "Freigabe, Abnahme und Release sind getrennte Kontrollpunkte mit Workflow-Vorlagen, etwa für Standardfälle, Sicherheitsprüfungen oder dringende Korrekturen."),
            ("Ticket-Plan und Jira", "Aus der freigegebenen Spec entsteht ein Ticket-Plan. Er lässt sich mit Jira abgleichen, ohne Jira laufen lokale Ersatz-Adapter."),
            ("Export mit Prüfsumme", "Die Spec verlässt SpecLab im Format `factory-spec/v1`: Markdown mit Ziel, Nicht-Zielen, nummerierten Akzeptanzkriterien und einer SHA-256-Prüfsumme."),
            ("Manipulationssicheres Protokoll", "Jede Änderung steht in einem hash-verketteten Audit-Log, das sich prüfen und exportieren lässt."),
            ("Retro und Wissensbasis", "Nach Abschluss schlägt eine Retro Wissenseinträge vor. Übernommen wird nur, was jemand annimmt."),
        ],
        "inputs": [],
        "outputs": [
            ("actor", "Freigegebene Spec als `factory-spec/v1`, mit Empfangsbestätigung."),
            ("ai-learning", "Die Spec als Quelle für Lerneinheiten."),
            ("company-mcp", "Ereignis `spec.approved` für den Release-Nachweis. KI-Aufrufe können über das Gateway von company-mcp laufen."),
        ],
        "stack": ["Java 25, Spring Boot 4.2, Spring Modulith", "Spring AI mit Anthropic Claude", "PostgreSQL mit Flyway", "React 19, TypeScript, Vite, Tailwind", "Vitest und Playwright", "Docker Compose mit Nginx (und optional Caddy Auto-TLS in compose.prod.yml)"],
        "architecture": "Ein Spring-Boot-Backend, aufgeteilt in fachliche Module (Spring Modulith), und ein React-Frontend. Die Anmeldung läuft über Sessions (HttpOnly, Secure, SameSite=Lax), Rollen gelten pro Projekt (PO, BA, RE, DEV, QA, VIEWER). Übergaben an andere Systeme laufen über eine Outbox mit Wiederholung und Empfangsbestätigung, damit keine freigegebene Spec verloren geht.",
        "quickstart": "cp .env.example .env\ndocker compose up -d --build   # http://localhost:8081 (Produktion mit Auto-HTTPS: compose.prod.yml)",
        "quickstart_note": "Docker Desktop muss laufen. Für echte KI-Antworten braucht das Backend einen Anthropic-API-Schlüssel; Demo-Konten starten nur mit SPECLAB_DEMO_SEED=true.",
        "status": "lokal",
        "status_text": "Der vollständige Ablauf von der Anforderung bis zum Export ist umgesetzt und durch eine große Testsuite abgedeckt.",
        "limits": ["Die Live-Anbindung an ein echtes Jira ist noch nicht geprüft.", "Eine eigene Stufe für Architektur und Design ist geplant."],
    },
    # ------------------------------------------------------------------ ACTOR
    {
        "slug": "actor",
        "name": "ACTOR",
        "folder": "ACTOR",
        "repo": "https://github.com/Arnold1307/ACTOR",
        "chain": "liefer",
        "tagline": "Ein Kanban-Board, auf dem jede Spalte ein KI-Agent ist.",
        "intro": "ACTOR ist eine Desktop-App für Entwicklungsteams. Wer eine Aufgabe in die Spalte „Architect“ zieht, bekommt sofort einen Architekturvorschlag; in der Spalte „Coder“ entsteht Code samt Pull Request. Das Team bleibt in einem Werkzeug, statt zwischen Ticketsystem, Chat-KI und Git zu wechseln.",
        "problem": "Teams arbeiten heute mit zerstückelten Werkzeugen: Aufgaben im Ticketsystem, Analyse im KI-Chat, Code in GitHub. Kontext geht bei jedem Wechsel verloren, und niemand weiß hinterher, welche KI-Antwort zu welcher Aufgabe gehörte. ACTOR bündelt den Ablauf und behält den Bezug zur Spec.",
        "audience": ["Entwicklungsteams ohne Jira-Pflicht", "Tech Leads, die Agenten-Arbeit steuern wollen", "Teams, die KI-Code nachvollziehbar einsetzen wollen"],
        "example": "SpecLab schickt die freigegebene Spec „Bestellung stornieren“ an ACTOR. ACTOR prüft die Prüfsumme und legt Aufgaben im Backlog an. Das Team plant sie in einen Sprint. In der Spalte „Architect“ schlägt der Agent ein Vorgehen vor, in „Coder“ entsteht ein Diff. Ein Entwickler prüft ihn und pusht; ACTOR legt Branch und Pull Request an. Prüfstand meldet zurück, ACTOR zeigt die Befunde an der Aufgabe.",
        "capabilities": [
            ("Spalten als Agenten", "Requirements Engineer, Analyst, Architekt, Coder, Tester, Wissens-Agent und DevOps. Jede Spalte hat einen spezialisierten Agenten, die Spalte „Finish“ hat keinen."),
            ("Live-Antworten", "Agenten streamen ihre Antwort live und nutzen Dokumente aus der Bibliothek als Kontext. Mit `@` lässt sich ein Dokument gezielt einbeziehen."),
            ("Code bis zum Pull Request", "Der Coder-Agent erzeugt einen Diff. Erst nach menschlicher Bestätigung legt ACTOR Branch und Pull Request an, in GitHub, GitLab oder Bitbucket."),
            ("Backlog und Sprints", "Prioritäten, Velocity, Sprints mit Zeitraum; unfertige Aufgaben wandern automatisch weiter, am Ende entsteht eine Retro."),
            ("Dokumentenbibliothek", "PDF, Word, Text und Markdown auf Firmen-, Team- oder persönlicher Ebene, durchsuchbar für die Agenten."),
            ("Spec-Import", "Freigegebene Specs aus SpecLab werden mit Empfangsbestätigung importiert. Derselbe Import zweimal erzeugt keine doppelten Aufgaben."),
            ("Review-Rückkanal", "Befunde aus Prüfstand landen direkt an der passenden Aufgabe."),
            ("Verschlüsselte Zugänge", "Persönliche Tokens für GitHub, GitLab, Jira und andere Dienste werden verschlüsselt gespeichert."),
        ],
        "inputs": [
            ("speclab", "Freigegebene Specs im Format `factory-spec/v1`."),
            ("pruefstand", "Review-Befunde zu einer Aufgabe."),
            ("company-brain", "Projektwissen als Kontext für die Agenten."),
            ("company-mcp", "Geprüfte Skills für die Agenten."),
        ],
        "outputs": [
            ("pruefstand", "Diffs und Pull Requests zur Prüfung."),
            ("company-mcp", "Ereignisse wie `task.created`, `task.done` und `merge.approved` für den Nachweis."),
        ],
        "stack": ["Electron 45 als Desktop-Hülle", "React 19, TypeScript, Vite, Tailwind, Zustand", "Java 25, Spring Boot 4.2", "Spring Security mit JWT", "PostgreSQL 16 mit pgvector"],
        "architecture": "Eine Electron-App mit React-Oberfläche spricht mit einem Spring-Boot-Backend. Das Backend steuert die Agenten, speichert Aufgaben, Sprints und Dokumente in PostgreSQL und nutzt pgvector für die Dokumentensuche. Die Anbindung an Versionsverwaltung und Wissensquellen läuft je Anbieter über eigene Adapter.",
        "quickstart": "cp .env.example .env   # JWT_SECRET, ENCRYPTION_KEY, DB_PASSWORD (optional: ACTOR_AI_GATEWAY_*)\ndocker compose up -d postgres\ncd backend && ./mvnw spring-boot:run\ncd frontend && npm install && npm run dev",
        "quickstart_note": "Voraussetzungen: Docker Desktop, Java 25, Node.js 24 LTS. Die App öffnet sich als Desktop-Fenster mit einem Einrichtungsassistenten.",
        "status": "lokal",
        "status_text": "Board, Agenten, Sprints, Spec-Import und Pull-Request-Erzeugung sind umgesetzt und getestet; der Ende-zu-Ende-Lauf mit SpecLab und Prüfstand ist lokal belegt.",
        "limits": ["Skills aus company-mcp fließen noch nicht automatisch in die Agenten-Prompts ein.", "Das Übergabeformat mit Prüfstand ist noch nicht in einem Live-Betrieb geprüft."],
    },
    # ------------------------------------------------------------------ Prüfstand
    {
        "slug": "pruefstand",
        "name": "Prüfstand",
        "folder": "Pipeline",
        "repo": "https://github.com/Arnold1307/Pruefstand",
        "chain": "liefer",
        "tagline": "Prüft jede Code-Änderung, bevor sie übernommen wird, und fasst dabei selbst nichts an.",
        "intro": "Prüfstand ist ein Prüfwerkzeug für die Kommandozeile und für CI-Pipelines. Er liest eine Änderung, sucht zuerst ohne KI nach Passwörtern und Schlüsseln und prüft dann gegen Spec und Teamregeln. Jeder Befund muss auf eine konkrete geänderte Zeile zeigen, sonst wird er verworfen.",
        "problem": "KI-Reviews klingen oft überzeugend, auch wenn sie danebenliegen, und manche Werkzeuge schicken ungefragt Code mit Geheimnissen an fremde Modelle. Prüfstand dreht das um: erst feste Regeln, dann, nur mit doppelter Zustimmung, ein Modell, und nur Befunde mit Beleg zählen.",
        "audience": ["Entwickler vor dem Merge Request", "Tech Leads und Qualitätssicherung", "CI-Betrieb in abgeschotteten Umgebungen"],
        "example": "Der Coder-Agent hat die Stornierung umgesetzt. Prüfstand findet in der Änderung einen API-Schlüssel und bricht ab, bevor überhaupt ein Modell den Code sieht. Nach der Korrektur prüft er gegen die Spec: AK-3 („nach dem Versand keine Stornierung“) hat keinen Test. Der Befund zeigt auf die Zeile und landet an der Aufgabe in ACTOR.",
        "capabilities": [
            ("Nur lesen", "Prüfstand schreibt nie in GitLab oder GitHub: keine Kommentare, keine Labels, keine Commits. Ergebnisse sind Markdown- oder JSON-Dateien."),
            ("Erst fest, dann Modell", "Ein lokaler Secret-Scan läuft immer zuerst. Ein Modell kommt nur nach doppelter ausdrücklicher Freigabe zum Einsatz und nie, wenn Geheimnisse im Spiel sein könnten."),
            ("Befunde mit Beleg", "Jeder Modellbefund muss auf eine hinzugefügte Diff-Zeile zeigen, alles andere fliegt raus."),
            ("Prüfung gegen die Spec", "Die Akzeptanzkriterien der Spec werden mit der Änderung abgeglichen."),
            ("Team-Checklisten", "Eigene Regeln eines Teams lassen sich als Checkliste prüfen."),
            ("Regelvorschläge", "Wiederkehrende Befunde aus vielen Prüfungen werden zu Vorschlägen für neue Teamregeln."),
            ("Offline-Replay", "Bekannte Fehler werden ohne Netz erneut durchgespielt, um die Prüfqualität zu messen."),
            ("Keine Abhängigkeiten", "Nur die Python-Standardbibliothek. Das macht das Werkzeug leicht prüfbar und gut in abgeschotteten CI-Umgebungen einsetzbar."),
        ],
        "inputs": [
            ("actor", "Diffs und Pull Requests, die geprüft werden sollen."),
            ("sdlc-contracts", "Die Spec im Format `factory-spec/v1` zum Abgleich."),
            ("company-brain", "Optional: Prüfung der Änderung gegen Specs und Fachnotizen."),
        ],
        "outputs": [
            ("actor", "Befunde als `review.feedback`."),
            ("company-mcp", "Ereignisse zum Review und, auf Wunsch, Regelvorschläge."),
        ],
        "stack": ["Python 3.12 oder neuer", "Ausschließlich Standardbibliothek", "Läuft im gepinnten Container ohne Netzwerk", "GitHub Action und GitLab-CI-Vorlage"],
        "architecture": "Eine Reihe kleiner Kommandozeilenprogramme (`agent_cli`, `spec_cli`, `proposal_cli` und weitere) mit klar getrennten Adaptern für GitLab, Modelle und Teamkontext. Der Kern ist deterministisch; das Modell ist ein austauschbarer, standardmäßig ausgeschalteter Baustein.",
        "quickstart": "$env:PYTHONPATH = \"src\"\npython -m pruefstand.agent_cli --diff examples/smoke/payment-change.diff --project demo/app --commit abcdef0 review",
        "quickstart_note": "Läuft ohne Modell und ohne Netz. Das README zeigt denselben Aufruf im abgeschotteten Container.",
        "status": "prototyp",
        "status_text": "Version 1.0 als Technikprototyp. Alle Adapter sind implementiert und getestet.",
        "limits": ["Noch nicht gegen echtes GitLab und einen echten Modellanbieter validiert.", "Die Treffsicherheit ist nur an synthetischen Fällen gemessen.", "Prüfstand ist ein Hinweisgeber, kein Merge-Gate. Freigeben muss ein Mensch."],
    },
    # ------------------------------------------------------------------ company-brain
    {
        "slug": "company-brain",
        "name": "company-brain",
        "folder": "company-brain",
        "repo": "https://github.com/Arnold1307/company-brain",
        "chain": "wissen",
        "tagline": "Merkt, wenn Doku und Code auseinanderlaufen, und macht Projektwissen für Menschen und Agenten nutzbar.",
        "intro": "company-brain, auch Open Brain genannt, liest die fachlichen Notizen eines Projekts und den zugehörigen Code. Es meldet, wo beides nicht mehr zusammenpasst, und belegt jeden Befund mit einem wörtlichen Zitat. Dazu kommen ein Code-Wiki, ein Wissens-Chat und Agenten, die Fragen an die Wissensbasis stellen.",
        "problem": "Doku veraltet leise. Was im Wiki steht, stimmt irgendwann nicht mehr mit dem Code überein, und niemand merkt es, bis ein neues Teammitglied oder ein KI-Agent darauf hereinfällt. company-brain macht diese Abweichungen sichtbar und lässt Änderungen an der Doku nur als Vorschlag zu, den ein Mensch freigibt.",
        "audience": ["Entwickler, die Projektwissen suchen", "Fachbereiche, die ihre Doku pflegen", "Verantwortliche für Go-live", "KI-Agenten, die Kontext brauchen"],
        "example": "In der fachlichen Doku steht: „Stornierungen sind bis 24 Stunden nach Bestellung möglich.“ Im Code gilt aber „bis zum Versand“. company-brain meldet den Widerspruch mit beiden Zitaten. Statt die Doku still zu ändern, schlägt es eine Korrektur als Merge Request vor; die Fachabteilung gibt frei. Vor dem Go-live warnt es zusätzlich, dass die Änderung bald live geht.",
        "capabilities": [
            ("Drift-Prüfung", "Vergleicht fachliche Notizen mit Code-Projekten. Befunde ohne prüfbares Zitat werden verworfen."),
            ("Vorschläge statt Überschreiben", "Änderungen an der Doku gehen immer über Branch und Merge Request mit menschlicher Freigabe."),
            ("Live-Status und Go-live-Warnung", "Zeigt, ob eine Änderung schon live ist, und warnt vor dem Go-live, ohne selbst zu entscheiden."),
            ("Code-Wiki", "Commit-genaue Verweise auf Wiki-Seiten und Wiki-Seiten zu Änderungen mit Bezug zur Spec."),
            ("Prüfung von Merge Requests", "Prüft eine Änderung gegen gefundene Specs und Fachnotizen und meldet nur belegte Widersprüche."),
            ("Doku aus Code", "Erzeugt technische Doku, Specs oder Änderungserklärungen direkt aus dem Code. Geheimnisse werden vorher maskiert, manuell gepflegte Notizen nie überschrieben."),
            ("Wissens-Chat", "Chat mit sichtbarer Kontext-Anzeige, gespeicherten Kontext-Sammlungen und durchsuchbaren Uploads inklusive PDFs."),
            ("Agenten und MCP", "Agenten laufen manuell, nach Zeitplan oder per signiertem Webhook. Über MCP können KI-Werkzeuge das Wissen lesend abrufen."),
        ],
        "inputs": [
            ("actor", "Merges, zu denen eine Wiki-Seite entsteht."),
            ("pruefstand", "Anfragen zur Prüfung einer Änderung gegen das Projektwissen."),
            ("sdlc-plattform", "Wiki-Seiten mit Spec-Bezug aus dem Ende-zu-Ende-Lauf."),
        ],
        "outputs": [
            ("actor", "Projektwissen als Kontext für Agenten."),
            ("pruefstand", "Prüfergebnis zu einer Änderung."),
            ("company-mcp", "Ereignis `wiki.updated` für den Nachweis."),
        ],
        "stack": ["Java 25, Spring Boot 4.2, Spring Modulith, Spring AI", "PostgreSQL 17 mit pgvector", "React 19, TypeScript, Vite", "Apache PDFBox für PDF-Text", "GitLab als Quelle für Doku und Code"],
        "architecture": "Ein modularer Monolith: Jedes Fachgebiet (Katalog, Drift, Vorschläge, Wiki, Review, Doku, Chat, Agenten, MCP und andere) ist ein eigenes Modul mit klaren Grenzen. Jede Leseoperation braucht einen Berechtigungsnachweis (`AccessScope`), der direkt in der Datenbankabfrage filtert. Wer in GitLab etwas nicht sehen darf, sieht es auch in company-brain nicht.",
        "quickstart": "docker compose up -d --build\n# http://localhost:8080 öffnen und den Einrichtungscode eingeben:\ndocker compose logs app",
        "quickstart_note": "Die Ersteinrichtung läuft im Browser: Admin-Konto, GitLab-Zugang, Quellen, KI-Test.",
        "status": "lokal",
        "status_text": "Umfangreich umgesetzt und mit Unit- und Integrationstests abgedeckt. Ersetzt zwei frühere Projekte (ein Code-Wiki und einen Kontext-Chat), die archiviert sind.",
        "limits": ["Ein Export von Auswertungsdaten wartet auf eine Datenschutzentscheidung.", "Als Quelle ist derzeit GitLab angebunden."],
    },
    # ------------------------------------------------------------------ company-mcp
    {
        "slug": "company-mcp",
        "name": "company-mcp",
        "folder": "company-mcp",
        "repo": "https://github.com/Arnold1307/company-mcp",
        "chain": "regeln",
        "tagline": "Die Zentrale für Regeln, KI-Modelle und Kosten, und der Ort, an dem der Release-Nachweis entsteht.",
        "intro": "company-mcp liefert KI-Agenten genau die Regeln, Prompts und Werkzeuge, die für ihr Team freigegeben sind. Alle KI-Aufrufe können über ein gemeinsames Gateway laufen, das Kosten bucht und Budgets einhält. Und es sammelt die Ereignisse aller Projekte, um daraus pro Release einen prüfbaren Nachweis zu bauen.",
        "problem": "Ohne zentrale Stelle hat jedes Team eigene Prompts, niemand weiß, welche KI-Modelle mit welchen Daten arbeiten, und die Kosten tauchen erst auf der Rechnung auf. Im Audit lässt sich dann nicht belegen, wie eine Änderung entstanden ist. company-mcp schafft eine Quelle für Regeln, eine Kasse für KI-Kosten und ein Dokument pro Release.",
        "audience": ["Plattform- und KI-Verantwortliche", "Kuratoren für Teamregeln", "Sicherheitsverantwortliche", "Auditoren und Release-Manager", "KI-Agenten über MCP"],
        "example": "Ein Entwickler schreibt einen Skill „So bauen wir Stornierungen“, testet ihn im Eval Lab gegen zwei Modelle und reicht ihn ein. Nach automatischen Prüfungen gibt eine zweite Person frei (Vier-Augen-Prinzip). Ab dann bekommt jeder Agent des Teams den Skill über MCP. Beim Release sammelt company-mcp alle Ereignisse von Spec-Freigabe bis Merge und erzeugt den Nachweis als JSON, HTML oder PDF.",
        "capabilities": [
            ("MCP-Server", "Agenten wie Claude Code oder Cursor finden und laden Skills und Werkzeuge, jeweils nur den Satz, der für Firma, Projekt und Person gilt."),
            ("Skill-Werkstatt", "Eigene Skills entwerfen, mit KI verbessern, prüfen und im Eval Lab gegen mehrere Modelle testen."),
            ("Freigabe mit vier Augen", "Neue Skills für Firma oder Projekt durchlaufen eine automatische Prüfkette inklusive Lizenzcheck und brauchen die Freigabe einer zweiten Person. Nur der eigene persönliche Bereich kommt ohne aus."),
            ("Notfall-Sperre", "Eine fehlerhafte Skill-Version lässt sich sofort sperren, mit Wirkungsanalyse und Protokolleintrag."),
            ("KI-Gateway", "Ein gemeinsamer, OpenAI-kompatibler Zugang zu Modellen mit Kostenbuch, Euro-Budget, Rate-Limit und Ausweichmodell."),
            ("Modell-Governance", "Modelle werden je Datenklasse freigegeben, von öffentlich bis vertraulich."),
            ("Release-Nachweis", "Aus den Ereignissen aller Projekte entsteht pro Release ein Dokument mit Hash-Kette, als JSON, HTML oder PDF."),
            ("Regressionsläufe", "Wechselt ein Modell oder kommt ein neuer Skill, prüft ein automatischer Lauf, ob die Qualität sinkt."),
        ],
        "inputs": [
            ("speclab", "Ereignisse wie `spec.approved`."),
            ("actor", "Ereignisse zu Aufgaben und Merges."),
            ("pruefstand", "Review-Ereignisse und Regelvorschläge."),
            ("company-brain", "Ereignis `wiki.updated`."),
            ("sdlc-plattform", "Test- und Release-Ereignisse sowie Alarme aus dem Betrieb."),
        ],
        "outputs": [
            ("actor", "Freigegebene Skills über MCP."),
            ("sdlc-contracts", "Nachweise im Format `sdlc-evidence/v1`, prüfbar mit der CLI `sdlc-evidence verify`."),
        ],
        "stack": ["Java 25, Spring Boot 4.2, Spring AI 2.1", "PostgreSQL 16 mit pgvector und Row-Level Security", "Angular 22 mit Nx", "Anmeldung per Token oder Entra ID"],
        "architecture": "Eine Full-Stack-Anwendung mit Mandantentrennung direkt in der Datenbank (PostgreSQL Row-Level Security): Firma, Projekt und Person sehen nur ihre Daten, Persönliches hat Vorrang vor Projekt und Firma. Ein Ereignisspeicher nimmt Meldungen aller Projekte an, ein Builder setzt daraus die Release-Nachweise zusammen. Zwei frühere Projekte für Regel-Workflows und Skill-Governance sind hier aufgegangen.",
        "quickstart": "cp .env.example .env\ndocker compose up -d --build\n# Backend: http://localhost:8080   Portal: http://localhost:4200 (nur 127.0.0.1)",
        "quickstart_note": "Demo-Konten mit den Rollen Admin, Editor und Viewer sind vorbereitet.",
        "status": "lokal",
        "status_text": "Umfangreich umgesetzt mit großer Backend-Testsuite: Skills, Gateway, Ereignisspeicher, Nachweise und Regressionsläufe.",
        "limits": ["Ein Nachweis aus einem echten Staging-Deployment steht noch aus.", "In der technischen Registry für MCP-Einträge veröffentlichen Admins und Projekt-Editoren weiter ohne zweite Person.", "Nicht alle Projekte leiten ihre KI-Aufrufe bereits über das Gateway."],
    },
    # ------------------------------------------------------------------ ai-learning
    {
        "slug": "ai-learning",
        "name": "ai-learning",
        "folder": "ai-learning",
        "repo": "https://github.com/Arnold1307/ai-learning",
        "chain": "lernen",
        "tagline": "Macht aus einem Text in wenigen Minuten eine Lerneinheit mit Video, Lesetext und Quiz.",
        "intro": "Ein Artikel-Link, ein PDF oder eigene Notizen genügen: ai-learning erstellt daraus ein bis drei kurze Kapitel, jedes mit Erklärvideo samt Untertiteln, Lesetext und Fragen. Am Ende wartet ein Quiz, das nie zweimal dieselben Fragen stellt. Im Verbund werden freigegebene Specs zu Onboarding-Material.",
        "problem": "Wissen steckt in langen Dokumenten, die niemand liest, und Schulungsmaterial zu erstellen kostet Tage. Neue Teammitglieder verstehen eine Spec schneller, wenn sie als kurze Lerneinheit aufbereitet ist, und zwar Entwickler ebenso wie Kolleginnen ohne Technik-Hintergrund.",
        "audience": ["Neue Teammitglieder", "Teams aus Entwicklern und Nicht-Entwicklern", "Verantwortliche für Weiterbildung"],
        "example": "Die freigegebene Spec „Bestellung stornieren“ wird zur Lerneinheit: Kapitel 1 erklärt in einem Drei-Minuten-Video, wann storniert werden darf, Kapitel 2 die Sonderfälle mit Gutscheinen. Das Quiz am Ende fragt die Regeln ab; wer 80 Prozent erreicht, hat bestanden.",
        "capabilities": [
            ("Eine Quelle, eine Einheit", "Text, Link oder Datei rein, ein bis drei Kapitel mit höchstens fünf Minuten Lesezeit raus."),
            ("Erklärvideos mit Untertiteln", "Szenenplan, Videoclips, Sprachausgabe und Schnitt laufen automatisch. Die Untertitel entstehen kostenlos aus den gemessenen Audiolängen."),
            ("Immer neue Fragen", "Eine Fragenbank merkt sich, was jemand schon gesehen hat, und füllt sich im Hintergrund nach. Die Bewertung ist fest geregelt, ohne KI-Richter."),
            ("Zusatzformate", "Lernkarten, Folien als PDF, Audio, Mindmap und Infografik lassen sich je Einheit dazuwählen."),
            ("Eingebaute Kostenbremse", "Budget-Deckel pro Einheit, Abrechnung nach Modelltarif und Rate-Limits auf allen kostenpflichtigen Endpunkten."),
            ("Specs als Lernquelle", "Freigegebene Specs aus SpecLab werden direkt eingelesen."),
        ],
        "inputs": [
            ("speclab", "Freigegebene Specs als Lernquelle."),
            ("company-mcp", "Optional: KI-Aufrufe über das gemeinsame Gateway."),
        ],
        "outputs": [],
        "stack": ["Java 27, Spring Boot 4.2, Spring AI", "Angular 22", "PostgreSQL und MinIO für Medien", "ffmpeg für den Videoschnitt", "Marp für Folien"],
        "architecture": "Ein Spring-Boot-Backend steuert eine Medien-Pipeline aus mehreren KI-Diensten (Text, Bild, Video, Sprache) und meldet den Fortschritt live an das Angular-Frontend. Fehlt ein Dienst, springt automatisch eine einfachere Variante ein, etwa Folien statt Video. Nach einem Neustart räumt das System hängende Aufträge selbst auf.",
        "quickstart": "cp .env.example .env   # OPENAI_API_KEY (OpenRouter) eintragen\ndocker compose up -d --build\n# Frontend: http://localhost:8082 (nur 127.0.0.1)",
        "quickstart_note": "Ein OpenRouter-Schlüssel reicht für Text und Bilder. Video braucht zusätzliche Schlüssel; ohne sie entstehen Folien.",
        "status": "lokal",
        "status_text": "Umfangreich umgesetzt mit großer Testsuite und Ende-zu-Ende-Tests im Browser.",
        "limits": ["Ein Live-Test gegen den Modellanbieter braucht einen eigenen API-Schlüssel.", "Lerneinheiten aus Betriebsvorfällen sind geplant."],
    },
    # ------------------------------------------------------------------ sdlc-contracts
    {
        "slug": "sdlc-contracts",
        "name": "sdlc-contracts",
        "folder": "sdlc-contracts",
        "repo": "https://github.com/Arnold1307/sdlc-contracts",
        "chain": "klammer",
        "tagline": "Die gemeinsame Sprache aller Projekte: Formate, Ereignisse und Prüfwerkzeuge.",
        "intro": "sdlc-contracts legt fest, wie eine Spec, ein Ereignis, eine Empfangsbestätigung und ein Release-Nachweis aussehen. Es liefert Bibliotheken für Java und Python, die diese Formate lesen und prüfen. Jede Formatänderung beginnt hier und erst dann in den anderen Projekten.",
        "problem": "Wenn fünf Werkzeuge Daten austauschen, entstehen schnell fünf leicht verschiedene Vorstellungen davon, wie eine Spec aussieht. Dann geht eine Übergabe still kaputt. Ein gemeinsames, versioniertes Vertragspaket mit Beispieldateien und Tests verhindert das.",
        "audience": ["Entwickler der beteiligten Projekte", "Alle, die eigene Werkzeuge an die Kette anschließen wollen", "Auditoren, die einen Nachweis prüfen"],
        "example": "SpecLab exportiert die Spec „Bestellung stornieren“ mit Prüfsumme. ACTOR liest sie mit der Java-Bibliothek, Prüfstand mit der Python-Bibliothek, beide nach denselben Regeln. Ein Auditor prüft später den Release-Nachweis mit `sdlc-evidence verify`: stimmt die Prüfsumme, ist die Kette zum vorigen Release intakt?",
        "capabilities": [
            ("`factory-spec/v1`", "Das Format der freigegebenen Spec: Markdown mit Kopfdaten, Zielen, Nicht-Zielen, Akzeptanzkriterien, Ticket-Plan und Prüfsumme."),
            ("`sdlc-event/v1`", "Der einheitliche Umschlag für Ereignisse, mit Kennung, Trace und Bezug zur Spec, plus Payload-Schemas für 32 Ereignistypen."),
            ("`sdlc-receipt/v1`", "Die Empfangsbestätigung: angenommen, schon bekannt oder abgelehnt."),
            ("`sdlc-evidence/v1`", "Der Release-Nachweis. Er enthält nur Prüfsummen und Metadaten, keine Prompts und keinen Quellcode."),
            ("Bibliotheken für Java und Python", "Parser, die Struktur und Prüfsumme prüfen, mit gemeinsamen Beispieldateien, damit beide Sprachen gleich entscheiden."),
            ("Zuverlässige Übergabe", "Ein Outbox-Baustein für PostgreSQL mit Wiederholung und Ablage für dauerhaft gescheiterte Meldungen."),
            ("Prüf-CLI", "`sdlc-evidence verify` prüft Prüfsumme, Verkettung und Status eines Nachweises."),
        ],
        "inputs": [],
        "outputs": [
            ("speclab", "Format und Parser für die Spec."),
            ("actor", "Parser für Import und Ereignisse."),
            ("pruefstand", "Python-Parser für den Spec-Abgleich."),
            ("releaseproof", "Erzeugt Release-Belege im Format `sdlc-evidence/v1`."),
            ("company-mcp", "Schemas für Ereignisse und Nachweise."),
            ("ai-learning", "Parser für den Spec-Import."),
        ],
        "stack": ["JSON Schema", "Java 21 mit Maven", "Python mit pytest", "Versionierte Releases als Git-Tags"],
        "architecture": "Normative Beschreibungen in `docs/`, JSON-Schemas in `schemas/`, Beispieldateien in `fixtures/` (gültige mit erwartetem Ergebnis, ungültige mit erwartetem Fehler) und je eine Implementierung in Java und Python, die gegen dieselben Beispieldateien getestet wird.",
        "quickstart": "pip install jsonschema pytest\npytest tests -v\ncd python && python -m pytest -v\ncd java && mvn -B verify",
        "quickstart_note": "Die anderen Projekte binden eine feste Version ein, aktuell die Reihe 2.x.",
        "status": "stabil",
        "status_text": "Versioniert mit Release-Tags; die Projekte der Kette binden die Reihe 2.x ein.",
        "limits": ["Der Outbox-Baustein ist vorbereitet, aber noch nicht als Paket veröffentlicht.", "Die Maven-Pakete liegen in GitHub Packages; Lesezugriff braucht dort ein Token."],
    },
    # ------------------------------------------------------------------ sdlc-plattform
    {
        "slug": "releaseproof",
        "name": "ReleaseProof",
        "folder": "ReleaseProof",
        "repo": "https://github.com/Arnold1307/ReleaseProof",
        "chain": "klammer",
        "tagline": "Belegt, wie ein Release entstanden ist – mit nachvollziehbarer Herkunft und klaren Grenzen.",
        "intro": "ReleaseProof ist ein Python-CLI, eine GitHub Action und ein GitLab-Job. Es liest vorhandene Anforderungen, Änderungen, Reviews, Testbelege, KI-Herkunft, Kosten und optionale SBOMs aus und erstellt daraus Lückenberichte oder Release-Pakete.",
        "problem": "Release-Informationen liegen oft verteilt in Git, Specs, Reviews und CI. ReleaseProof verbindet diese Quellen, ohne eine neue Plattform oder einen zusätzlichen Dienst vorauszusetzen.",
        "audience": ["Release-Manager", "Entwicklungsteams ohne zentrale Release-Plattform", "Auditoren, die Release-Belege prüfen"],
        "example": "Ein Team startet `releaseproof gaps` im Repository. Der Bericht weist fehlende Anforderungen oder Freigaben als Lücken aus. Für ein Release erstellt `releaseproof release` ein versioniertes Paket, dessen Integrität offline geprüft werden kann.",
        "capabilities": [
            ("Lückenbericht", "`gaps` markiert fehlende Anforderungen, Freigaben oder Testbelege, statt sie als erfüllt anzunehmen."),
            ("Release-Paket", "`release` erstellt `sdlc-evidence/v1` aus den verfügbaren Quellen."),
            ("Offline-Prüfung", "`verify` prüft Hashes, Verkettung und optional die SSH-Signatur."),
            ("Schwachstellenbezug", "`affected` findet gespeicherte Releases, die eine betroffene SBOM-Komponente enthalten."),
            ("KI-Herkunft und Kosten", "Optionale Quellen ergänzen Herkunftsangaben und gemessene Token-Kosten; Kosten sind keine Qualitätsbewertung."),
            ("GitHub Action und GitLab-CI", "Das Werkzeug läuft im bestehenden CI des Ziel-Repositories, ohne einen eigenen Dienst zu benötigen."),
        ],
        "inputs": [
            ("sdlc-contracts", "Release-Schema `sdlc-evidence/v1` und Spec-Format `factory-spec/v1`."),
        ],
        "outputs": [
            ("sdlc-contracts", "Release-Belege im Format `sdlc-evidence/v1`."),
        ],
        "stack": ["Python 3.11+", "Git", "SQLite für Release-Verkettung", "GitHub Action und GitLab-CI"],
        "architecture": "Ein kleines Python-Paket liest lokale Git-Historie und optionale Forge-/CI-Daten. Das CLI und die CI-Integrationen schreiben maschinenlesbare Belege; SQLite hält die Kette zwischen Läufen. Das Signaturnamespace `nachweis` bleibt für die Verifikation älterer Bundles stabil.",
        "quickstart": "python -m pip install .\nreleaseproof gaps --repo . --since 2026-12-01 --out out",
        "quickstart_note": "Voraussetzungen: Python 3.11 oder neuer und Git. Forge-Abfragen brauchen den passenden Token. Ohne Signatur belegt ein Paket Integrität, nicht Herkunft.",
        "status": "prototyp",
        "status_text": "Früher Prototyp mit grüner lokaler Testsuite und synthetischer Demo; noch kein externer Pilot.",
        "limits": ["Fehlende KI-Herkunft bleibt unbekannt.", "Kosten aus lokalen Claude-Code-Protokollen sind Listenpreise, keine Abrechnung.", "Ein signiertes Paket belegt Herkunft nur relativ zu einem vertrauten Schlüssel."],
    },
    # ------------------------------------------------------------------ Rulewright
    {
        "slug": "rulewright",
        "name": "Rulewright",
        "folder": "Rulewright",
        "repo": "https://github.com/Arnold1307/Rulewright",
        "chain": "klammer",
        "tagline": "Der Mensch schreibt die Regeln, die KI den Code, und der Build lehnt Verstöße ab.",
        "intro": "Rulewright ist eine Maven-Bibliothek für Spring-Projekte. Regeln stehen als Annotationen am Java-Interface. Ein Test erzeugt daraus viele Eingaben, prüft die Klasse dahinter und nennt bei einem Verstoß das kleinste Gegenbeispiel.",
        "problem": "KI-generierter Code sieht oft richtig aus und verletzt trotzdem eine fachliche Regel. Von derselben KI geschriebene Tests finden das selten. Rulewright trennt beides: Die Regel kommt vom Menschen, geprüft wird automatisch.",
        "audience": ["Entwicklungsteams mit Spring Boot", "Reviewer von KI-generiertem Code", "Teams, die bestehenden Code vor einem Umbau absichern wollen"],
        "example": "Am Interface steht: Eine Abbuchung darf den Kontostand nie unter null bringen. Die KI schreibt die Klasse und vergisst den Fall. Der Build schlägt fehl und nennt den Betrag, bei dem die Regel bricht.",
        "capabilities": [
            ("Regeln am Interface", "`@Rule` und `@ThrowsWhen` beschreiben Ergebnis und Fehlerfälle, `@Modifies` die Tabellen, die sich ändern dürfen."),
            ("Erzeugte Testfälle", "`@ContractTest` prüft mit vielen Eingaben und verkleinert ein Gegenbeispiel."),
            ("Freigabe von Verträgen", "Geänderte Regeln fallen im Build auf, bis ein Mensch sie freigibt."),
            ("Schwache Verträge", "Absichtlich falsche Ergebnisse zeigen, welche Verträge zu wenig prüfen."),
            ("Vergleich alt gegen neu", "`@ComparisonTest` hält eine neue Klasse gegen die bisherige."),
            ("Kriterien-Belege", "Ab 0.6.0 nennen `@Rule` und `@ThrowsWhen` über `criteria` das Akzeptanzkriterium aus der Spec; `@ContractTest` schreibt JUnit-XML nach `target/contracts` für Crucible."),
            ("Protokoll im Betrieb", "Der optionale Starter schreibt Verstöße im laufenden Dienst ins Log."),
        ],
        "inputs": [],
        "outputs": [],
        "stack": ["Java 17+", "Spring Boot 4.2 und 3.5", "JUnit", "Maven"],
        "architecture": "Drei Module: `rulewright-annotations` für den Produktivcode, `rulewright-test` für die Prüfung im Build und `rulewright-starter` für die optionale Prüfung zur Laufzeit. Kein eigener Dienst.",
        "quickstart": "mvn clean install\ncd example\nmvn test",
        "quickstart_note": "Voraussetzungen: Java 17 oder neuer und Maven. Ohne beides: `docker compose --env-file .env.local run --rm rulewright-check` im Superprojekt.",
        "status": "prototyp",
        "status_text": "Version 0.6.0 mit grüner lokaler Testsuite und zwei Beispielprojekten; in Lodestar, company-mcp, ACTOR, ai-learning und SpecLab aktuell als vendoriertes 0.5.0 eingebunden (Wechsel auf 0.6.0, sobald Verträge Spec-Kriterien nennen).",
        "limits": ["Gründliches Testen, kein mathematischer Beweis.", "Reaktive Typen wie Mono und Flux werden nicht geprüft.", "Liest die Spezifikation nicht selbst: Kriterien ohne Regel meldet Crucible.", "Noch kein veröffentlichtes Maven-Paket und noch nicht in SpecLab und company-brain eingebunden."],
    },
    # ------------------------------------------------------------------ sdlc-plattform
    {
        "slug": "sdlc-plattform",
        "name": "sdlc-plattform",
        "folder": "sdlc-plattform",
        "repo": "https://github.com/Arnold1307/sdlc-plattform",
        "chain": "klammer",
        "tagline": "Der Plan über allem und der Beweis, dass die Kette von Anfang bis Ende funktioniert.",
        "intro": "sdlc-plattform enthält keine eigene Anwendung, sondern das, was zwischen den Projekten liegt: Specs für 23 Arbeitsbereiche, Architekturentscheidungen, einen Ende-zu-Ende-Lauf durch alle Werkzeuge (den Golden Path) und einen lokalen Stack, mit dem man Spuren, Metriken und Logs aller Dienste sieht.",
        "problem": "Neun einzelne Projekte ergeben noch keine Werkzeugkette. Jemand muss festhalten, wer wofür zuständig ist, in welcher Reihenfolge gebaut wird, und regelmäßig beweisen, dass eine Spec wirklich von SpecLab bis zum Nachweis durchläuft. Genau das leistet dieses Repo.",
        "audience": ["Alle, die das Gesamtbild verstehen wollen", "Architektur und Plattform-Team", "Betrieb und Bereitschaft"],
        "example": "Der Golden Path startet SpecLab, ACTOR und company-brain in Containern und spielt die Stornierungs-Spec durch: Freigabe, Import, Diff, Prüfung, Review-Rückkanal, Merge, Wiki-Seite, Release. Im Tracing-Dashboard sieht man den Weg als eine zusammenhängende Spur über alle Dienste.",
        "capabilities": [
            ("Produktkarte", "Pro Nutzeraufgabe genau ein führendes Produkt. Damit ist klar, wer wofür zuständig ist."),
            ("Specs für 23 Arbeitsbereiche", "Jeder Bereich mit Problem, Ziel, Anforderungen, Akzeptanzkriterien, Nicht-Zielen und Aufgabenliste."),
            ("Architekturentscheidungen", "Festgehaltene Entscheidungen (ADRs), etwa welches System bei Skills führend ist."),
            ("Golden Path", "Ein reproduzierbarer Ende-zu-Ende-Lauf durch alle Werkzeuge mit Protokoll und Schema-Prüfung."),
            ("Observability-Stack", "OpenTelemetry, Tempo, Prometheus, Loki und Grafana lokal, mit Service-Zielen, Alarmregeln, Dashboards und Runbooks."),
            ("Dienstkatalog", "Ein maschinenlesbarer Katalog aller Projekte mit Rolle, Technik, Verträgen und Ereignissen, mit eigener Prüfung."),
            ("Vorlagen", "Wiederverwendbare Workflows für Tests, Sicherheitsscans und Auslieferung."),
            ("VPS-Produktionsstack", "Fertiger Compose-Stack in `deploy/vps/` mit Caddy Auto-HTTPS, HSTS, isolierten Datenbanken und täglichen PostgreSQL-Backups."),
            ("Übersichtsseite", "Diese Website: eine statische Erklärung aller Projekte, gebaut aus `site/content.py`."),
        ],
        "inputs": [("sdlc-contracts", "Formate und Ereignisse, gegen die der Golden Path prüft.")],
        "outputs": [
            ("company-brain", "Wiki-Seiten mit Spec-Bezug aus dem Golden Path."),
            ("company-mcp", "Test-, Release- und Alarm-Ereignisse."),
        ],
        "stack": ["Markdown für Specs und Entscheidungen", "Python für Golden Path und Prüfskripte", "Docker Compose", "OpenTelemetry, Tempo, Prometheus, Loki, Grafana"],
        "architecture": "Ein Dokumentations- und Betriebs-Repo: `specs/` und `tasks/` beschreiben die Arbeit, `adr/` die Entscheidungen, `golden-path/` den Ende-zu-Ende-Lauf, `observability/` den Überwachungs-Stack, `catalog.yaml` den Dienstkatalog, `site/` diese Übersichtsseite. Einstieg für das Gesamtbild sind `PRODUKTKARTE.md` und `PROJEKTUEBERSICHT.md`.",
        "quickstart": "cd golden-path\nCopy-Item .env.example .env\ndocker compose --env-file .env up -d --build --wait\npython run.py --check-only",
        "quickstart_note": "Die einzelnen Schritte lassen sich auch getrennt starten, Details in `golden-path/README.md` und `golden-path/VORFUEHRUNG.md`.",
        "status": "plan",
        "status_text": "Der Golden Path läuft lokal von der Spec bis zum Release, der Observability-Stack ist lokal nachgewiesen.",
        "limits": ["Der Golden Path ist noch nicht in einer echten CI gelaufen.", "Ein echtes Deployment mit Rollback in eine Zielumgebung steht aus."],
    },
]
