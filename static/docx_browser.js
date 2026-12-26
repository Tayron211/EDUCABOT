/* =========================================================================
   MOTOR WORD (.DOCX) EN NAVEGADOR / CLOUDFLARE EDGE (JSZip + DOMParser)
   Clona 100% los estilos, tablas, bordes, colores y líneas divisorias de
   'EDA TODOS JUNTOS APRENDEMOS Y CELEBRAMOS.docx' sin requerir Python.
   ========================================================================= */
"use strict";

const W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main";
const XML_NS = "http://www.w3.org/XML/1998/namespace";

let cachedTemplateArrayBuffer = null;

async function fetchDefaultTemplateBuffer() {
  if (cachedTemplateArrayBuffer) return cachedTemplateArrayBuffer;
  const resp = await fetch("/static/template.docx");
  if (!resp.ok) throw new Error("No se pudo descargar la plantilla Word base.");
  cachedTemplateArrayBuffer = await resp.arrayBuffer();
  return cachedTemplateArrayBuffer;
}

function normKeyJs(text) {
  return String(text || "")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, " ")
    .trim();
}

function qnAll(parent, localName) {
  const out = [];
  if (!parent || !parent.childNodes) return out;
  for (let i = 0; i < parent.childNodes.length; i++) {
    const n = parent.childNodes[i];
    if (n.nodeType === 1 && (n.localName === localName || n.nodeName === `w:${localName}`)) {
      out.push(n);
    }
  }
  return out;
}

function qnFirst(parent, localName) {
  if (!parent || !parent.childNodes) return null;
  for (let i = 0; i < parent.childNodes.length; i++) {
    const n = parent.childNodes[i];
    if (n.nodeType === 1 && (n.localName === localName || n.nodeName === `w:${localName}`)) {
      return n;
    }
  }
  return null;
}

function qnDescendantAll(parent, localName) {
  const out = [];
  function walk(node) {
    if (!node || !node.childNodes) return;
    for (let i = 0; i < node.childNodes.length; i++) {
      const c = node.childNodes[i];
      if (c.nodeType === 1) {
        if (c.localName === localName || c.nodeName === `w:${localName}`) {
          out.push(c);
        }
        walk(c);
      }
    }
  }
  walk(parent);
  return out;
}

function elTextJs(el) {
  const txbxs = qnDescendantAll(el, "txbxContent");
  if (txbxs.length > 0) {
    const ps = qnAll(txbxs[0], "p");
    const lines = ps
      .map((p) =>
        qnDescendantAll(p, "t")
          .map((t) => t.textContent || "")
          .join("")
          .trim()
      )
      .filter(Boolean);
    return lines.join("\n").trim();
  }

  const ps = qnAll(el, "p");
  if (ps.length > 0) {
    const lines = [];
    for (const p of ps) {
      const runTexts = [];
      for (const r of qnAll(p, "r")) {
        const colors = qnDescendantAll(r, "color");
        if (colors.length > 0) {
          const val = (colors[0].getAttribute("w:val") || colors[0].getAttribute("val") || "").toUpperCase();
          if (val === "FFFF00") continue;
        }
        runTexts.push(
          qnAll(r, "t")
            .map((t) => t.textContent || "")
            .join("")
        );
      }
      const line = runTexts.join("").trim();
      if (line) lines.push(line);
    }
    return lines.join("\n").trim();
  }

  return qnDescendantAll(el, "t")
    .map((t) => t.textContent || "")
    .join("")
    .trim();
}

function setParagraphTextPreserveStyleJs(xmlDoc, pEl, text) {
  let rPrTemplate = null;
  const firstR = qnFirst(pEl, "r");
  if (firstR) {
    const rPr = qnFirst(firstR, "rPr");
    if (rPr) rPrTemplate = rPr.cloneNode(true);
  }
  const toRemove = [];
  for (let i = 0; i < pEl.childNodes.length; i++) {
    const c = pEl.childNodes[i];
    if (c.nodeType !== 1 || (c.localName !== "pPr" && c.nodeName !== "w:pPr")) {
      toRemove.push(c);
    }
  }
  toRemove.forEach((c) => pEl.removeChild(c));

  const r = xmlDoc.createElementNS(W_NS, "w:r");
  if (rPrTemplate) r.appendChild(rPrTemplate.cloneNode(true));
  const t = xmlDoc.createElementNS(W_NS, "w:t");
  t.setAttributeNS(XML_NS, "xml:space", "preserve");
  t.textContent = text;
  r.appendChild(t);
  pEl.appendChild(r);
}

function stripNumPrJs(pPrEl) {
  if (!pPrEl) return;
  const numPr = qnFirst(pPrEl, "numPr");
  if (numPr) pPrEl.removeChild(numPr);
}

