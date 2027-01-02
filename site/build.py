"""Erzeugt die statische Site in docs/ aus content.py.

Aufruf:  python build.py
Ergebnis: docs/index.html, docs/projekte/<slug>.html, docs/assets/style.css

Keine Abhängigkeiten außer der Python-Standardbibliothek.
"""

from __future__ import annotations

import html
import re
import shutil
from pathlib import Path

import content as C

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
BY_SLUG = {p["slug"]: p for p in C.PROJECTS}
CHAIN_BY_ID = {c["id"]: c for c in C.CHAINS}

_CODE = re.compile(r"`([^`]+)`")


def t(text: str) -> str:
    """Text escapen und `Backticks` als <code> setzen."""
    return _CODE.sub(r"<code>\1</code>", html.escape(text, quote=False))


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def check_content() -> None:
    """Bricht ab, wenn Verweise ins Leere zeigen."""
    errors = []
    expected_help = {"index", *BY_SLUG}
    for key in expected_help:
        if key not in C.PAGE_HELP or not all(C.PAGE_HELP[key]):
            errors.append(f"Seitenhilfe fehlt oder ist unvollständig für {key!r}")
    for key in C.PAGE_HELP.keys() - expected_help:
        errors.append(f"Seitenhilfe verweist auf unbekannte Seite {key!r}")
    for step in C.ROUTE:
        for key in ("slug", "alt"):
            if key in step and step[key] not in BY_SLUG:
                errors.append(f"ROUTE verweist auf unbekanntes Projekt {step[key]!r}")
    for p in C.PROJECTS:
        if p["chain"] not in CHAIN_BY_ID:
            errors.append(f"{p['slug']}: unbekannte Kette {p['chain']!r}")
        if p["status"] not in C.STATUS_LEVELS:
            errors.append(f"{p['slug']}: unbekannter Status {p['status']!r}")
        for other, _ in p["inputs"] + p["outputs"]:
            if other not in BY_SLUG:
                errors.append(f"{p['slug']}: Verbindung zu unbekanntem Projekt {other!r}")
        if not p["repo"].startswith("https://github.com/"):
            errors.append(f"{p['slug']}: Repo-Link ist keine GitHub-URL")
    if errors:
        raise SystemExit("Inhaltsfehler:\n  " + "\n  ".join(errors))


# ---------------------------------------------------------------- Bausteine

def private_count_label() -> str:
    n = len(C.PRIVATE)
    words = {0: "kein Projekt ist", 1: "ein Projekt ist", 2: "zwei Projekte sind",
             3: "drei Projekte sind", 4: "vier Projekte sind", 5: "fünf Projekte sind"}
    return words.get(n, f"{n} Projekte sind")


def page(title: str, description: str, body: str, depth: int, help_key: str) -> str:
    up = "../" * depth
    help_title, help_text = C.PAGE_HELP[help_key]
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="stylesheet" href="{up}assets/style.css">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="masthead">
  <a class="brand" href="{up}index.html">{esc(C.SITE['title'])}</a>
  <div class="masthead-actions">
    <nav aria-label="Hauptnavigation">
      <a href="{up}index.html#weg">Der Weg</a>
      <a href="{up}index.html#projekte">Projekte</a>
      <a href="{up}index.html#begriffe">Begriffe</a>
    </nav>
    <details class="page-help">
      <summary aria-label="{esc(help_title)} öffnen oder schließen" aria-controls="seitenhilfe">?</summary>
      <div class="page-help-panel" id="seitenhilfe" aria-labelledby="seitenhilfe-titel">
        <h2 id="seitenhilfe-titel">{esc(help_title)}</h2>
        <p>{t(help_text)}</p>
      </div>
    </details>
  </div>
</header>
<main id="inhalt">
{body}
</main>
<footer class="foot">
  <p>{esc(C.SITE['author'])}. Stand {esc(C.SITE['stand'])}. Der Code liegt auf GitHub, alle Rechte vorbehalten (Rulewright: MIT-Lizenz); {private_count_label()} noch nicht öffentlich.</p>
