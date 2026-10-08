import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

// El Markdown es el registro editable. Este archivo prepara su copia LaTeX.
const dir = path.dirname(fileURLToPath(import.meta.url));
const stem = "ThesisPhD_Sebas_ms20260929-comentarios";
const mdPath = path.join(dir, stem + ".md");
const texPath = path.join(dir, stem + ".tex");
const md = fs.readFileSync(mdPath, "utf8");
const headers = [...md.matchAll(/^### ([CHR]\d{3}) · (.+)$/gm)];
const allowed = new Set(["Hecho", "Pendiente", "Parcial", "Por verificar"]);

function field(block, name) {
  const safe = name.replace(/[.*+?^\x24{}()|[\]\\]/g, "\\$&");
  const match = block.match(new RegExp("^- \\*\\*" + safe + ":\\*\\* (.+)$", "m"));
  return match?.[1] ?? "";
}

const rows = headers.map((h, i) => {
  const block = md.slice(h.index, headers[i + 1]?.index ?? md.length);
  const state = block.match(/^- \[([ x])\] \*\*Estado: (.+)\*\*$/m);
  const page = Number(field(block, "Página del PDF de comentarios"));
  const printedRaw = field(block, "Página impresa");
  const printed = /^\d+$/.test(printedRaw) ? Number(printedRaw) : null;
  return {
    id: h[1], title: h[2], done: state?.[1] === "x",
    status: state?.[2], page, printed,
    location: field(block, "Lugar"),
    annotation: field(block, "Tipo de anotación"),
    action: field(block, "Qué revisar"),
    record: field(block, "Registro conservado"),
    related: field(block, "Relacionado con")
  };
});

const stickyComments = new Set(["C027", "C032", "C033", "C034"]);
const expected = new Set();
for (const [prefix, count] of [["C", 45], ["H", 21], ["R", 28]]) {
  for (let i = 1; i <= count; i++) expected.add(prefix + String(i).padStart(3, "0"));
}
if (rows.length !== 94 || new Set(rows.map(r => r.id)).size !== 94 ||
    rows.some(r => !expected.has(r.id))) throw new Error("Deben conservarse los 94 identificadores.");
for (const r of rows) {
  if (r.id.startsWith("C") && r.annotation !== (stickyComments.has(r.id) ? "Nota adhesiva (icono amarillo)" : "Texto azul"))
    throw new Error("Falta o no coincide el tipo de anotación de " + r.id);
  if (!allowed.has(r.status) || r.done !== (r.status === "Hecho"))
    throw new Error("Estado o casilla incoherente en " + r.id);
  if (!Number.isInteger(r.page) || r.page < 1 || !r.location || !r.action || !r.record)
    throw new Error("Ficha incompleta: " + r.id);
  if ((r.page >= 19 && r.printed !== r.page - 18) || (r.page < 19 && r.printed !== null))
    throw new Error("Revisar la página impresa de " + r.id);
}
const counts = Object.fromEntries([...allowed].map(s => [s, rows.filter(r => r.status === s).length]));
for (const [state, count] of Object.entries(counts)) {
  const escaped = state.replace(/[.*+?^\x24{}()|[\]\\]/g, "\\$&");
  const m = md.match(new RegExp("^\\| " + escaped + " \\| (\\d+) \\|$", "m"));
  if (Number(m?.[1]) !== count) throw new Error("Actualizar el resumen del estado " + state);
}
const version = md.match(/Versión de la tesis al preparar esta lista:\*\* (\d+\.\d+)\./)?.[1];
const updated = md.match(/Registro actualizado:\*\* (.+)\./)?.[1];
if (!version || !updated) throw new Error("Faltan los datos de preparación de la lista.");

function tex(value) {
  const tokens = [];
  const token = code => "\uE000" + (tokens.push(code) - 1) + "\uE001";
  let s = value.replace(/\u00ab/g, "“").replace(/\u00bb/g, "”").replace(/🔎\s*/g, "");
  s = s.replace(/\*\*/g, "").replace(/\x60([^\x60]+)\x60/g, "$1");
  s = s.replace(/https?:\/\/[^\s\x60]+/g, raw => {
    const parts = raw.match(/^(.*?)([.,;:!?“”‘’)]*)$/u);
    const url = parts[1];
    return token("\\url{" + url.replace(/%/g, "\\%").replace(/#/g, "\\#") + "}") + parts[2];
  });
  s = s.replace(/\b99mTc\b/g, () => token("\\(^{99\\mathrm{m}}\\mathrm{Tc}\\)"))
       .replace(/\b90Y\b/g, () => token("\\(^{90}\\mathrm{Y}\\)"))
       .replace(/\b166Ho\b/g, () => token("\\(^{166}\\mathrm{Ho}\\)"))
       .replace(/α\/β/g, () => token("\\(\\alpha/\\beta\\)"))
       .replace(/[−–—‑]/g, "-");
  const escape = {
    "\\": "\\textbackslash{}", "&": "\\&", "%": "\\%", "$": "\\$",
    "#": "\\#", "_": "\\_", "{": "\\{", "}": "\\}", "~": "\\textasciitilde{}",
    "^": "\\textasciicircum{}"
  };
  s = s.replace(/[\\&%\x24#_{}~^]/g, c => escape[c]);
  return s.replace(/\uE000(\d+)\uE001/g, (_, n) => tokens[Number(n)]);
}

const order = (a, b) => a.page - b.page || a.id.localeCompare(b.id);
const open = rows.filter(r => !r.done).sort(order);
const done = rows.filter(r => r.done).sort(order);

const TEMPLATES = {
  "preamble": "% !TeX program = xelatex\n% Lista imprimible de la revisión de septiembre.\n% Generada desde el Markdown del mismo nombre con generar_lista_revision.mjs.\n% Editar las fichas en el Markdown y regenerar este archivo.\n\\documentclass[10pt,a4paper]{article}\n\\usepackage[margin=19mm,headheight=14pt,headsep=7mm,footskip=9mm]{geometry}\n\\usepackage{fontspec}\n\\IfFontExistsTF{Arial}{\\setmainfont{Arial}}{\\setmainfont{TeX Gyre Heros}}\n\\usepackage[spanish]{babel}\n\\usepackage{amssymb}\n\\usepackage{array,longtable,booktabs}\n\\usepackage{xcolor}\n\\usepackage{etoolbox}\n\\usepackage{fancyhdr}\n\\usepackage{hyperref}\n\\hypersetup{hidelinks,pdftitle={Lista de revisión de la tesis},pdfauthor={Sebastián Gossio}}\n\\urlstyle{same}\n\\setlength{\\parindent}{0pt}\n\\setlength{\\parskip}{4pt}\n\\setlength{\\emergencystretch}{1.5em}\n\\hyphenpenalty=10000\n\\exhyphenpenalty=10000\n\\renewcommand{\\arraystretch}{1.15}\n\\pagestyle{fancy}\n\\fancyhf{}\n\\fancyhead[L]{\\small Lista de revisión de la tesis}\n\\fancyhead[R]{\\small PDF de comentarios: septiembre de 2026}\n\\fancyfoot[C]{\\small Página \\thepage\\ de \\pageref{ultimapagina}}\n\\renewcommand{\\headrulewidth}{0.3pt}\n\\newcommand{\\casilla}[1]{\\ifstrequal{#1}{Hecho}{\\(\\boxtimes\\)}{\\(\\square\\)}}\n\\newcommand{\\tipoanotacion}{}\n\\newif\\ifnotas\n\\newcommand{\\ficha}[9]{%\n  \\par\\addvspace{8pt}\\noindent\n  \\begin{minipage}{\\linewidth}\n  \\raggedright\n  \\rule{\\linewidth}{0.35pt}\\par\n  {\\large\\bfseries \\casilla{#2}\\ #1}\\quad\\textbf{#2}%\n  \\hfill{\\small PDF de comentarios: \\textbf{#3}; impresa: \\textbf{#4}}\\par\n  \\textbf{#5}\\par\n  \\ifdefempty{\\tipoanotacion}{}{{\\small\\textbf{Anotación original:} \\tipoanotacion}\\par}\n  {\\small\\textbf{Lugar:} #6}\\par\n  \\textbf{Qué revisar:} #7\\par\n  {\\small\\textbf{Registro conservado:} #8}\\par\n  \\ifstrempty{#9}{}{{\\small\\textbf{Relacionado con:} #9}\\par}\n  \\ifnotas\n    \\vspace{2mm}\n    \\textbf{Decisión / notas:}\\ \\hrulefill\\par\n    \\vspace{2mm}\n    \\textbf{Fecha / responsable:}\\ \\hrulefill\\par\n  \\fi\n  \\end{minipage}\\par\n}\n\\begin{document}\n\\fontsize{10.2}{12.7}\\selectfont\n\\pdfbookmark[0]{Control rápido}{control}\n{\\LARGE\\bfseries Lista de revisión de la tesis}\\par\n\\textbf{PDF revisado:} \\texttt{ThesisPhD\\_Sebas\\_ms20260929.pdf}\\par\n",
  "cover": "\n\\textbf{Páginas:} “PDF” siempre indica la página del PDF de comentarios.\n“Imp.” es el número impreso en esa página. Las páginas al pie de esta lista\nson solamente para organizar la impresión.\\par\n\\textbf{Uso:} buscar el código, revisar la ficha y anotar la decisión.\nTildar la casilla cuando el asunto quede atendido con la aprobación del autor.\nLas casillas ya marcadas conservan el estado del registro anterior.\\par\n\\textbf{Para trabajar solo los asuntos abiertos:} imprimir las páginas\n1 a \\pageref{finabiertos}. El historial de lo atendido viene después.\\par\n{\\large\\bfseries Control rápido: @@OPEN_COUNT@@ asuntos abiertos}\\par\n{\\small\n\\setlength{\\tabcolsep}{3pt}\n\\begin{longtable}{@{}p{4mm}p{10mm}>{\\centering\\arraybackslash}p{8mm}>{\\centering\\arraybackslash}p{8mm}p{20mm}p{\\dimexpr\\linewidth-50mm-10\\tabcolsep\\relax}@{}}\n\\toprule\n & Código & PDF & Imp. & Estado & Tema\\\\\n\\midrule\n\\endfirsthead\n\\toprule\n & Código & PDF & Imp. & Estado & Tema\\\\\n\\midrule\n\\endhead\n",
  "open": "\\bottomrule\n\\end{longtable}\n}\n{\\small\\textbf{C}: comentario de texto (41 notas en azul y 4 notas adhesivas con icono amarillo); \\textbf{H}: resaltado; \\textbf{R}: marca roja.\nLos 94 códigos corresponden exclusivamente a este PDF de comentarios.}\\par\n\\clearpage\n\\pdfbookmark[0]{Asuntos abiertos}{abiertos}\n\\section*{1. Fichas de asuntos abiertos}\nOrdenadas por la página del PDF de comentarios. Una casilla vacía\npuede corresponder a un asunto pendiente, parcial o por verificar.\\par\n\\notastrue\n",
  "history": "\\phantomsection\\label{finabiertos}\n\\clearpage\n\\pdfbookmark[0]{Historial de asuntos atendidos}{historial}\n\\section*{2. Historial de asuntos atendidos}\nSe conservan las decisiones del registro anterior. Esta reorganización\nno resuelve comentarios nuevos. La revisión completa contiene 45 comentarios\nde texto, 21 resaltados y 28 marcas rojas. Los dos comentarios con resaltados\ncontiguos (PDF 68 y 81) se mantienen íntegros.\\par\n\\notasfalse\n",
  "end": "\\phantomsection\\label{ultimapagina}\n\\end{document}\n"
};
let out = TEMPLATES.preamble;
out += "\\textbf{Preparación de esta lista:} " + tex(updated) + ".\\quad\\textbf{Tesis:} versión " + tex(version) + ".\\par\n";
out += "\\textbf{Estado:} 94 entradas; " + counts.Hecho + " hechas; " + counts.Pendiente +
  " pendientes; " + counts.Parcial + " parcial; " + counts["Por verificar"] + " por verificar.\\par\n";
out += TEMPLATES.cover.replace("@@OPEN_COUNT@@", String(open.length));
for (const r of open) {
  out += "\\(\\square\\) & " + r.id + " & " + r.page + " & " + (r.printed ?? "s/n") +
    " & " + tex(r.status) + " & " + tex((r.annotation ? (r.annotation === "Texto azul" ? "Azul: " : "Nota adhesiva: ") : "") + r.title) + "\\\\\n";
}
out += TEMPLATES.open;
function entry(r) {
  return [
    "\\def\\tipoanotacion{" + tex(r.annotation) + "}",
    "\\ficha{" + r.id + "}{" + tex(r.status) + "}{" + r.page + "}{" + (r.printed ?? "s/n") + "}",
    "  {" + tex(r.title) + "}",
    "  {" + tex(r.location) + "}",
    "  {" + tex(r.action) + "}",
    "  {" + tex(r.record) + "}",
    "  {" + tex(r.related) + "}"
  ].join("\n") + "\n\n";
}
for (const r of open) out += entry(r);
out += TEMPLATES.history;
for (const r of done) out += entry(r);
out += TEMPLATES.end;
fs.writeFileSync(texPath, out, "utf8");
console.log(JSON.stringify({markdown: path.basename(mdPath), latex: path.basename(texPath), total: rows.length, abiertos: open.length, estados: counts}, null, 2));