function makeRunJs(xmlDoc, text, baseRPr = null, { bold = null, underline = false, italic = false, colorHex = null } = {}) {
  const r = xmlDoc.createElementNS(W_NS, "w:r");
  const rPr = baseRPr ? baseRPr.cloneNode(true) : xmlDoc.createElementNS(W_NS, "w:rPr");

  if (bold === true) {
    if (!qnFirst(rPr, "b")) rPr.appendChild(xmlDoc.createElementNS(W_NS, "w:b"));
  } else if (bold === false) {
    const bEl = qnFirst(rPr, "b");
    if (bEl) rPr.removeChild(bEl);
  }

  if (underline) {
    let uEl = qnFirst(rPr, "u");
    if (!uEl) {
      uEl = xmlDoc.createElementNS(W_NS, "w:u");
      rPr.appendChild(uEl);
    }
    uEl.setAttributeNS(W_NS, "w:val", "single");
  } else {
    const uEl = qnFirst(rPr, "u");
    if (uEl) rPr.removeChild(uEl);
  }

  if (italic) {
    if (!qnFirst(rPr, "i")) rPr.appendChild(xmlDoc.createElementNS(W_NS, "w:i"));
  } else {
    const iEl = qnFirst(rPr, "i");
    if (iEl) rPr.removeChild(iEl);
  }

  if (colorHex) {
    let cEl = qnFirst(rPr, "color");
    if (!cEl) {
      cEl = xmlDoc.createElementNS(W_NS, "w:color");
      rPr.appendChild(cEl);
    }
    cEl.setAttributeNS(W_NS, "w:val", colorHex);
  } else {
    const cEl = qnFirst(rPr, "color");
    if (cEl) rPr.removeChild(cEl);
  }

  if (rPr.childNodes.length > 0) {
    r.appendChild(rPr);
  }

  const t = xmlDoc.createElementNS(W_NS, "w:t");
  t.setAttributeNS(XML_NS, "xml:space", "preserve");
  t.textContent = text;
  r.appendChild(t);
  return r;
}

function setCellMultilinePreserveStyleJs(xmlDoc, tcEl, text) {
  const existingPs = qnAll(tcEl, "p");
  let pPrTemplate = null;
  let rPrTemplate = null;

  if (existingPs.length > 0) {
    const p0 = existingPs[0];
    const pPr = qnFirst(p0, "pPr");
    if (pPr) {
      pPrTemplate = pPr.cloneNode(true);
      stripNumPrJs(pPrTemplate);
    }
    for (const p of existingPs) {
      const r0 = qnFirst(p, "r");
      if (r0) {
        const rPr = qnFirst(r0, "rPr");
        if (rPr) {
          rPrTemplate = rPr.cloneNode(true);
          break;
        }
      }
    }
  }

  existingPs.forEach((p) => tcEl.removeChild(p));

  let lines = String(text || "").split(/\r?\n/);
  if (lines.length === 0) lines = [""];

  for (const line of lines) {
    const p = xmlDoc.createElementNS(W_NS, "w:p");
    if (pPrTemplate) p.appendChild(pPrTemplate.cloneNode(true));
    p.appendChild(makeRunJs(xmlDoc, line, rPrTemplate));
    tcEl.appendChild(p);
  }
}