</footer>
</body>
</html>
"""


def route(depth: int, current: str | None = None) -> str:
    """Der Weg einer Anforderung. Echte Reihenfolge, deshalb <ol>."""
    up = "../" * depth
    items = []
    for i, step in enumerate(C.ROUTE, start=1):
        slug = step["slug"]
        is_here = current is not None and current in (slug, step.get("alt"))
        name = BY_SLUG[slug]["name"]
        alt = ""
        if "alt" in step:
            a = BY_SLUG[step["alt"]]
            alt_here = ' aria-current="page"' if current == a["slug"] else ""
            alt = f'<a class="station-alt" href="{up}projekte/{a["slug"]}.html"{alt_here}>oder {esc(a["name"])} in Jira</a>'
        here = ' aria-current="page"' if current == slug else ""
        items.append(f"""
    <li class="station{' is-here' if is_here else ''}">
      <span class="station-no" aria-hidden="true">{i}</span>
      <span class="station-step">{esc(step['step'])}</span>
      <a class="station-name" href="{up}projekte/{slug}.html"{here}>{esc(name)}</a>
      {alt}
      <p class="station-text">{t(step['text'])}</p>
    </li>""")
    return f'<ol class="route" aria-label="Der Weg einer Anforderung">{"".join(items)}\n  </ol>'


def support_line(depth: int, current: str | None = None) -> str:
    """Projekte neben dem Weg: Lernen und Klammer."""
    up = "../" * depth
    parts = []
    for slug in ("ai-learning", "sdlc-contracts", "sdlc-plattform"):
        p = BY_SLUG[slug]
        here = ' aria-current="page"' if current == slug else ""
        parts.append(f'<a class="chip chain-{p["chain"]}" href="{up}projekte/{slug}.html"{here}>{esc(p["name"])}</a>')
    return (
        '<p class="support">Daneben: '
        f'{parts[0]} macht aus Specs Lerneinheiten. '
        f'{parts[1]} und {parts[2]} halten alles zusammen.</p>'
    )


def status_badge(p: dict) -> str:
    return f'<span class="status status-{p["status"]}">{esc(C.STATUS_LEVELS[p["status"]])}</span>'


def repo_link(p: dict, css: str, text: str) -> str:
    if p["slug"] in C.PRIVATE:
        return '<span class="muted">Code noch nicht öffentlich</span>'
    return f'<a class="{css}" href="{esc(p["repo"])}">{text}</a>'


def tool_rows() -> str:
    return "".join(f"""
    <article class="project chain-klammer">
      <h3><a href="https://github.com/Arnold1307/{esc(name)}">{esc(name)}</a></h3>
      <p class="tagline">{esc(question)}</p>
      <p>{esc(answer)}</p>
      <pre><code>{esc(command)}</code></pre>
    </article>""" for name, question, answer, command in C.TOOLS)


def project_row(p: dict) -> str:
    return f"""
    <article class="project chain-{p['chain']}">
      <h3><a href="projekte/{p['slug']}.html">{esc(p['name'])}</a></h3>
      <p class="tagline">{t(p['tagline'])}</p>
      <p>{t(p['intro'])}</p>
      <p class="for-whom"><span>Für</span> {esc(', '.join(p['audience']))}</p>
      <p class="row-foot">{status_badge(p)}
        <a class="more" href="projekte/{p['slug']}.html">{esc(p['name'])} im Detail</a>
        {repo_link(p, 'gh', 'Code auf GitHub')}
      </p>
    </article>"""


# ---------------------------------------------------------------- Startseite

def build_index() -> str:
    story = "".join(
        f'<li><span class="story-who">{esc(who)}</span><p>{t(text)}</p></li>' for who, text in C.STORY
    )
    groups = []
    for chain in C.CHAINS:
        members = [p for p in C.PROJECTS if p["chain"] == chain["id"]]
        rows = "".join(project_row(p) for p in members)
        groups.append(f"""
  <section class="chain chain-{chain['id']}" aria-labelledby="kette-{chain['id']}">
    <div class="chain-head">
      <h2 id="kette-{chain['id']}">{esc(chain['name'])}</h2>
      <p>{t(chain['summary'])}</p>
    </div>
    {rows}
  </section>""")
    glossary = "".join(f"<dt>{esc(term)}</dt><dd>{t(desc)}</dd>" for term, desc in C.GLOSSARY)

    body = f"""
<section class="hero">
  <h1>Vom Wunsch zum belegten Release</h1>
  <p class="lead">{t(C.SITE['lead'])}</p>
  <p class="hero-actions"><a href="#weg">Den Weg ansehen</a><a href="#projekte">Projekte entdecken</a></p>
</section>

