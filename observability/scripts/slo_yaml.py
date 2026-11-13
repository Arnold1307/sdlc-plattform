"""Enger YAML-Parser fuer slo.yaml (WS-23 T3).

PyYAML ist in dieser Umgebung nicht installiert. Dieser Parser deckt nur die
Teilmenge ab, die slo.yaml braucht:

- Mappings mit Einrückung in Zweierschritten (keine Tabs)
- Skalare: Zahlen (int/float), 'einfach' oder "doppelt" gequotete Strings, Plain-Strings
- Kommentare mit '#' (ausserhalb von Anführungszeichen)
- Leerzeilen

Nicht unterstuetzt (fuehrt zu SloYamlError): Listen ("- "), Flow-Syntax ({}, []),
Anker, Mehrzeilenstrings, Tags. Wer mehr braucht, soll PyYAML installieren und
diesen Parser ersetzen.
"""

import re


class SloYamlError(ValueError):
    pass


_KEY_RE = re.compile(r"^([A-Za-z0-9_][A-Za-z0-9_.\-]*):(?:\s+(.*))?$")


def _strip_comment(value):
    quote = None
    for i, ch in enumerate(value):
        if quote:
            if ch == quote:
                quote = None
        elif ch in ("'", '"'):
            quote = ch
        elif ch == "#" and (i == 0 or value[i - 1] in " \t"):
            return value[:i].rstrip()
    return value.rstrip()


def _scalar(raw, lineno):
    if raw == "":
        return None
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in ("'", '"'):
        inner = raw[1:-1]
        if raw[0] == "'":
            return inner.replace("''", "'")
        return inner.replace('\\"', '"').replace("\\\\", "\\")
    if re.fullmatch(r"-?\d+", raw):
        return int(raw)
    if re.fullmatch(r"-?\d+\.\d+", raw):
        return float(raw)
    if raw[0] in "[{&*!|>":
        raise SloYamlError(f"Zeile {lineno}: nicht unterstuetzte YAML-Syntax: {raw!r}")
    return raw


def loads(text):
    root = {}
    # Stack of (indent, mapping) pairs; root has indent -1.
    stack = [(-1, root)]
    for lineno, line in enumerate(text.splitlines(), start=1):
        if "\t" in line[: len(line) - len(line.lstrip())]:
            raise SloYamlError(f"Zeile {lineno}: Tabs zur Einrueckung nicht erlaubt")
        content = _strip_comment(line.strip())
        if not content:
            continue
        indent = len(line) - len(line.lstrip(" "))
        if indent % 2 != 0:
            raise SloYamlError(f"Zeile {lineno}: Einrueckung muss ein Vielfaches von 2 sein")
        if content.startswith("- ") or content == "-":
            raise SloYamlError(f"Zeile {lineno}: Listen werden nicht unterstuetzt")
        match = _KEY_RE.match(content)
        if not match:
            raise SloYamlError(f"Zeile {lineno}: kein 'schluessel: wert' erkannt: {content!r}")
        key, raw_value = match.group(1), match.group(2)

        while stack and stack[-1][0] >= indent:
            stack.pop()
        if not stack:
            raise SloYamlError(f"Zeile {lineno}: fehlerhafte Einrueckung")
        parent = stack[-1][1]
        if key in parent:
            raise SloYamlError(f"Zeile {lineno}: Schluessel doppelt: {key!r}")

        if raw_value is None or raw_value.strip() == "":
            child = {}
            parent[key] = child
            stack.append((indent, child))
        else:
            parent[key] = _scalar(raw_value.strip(), lineno)
    return root


def load(path):
    with open(path, encoding="utf-8") as handle:
        return loads(handle.read())