function setSecuenciaDidacticaCellJs(xmlDoc, tcEl, text) {
  const existingPs = qnAll(tcEl, "p");
  let bulletPPr = null;
  let plainPPr = null;
  let baseRPr = null;
  let dividerPTemplate = null;

  if (existingPs.length > 0) {
    const p0 = existingPs[0];
    const p0PPr = qnFirst(p0, "pPr");
    if (p0PPr) {
      bulletPPr = p0PPr.cloneNode(true);
      plainPPr = p0PPr.cloneNode(true);
      stripNumPrJs(plainPPr);
    }
    for (const p of existingPs) {
      if (!dividerPTemplate && qnDescendantAll(p, "pict").length > 0) {
        dividerPTemplate = p.cloneNode(true);
      }
      if (!baseRPr) {
        const r0 = qnFirst(p, "r");
        if (r0 && qnFirst(r0, "rPr")) {
          baseRPr = qnFirst(r0, "rPr").cloneNode(true);
        }
      }
    }
  }

  existingPs.forEach((p) => tcEl.removeChild(p));

  let lines = String(text || "").split(/\r?\n/);
  if (lines.length === 0) lines = [""];

  const bulletHeaders = ["NOS SALUDAMOS", "PARTICIPAMOS EN LAS ACTIVIDADES", "(ASISTENCIA", "JUEGO COMPARTIENDO"];
  const underlinedPrefixes = [
    "Organización:",
    "Ejecución o Desarrollo:",
    "Orden:",
    "Socialización:",
    "Representación y metacognición:",
  ];
  const redSectionHeaders = ["INICIO:", "DESARROLLO:", "CIERRE:"];
  const boldFullLines = [
    "¡ATENCIÓN!",
    "TÍTULO:",
    "MOTIVACIÓN",
    "SABERES PREVIOS",
    "RESCATE DE SABERES",
    "DIÁLOGO DE SABERES",
    "PREGUNTA RETADORA",
    "PROPÓSITO DE LA SESIÓN",
    "COMAMOS ALIMENTOS",
    "JUGAMOS EN EL PATIO",
    "TALLER:",
    "ACTIVIDADES DE SALIDA",
  ];
  const boldDidacticPrefixes = [
    "Socialización y metacognición:",
    "Vivencia de experiencias:",
    "Reconocimiento de sí mismos:",
    "Expresión de emociones:",
    "Valoración personal:",
    "Reflexión:",
    "Problematización:",
    "Análisis de situaciones:",
    "Diálogo y reflexión:",
    "Toma de decisiones:",
    "Participación:",
    "Observación de situaciones:",
    "Escucha y comprensión de relatos bíblicos:",
    "Expresión:",
    "Vivencia de valores:",
    "Asamblea:",
    "Expresividad motriz:",
    "Desarrollo de la actividad motriz:",
    "Relajación:",
    "Expresión gráfico-plástica:",
    "Cierre:",
    "Antes del discurso:",
    "Durante el discurso:",
    "Después del discurso:",
    "Antes de la lectura:",
    "Durante la lectura:",
    "Después de la lectura:",
    "Planificación:",
    "Textualización:",
    "Revisión:",
    "Exploración y experimentación:",
    "Desarrollo de la propuesta creativa:",
    "Socialización:",
    "Familiarización con el problema:",
    "Búsqueda y ejecución de estrategias:",
    "Socialización de representaciones:",
    "Reflexión y formalización:",
    "Planteamiento de otros problemas:",
    "Planteamiento de hipótesis:",
    "Elaboración del plan de acción:",
    "Recojo y registro de datos:",
    "Análisis de resultados:",
    "Estructuración del saber construido:",
    "Evaluación y comunicación:",
  ];

  let inTaller = false;

  for (const line of lines) {
    const stripped = line.trim();
    const upper = stripped.toUpperCase();

    if (upper.startsWith("TALLER:")) {
      inTaller = true;
      if (dividerPTemplate) tcEl.appendChild(dividerPTemplate.cloneNode(true));
    } else if (upper.startsWith("CIERRE:") && !inTaller) {
      if (dividerPTemplate) tcEl.appendChild(dividerPTemplate.cloneNode(true));
    }

    const p = xmlDoc.createElementNS(W_NS, "w:p");

    if (bulletHeaders.some((bh) => upper.startsWith(bh))) {
      if (bulletPPr) p.appendChild(bulletPPr.cloneNode(true));
      const isBold = !upper.startsWith("(ASISTENCIA");
      p.appendChild(makeRunJs(xmlDoc, stripped, baseRPr, { bold: isBold }));
      tcEl.appendChild(p);
      continue;
    }

    if (plainPPr) p.appendChild(plainPPr.cloneNode(true));

    if (!stripped) {
      p.appendChild(makeRunJs(xmlDoc, "", baseRPr, { bold: false }));
      tcEl.appendChild(p);
      continue;
    }

    const matchedU = underlinedPrefixes.find((upref) => stripped.startsWith(upref));
    if (matchedU) {
      const labelPart = matchedU.slice(0, -1);
      const restPart = stripped.slice(matchedU.length);
      p.appendChild(makeRunJs(xmlDoc, labelPart, baseRPr, { bold: true, underline: true }));
      p.appendChild(makeRunJs(xmlDoc, `:${restPart}`, baseRPr, { bold: false }));
      tcEl.appendChild(p);
      continue;
    }

    const matchedRed = redSectionHeaders.find((rh) => upper.startsWith(rh));
    if (matchedRed) {
      const restPart = stripped.slice(matchedRed.length);
      if (!inTaller) {
        p.appendChild(makeRunJs(xmlDoc, matchedRed, baseRPr, { bold: true, colorHex: "FF0000" }));
        if (restPart) p.appendChild(makeRunJs(xmlDoc, restPart, baseRPr, { bold: true }));
      } else {
        p.appendChild(makeRunJs(xmlDoc, matchedRed, baseRPr, { bold: true }));
        if (restPart) p.appendChild(makeRunJs(xmlDoc, restPart, baseRPr, { bold: false }));
      }
      tcEl.appendChild(p);
      continue;
    }

    if (upper.startsWith("DUA:")) {
      const restPart = stripped.slice(4);
      p.appendChild(makeRunJs(xmlDoc, "DUA:", baseRPr, { bold: true }));
      p.appendChild(makeRunJs(xmlDoc, restPart, baseRPr, { bold: false }));
      tcEl.appendChild(p);
      continue;
    }

    if (upper.startsWith("TALLER:")) {
      const restPart = stripped.slice(7);
      p.appendChild(makeRunJs(xmlDoc, "Taller:", baseRPr, { bold: true }));
      if (restPart) p.appendChild(makeRunJs(xmlDoc, restPart, baseRPr, { bold: false }));
      tcEl.appendChild(p);
      continue;
    }

    const mSub = stripped.match(/^([a-d]\)\s+[^:]{2,45}:)(.*)$/i);
    if (mSub) {
      p.appendChild(makeRunJs(xmlDoc, mSub[1], baseRPr, { bold: true }));
      if (mSub[2]) p.appendChild(makeRunJs(xmlDoc, mSub[2], baseRPr, { bold: false }));
      tcEl.appendChild(p);
      continue;
    }

    const matchedDp = boldDidacticPrefixes.find((dp) => stripped.startsWith(dp));
    if (matchedDp) {
      const restPart = stripped.slice(matchedDp.length);
      p.appendChild(makeRunJs(xmlDoc, matchedDp, baseRPr, { bold: true }));
      if (restPart) p.appendChild(makeRunJs(xmlDoc, restPart, baseRPr, { bold: false }));
      tcEl.appendChild(p);
      continue;
    }

    if (boldFullLines.some((bfl) => upper.startsWith(bfl))) {
      p.appendChild(makeRunJs(xmlDoc, stripped, baseRPr, { bold: true }));
      tcEl.appendChild(p);
      continue;
    }

    const isQuote = stripped.startsWith("«") || stripped.startsWith('"') || stripped.includes("«Hoy trabajaremos");
    p.appendChild(makeRunJs(xmlDoc, stripped, baseRPr, { bold: isQuote, italic: isQuote }));
    tcEl.appendChild(p);
  }
}

