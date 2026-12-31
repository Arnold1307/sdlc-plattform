// Erzeugt Projektuebersicht.docx aus sdlc-plattform/PROJEKTUEBERSICHT.md.
// Aufruf: node build.js <eingabe.md> <ausgabe.docx>
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell,
  WidthType, ShadingType, BorderStyle, AlignmentType, LevelFormat, TableOfContents,
  PageBreak, Footer, PageNumber, ExternalHyperlink,
} = require('docx');

const [, , input, output] = process.argv;
const lines = fs.readFileSync(input, 'utf8').replace(/\r\n/g, '\n').split('\n');

const FONT = 'Arial';
const PAGE_W = 11906, MARGIN = 900, CONTENT_W = PAGE_W - 2 * MARGIN; // A4 hoch, DXA
const ACCENT = '1A4E8A', HEAD_FILL = 'DCE6F2', ZEBRA = 'F5F8FC', MUTED = '5A6472';

// ---- Inline-Formatierung: **fett**, *kursiv*, `code`, [text](link) ----------
function inline(text, base = {}) {
  const runs = [];
  const re = /(\*\*[^*]+\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|\*[^*\s][^*]*\*)/g;
  let last = 0, m;
  const push = (t, extra = {}) => { if (t) runs.push(new TextRun({ text: t, font: FONT, ...base, ...extra })); };
  while ((m = re.exec(text)) !== null) {
    push(text.slice(last, m.index));
    const tok = m[0];
    if (tok.startsWith('**')) push(tok.slice(2, -2), { bold: true });
    else if (tok.startsWith('`')) push(tok.slice(1, -1), { font: 'Consolas', color: '7A2E0E' });
    else if (tok.startsWith('[')) {
      const lm = /^\[([^\]]+)\]\(([^)]+)\)$/.exec(tok);
      if (/^https?:/.test(lm[2])) {
        runs.push(new ExternalHyperlink({ link: lm[2], children: [new TextRun({ text: lm[1], font: FONT, style: 'Hyperlink', ...base })] }));
      } else {
        push(lm[1], { color: ACCENT }); // relative Links: nur Text, Pfad ist im Repo
      }
    } else push(tok.slice(1, -1), { italics: true });
    last = m.index + tok.length;
  }
  push(text.slice(last));
  return runs;
}

const children = [];
const para = (text, opts = {}) => new Paragraph({ children: inline(text, opts.run || {}), spacing: { after: 120 }, ...opts.p });

// ---- Titelseite ----------------------------------------------------------
children.push(
  new Paragraph({ spacing: { before: 2400, after: 200 }, children: [new TextRun({ text: 'Projektübersicht', font: FONT, size: 64, bold: true, color: ACCENT })] }),
  new Paragraph({ spacing: { after: 400 }, children: [new TextRun({ text: 'Der rote Faden durch den KI-gestützten SDLC', font: FONT, size: 32, color: MUTED })] }),
  new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: ACCENT, space: 4 } }, spacing: { after: 300 }, children: [] }),
  para('19 eigenständige Repositories, die Bibliothek Rulewright und die archivierten Vorgänger im SDLC-Workspace: was jedes für sich leistet, wie sie zusammenhängen, was in der SDLC-Kette fehlt und was verbessert werden sollte.', { run: { size: 24 } }),
  para('Stand: 31. Dezember 2026 · Quelle: sdlc-plattform/PROJEKTUEBERSICHT.md (versioniert) · Ersetzt die Fassung vom 16. Dezember 2026', { run: { size: 20, color: MUTED } }),
  new Paragraph({ children: [new PageBreak()] }),
  new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: 'Inhalt', font: FONT })] }),
  new TableOfContents('Inhalt', { hyperlink: true, headingStyleRange: '1-2' }),
  para('Hinweis: Das Inhaltsverzeichnis aktualisiert Word beim Öffnen bzw. über „Felder aktualisieren“ (F9).', { run: { size: 18, color: MUTED, italics: true } }),
  new Paragraph({ children: [new PageBreak()] }),
);

// ---- Tabellen ------------------------------------------------------------
function splitRow(l) { return l.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map(c => c.trim()); }