<section class="weg" id="weg" aria-labelledby="weg-titel">
  <h2 id="weg-titel" class="visually-hidden">Der Weg einer Anforderung</h2>
  {route(0)}
  {support_line(0)}
</section>

<section class="prose" aria-labelledby="worum">
  <h2 id="worum">Worum geht es?</h2>
  <p>KI-Assistenten schreiben inzwischen einen großen Teil des Codes mit. Das macht Teams schneller, wirft aber eine unbequeme Frage auf: <strong>Woher wissen wir hinterher, warum eine Zeile Code so aussieht, wie sie aussieht?</strong> Welche Anforderung lag zugrunde, welches KI-Modell war beteiligt, was hat es gekostet, und wer hat zugestimmt?</p>
  <p>Diese Werkzeugkette beantwortet das mit einem Grundsatz: <strong>Jede KI-Änderung im Code lässt sich bis zur freigegebenen Anforderung zurückverfolgen, mit Beleg, Modell, Kosten und dem Menschen, der freigegeben hat.</strong> Nicht der Prompt an die KI ist die verbindliche Grundlage, sondern eine geprüfte Spezifikation. Agenten arbeiten unter Prüfstationen, jeder Schritt hinterlässt ein Ereignis, und ein Mensch gibt frei.</p>
  <p>Jedes Projekt ist für sich nutzbar. Zusammen ergeben sie den Weg oben. Sie sprechen dieselbe Sprache, weil alle dieselben Formate aus <a href="projekte/sdlc-contracts.html">sdlc-contracts</a> verwenden.</p>
</section>

<section class="story" aria-labelledby="beispiel">
  <h2 id="beispiel">Ein Beispiel von Anfang bis Ende</h2>
  <p class="prose-intro">So läuft eine einzige kleine Anforderung durch die ganze Kette.</p>
  <ol class="story-list">{story}</ol>
</section>

<div id="projekte" class="projects">
  <h2 class="projects-title">Die Projekte</h2>
  <p class="prose-intro">Geordnet nach ihrer Aufgabe. Jede Detailseite beginnt in einfachen Worten und geht danach in die Technik.</p>
  {''.join(groups)}
  <section class="chain chain-klammer" id="werkzeuge" aria-labelledby="werkzeuge-titel">
    <div class="chain-head">
      <h2 id="werkzeuge-titel">Neun kleine Werkzeuge</h2>
      <p>Jedes beantwortet eine Frage, auch ohne die übrigen Projekte. Kommandozeile und GitHub Action, kein Server. Stand: erste Version, noch ohne Einsatz in fremden Teams.</p>
    </div>
    {tool_rows()}
  </section>
</div>

<section class="glossary" id="begriffe" aria-labelledby="begriffe-titel">
  <h2 id="begriffe-titel">Begriffe, kurz erklärt</h2>
  <dl>{glossary}</dl>
</section>
"""
    return page(
        f"{C.SITE['title']}",
        "Überblick über Projekte für nachvollziehbare, KI-gestützte Softwareentwicklung.",
        body,
        depth=0,
        help_key="index",
    )


# ---------------------------------------------------------------- Detailseiten

def links(pairs: list[tuple[str, str]], empty: str) -> str:
    if not pairs:
        return f'<p class="muted">{esc(empty)}</p>'
    items = "".join(
        f'<li><a class="chip chain-{BY_SLUG[s]["chain"]}" href="{s}.html">{esc(BY_SLUG[s]["name"])}</a> {t(what)}</li>'
        for s, what in pairs
    )
    return f'<ul class="links">{items}</ul>'


def build_project(p: dict) -> str:
    chain = CHAIN_BY_ID[p["chain"]]
    caps = "".join(f"<li><strong>{t(title)}</strong> {t(desc)}</li>" for title, desc in p["capabilities"])
    audience = "".join(f"<li>{esc(a)}</li>" for a in p["audience"])
    stack = "".join(f"<li>{t(s)}</li>" for s in p["stack"])
    limits = "".join(f"<li>{t(s)}</li>" for s in p["limits"])
    idx = [x["slug"] for x in C.PROJECTS].index(p["slug"])
    prev_p = C.PROJECTS[idx - 1]
    next_p = C.PROJECTS[(idx + 1) % len(C.PROJECTS)]
    folder_note = "" if p["folder"] == p["name"] else f' Im Ordner <code>{esc(p["folder"])}</code>.'
    repo_name = p["repo"].removeprefix("https://github.com/")
    source = ("Dieses Repo ist noch nicht öffentlich." if p["slug"] in C.PRIVATE else
              "Der vollständige Code, die Dokumentation und die Tests liegen offen auf GitHub unter "
              f'<a href="{esc(p["repo"])}">{esc(repo_name)}</a>.{folder_note}')

    body = f"""