function expandDateWithMonthJs(fechaShort, duracion) {
  const fUp = String(fechaShort || "").replace(/\s+/g, " ").trim().toUpperCase();
  if (!fUp || fUp.includes(" DE ")) return fUp;
  const mDay = fUp.match(/\b(\d{1,2})\b/);
  if (!mDay) return fUp;
  const dayNum = parseInt(mDay[1], 10);

  const durUp = String(duracion || "").toUpperCase();
  const re = /(\d{1,2})?\s*DE\s+(ENERO|FEBRERO|MARZO|ABRIL|MAYO|JUNIO|JULIO|AGOSTO|SETIEMBRE|SEPTIEMBRE|OCTUBRE|NOVIEMBRE|DICIEMBRE)/g;
  const monthsFound = [...durUp.matchAll(re)];
  if (monthsFound.length === 0) return fUp;

  const startDay = monthsFound[0][1] ? parseInt(monthsFound[0][1], 10) : 1;
  const startMonth = monthsFound[0][2];
  const endMonth = monthsFound.length > 1 ? monthsFound[1][2] : startMonth;

  let chosenMonth = startMonth;
  if (endMonth !== startMonth && dayNum < startDay) {
    chosenMonth = endMonth;
  }
  return `${fUp} DE ${chosenMonth}`;
}