function buildTable(rows) {
  const header = rows[0], body = rows.slice(1);
  const n = header.length;
  // Spaltenbreiten nach Textlänge, mit Mindestbreite
  const len = Array.from({ length: n }, (_, i) => Math.max(...rows.map(r => (r[i] || '').replace(/[`*]/g, '').length), 4));
  const minW = 1000;
  const raw = len.map(l => Math.sqrt(l));
  const sum = raw.reduce((a, b) => a + b, 0);
  let widths = raw.map(r => Math.max(minW, Math.round(CONTENT_W * r / sum)));
  const diff = CONTENT_W - widths.reduce((a, b) => a + b, 0);
  widths[widths.indexOf(Math.max(...widths))] += diff;

  const border = { style: BorderStyle.SINGLE, size: 4, color: 'B8C4D6' };
  const borders = { top: border, bottom: border, left: border, right: border };
  const cell = (text, i, isHead, zebra) => new TableCell({
    width: { size: widths[i], type: WidthType.DXA },
    borders,
    shading: isHead ? { type: ShadingType.CLEAR, fill: HEAD_FILL, color: 'auto' } : zebra ? { type: ShadingType.CLEAR, fill: ZEBRA, color: 'auto' } : undefined,
    margins: { top: 60, bottom: 60, left: 90, right: 90 },
    children: [new Paragraph({ children: inline(text, { size: 16, bold: isHead || undefined }) })],
  });
  return new Table({
    width: { size: CONTENT_W, type: WidthType.DXA },
    columnWidths: widths,
    rows: [
      new TableRow({ tableHeader: true, children: header.map((t, i) => cell(t, i, true, false)) }),
      ...body.map((r, ri) => new TableRow({ children: Array.from({ length: n }, (_, i) => cell(r[i] || '', i, false, ri % 2 === 1)) })),
    ],
  });
}

// ---- Markdown durchlaufen ------------------------------------------------
let i = 0;
let firstH1Skipped = false;
while (i < lines.length) {
  const l = lines[i];
  if (/^```/.test(l)) {
    // Codeblock (Mermaid): in Word nicht darstellbar
    while (++i < lines.length && !/^```/.test(lines[i])) { /* überspringen */ }
    i++;
    children.push(new Paragraph({
      shading: { type: ShadingType.CLEAR, fill: ZEBRA, color: 'auto' },
      border: { left: { style: BorderStyle.SINGLE, size: 18, color: ACCENT, space: 8 } },
      spacing: { before: 120, after: 200 },
      children: inline('Das Zusammenhangsdiagramm liegt als Mermaid-Grafik in `sdlc-plattform/PROJEKTUEBERSICHT.md` (GitHub und VS Code zeigen es an). Inhaltlich steht dasselbe in der Übergabetabelle 3.2: durchgezogene Linien = umgesetzt bzw. lokal belegt, gestrichelte = vorbereitet oder geplant.', { size: 20 }),
    }));
    continue;
  }
  if (/^\|/.test(l)) {
    const rows = [];
    while (i < lines.length && /^\|/.test(lines[i])) {
      if (!/^\|\s*-{2,}/.test(lines[i].replace(/:/g, ''))) rows.push(splitRow(lines[i]));
      i++;
    }
    children.push(buildTable(rows), new Paragraph({ spacing: { after: 120 }, children: [] }));
    continue;
  }
  let m;
  if ((m = /^(#{1,3})\s+(.*)$/.exec(l))) {
    const level = m[1].length;
    if (level === 1 && !firstH1Skipped) { firstH1Skipped = true; i++; continue; } // Titel steht auf der Titelseite
    const heading = level <= 2 ? HeadingLevel.HEADING_1 : HeadingLevel.HEADING_2;
    if (level === 2 && children.length > 12) children.push(new Paragraph({ children: [new PageBreak()] }));
    children.push(new Paragraph({ heading, children: inline(m[2]) }));
    i++; continue;
  }
  if (/^---\s*$/.test(l)) { i++; continue; }
  if ((m = /^>\s?(.*)$/.exec(l))) {
    children.push(new Paragraph({
      shading: { type: ShadingType.CLEAR, fill: HEAD_FILL, color: 'auto' },
      border: { left: { style: BorderStyle.SINGLE, size: 24, color: ACCENT, space: 8 } },
      spacing: { before: 120, after: 200 },
      children: inline(m[1], { size: 24 }),
    }));
    i++; continue;
  }
  if ((m = /^\s*-\s+(.*)$/.exec(l))) {
    children.push(new Paragraph({ numbering: { reference: 'bullets', level: 0 }, spacing: { after: 60 }, children: inline(m[1]) }));
    i++; continue;
  }
  if ((m = /^\s*\d+\.\s+(.*)$/.exec(l))) {
    // jede nummerierte Liste neu beginnen: Instanz je zusammenhängendem Block
    const instance = i;
    while (i < lines.length && (m = /^\s*\d+\.\s+(.*)$/.exec(lines[i]))) {
      children.push(new Paragraph({ numbering: { reference: 'numbers', level: 0, instance }, spacing: { after: 60 }, children: inline(m[1]) }));
      i++;
    }
    continue;
  }
  if (l.trim() === '') { i++; continue; }
  // Absatz: Folgezeilen zusammenführen
  let text = l.trim();
  while (i + 1 < lines.length && lines[i + 1].trim() !== '' && !/^(#|\||>|```|\s*-\s|\s*\d+\.\s|---)/.test(lines[i + 1])) {
    text += ' ' + lines[++i].trim();
  }
  children.push(para(text));
  i++;
}

const doc = new Document({
  creator: 'SDLC-Workspace',
  title: 'Projektübersicht SDLC-Workspace',
  description: 'Stand 31.12.2026',
  features: { updateFields: true },
  styles: {
    default: { document: { run: { font: FONT, size: 20 } } },
    paragraphStyles: [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: 32, bold: true, color: ACCENT },
        paragraph: { spacing: { before: 240, after: 160 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: 24, bold: true, color: '243B5A' },
        paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: {
    config: [
      { reference: 'bullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] },
      { reference: 'numbers', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] },
    ],
  },
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: 16838 }, margin: { top: 1000, bottom: 1000, left: MARGIN, right: MARGIN } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [
      new TextRun({ text: 'Projektübersicht SDLC · Stand 31.12.2026 · Seite', font: FONT, size: 16, color: MUTED }),
      new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: MUTED }),
    ] })] }) },
    children,
  }],
});

Packer.toBuffer(doc).then(buf => { fs.writeFileSync(output, buf); console.log('geschrieben:', output, buf.length, 'Bytes'); });