<article class="detail chain-{p['chain']}">
  <header class="detail-head">
    <p class="crumbs"><a href="../index.html#projekte">Alle Projekte</a> <span aria-hidden="true">/</span> <a href="../index.html#kette-{chain['id']}">{esc(chain['name'])}</a></p>
    <h1>{esc(p['name'])}</h1>
    <p class="lead">{t(p['tagline'])}</p>
    <p class="head-actions">
      {repo_link(p, 'button', 'Code auf GitHub ansehen')}
      {status_badge(p)}
    </p>
  </header>

  <nav class="mini-route" aria-label="Wo das Projekt im Ablauf steht">
    {route(1, current=p['slug'])}
    {support_line(1, current=p['slug'])}
  </nav>

  <section class="layer layer-plain" aria-labelledby="einfach">
    <h2 id="einfach">In einfachen Worten</h2>
    <div class="plain-grid">
      <div>
        <h3>Was ist das?</h3>
        <p>{t(p['intro'])}</p>
        <h3>Welches Problem löst es?</h3>
        <p>{t(p['problem'])}</p>
      </div>
      <aside>
        <h3>Für wen?</h3>
        <ul class="audience">{audience}</ul>
      </aside>
    </div>
    <figure class="example">
      <figcaption>Ein Beispiel</figcaption>
      <p>{t(p['example'])}</p>
    </figure>
  </section>

  <section class="layer" aria-labelledby="kann">
    <h2 id="kann">Was es kann</h2>
    <ul class="caps">{caps}</ul>
  </section>

  <section class="layer" aria-labelledby="zusammen">
    <h2 id="zusammen">Wie es mit den anderen zusammenspielt</h2>
    <div class="io">
      <div><h3>Bekommt von</h3>{links(p['inputs'], 'Steht am Anfang, bekommt nichts von den anderen Projekten.')}</div>
      <div><h3>Gibt weiter an</h3>{links(p['outputs'], 'Liefert an Menschen, nicht an andere Projekte der Kette.')}</div>
    </div>
  </section>

  <section class="layer layer-tech" aria-labelledby="technik">
    <h2 id="technik">Für Entwicklerinnen und Entwickler</h2>
    <p>{t(p['architecture'])}</p>
    <div class="tech-grid">
      <div>
        <h3>Technik</h3>
        <ul class="stack">{stack}</ul>
      </div>
      <div>
        <h3>Schnellstart</h3>
        <pre><code>{esc(p['quickstart'])}</code></pre>
        <p class="muted">{t(p['quickstart_note'])}</p>
      </div>
    </div>
  </section>

  <section class="layer" aria-labelledby="stand">
    <h2 id="stand">Stand und Grenzen</h2>
    <p>{status_badge(p)} {t(p['status_text'])}</p>
    <ul class="limits">{limits}</ul>
  </section>

  <section class="repo-box" aria-labelledby="mitmachen">
    <h2 id="mitmachen">Quellcode</h2>
    <p>{source}</p>
  </section>

  <nav class="pager" aria-label="Weitere Projekte">
    <a href="{prev_p['slug']}.html"><span>Vorheriges Projekt</span> {esc(prev_p['name'])}</a>
    <a href="{next_p['slug']}.html"><span>Nächstes Projekt</span> {esc(next_p['name'])}</a>
  </nav>
</article>
"""
    return page(
        f"{p['name']}: {C.SITE['title']}",
        p["tagline"],
        body,
        depth=1,
        help_key=p["slug"],
    )


# ---------------------------------------------------------------- Ausgabe

def main() -> None:
    check_content()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "projekte").mkdir(parents=True)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUT / "index.html").write_text(build_index(), encoding="utf-8", newline="\n")
    for p in C.PROJECTS:
        (OUT / "projekte" / f"{p['slug']}.html").write_text(build_project(p), encoding="utf-8", newline="\n")
    print(f"{1 + len(C.PROJECTS)} Seiten nach {OUT} geschrieben.")


if __name__ == "__main__":
    main()