window.parseEdaDocxInBrowser = async function (file) {
  if (!window.JSZip) throw new Error("JSZip no está cargado.");
  const buf = await file.arrayBuffer();
  const zip = await window.JSZip.loadAsync(buf);
  const xmlStr = await zip.file("word/document.xml").async("string");
  const parser = new DOMParser();
  const xmlDoc = parser.parseFromString(xmlStr, "application/xml");
  const body = qnFirst(xmlDoc.documentElement, "body");
  const children = [];
  for (let i = 0; i < body.childNodes.length; i++) {
    if (body.childNodes[i].nodeType === 1) children.push(body.childNodes[i]);
  }

  const datos = {
    numero_eda: "10",
    nombre_proyecto: "",
    duracion: "",
    edad_seccion: "4 AÑOS",
    docente: "",
    directora: "",
  };

  const earlyText = children
    .slice(0, 12)
    .filter((el) => el.localName === "p" || el.nodeName === "w:p")
    .map(elTextJs)
    .join("\n");

  const mNum = earlyText.match(/APRENDIZAJE\s*N[°º]?\s*(\d+)/i);
  if (mNum) datos.numero_eda = mNum[1].trim();

  const mNom = earlyText.match(/NOMBRE DEL PROYECTO\s*:\s*[“"']?([^”"'\n]+?)[”"']?(?:\s*TIEMPO|\s*\n|\s*$)/i);
  if (mNom) datos.nombre_proyecto = mNom[1].replace(/\s+/g, " ").trim().replace(/^[“”"']|[“”"']$/g, "");

  const mDur = earlyText.match(/TIEMPO DE DURACIÓN\s*:\s*([^\n]+?)(?:\s*EDAD\s+Y\s+SECCIÓN|\s*\n|\s*$)/i);
  if (mDur) datos.duracion = mDur[1].replace(/\s+/g, " ").trim();

  const mEdad = earlyText.match(/EDAD\s+Y\s+SECCIÓN\s*:\s*([^\n]+?)(?:\s*DOCENTE|\s*\n|\s*$)/i);
  if (mEdad) datos.edad_seccion = mEdad[1].replace(/\s+/g, " ").trim();

  const mDoc = earlyText.match(/DOCENTE\s*:\s*([^\n]+?)(?:\s*DIRECTORA|\s*\n|\s*$)/i);
  if (mDoc) datos.docente = mDoc[1].replace(/\s+/g, " ").trim();

  const mDir = earlyText.match(/DIRECTORA\s*:\s*([^\n]+?)(?:\n|$)/i);
  if (mDir) datos.directora = mDir[1].replace(/\s+/g, " ").trim();

  const sitLines = [];
  let inSit = false;
  for (const el of children) {
    const isP = el.localName === "p" || el.nodeName === "w:p";
    if (!isP) {
      if (inSit) break;
      continue;
    }
    const t = elTextJs(el);
    if (!t) continue;
    const up = t.toUpperCase();
    if (up.includes("SITUACIÓN SIGNI") || up.includes("SITUACION SIGNI")) {
      inSit = true;
      continue;
    }
    if (inSit) {
      if (up.includes("PROPÓSITOS DE APRENDIZAJE") || up.includes("PROPOSITOS DE APRENDIZAJE")) break;
      sitLines.push(t.replace(/\s+/g, " "));
    }
  }

  let proyeccion = [];
  let foundProyHeader = false;
  let proyTbl = null;
  for (const el of children) {
    const isP = el.localName === "p" || el.nodeName === "w:p";
    const isTbl = el.localName === "tbl" || el.nodeName === "w:tbl";
    if (isP && elTextJs(el).toUpperCase().includes("PROYECCIÓN DE ACTIVIDADES")) {
      foundProyHeader = true;
      continue;
    }
    if (foundProyHeader && isTbl) {
      proyTbl = el;
      break;
    }
  }

  const dayNames = ["LUNES", "MARTES", "MIÉRCOLES", "JUEVES", "VIERNES"];
  if (proyTbl) {
    const rows = qnAll(proyTbl, "tr");
    for (let rIdx = 0; rIdx < rows.length - 1; rIdx += 2) {
      const dateCells = qnAll(rows[rIdx], "tc");
      const actCells = qnAll(rows[rIdx + 1], "tc");
      const semana = Math.floor(rIdx / 2) + 1;
      const count = Math.min(dateCells.length, actCells.length);
      for (let cIdx = 0; cIdx < count; cIdx++) {
        const rawFecha = elTextJs(dateCells[cIdx]).replace(/\s+/g, " ").trim().toUpperCase();
        const mD = rawFecha.match(/\b(\d{1,2})\b/);
        const fecha = mD ? `${dayNames[cIdx % 5]} ${parseInt(mD[1], 10)}` : rawFecha || dayNames[cIdx % 5];
        const rawAct = elTextJs(actCells[cIdx]).replace(/\s+/g, " ").trim();
        let titulo = rawAct;
        let taller = "";
        const mT = rawAct.match(/\btaller\s*:?\s*/i);
        if (mT) {
          titulo = rawAct.slice(0, mT.index).replace(/^[\s\-–—:]+|[\s\-–—:]+$/g, "");
          taller = rawAct.slice(mT.index + mT[0].length).replace(/^[\s\-–—:]+|[\s\-–—:]+$/g, "");
        }
        proyeccion.push({
          id: `s${semana}_d${cIdx + 1}`,
          semana,
          dia_idx: cIdx,
          fecha,
          titulo,
          taller,
        });
      }
    }
  }

  return {
    filename: file.name || "Plantilla_Importada.docx",
    datos,
    situacion_significativa: sitLines.join("\n\n"),
    proyeccion,
  };
};

window.buildEdaDocxInBrowser = async function ({
  datos = {},
  situacion_significativa = "",
  proyeccion = [],
  sesiones = [],
  estudiantes = [],
}) {
  if (!window.JSZip) throw new Error("JSZip no está cargado.");
  const tplBuf = await fetchDefaultTemplateBuffer();
  const zip = await window.JSZip.loadAsync(tplBuf);
  const xmlStr = await zip.file("word/document.xml").async("string");
  const parser = new DOMParser();
  const xmlDoc = parser.parseFromString(xmlStr, "application/xml");
  const body = qnFirst(xmlDoc.documentElement, "body");

  const getBodyChildren = () => {
    const arr = [];
    for (let i = 0; i < body.childNodes.length; i++) {
      if (body.childNodes[i].nodeType === 1) arr.push(body.childNodes[i]);
    }
    return arr;
  };

  let children = getBodyChildren();
  const numEda = String(datos.numero_eda || "10").trim();

  // 0. Actualizar Datos Informativos
  for (const el of children.slice(0, 6)) {
    for (const txbx of qnDescendantAll(el, "txbxContent")) {
      for (const p of qnAll(txbx, "p")) {
        const ptxt = qnDescendantAll(p, "t")
          .map((t) => t.textContent || "")
          .join("")
          .trim();
        const up = ptxt.toUpperCase();
        if (up.includes("EXPERIENCIA DE APRENDIZAJE")) {
          setParagraphTextPreserveStyleJs(xmlDoc, p, `EXPERIENCIA DE APRENDIZAJE N° ${numEda}`);
        } else if (up.startsWith("NOMBRE DEL PROYECTO") && datos.nombre_proyecto) {
          setParagraphTextPreserveStyleJs(
            xmlDoc,
            p,
            `NOMBRE DEL PROYECTO          : “${datos.nombre_proyecto.trim().replace(/^[“”"']|[“”"']$/g, "")}”`
          );
        } else if (up.startsWith("TIEMPO DE DURACIÓN") && datos.duracion) {
          setParagraphTextPreserveStyleJs(xmlDoc, p, `TIEMPO DE DURACIÓN          : ${datos.duracion.trim()}`);
        } else if (up.startsWith("EDAD Y SECCIÓN") && datos.edad_seccion) {
          setParagraphTextPreserveStyleJs(xmlDoc, p, `EDAD Y SECCIÓN                    : ${datos.edad_seccion.trim()}`);
        } else if (up.startsWith("DOCENTE") && datos.docente) {
          setParagraphTextPreserveStyleJs(xmlDoc, p, `DOCENTE          : ${datos.docente.trim()}`);
        } else if (up.startsWith("DIRECTORA") && datos.directora) {
          setParagraphTextPreserveStyleJs(xmlDoc, p, `DIRECTORA          : ${datos.directora.trim()}`);
        }
      }
    }
  }

  // 1. Actualizar tabla III-PROPÓSITOS DE APRENDIZAJE
  let propTbl = null;
  let foundPropHeader = false;
  for (const el of children) {
    const isP = el.localName === "p" || el.nodeName === "w:p";
    const isTbl = el.localName === "tbl" || el.nodeName === "w:tbl";
    if (isP && elTextJs(el).toUpperCase().includes("PROPÓSITOS DE APRENDIZAJE")) {
      foundPropHeader = true;
      continue;
    }
    if (foundPropHeader && isTbl) {
      propTbl = el;
      break;
    }
  }

  if (propTbl && sesiones.length > 0) {
    const byComp = {};
    const byArea = {};
    for (const s of sesiones) {
      const ck = normKeyJs(s.competencia);
      const ak = normKeyJs(s.area);
      const des = String(s.desempeno || "").trim();
      const crit = String(s.criterio_evaluacion || "").trim();
      const evid = String(s.evidencias || "").trim();
      if (ck) {
        if (!byComp[ck]) byComp[ck] = { des: [], crit: [], evid: [] };
        if (des && !byComp[ck].des.includes(des)) byComp[ck].des.push(des);
        if (crit && !byComp[ck].crit.includes(crit)) byComp[ck].crit.push(crit);
        if (evid && !byComp[ck].evid.includes(evid)) byComp[ck].evid.push(evid);
      }
      if (ak && !byArea[ak]) byArea[ak] = s;
    }

    const rows = qnAll(propTbl, "tr");
    for (const r of rows.slice(1)) {
      const cells = qnAll(r, "tc");
      if (cells.length < 7) continue;
      const rowAreaKey = normKeyJs(elTextJs(cells[0]));
      const rowCompKey = normKeyJs(elTextJs(cells[1]));
      let matchedEntry = null;
      for (const [ck, val] of Object.entries(byComp)) {
        if (ck && rowCompKey && (ck.includes(rowCompKey) || rowCompKey.includes(ck))) {
          matchedEntry = val;
          break;
        }
      }
      if (matchedEntry) {
        setCellMultilinePreserveStyleJs(xmlDoc, cells[4], matchedEntry.des.slice(0, 2).join("\n"));
        setCellMultilinePreserveStyleJs(xmlDoc, cells[5], matchedEntry.crit.slice(0, 2).join("\n"));
        setCellMultilinePreserveStyleJs(xmlDoc, cells[6], matchedEntry.evid.slice(0, 2).join("\n"));
      } else if (sesiones.length === 1 && rowAreaKey && byArea[rowAreaKey]) {
        const s0 = byArea[rowAreaKey];
        setCellMultilinePreserveStyleJs(xmlDoc, cells[1], s0.competencia || "");
        setCellMultilinePreserveStyleJs(xmlDoc, cells[2], s0.estandar || "");
        setCellMultilinePreserveStyleJs(xmlDoc, cells[3], s0.capacidades || "");
        setCellMultilinePreserveStyleJs(xmlDoc, cells[4], s0.desempeno || "");
        setCellMultilinePreserveStyleJs(xmlDoc, cells[5], s0.criterio_evaluacion || "");
        setCellMultilinePreserveStyleJs(xmlDoc, cells[6], s0.evidencias || "");
      }
    }
  }

  // 2. Actualizar tabla PROYECCIÓN DE ACTIVIDADES
  let foundProy = false;
  let proyTbl = null;
  for (const el of children) {
    const isP = el.localName === "p" || el.nodeName === "w:p";
    const isTbl = el.localName === "tbl" || el.nodeName === "w:tbl";
    if (isP && elTextJs(el).toUpperCase().includes("PROYECCIÓN DE ACTIVIDADES")) {
      foundProy = true;
      continue;
    }
    if (foundProy && isTbl) {
      proyTbl = el;
      break;
    }
  }

  if (proyTbl && proyeccion.length > 0) {
    const rows = qnAll(proyTbl, "tr");
    if (rows.length >= 2) {
      const tplDateRow = rows[0].cloneNode(true);
      const tplActRow = rows[1].cloneNode(true);
      rows.forEach((r) => proyTbl.removeChild(r));

      for (let start = 0; start < proyeccion.length; start += 5) {
        const chunk = proyeccion.slice(start, start + 5);
        const rDate = tplDateRow.cloneNode(true);
        const rAct = tplActRow.cloneNode(true);
        const dCells = qnAll(rDate, "tc");
        const aCells = qnAll(rAct, "tc");
        const limit = Math.min(5, dCells.length, aCells.length);

        for (let i = 0; i < limit; i++) {
          if (i < chunk.length) {
            const item = chunk[i];
            setCellMultilinePreserveStyleJs(xmlDoc, dCells[i], item.fecha || "");
            const titulo = String(item.titulo || "").trim();
            const taller = String(item.taller || "").trim();
            const cellTxt = taller ? `${titulo}\n\nTaller: ${taller}` : titulo;
            setCellMultilinePreserveStyleJs(xmlDoc, aCells[i], cellTxt);
          } else {
            setCellMultilinePreserveStyleJs(xmlDoc, dCells[i], "");
            setCellMultilinePreserveStyleJs(xmlDoc, aCells[i], "");
          }
        }
        proyTbl.appendChild(rDate);
        proyTbl.appendChild(rAct);
      }
    }
  }

  // 3. Actualizar SITUACIÓN SIGNIFICATIVA
  if (situacion_significativa && situacion_significativa.trim()) {
    let sitStart = null;
    let sitEnd = null;
    for (let idx = 0; idx < children.length; idx++) {
      const el = children[idx];
      if (el.localName === "p" || el.nodeName === "w:p") {
        const u = elTextJs(el).toUpperCase();
        if (u.includes("SITUACIÓN SIGNI") || u.includes("SITUACION SIGNI")) {
          sitStart = idx + 1;
        } else if (sitStart !== null && (u.includes("PROPÓSITOS DE APRENDIZAJE") || u.includes("PROPOSITOS DE APRENDIZAJE"))) {
          sitEnd = idx;
          break;
        }
      }
    }
    if (sitStart !== null && sitEnd !== null && sitEnd > sitStart) {
      let sampleP = null;
      for (let idx = sitStart; idx < sitEnd; idx++) {
        const el = children[idx];
        if ((el.localName === "p" || el.nodeName === "w:p") && elTextJs(el)) {
          sampleP = el.cloneNode(true);
          break;
        }
      }
      if (sampleP) {
        const anchorEl = children[sitEnd];
        for (let idx = sitStart; idx < sitEnd; idx++) {
          const el = children[idx];
          if ((el.localName === "p" || el.nodeName === "w:p") && qnDescendantAll(el, "drawing").length === 0) {
            body.removeChild(el);
          }
        }
        const paras = situacion_significativa
          .split("\n\n")
          .map((s) => s.trim())
          .filter(Boolean);
        for (const pText of paras) {
          const newP = sampleP.cloneNode(true);
          setParagraphTextPreserveStyleJs(xmlDoc, newP, pText);
          body.insertBefore(newP, anchorEl);
        }
      }
    }
  }

  children = getBodyChildren();

  // 4. Localizar DESARROLLO DE LAS ACTIVIDADES DE APRENDIZAJE
  let devStartIdx = null;
  for (let idx = 0; idx < children.length; idx++) {
    const el = children[idx];
    if ((el.localName === "p" || el.nodeName === "w:p") && elTextJs(el).toUpperCase().includes("DESARROLLO DE LAS ACTIVIDADES")) {
      devStartIdx = idx;
      break;
    }
  }

  const tplTitleP = children[devStartIdx].cloneNode(true);
  let tplDateP = null;
  let tplT1 = null;
  let tplT2 = null;
  let tplT3 = null;

  for (const el of children.slice(devStartIdx + 1)) {
    const isP = el.localName === "p" || el.nodeName === "w:p";
    const isTbl = el.localName === "tbl" || el.nodeName === "w:tbl";
    if (isP && !tplDateP && elTextJs(el)) {
      tplDateP = el.cloneNode(true);
    } else if (isTbl) {
      if (!tplT1) tplT1 = el.cloneNode(true);
      else if (!tplT2) tplT2 = el.cloneNode(true);
      else if (!tplT3) {
        tplT3 = el.cloneNode(true);
        break;
      }
    }
  }
  if (!tplDateP) tplDateP = tplTitleP.cloneNode(true);

  const sectPr = qnFirst(body, "sectPr");
  for (const el of children.slice(devStartIdx)) {
    if (el === sectPr) continue;
    body.removeChild(el);
  }

  const appendToBody = (el) => {
    if (sectPr) body.insertBefore(el, sectPr);
    else body.appendChild(el);
  };

  const makePageBreakP = () => {
    const p = xmlDoc.createElementNS(W_NS, "w:p");
    const r = xmlDoc.createElementNS(W_NS, "w:r");
    const br = xmlDoc.createElementNS(W_NS, "w:br");
    br.setAttributeNS(W_NS, "w:type", "page");
    r.appendChild(br);
    p.appendChild(r);
    return p;
  };

  const studentNames = (estudiantes || []).map((s) => String(s || "").trim()).filter(Boolean);
  const totalStudentRows = Math.max(studentNames.length, 10);

  for (let sIdx = 0; sIdx < sesiones.length; sIdx++) {
    const sesion = sesiones[sIdx];
    if (sIdx > 0) appendToBody(makePageBreakP());

    const pTitle = tplTitleP.cloneNode(true);
    setParagraphTextPreserveStyleJs(xmlDoc, pTitle, `DESARROLLO DE LAS ACTIVIDADES DE APRENDIZAJE N° ${numEda}`);
    appendToBody(pTitle);

    const rawFechaTxt = String(sesion.fecha || "").trim().toUpperCase();
    const fullFechaTxt = expandDateWithMonthJs(rawFechaTxt, datos.duracion || "");
    const pDate = tplDateP.cloneNode(true);
    setParagraphTextPreserveStyleJs(xmlDoc, pDate, fullFechaTxt);
    appendToBody(pDate);

    // Tabla 1
    const t1 = tplT1.cloneNode(true);
    const t1Rows = qnAll(t1, "tr");
    if (t1Rows.length >= 2) {
      const cells = qnAll(t1Rows[1], "tc");
      const vals = [
        sesion.titulo || "",
        sesion.proposito || "",
        sesion.area || "",
        sesion.competencia || "",
        sesion.estandar || "",
        sesion.capacidades || "",
        sesion.desempeno || "",
        sesion.criterio_evaluacion || "",
        sesion.evidencias || "",
      ];
      vals.forEach((v, idx) => {
        if (idx < cells.length) setCellMultilinePreserveStyleJs(xmlDoc, cells[idx], String(v || ""));
      });
    }
    appendToBody(t1);
    appendToBody(xmlDoc.createElementNS(W_NS, "w:p"));

    // Tabla 2
    const t2 = tplT2.cloneNode(true);
    const t2Rows = qnAll(t2, "tr");
    if (t2Rows.length >= 2) {
      const cells2 = qnAll(t2Rows[1], "tc");
      if (cells2.length >= 3) {
        const fechaVertical = fullFechaTxt ? fullFechaTxt.split(/\s+/).join("\n") : "";
        setCellMultilinePreserveStyleJs(xmlDoc, cells2[0], fechaVertical);
        setSecuenciaDidacticaCellJs(xmlDoc, cells2[1], String(sesion.secuencia_didactica || ""));
        setCellMultilinePreserveStyleJs(xmlDoc, cells2[2], String(sesion.recursos || ""));
      }
    }
    appendToBody(t2);
    appendToBody(xmlDoc.createElementNS(W_NS, "w:p"));

    // Tabla 3
    const t3 = tplT3.cloneNode(true);
    const t3Rows = qnAll(t3, "tr");
    if (t3Rows.length >= 5) {
      const r0Cells = qnAll(t3Rows[0], "tc");
      if (r0Cells.length >= 2) setCellMultilinePreserveStyleJs(xmlDoc, r0Cells[1], String(sesion.competencia || ""));
      const r1Cells = qnAll(t3Rows[1], "tc");
      if (r1Cells.length >= 2)
        setCellMultilinePreserveStyleJs(xmlDoc, r1Cells[1], String(sesion.criterio_evaluacion || ""));

      const tplStudentRow = t3Rows[4].cloneNode(true);
      t3Rows.slice(4).forEach((oldR) => t3.removeChild(oldR));

      for (let stI = 0; stI < totalStudentRows; stI++) {
        const stRow = tplStudentRow.cloneNode(true);
        const stCells = qnAll(stRow, "tc");
        if (stCells.length >= 2) {
          setCellMultilinePreserveStyleJs(xmlDoc, stCells[0], String(stI + 1).padStart(2, "0"));
          setCellMultilinePreserveStyleJs(xmlDoc, stCells[1], stI < studentNames.length ? studentNames[stI] : "");
          stCells.slice(2).forEach((restC) => setCellMultilinePreserveStyleJs(xmlDoc, restC, ""));
        }
        t3.appendChild(stRow);
      }
    }
    appendToBody(t3);
  }

  const serializer = new XMLSerializer();
  const updatedXml = serializer.serializeToString(xmlDoc);
  zip.file("word/document.xml", updatedXml);
  return await zip.generateAsync({
    type: "blob",
    mimeType: "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
  });
};
