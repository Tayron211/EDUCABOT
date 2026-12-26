"use strict";

const state = {
  competencias: [],
  proyeccion: [],
  sesionesById: new Map(),
  statusById: new Map(), // 'pending' | 'loading' | 'done' | 'error'
  variantById: new Map(), // tracks pedagogical variant (0, 1, 2, 3...) per session
  situacionVariant: 0,
  lastUpdatedId: null,
  stopRequested: false,
  isBatchRunning: false,
};

/* =========================================================================
   SISTEMA DE ÍCONOS VECTORIALES SVG PERSONALIZADOS (Cero emojis de Windows)
   ========================================================================= */
const SVG_PATHS = {
  sparkle: `<path d="M12 3l1.9 5.8h6.1l-4.9 3.6 1.9 5.8L12 14.6l-5 3.6 1.9-5.8L4 8.8h6.1L12 3z" fill="currentColor" fill-opacity="0.25"/>`,
  edit: `<path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z" fill="currentColor" fill-opacity="0.22"/><path d="m15 5 4 4"/>`,
  refresh: `<path d="M21 12a9 9 0 0 0-9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/><path d="M3 12a9 9 0 0 0 9 9 9.75 9.75 0 0 0 6.74-2.74L21 16"/><path d="M16 16h5v5"/>`,
  word: `<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" fill="currentColor" fill-opacity="0.2"/><polyline points="14 2 14 8 20 8"/><path d="M12 18v-6"/><path d="M9 15l3 3 3-3"/>`,
  check: `<path d="M20 6 9 17l-5-5"/>`,
  spinner: `<path d="M21 12a9 9 0 1 1-6.219-8.56"/>`,
  alert: `<circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/>`,
  sun: `<circle cx="12" cy="12" r="4" fill="#fde047"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>`,
  heart: `<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z" fill="#fda4af"/>`,
  leaf: `<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z" fill="#6ee7b7"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>`,
  cloud: `<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z" fill="#bae6fd"/>`,
  music: `<path d="M9 18V5l12-2v13" fill="#e9d5ff"/><circle cx="6" cy="18" r="3" fill="#d8b4fe"/><circle cx="18" cy="16" r="3" fill="#d8b4fe"/>`,
  star: `<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2" fill="currentColor" fill-opacity="0.22"/>`,
  palette: `<circle cx="13.5" cy="6.5" r=".5" fill="currentColor"/><circle cx="17.5" cy="10.5" r=".5" fill="currentColor"/><circle cx="8.5" cy="7.5" r=".5" fill="currentColor"/><circle cx="6.5" cy="12.5" r=".5" fill="currentColor"/><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.926 0 1.648-.746 1.648-1.688 0-.437-.18-.835-.437-1.125-.29-.289-.438-.652-.438-1.125a1.64 1.64 0 0 1 1.668-1.668h1.996c3.051 0 5.555-2.503 5.555-5.554C21.965 6.012 17.461 2 12 2z" fill="currentColor" fill-opacity="0.18"/>`,
  puzzle: `<rect x="3" y="3" width="7" height="7" rx="1.5" fill="currentColor" fill-opacity="0.2"/><rect x="14" y="3" width="7" height="7" rx="1.5" fill="currentColor" fill-opacity="0.2"/><rect x="14" y="14" width="7" height="7" rx="1.5" fill="currentColor" fill-opacity="0.2"/><rect x="3" y="14" width="7" height="7" rx="1.5" fill="currentColor" fill-opacity="0.2"/>`,
  com: `<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" fill="currentColor" fill-opacity="0.2"/>`,
  mat: `<rect x="4" y="2" width="16" height="20" rx="2" fill="currentColor" fill-opacity="0.18"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="16" y1="14" x2="16" y2="18"/><path d="M16 10h.01"/><path d="M12 10h.01"/><path d="M8 10h.01"/><path d="M12 14h.01"/><path d="M8 14h.01"/><path d="M12 18h.01"/><path d="M8 18h.01"/>`,
  ps: `<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z" fill="currentColor" fill-opacity="0.22"/>`,
  psico: `<circle cx="12" cy="5" r="2" fill="currentColor"/><path d="m7 21 3-6 2 2 3-6"/><path d="m5 11 4-2 5 1 5-3"/>`,
  cyt: `<path d="M10 2v7.31"/><path d="M14 9.3V1.99"/><path d="M8.5 2h7"/><path d="M14 9.3a6.5 6.5 0 1 1-4 0"/><path d="M5.52 16h12.96"/>`,
  calendar: `<rect x="3" y="4" width="18" height="18" rx="2" fill="currentColor" fill-opacity="0.18"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>`,
  copy: `<rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>`,
  paste: `<path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><rect x="8" y="2" width="8" height="4" rx="1" ry="1"/>`,
  select: `<path d="M5 3a2 2 0 0 0-2 2"/><path d="M19 3a2 2 0 0 1 2 2"/><path d="M21 19a2 2 0 0 1-2 2"/><path d="M5 21a2 2 0 0 1-2-2"/><path d="M9 3h1"/><path d="M9 21h1"/><path d="M14 3h1"/><path d="M14 21h1"/><path d="M3 9v1"/><path d="M21 9v1"/><path d="M3 14v1"/><path d="M21 14v1"/>`,
  trash: `<path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>`,
  book: `<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>`,
};

function iconSvg(name, extraClass = "") {
  const inner = SVG_PATHS[name] || SVG_PATHS.sparkle;
  const spinClass = name === "spinner" ? " svg-spin" : "";
  const cls = `svg-icon${extraClass ? " " + extraClass : ""}${spinClass}`;
  return `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${inner}</svg>`;
}

const DAY_META = [
  { iconName: "sun", label: "Lunes", theme: "day-theme-0", color: "#d97706" },
  { iconName: "heart", label: "Martes", theme: "day-theme-1", color: "#e11d48" },
  { iconName: "leaf", label: "Miércoles", theme: "day-theme-2", color: "#059669" },
  { iconName: "cloud", label: "Jueves", theme: "day-theme-3", color: "#0284c7" },
  { iconName: "music", label: "Viernes", theme: "day-theme-4", color: "#7c3aed" },
];

const els = {
  statusDot: document.getElementById("status-dot"),
  statusText: document.getElementById("status-text"),
  modelSelect: document.getElementById("model-select"),
  banner: document.getElementById("global-banner"),
  btnLoadExample: document.getElementById("btn-load-example"),
  btnNewBlank: document.getElementById("btn-new-blank"),
  docxUpload: document.getElementById("docx-upload"),
  btnGenSituacion: document.getElementById("btn-gen-situacion"),
  situacionVariantBadge: document.getElementById("situacion-variant-badge"),
  btnRemoveWeek: document.getElementById("btn-remove-week"),
  btnAddWeek: document.getElementById("btn-add-week"),
  weeksContainer: document.getElementById("weeks-container"),
  progressArea: document.getElementById("progress-area"),
  progressLabel: document.getElementById("progress-label"),
  progressCount: document.getElementById("progress-count"),
  progressBarTrack: document.getElementById("custom-progress-bar"),
  genProgressFill: document.getElementById("gen-progress-fill"),
  btnGenerateAll: document.getElementById("btn-generate-all"),
  btnRegenerateAllTop: document.getElementById("btn-regenerate-all-top"),
  btnRegenerateAllBottom: document.getElementById("btn-regenerate-all-bottom"),
  btnStopGeneration: document.getElementById("btn-stop-generation"),
  btnExportDocx: document.getElementById("btn-export-docx"),
  btnExportDocxBottom: document.getElementById("btn-export-docx-bottom"),
  generatedCount: document.getElementById("generated-count"),
  emptySessions: document.getElementById("empty-sessions"),
  sessionsTableWrap: document.getElementById("sessions-table-wrap"),
  sessionsTbody: document.getElementById("sessions-tbody"),
  modal: document.getElementById("session-modal"),
  modalFecha: document.getElementById("modal-fecha"),
  modalEditForm: document.getElementById("modal-edit-form"),
  btnModalRegenerate: document.getElementById("btn-modal-regenerate"),
  btnModalExportDay: document.getElementById("btn-modal-export-day"),
  btnModalClose: document.getElementById("btn-modal-close"),
  btnModalCancel: document.getElementById("btn-modal-cancel"),
  contextMenu: document.getElementById("custom-context-menu"),
  tooltip: document.getElementById("custom-tooltip"),
};

let bannerTimer = null;

function showBanner(msg, isError = false) {
  if (!els.banner) return;
  const ico = isError ? iconSvg("alert", "svg-sm") : iconSvg("sparkle", "svg-sm");
  els.banner.innerHTML = `<span class="banner-inner">${ico}<span>${msg}</span></span>`;
  els.banner.classList.toggle("error", isError);
  els.banner.hidden = false;
  if (bannerTimer) clearTimeout(bannerTimer);
  if (!isError) {
    bannerTimer = setTimeout(() => {
      els.banner.hidden = true;
    }, 6000);
  }
}

function hideBanner() {
  if (!els.banner) return;
  els.banner.hidden = true;
}

function setProgressBar(current, max) {
  const pct = max > 0 ? Math.min(100, Math.round((current / max) * 100)) : 0;
  if (els.genProgressFill) {
    els.genProgressFill.style.width = `${pct}%`;
  }
  if (els.progressBarTrack) {
    els.progressBarTrack.setAttribute("aria-valuenow", String(pct));
  }
}

function getAreaClass(areaName) {
  const a = (areaName || "").toUpperCase();
  if (a.includes("MATEM")) return "area-mat";
  if (a.includes("PERSONAL")) return "area-ps";
  if (a.includes("PSICO")) return "area-psico";
  if (a.includes("CIENCIA")) return "area-cyt";
  return "area-com";
}

function getAreaIconName(areaName) {
  const a = (areaName || "").toUpperCase();
  if (a.includes("MATEM")) return "mat";
  if (a.includes("PERSONAL")) return "ps";
  if (a.includes("PSICO")) return "psico";
  if (a.includes("CIENCIA")) return "cyt";
  return "com";
}

function getDatosForm() {
  return {
    numero_eda: document.getElementById("numero-eda").value.trim() || "10",
    nombre_proyecto: document.getElementById("nombre-proyecto").value.trim(),
    duracion: document.getElementById("duracion").value.trim(),
    edad_seccion: document.getElementById("edad-seccion").value.trim() || "4 AÑOS",
    docente: document.getElementById("docente").value.trim(),
    directora: document.getElementById("directora").value.trim(),
  };
}

function setDatosForm(datos, situacion) {
  document.getElementById("numero-eda").value = datos.numero_eda || "1";
  document.getElementById("nombre-proyecto").value = datos.nombre_proyecto || "";
  document.getElementById("duracion").value = datos.duracion || "";
  document.getElementById("edad-seccion").value = datos.edad_seccion || "4 AÑOS";
  document.getElementById("docente").value = datos.docente || "";
  document.getElementById("directora").value = datos.directora || "";
  document.getElementById("situacion-significativa").value = situacion || "";
}

function getEstudiantesList() {
  const el = document.getElementById("estudiantes-list");
  const raw = (el && el.value) || "";
  return raw
    .split(/\r?\n/)
    .map((s) => s.trim())
    .filter(Boolean);
}

const DAY_NAMES_ES = ["LUNES", "MARTES", "MIÉRCOLES", "JUEVES", "VIERNES"];

const MONTH_NAMES_ES = [
  "ENERO",
  "FEBRERO",
  "MARZO",
  "ABRIL",
  "MAYO",
  "JUNIO",
  "JULIO",
  "AGOSTO",
  "SETIEMBRE",
  "OCTUBRE",
  "NOVIEMBRE",
  "DICIEMBRE",
];

function getCurrentOrNextMonday(baseDate = new Date()) {
  const d = new Date(baseDate.getFullYear(), baseDate.getMonth(), baseDate.getDate());
  const dow = d.getDay(); // 0 = Sunday, 1 = Monday ... 6 = Saturday
  if (dow === 0) {
    // Domingo -> empieza el Lunes siguiente (mañana)
    d.setDate(d.getDate() + 1);
  } else if (dow === 6) {
    // Sábado -> empieza el Lunes siguiente (+2 días)
    d.setDate(d.getDate() + 2);
  } else {
    // Lunes a Viernes -> Lunes de la semana actual
    d.setDate(d.getDate() - (dow - 1));
  }
  return d;
}

function addDays(dateObj, days) {
  const d = new Date(dateObj.getFullYear(), dateObj.getMonth(), dateObj.getDate());
  d.setDate(d.getDate() + days);
  return d;
}

function formatShortDayDate(dateObj, dayIdx) {
  return `${DAY_NAMES_ES[dayIdx % 5]} ${dateObj.getDate()}`;
}

function formatFullDayDate(dateObj, dayIdx) {
  return `${DAY_NAMES_ES[dayIdx % 5]} ${dateObj.getDate()} DE ${MONTH_NAMES_ES[dateObj.getMonth()]}`;
}

function updateDuracionFromProyeccion() {
  if (!state.proyeccion || state.proyeccion.length === 0) return;
  const first = state.proyeccion[0]._dateObj;
  const last = state.proyeccion[state.proyeccion.length - 1]._dateObj;
  if (!first || !last) return;

  const totalWeeks = Math.max(1, Math.ceil(state.proyeccion.length / 5));
  const semLabel = totalWeeks === 1 ? "1 Semana" : `${totalWeeks} Semanas`;
  const durEl = document.getElementById("duracion");
  if (durEl) {
    durEl.value = `DEL ${first.getDate()} DE ${MONTH_NAMES_ES[first.getMonth()]} AL ${last.getDate()} DE ${MONTH_NAMES_ES[last.getMonth()]} (${semLabel})`;
  }
}

function applyRealChronologyFromMonday(mondayDate) {
  let curDate = new Date(mondayDate.getFullYear(), mondayDate.getMonth(), mondayDate.getDate());
  for (let i = 0; i < state.proyeccion.length; i++) {
    const dIdx = i % 5;
    if (i > 0) {
      curDate = addDays(curDate, dIdx === 0 ? 3 : 1);
    }
    const it = state.proyeccion[i];
    it.dia_idx = dIdx;
    it.semana = Math.floor(i / 5) + 1;
    it._dateObj = new Date(curDate.getFullYear(), curDate.getMonth(), curDate.getDate());
    it.fecha = formatShortDayDate(it._dateObj, dIdx);
    it.fecha_completa = formatFullDayDate(it._dateObj, dIdx);

    const ses = state.sesionesById.get(it.id);
    if (ses) {
      ses.fecha = it.fecha;
      ses.fecha_completa = it.fecha_completa;
    }
  }
  updateDuracionFromProyeccion();
}

function extractDayNumber(fechaStr) {
  const m = String(fechaStr || "").match(/\b(\d{1,2})\b/);
  return m ? parseInt(m[1], 10) : null;
}

function propagateChronologyFrom(startIndex) {
  if (startIndex < 0 || startIndex >= state.proyeccion.length) return;
  const startItem = state.proyeccion[startIndex];
  const startDayIdx = startIndex % 5;
  const num = extractDayNumber(startItem.fecha);
  if (num === null || num < 1 || num > 31) return;

  const refDate = startItem._dateObj || getCurrentOrNextMonday();
  let baseDate = new Date(refDate.getFullYear(), refDate.getMonth(), num);

  startItem._dateObj = baseDate;
  startItem.fecha = formatShortDayDate(baseDate, startDayIdx);
  startItem.fecha_completa = formatFullDayDate(baseDate, startDayIdx);
  const startSesion = state.sesionesById.get(startItem.id);
  if (startSesion) {
    startSesion.fecha = startItem.fecha;
    startSesion.fecha_completa = startItem.fecha_completa;
  }

  let curDate = baseDate;
  for (let i = startIndex + 1; i < state.proyeccion.length; i++) {
    const dIdx = i % 5;
    curDate = addDays(curDate, dIdx === 0 ? 3 : 1);
    const it = state.proyeccion[i];
    it.dia_idx = dIdx;
    it.semana = Math.floor(i / 5) + 1;
    it._dateObj = new Date(curDate.getFullYear(), curDate.getMonth(), curDate.getDate());
    it.fecha = formatShortDayDate(it._dateObj, dIdx);
    it.fecha_completa = formatFullDayDate(it._dateObj, dIdx);
    const ses = state.sesionesById.get(it.id);
    if (ses) {
      ses.fecha = it.fecha;
      ses.fecha_completa = it.fecha_completa;
    }
  }
  updateDuracionFromProyeccion();
}

function createEmptyWeek(weekNumber, mondayDateObj = null) {
  let mon = mondayDateObj;
  if (!mon) {
    if (state.proyeccion.length > 0 && state.proyeccion[state.proyeccion.length - 1]._dateObj) {
      mon = addDays(state.proyeccion[state.proyeccion.length - 1]._dateObj, 3);
    } else {
      mon = addDays(getCurrentOrNextMonday(), (weekNumber - 1) * 7);
    }
  }

  let cur = new Date(mon.getFullYear(), mon.getMonth(), mon.getDate());
  return DAY_NAMES_ES.map((_, idx) => {
    if (idx > 0) {
      cur = addDays(cur, 1);
    }
    const dCopy = new Date(cur.getFullYear(), cur.getMonth(), cur.getDate());
    return {
      id: `s${weekNumber}_d${idx + 1}_${Date.now()}_${idx}`,
      semana: weekNumber,
      dia_idx: idx,
      _dateObj: dCopy,
      fecha: formatShortDayDate(dCopy, idx),
      fecha_completa: formatFullDayDate(dCopy, idx),
      titulo: "",
      taller: "",
      competencia_id: "",
    };
  });
}

/* =========================================================================
   MENÚ DESPLEGABLE PERSONALIZADO (Con íconos SVG propios)
   ========================================================================= */
function closeAllCustomDropdowns(exceptWrap = null) {
  document.querySelectorAll(".custom-select-wrap.is-open").forEach((w) => {
    if (w !== exceptWrap) {
      w.classList.remove("is-open");
      const card = w.closest(".day-card");
      if (card) card.classList.remove("has-open-menu");
      const week = w.closest(".week-block");
      if (week) week.classList.remove("has-open-menu");
      const btn = w.querySelector(".custom-select-trigger");
      if (btn) btn.setAttribute("aria-expanded", "false");
    }
  });
}

function buildCustomCompetenciaDropdown(item) {
  const wrap = document.createElement("div");
  wrap.className = "custom-select-wrap";

  const trigger = document.createElement("button");
  trigger.type = "button";
  trigger.className = "custom-select-trigger";
  trigger.id = `comp-${item.id}`;
  trigger.setAttribute("aria-haspopup", "listbox");
  trigger.setAttribute("aria-expanded", "false");

  const labelSpan = document.createElement("span");
  labelSpan.className = "custom-select-label";

  const arrowSpan = document.createElement("span");
  arrowSpan.className = "custom-select-arrow";
  arrowSpan.setAttribute("aria-hidden", "true");
  arrowSpan.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>`;

  function updateTriggerText() {
    if (!item.competencia_id) {
      labelSpan.innerHTML = `${iconSvg("sparkle", "svg-xs")}<span>Automática según título</span>`;
      trigger.dataset.hasCustom = "false";
    } else {
      const found = state.competencias.find((c) => c.id === item.competencia_id);
      if (found) {
        labelSpan.innerHTML = `${iconSvg(getAreaIconName(found.area), "svg-xs")}<span>${found.area}: ${found.competencia}</span>`;
        trigger.dataset.hasCustom = "true";
      } else {
        labelSpan.innerHTML = `${iconSvg("sparkle", "svg-xs")}<span>Automática según título</span>`;
        trigger.dataset.hasCustom = "false";
      }
    }
  }
  updateTriggerText();

  trigger.append(labelSpan, arrowSpan);

  const menu = document.createElement("div");
  menu.className = "custom-select-menu";
  menu.setAttribute("role", "listbox");

  const optionsData = [
    {
      id: "",
      iconName: "sparkle",
      area: "AUTOMÁTICA",
      competencia: "Elegir automáticamente según el título",
      areaClass: "area-auto",
    },
    ...state.competencias.map((c) => ({
      id: c.id,
      iconName: getAreaIconName(c.area),
      area: c.area,
      competencia: c.competencia,
      areaClass: getAreaClass(c.area),
    })),
  ];

  function renderMenuOptions() {
    menu.innerHTML = "";
    for (const opt of optionsData) {
      const isSelected = (item.competencia_id || "") === opt.id;
      const optBtn = document.createElement("button");
      optBtn.type = "button";
      optBtn.className = `custom-select-option ${isSelected ? "is-selected" : ""}`;
      optBtn.setAttribute("role", "option");
      optBtn.setAttribute("aria-selected", isSelected ? "true" : "false");

      const topRow = document.createElement("div");
      topRow.className = "custom-opt-top";

      const badge = document.createElement("span");
      badge.className = `custom-opt-area ${opt.areaClass}`;
      badge.innerHTML = `${iconSvg(opt.iconName, "svg-xxs")}<span>${opt.area}</span>`;
      topRow.appendChild(badge);

      if (isSelected) {
        const check = document.createElement("span");
        check.className = "custom-opt-check";
        check.innerHTML = iconSvg("check", "svg-xxs");
        topRow.appendChild(check);
      }

      const desc = document.createElement("div");
      desc.className = "custom-opt-desc";
      desc.textContent = opt.competencia;

      optBtn.append(topRow, desc);
      optBtn.addEventListener("click", (e) => {
        e.stopPropagation();
        item.competencia_id = opt.id;
        updateTriggerText();
        closeAllCustomDropdowns();
      });
      menu.appendChild(optBtn);
    }
  }

  trigger.addEventListener("click", (e) => {
    e.stopPropagation();
    const willOpen = !wrap.classList.contains("is-open");
    closeAllCustomDropdowns(wrap);
    const parentCard = wrap.closest(".day-card");
    const parentWeek = wrap.closest(".week-block");
    if (willOpen) {
      renderMenuOptions();
      wrap.classList.add("is-open");
      if (parentCard) parentCard.classList.add("has-open-menu");
      if (parentWeek) parentWeek.classList.add("has-open-menu");
      trigger.setAttribute("aria-expanded", "true");
    } else {
      wrap.classList.remove("is-open");
      if (parentCard) parentCard.classList.remove("has-open-menu");
      if (parentWeek) parentWeek.classList.remove("has-open-menu");
      trigger.setAttribute("aria-expanded", "false");
    }
  });

  wrap.append(trigger, menu);
  return wrap;
}

function renderWeeks() {
  els.weeksContainer.innerHTML = "";
  const totalWeeks = Math.max(1, Math.ceil(state.proyeccion.length / 5));
  els.btnRemoveWeek.disabled = totalWeeks <= 1 || state.isBatchRunning;
  els.btnAddWeek.disabled = state.isBatchRunning;

  for (let w = 0; w < totalWeeks; w++) {
    const slice = state.proyeccion.slice(w * 5, w * 5 + 5);
    const weekBlock = document.createElement("div");
    weekBlock.className = "week-block";

    const weekTitle = document.createElement("h3");
    weekTitle.className = "week-title";

    const weekTitleLeft = document.createElement("span");
    weekTitleLeft.className = "week-title-left";
    weekTitleLeft.innerHTML = `${iconSvg("calendar", "svg-sm")}<span>Semana ${w + 1}</span>`;

    const doneInWeek = slice.filter((it) => state.sesionesById.has(it.id)).length;
    const weekTitleRight = document.createElement("span");
    weekTitleRight.className = "week-counter-pill";
    weekTitleRight.textContent = `${doneInWeek} / ${slice.length} listas`;

    weekTitle.append(weekTitleLeft, weekTitleRight);
    weekBlock.appendChild(weekTitle);

    const grid = document.createElement("div");
    grid.className = "week-grid";

    slice.forEach((item, idx) => {
      grid.appendChild(buildDayCard(item, idx));
    });

    weekBlock.appendChild(grid);
    els.weeksContainer.appendChild(weekBlock);
  }
}

function updateCardBadgeLive(itemId, text) {
  const badge = els.weeksContainer.querySelector(
    `.day-card[data-item-id="${CSS.escape(itemId)}"] .day-badge`
  );
  if (badge) {
    badge.innerHTML = `${iconSvg("spinner", "svg-xxs")}<span>${text}</span>`;
  }
}

function buildDayCard(item, idxInWeek = 0) {
  const st = state.statusById.get(item.id) || "pending";
  const hasSession = state.sesionesById.has(item.id);
  const currentVariant = state.variantById.get(item.id) || 0;
  const meta = DAY_META[idxInWeek % DAY_META.length];

  const card = document.createElement("article");
  card.className = `day-card ${meta.theme}`;
  card.dataset.itemId = item.id;
  if (st === "done" || hasSession) card.classList.add("is-done");
  if (st === "loading") card.classList.add("is-loading");
  if (state.lastUpdatedId === item.id) card.classList.add("just-updated");

  const head = document.createElement("div");
  head.className = "day-card-head";

  const dayIcon = document.createElement("span");
  dayIcon.className = "day-head-icon";
  dayIcon.style.color = meta.color;
  dayIcon.innerHTML = iconSvg(meta.iconName, "svg-sm");

  const dateInput = document.createElement("input");
  dateInput.type = "text";
  dateInput.className = "day-date-input";
  dateInput.value = item.fecha || "";
  dateInput.placeholder = "Ej. LUNES 12";
  dateInput.ariaLabel = "Fecha de la sesión";
  dateInput.autocomplete = "off";
  dateInput.addEventListener("input", () => {
    item.fecha = dateInput.value;
    const existing = state.sesionesById.get(item.id);
    if (existing) existing.fecha = dateInput.value;
  });
  dateInput.addEventListener("change", () => {
    const globalIdx = state.proyeccion.findIndex((p) => p.id === item.id);
    if (globalIdx !== -1 && extractDayNumber(dateInput.value) !== null) {
      propagateChronologyFrom(globalIdx);
      renderWeeks();
      renderSessionsTable();
      showBanner(`Calendario actualizado cronológicamente a partir de "${item.fecha}".`);
    }
  });

  head.append(dayIcon, dateInput);

  const body = document.createElement("div");
  body.className = "day-card-body";

  const lblTitulo = document.createElement("label");
  lblTitulo.htmlFor = `titulo-${item.id}`;
  lblTitulo.innerHTML = `<span class="lbl-icon">${iconSvg("star", "svg-xxs")}</span><span>Título de la sesión</span>`;

  const tituloInput = document.createElement("textarea");
  tituloInput.id = `titulo-${item.id}`;
  tituloInput.className = "day-titulo-input";
  tituloInput.rows = 2;
  tituloInput.value = item.titulo || "";
  tituloInput.placeholder = "Escribe el título...";
  tituloInput.addEventListener("input", () => {
    item.titulo = tituloInput.value;
  });

  const lblTaller = document.createElement("label");
  lblTaller.htmlFor = `taller-${item.id}`;
  lblTaller.innerHTML = `<span class="lbl-icon">${iconSvg("palette", "svg-xxs")}</span><span>Taller (opcional)</span>`;

  const tallerInput = document.createElement("input");
  tallerInput.type = "text";
  tallerInput.id = `taller-${item.id}`;
  tallerInput.className = "day-taller-input";
  tallerInput.value = item.taller || "";
  tallerInput.placeholder = "Ej. Mini chef / Vocal A...";
  tallerInput.autocomplete = "off";
  tallerInput.addEventListener("input", () => {
    item.taller = tallerInput.value;
  });

  const lblComp = document.createElement("label");
  lblComp.htmlFor = `comp-${item.id}`;
  lblComp.innerHTML = `<span class="lbl-icon">${iconSvg("puzzle", "svg-xxs")}</span><span>Competencia MINEDU</span>`;

  const customCompDropdown = buildCustomCompetenciaDropdown(item);

  body.append(lblTitulo, tituloInput, lblTaller, tallerInput, lblComp, customCompDropdown);

  const foot = document.createElement("div");
  foot.className = "day-card-foot";

  const badge = document.createElement("span");
  badge.className = `day-badge ${st === "done" || hasSession ? "done" : st}`;
  if (st === "loading") {
    badge.innerHTML = `${iconSvg("spinner", "svg-xxs")}<span>Generando...</span>`;
  } else if (st === "error") {
    badge.innerHTML = `${iconSvg("alert", "svg-xxs")}<span>Error</span>`;
  } else if (hasSession) {
    badge.innerHTML = `${iconSvg("check", "svg-xxs")}<span>Propuesta #${(currentVariant % 4) + 1}</span>`;
  } else {
    badge.textContent = "Sin generar";
  }

  const btnGroup = document.createElement("div");
  btnGroup.className = "day-foot-btns";

  if (hasSession) {
    const btnEdit = document.createElement("button");
    btnEdit.type = "button";
    btnEdit.className = "btn btn-sky btn-xs";
    btnEdit.innerHTML = `${iconSvg("edit", "svg-xs")}<span>Editar</span>`;
    btnEdit.dataset.tooltip = "Ver y editar todos los recuadros de esta sesión";
    btnEdit.disabled = st === "loading" || state.isBatchRunning;
    btnEdit.addEventListener("click", () => openSessionModal(item.id));

    const btnRegenCard = document.createElement("button");
    btnRegenCard.type = "button";
    btnRegenCard.className = "btn btn-purple btn-xs";
    btnRegenCard.innerHTML =
      st === "loading"
        ? `${iconSvg("spinner", "svg-xs")}<span>...</span>`
        : `${iconSvg("refresh", "svg-xs")}<span>Regenerar</span>`;
    btnRegenCard.dataset.tooltip = "Cambiar por una nueva propuesta pedagógica";
    btnRegenCard.disabled = st === "loading" || state.isBatchRunning;
    btnRegenCard.addEventListener("click", () => {
      regenerateWithPreview(item);
    });

    const btnExportDayCard = document.createElement("button");
    btnExportDayCard.type = "button";
    btnExportDayCard.className = "btn btn-success btn-xs btn-span-full";
    btnExportDayCard.innerHTML = `${iconSvg("word", "svg-xs")}<span>Exportar Word (.docx)</span>`;
    btnExportDayCard.dataset.tooltip = "Exportar el documento Word (.docx) de este día";
    btnExportDayCard.disabled = st === "loading" || state.isBatchRunning;
    btnExportDayCard.addEventListener("click", () => {
      handleExportSingleDayDocx(item, btnExportDayCard);
    });

    btnGroup.append(btnEdit, btnRegenCard, btnExportDayCard);
  } else {
    const btnAction = document.createElement("button");
    btnAction.type = "button";
    btnAction.className = "btn btn-primary btn-xs";
    btnAction.innerHTML =
      st === "loading"
        ? `${iconSvg("spinner", "svg-xs")}<span>...</span>`
        : `${iconSvg("sparkle", "svg-xs")}<span>Generar</span>`;
    btnAction.dataset.tooltip = "Generar la sesión completa de este día";
    btnAction.disabled = st === "loading" || state.isBatchRunning;
    btnAction.addEventListener("click", () => {
      generateSingleItem(item, null, false);
    });

    const btnExportDayCard = document.createElement("button");
    btnExportDayCard.type = "button";
    btnExportDayCard.className = "btn btn-success btn-xs";
    btnExportDayCard.innerHTML = `${iconSvg("word", "svg-xs")}<span>Word</span>`;
    btnExportDayCard.dataset.tooltip = "Generar y descargar el Word (.docx) de este día";
    btnExportDayCard.disabled = st === "loading" || state.isBatchRunning;
    btnExportDayCard.addEventListener("click", () => {
      handleExportSingleDayDocx(item, btnExportDayCard);
    });

    btnGroup.append(btnAction, btnExportDayCard);
  }

  foot.append(badge, btnGroup);
  card.append(head, body, foot);
  return card;
}

function updateActionButtonsState(generatedLen) {
  const hasAny = generatedLen > 0;
  if (els.btnExportDocx) els.btnExportDocx.disabled = !hasAny || state.isBatchRunning;
  if (els.btnExportDocxBottom) els.btnExportDocxBottom.disabled = !hasAny || state.isBatchRunning;
  if (els.btnRegenerateAllTop) els.btnRegenerateAllTop.disabled = !hasAny || state.isBatchRunning;
  if (els.btnRegenerateAllBottom) els.btnRegenerateAllBottom.disabled = !hasAny || state.isBatchRunning;
}

function renderSessionsTable() {
  const ordered = state.proyeccion
    .filter((item) => state.sesionesById.has(item.id))
    .map((item) => ({ item, sesion: state.sesionesById.get(item.id) }));

  els.generatedCount.textContent = String(ordered.length);
  updateActionButtonsState(ordered.length);

  if (ordered.length === 0) {
    els.emptySessions.hidden = false;
    els.sessionsTableWrap.hidden = true;
    els.sessionsTbody.innerHTML = "";
    return;
  }

  els.emptySessions.hidden = true;
  els.sessionsTableWrap.hidden = false;
  els.sessionsTbody.innerHTML = "";

  for (const { item, sesion } of ordered) {
    const st = state.statusById.get(item.id) || "done";
    const vNum = ((state.variantById.get(item.id) || 0) % 4) + 1;

    const tr = document.createElement("tr");
    tr.dataset.itemId = item.id;
    if (state.lastUpdatedId === item.id) {
      tr.className = "row-just-updated";
    }

    const thFecha = document.createElement("th");
    thFecha.scope = "row";
    const dateBadge = document.createElement("span");
    dateBadge.className = "table-date-pill";
    dateBadge.textContent = sesion.fecha || item.fecha || "-";
    thFecha.appendChild(dateBadge);

    const tdTitulo = document.createElement("td");
    const strong = document.createElement("strong");
    strong.className = "table-session-title";
    strong.textContent = sesion.titulo;
    tdTitulo.appendChild(strong);
    if (sesion.taller) {
      const pTaller = document.createElement("div");
      pTaller.className = "table-taller-pill";
      pTaller.innerHTML = `${iconSvg("palette", "svg-xxs")}<span>Taller: ${sesion.taller}</span>`;
      tdTitulo.appendChild(pTaller);
    }
    const variantPill = document.createElement("span");
    variantPill.className = "variant-pill";
    variantPill.innerHTML = `${iconSvg("sparkle", "svg-xxs")}<span>Propuesta #${vNum}</span>`;
    tdTitulo.appendChild(variantPill);

    const tdArea = document.createElement("td");
    const tag = document.createElement("span");
    tag.className = `area-tag ${getAreaClass(sesion.area)}`;
    tag.innerHTML = `${iconSvg(getAreaIconName(sesion.area), "svg-xxs")}<span>${sesion.area}</span>`;
    const compDiv = document.createElement("div");
    compDiv.className = "table-comp-text";
    compDiv.textContent = sesion.competencia;
    tdArea.append(tag, compDiv);

    const tdProp = document.createElement("td");
    tdProp.className = "table-proposito-text";
    tdProp.textContent = sesion.proposito;

    const tdAcc = document.createElement("td");
    const wrap = document.createElement("div");
    wrap.className = "row-actions";

    const btnEdit = document.createElement("button");
    btnEdit.type = "button";
    btnEdit.className = "btn btn-sky btn-sm";
    btnEdit.innerHTML = `${iconSvg("edit", "svg-xs")}<span>Editar</span>`;
    btnEdit.dataset.tooltip = "Editar cualquier recuadro de esta sesión";
    btnEdit.disabled = st === "loading" || state.isBatchRunning;
    btnEdit.addEventListener("click", () => openSessionModal(item.id));

    const btnRegen = document.createElement("button");
    btnRegen.type = "button";
    btnRegen.className = "btn btn-purple btn-sm";
    btnRegen.innerHTML =
      st === "loading"
        ? `${iconSvg("spinner", "svg-xs")}<span>Regenerando...</span>`
        : `${iconSvg("refresh", "svg-xs")}<span>Regenerar</span>`;
    btnRegen.dataset.tooltip = "Generar una nueva propuesta didáctica para este día";
    btnRegen.disabled = st === "loading" || state.isBatchRunning;
    btnRegen.addEventListener("click", () => regenerateWithPreview(item));

    const btnExportDay = document.createElement("button");
    btnExportDay.type = "button";
    btnExportDay.className = "btn btn-success btn-sm";
    btnExportDay.innerHTML = `${iconSvg("word", "svg-xs")}<span>Exportar Word</span>`;
    btnExportDay.dataset.tooltip = "Descargar el documento Word (.docx) de este día";
    btnExportDay.disabled = st === "loading" || state.isBatchRunning;
    btnExportDay.addEventListener("click", () => handleExportSingleDayDocx(item, btnExportDay));

    wrap.append(btnEdit, btnRegen, btnExportDay);
    tdAcc.appendChild(wrap);

    tr.append(thFecha, tdTitulo, tdArea, tdProp, tdAcc);
    els.sessionsTbody.appendChild(tr);
  }
}

async function generateSingleItem(item, onProgressPct = null, isRegenerate = false, silent = false) {
  if (!item.titulo || !item.titulo.trim()) {
    showBanner("Escribe primero el título de la sesión antes de generar.", true);
    const inputEl = document.getElementById(`titulo-${item.id}`);
    if (inputEl) inputEl.focus();
    return false;
  }

  if (!silent) hideBanner();

  const prevVariant = state.variantById.get(item.id) ?? 0;
  const nextVariant = isRegenerate ? prevVariant + 1 : prevVariant;
  state.variantById.set(item.id, nextVariant);

  state.statusById.set(item.id, "loading");
  renderWeeks();
  renderSessionsTable();

  const datos = getDatosForm();
  const situacion = document.getElementById("situacion-significativa").value.trim();
  const selectedModel = (els.modelSelect && els.modelSelect.value) || "instant:minedu";
  const payload = {
    titulo: item.titulo.trim(),
    fecha: (item.fecha_completa || item.fecha || "").trim(),
    taller: (item.taller || "").trim(),
    edad: datos.edad_seccion || "4 años",
    nombre_proyecto: datos.nombre_proyecto || "",
    situacion_significativa: situacion,
    competencia_id: item.competencia_id || null,
    model: selectedModel,
    variant: nextVariant,
  };

  try {
    if (isRegenerate && !silent && selectedModel.startsWith("instant:")) {
      await new Promise((r) => setTimeout(r, 240));
    }

    const resp = await fetch("/api/generate/session", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const data = await resp.json();
    if (!resp.ok || !data.sesion) {
      throw new Error(data.detail || "Error al generar la sesión.");
    }

    if (onProgressPct) onProgressPct(100, 0);
    state.sesionesById.set(item.id, data.sesion);
    state.statusById.set(item.id, "done");
    state.lastUpdatedId = item.id;
    renderWeeks();
    renderSessionsTable();

    if (!silent) {
      const propNum = (nextVariant % 4) + 1;
      showBanner(
        isRegenerate
          ? `¡Sesión "${item.titulo}" regenerada con éxito (Propuesta #${propNum})!`
          : `¡Sesión "${item.titulo}" generada y lista!`
      );
    }
    return true;
  } catch (err) {
    state.statusById.set(item.id, "error");
    renderWeeks();
    renderSessionsTable();
    showBanner(`Error en "${item.titulo}": ${err.message}`, true);
    return false;
  }
}

async function generateAllWithTitles(isRegenerateAll = false) {
  const queue = isRegenerateAll
    ? state.proyeccion.filter((item) => state.sesionesById.has(item.id) && item.titulo && item.titulo.trim())
    : state.proyeccion.filter((item) => item.titulo && item.titulo.trim());

  if (queue.length === 0) {
    showBanner("Escribe al menos un título en el Paso 2 para generar.", true);
    return;
  }

  hideBanner();
  state.isBatchRunning = true;
  state.stopRequested = false;
  els.btnGenerateAll.disabled = true;
  updateActionButtonsState(state.sesionesById.size);
  if (els.btnStopGeneration) els.btnStopGeneration.hidden = false;
  els.progressArea.hidden = false;
  const maxUnits = queue.length * 100;
  setProgressBar(0, maxUnits);

  let completed = 0;
  for (const item of queue) {
    if (state.stopRequested) break;
    els.progressLabel.textContent = isRegenerateAll
      ? `Regenerando: "${item.titulo}"...`
      : `Generando: "${item.titulo}"...`;
    els.progressCount.textContent = `${completed} / ${queue.length}`;

    await generateSingleItem(
      item,
      (pct, elapsed) => {
        setProgressBar(completed * 100 + pct, maxUnits);
        els.progressLabel.textContent = `${isRegenerateAll ? "Regenerando" : "Generando"}: "${item.titulo}" — ${pct}% (${elapsed}s)`;
      },
      isRegenerateAll,
      true
    );

    completed += 1;
    setProgressBar(completed * 100, maxUnits);
    els.progressCount.textContent = `${completed} / ${queue.length}`;
  }

  state.isBatchRunning = false;
  els.btnGenerateAll.disabled = false;
  if (els.btnStopGeneration) els.btnStopGeneration.hidden = true;
  const doneMsg = state.stopRequested
    ? `Generación detenida (${completed} de ${queue.length} listas).`
    : isRegenerateAll
    ? `¡Completado! Se regeneraron ${completed} sesiones con nuevas propuestas pedagógicas.`
    : `¡Completado! ${completed} sesiones listas para revisar o descargar en Word.`;
  els.progressLabel.textContent = doneMsg;
  renderWeeks();
  renderSessionsTable();
  showBanner(doneMsg);
}

function extractTallerBlockFromSecuencia(secText) {
  const lines = (secText || "").split(/\r?\n/);
  const startIdx = lines.findIndex((l) => l.trim().toUpperCase().startsWith("TALLER:"));
  if (startIdx === -1) return "";
  let endIdx = lines.findIndex((l, idx) => idx > startIdx && l.trim().toUpperCase().startsWith("ACTIVIDADES DE SALIDA"));
  if (endIdx === -1) endIdx = lines.length;
  return lines.slice(startIdx, endIdx).join("\n").trim();
}

function mergeTallerIntoSecuencia(secText, tallerBlock) {
  const cleanBlock = (tallerBlock || "").trim();
  const lines = (secText || "").split(/\r?\n/);
  const startIdx = lines.findIndex((l) => l.trim().toUpperCase().startsWith("TALLER:"));
  const salidaIdx = lines.findIndex((l) => l.trim().toUpperCase().startsWith("ACTIVIDADES DE SALIDA"));

  if (startIdx !== -1) {
    const endIdx = salidaIdx !== -1 && salidaIdx > startIdx ? salidaIdx : lines.length;
    const before = lines.slice(0, startIdx);
    const after = lines.slice(endIdx);
    while (before.length > 0 && !before[before.length - 1].trim()) before.pop();
    const out = [...before];
    if (cleanBlock) {
      out.push("", cleanBlock, "");
    } else {
      out.push("");
    }
    return [...out, ...after].join("\n").trim();
  }

  if (!cleanBlock) return (secText || "").trim();

  if (salidaIdx !== -1) {
    const before = lines.slice(0, salidaIdx);
    const after = lines.slice(salidaIdx);
    while (before.length > 0 && !before[before.length - 1].trim()) before.pop();
    return [...before, "", cleanBlock, "", ...after].join("\n").trim();
  }

  return `${(secText || "").trim()}\n\n${cleanBlock}\n\nACTIVIDADES DE SALIDA`.trim();
}

function populateModalFields(sesion) {
  const id = document.getElementById("edit-session-id").value;
  const vNum = ((state.variantById.get(id) || 0) % 4) + 1;
  els.modalFecha.textContent = `${sesion.fecha || "SESIÓN"} · Propuesta #${vNum}`;
  document.getElementById("edit-fecha").value = sesion.fecha || "";
  document.getElementById("edit-titulo").value = sesion.titulo || "";
  document.getElementById("edit-area").value = sesion.area || "";
  document.getElementById("edit-competencia").value = sesion.competencia || "";
  document.getElementById("edit-proposito").value = sesion.proposito || "";
  document.getElementById("edit-estandar").value = sesion.estandar || "";
  document.getElementById("edit-capacidades").value = sesion.capacidades || "";
  document.getElementById("edit-desempeno").value = sesion.desempeno || "";
  document.getElementById("edit-criterio").value = sesion.criterio_evaluacion || "";
  document.getElementById("edit-evidencias").value = sesion.evidencias || "";
  document.getElementById("edit-secuencia").value = sesion.secuencia_didactica || "";
  const tallerTituloEl = document.getElementById("edit-taller-titulo");
  const tallerDetalleEl = document.getElementById("edit-taller-detalle");
  if (tallerTituloEl) tallerTituloEl.value = sesion.taller || "";
  if (tallerDetalleEl) {
    tallerDetalleEl.value =
      sesion.taller_detalle || extractTallerBlockFromSecuencia(sesion.secuencia_didactica || "");
  }
  document.getElementById("edit-recursos").value = sesion.recursos || "";
}

function openSessionModal(itemId) {
  const sesion = state.sesionesById.get(itemId);
  if (!sesion) return;

  document.getElementById("edit-session-id").value = itemId;
  populateModalFields(sesion);
  els.modal.showModal();
}

async function handleRegenerateInsideModal() {
  const itemId = document.getElementById("edit-session-id").value;
  const item = state.proyeccion.find((p) => p.id === itemId);
  if (!item) return;

  item.fecha = document.getElementById("edit-fecha").value.trim() || item.fecha;
  item.titulo = document.getElementById("edit-titulo").value.trim() || item.titulo;
  const modalTallerVal = document.getElementById("edit-taller-titulo")?.value.trim();
  if (modalTallerVal !== undefined) {
    item.taller = modalTallerVal;
  }

  els.btnModalRegenerate.disabled = true;
  els.btnModalRegenerate.innerHTML = `${iconSvg("spinner")}<span>Regenerando...</span>`;
  try {
    const ok = await generateSingleItem(item, null, true, false);
    if (ok) {
      const updated = state.sesionesById.get(itemId);
      if (updated) {
        populateModalFields(updated);
        const modalBody = els.modal.querySelector(".modal-body");
        if (modalBody) {
          modalBody.classList.remove("flash-highlight");
          void modalBody.offsetWidth;
          modalBody.classList.add("flash-highlight");
        }
      }
    }
  } finally {
    els.btnModalRegenerate.disabled = false;
    els.btnModalRegenerate.innerHTML = `${iconSvg("refresh")}<span>Regenerar propuesta</span>`;
  }
}

async function loadDefaultTemplate() {
  hideBanner();
  try {
    const resp = await fetch("/api/template/default");
    const data = await resp.json();
    if (!resp.ok) throw new Error(data.detail || "No se pudo cargar el Word por defecto.");
    applyImportedTemplate(data);
  } catch (err) {
    showBanner(err.message, true);
  }
}

function applyImportedTemplate(data) {
  setDatosForm(data.datos || {}, data.situacion_significativa || "");
  state.proyeccion = (data.proyeccion || []).map((item, i) => ({
    ...item,
    id: item.id || `imp_${i}_${Date.now()}`,
    dia_idx: i % 5,
    semana: Math.floor(i / 5) + 1,
    competencia_id: item.competencia_id || "",
  }));
  if (state.proyeccion.length === 0) {
    state.proyeccion = createEmptyWeek(1, getCurrentOrNextMonday());
  }
  // Aplicar siempre la cronología real actual (a partir del Lunes de la semana actual / entrante)
  applyRealChronologyFromMonday(getCurrentOrNextMonday());

  state.sesionesById.clear();
  state.statusById.clear();
  state.variantById.clear();
  state.lastUpdatedId = null;
  els.progressArea.hidden = true;
  renderWeeks();
  renderSessionsTable();
}

function handleNewBlank() {
  setDatosForm(
    {
      numero_eda: "1",
      nombre_proyecto: "",
      duracion: "",
      edad_seccion: "4 AÑOS",
      docente: "",
      directora: "",
    },
    ""
  );
  state.proyeccion = [];
  const startMon = getCurrentOrNextMonday();
  state.proyeccion.push(...createEmptyWeek(1, startMon));
  state.proyeccion.push(...createEmptyWeek(2));
  state.proyeccion.push(...createEmptyWeek(3));
  state.proyeccion.push(...createEmptyWeek(4));
  updateDuracionFromProyeccion();
  state.sesionesById.clear();
  state.statusById.clear();
  state.variantById.clear();
  state.lastUpdatedId = null;
  els.progressArea.hidden = true;
  renderWeeks();
  renderSessionsTable();
  showBanner("Campos limpiados con las fechas del calendario actual.");
}

async function handleUploadDocx(file) {
  if (!file) return;
  hideBanner();
  const fd = new FormData();
  fd.append("file", file);
  try {
    const resp = await fetch("/api/template/upload", { method: "POST", body: fd });
    let data = null;
    if (resp.ok) {
      data = await resp.json();
    } else if (window.parseEdaDocxInBrowser) {
      data = await window.parseEdaDocxInBrowser(file);
    } else {
      const errJson = await resp.json().catch(() => ({}));
      throw new Error(errJson.detail || "Error leyendo el archivo Word.");
    }
    applyImportedTemplate(data);
    showBanner(`Archivo "${data.filename}" importado con ${data.proyeccion.length} actividades.`);
  } catch (err) {
    if (window.parseEdaDocxInBrowser) {
      try {
        const data = await window.parseEdaDocxInBrowser(file);
        applyImportedTemplate(data);
        showBanner(`Archivo "${data.filename}" importado con ${data.proyeccion.length} actividades.`);
        return;
      } catch (e2) {
        showBanner(e2.message, true);
        return;
      }
    }
    showBanner(err.message, true);
  }
}

async function handleGenerateSituacion() {
  const datos = getDatosForm();
  const proyName = datos.nombre_proyecto || "TODOS JUNTOS APRENDEMOS Y CELEBRAMOS";
  if (!datos.nombre_proyecto) {
    document.getElementById("nombre-proyecto").value = proyName;
  }
  els.btnGenSituacion.disabled = true;
  els.btnGenSituacion.innerHTML = `${iconSvg("spinner")}<span>Redactando...</span>`;
  try {
    const currentVariant = state.situacionVariant;
    state.situacionVariant = currentVariant + 1;

    const [resp] = await Promise.all([
      fetch("/api/generate/situacion", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          nombre_proyecto: proyName,
          edad: datos.edad_seccion || "4 años",
          titulos: state.proyeccion.map((p) => p.titulo).filter(Boolean),
          model: (els.modelSelect && els.modelSelect.value) || "instant:minedu",
          variant: currentVariant,
        }),
      }),
      new Promise((r) => setTimeout(r, 220)),
    ]);
    const data = await resp.json();
    if (!resp.ok) throw new Error(data.detail || "Error al redactar la situación significativa.");

    const textarea = document.getElementById("situacion-significativa");
    textarea.value = data.situacion_significativa;
    textarea.classList.remove("flash-highlight");
    void textarea.offsetWidth;
    textarea.classList.add("flash-highlight");

    const vLabel = (currentVariant % 4) + 1;
    if (els.situacionVariantBadge) {
      els.situacionVariantBadge.textContent = `Propuesta narrativa #${vLabel} de 4 aplicada`;
    }
    showBanner(`¡Situación Significativa redactada correctamente (Propuesta #${vLabel})!`);
  } catch (err) {
    showBanner(err.message, true);
  } finally {
    els.btnGenSituacion.disabled = false;
    els.btnGenSituacion.innerHTML = `${iconSvg("refresh")}<span>Redactar / Regenerar con IA</span>`;
  }
}

async function handleExportSingleDayDocx(item, triggerBtn = null) {
  if (!item.titulo || !item.titulo.trim()) {
    showBanner("Escribe primero el título de la sesión de este día antes de exportar su Word.", true);
    const inputEl = document.getElementById(`titulo-${item.id}`);
    if (inputEl) inputEl.focus();
    return;
  }

  const origHTML = triggerBtn ? triggerBtn.innerHTML : "";
  if (triggerBtn) {
    triggerBtn.disabled = true;
    triggerBtn.innerHTML = `${iconSvg("spinner", "svg-xs")}<span>Exportando...</span>`;
  }

  try {
    if (!state.sesionesById.has(item.id)) {
      const ok = await generateSingleItem(item, null, false, true);
      if (!ok) return;
    }

    const sesion = state.sesionesById.get(item.id);
    if (!sesion) {
      throw new Error("No se pudo obtener la sesión generada para este día.");
    }
    // Asegurar que la sesión exportada lleve exactamente el día y título actuales de la tarjeta
    const sesionForWord = {
      ...sesion,
      fecha: (item.fecha_completa || item.fecha || sesion.fecha || "").trim(),
      titulo: (item.titulo || sesion.titulo || "").trim(),
      taller: (item.taller || sesion.taller || "").trim(),
    };

    const payload = {
      datos: getDatosForm(),
      situacion_significativa: document.getElementById("situacion-significativa").value.trim(),
      proyeccion: state.proyeccion,
      sesiones: [sesionForWord],
      estudiantes: getEstudiantesList(),
    };

    let blob = null;
    let filename = `EDA_${(sesionForWord.fecha || "DIA").replace(/\s+/g, "_")}.docx`;

    try {
      const resp = await fetch("/api/export/docx", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (resp.ok && (resp.headers.get("Content-Type") || "").includes("officedocument")) {
        blob = await resp.blob();
        const disp = resp.headers.get("Content-Disposition") || "";
        const m = disp.match(/filename="([^"]+)"/);
        if (m) filename = m[1];
      }
    } catch (_) {
      // Fallback en navegador (Cloudflare Pages)
    }

    if (!blob && window.buildEdaDocxInBrowser) {
      blob = await window.buildEdaDocxInBrowser(payload);
    }
    if (!blob) {
      throw new Error("No se pudo construir el documento Word de este día.");
    }

    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
    showBanner(`Word del día "${sesion.fecha || item.fecha} — ${sesion.titulo}" descargado ("${filename}").`);
  } catch (err) {
    showBanner(err.message, true);
  } finally {
    if (triggerBtn) {
      triggerBtn.disabled = false;
      triggerBtn.innerHTML = origHTML;
    }
  }
}

async function handleExportDocx() {
  const sesiones = state.proyeccion
    .filter((item) => state.sesionesById.has(item.id))
    .map((item) => {
      const s = { ...state.sesionesById.get(item.id) };
      s.fecha = (item.fecha_completa || item.fecha || s.fecha || "").trim();
      s.titulo = (item.titulo || s.titulo || "").trim();
      s.taller = (item.taller || s.taller || "").trim();
      return s;
    });

  if (sesiones.length === 0) {
    showBanner("Genera al menos una sesión antes de descargar el Word.", true);
    return;
  }

  if (els.btnExportDocx) els.btnExportDocx.disabled = true;
  if (els.btnExportDocxBottom) els.btnExportDocxBottom.disabled = true;
  if (els.btnExportDocx) els.btnExportDocx.innerHTML = `${iconSvg("spinner")}<span>Armando Word...</span>`;
  if (els.btnExportDocxBottom) els.btnExportDocxBottom.innerHTML = `${iconSvg("spinner")}<span>Armando Word...</span>`;

  try {
    const payload = {
      datos: getDatosForm(),
      situacion_significativa: document.getElementById("situacion-significativa").value.trim(),
      proyeccion: state.proyeccion,
      sesiones,
      estudiantes: getEstudiantesList(),
    };

    let blob = null;
    const safeProy = (payload.datos.nombre_proyecto || "PROYECTO").replace(/[^A-Za-z0-9_-]+/g, "_");
    let filename = `EDA_${payload.datos.numero_eda || "10"}_${safeProy}.docx`;

    try {
      const resp = await fetch("/api/export/docx", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (resp.ok && (resp.headers.get("Content-Type") || "").includes("officedocument")) {
        blob = await resp.blob();
        const disp = resp.headers.get("Content-Disposition") || "";
        const m = disp.match(/filename="([^"]+)"/);
        if (m) filename = m[1];
      }
    } catch (_) {
      // Fallback en navegador (Cloudflare Pages)
    }

    if (!blob && window.buildEdaDocxInBrowser) {
      blob = await window.buildEdaDocxInBrowser(payload);
    }
    if (!blob) {
      throw new Error("No se pudo construir el documento Word.");
    }

    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
    showBanner(`Documento "${filename}" descargado con ${sesiones.length} sesiones completas.`);
  } catch (err) {
    showBanner(err.message, true);
  } finally {
    if (els.btnExportDocx) els.btnExportDocx.innerHTML = `${iconSvg("word")}<span>Descargar Word (.docx)</span>`;
    if (els.btnExportDocxBottom) els.btnExportDocxBottom.innerHTML = `${iconSvg("word")}<span>Descargar Word (.docx)</span>`;
    updateActionButtonsState(state.sesionesById.size);
  }
}

/* =========================================================================
   MENÚ CONTEXTUAL PERSONALIZADO INFANTIL (Clic Derecho con íconos SVG)
   ========================================================================= */
function hideContextMenu() {
  if (els.contextMenu) {
    els.contextMenu.hidden = true;
    els.contextMenu.innerHTML = "";
  }
}

function addContextMenuItem(iconName, label, badgeText, onClick, disabled = false) {
  const btn = document.createElement("button");
  btn.type = "button";
  btn.className = "ctx-menu-item";
  btn.disabled = disabled;
  btn.setAttribute("role", "menuitem");

  const left = document.createElement("span");
  left.className = "ctx-item-left";
  left.innerHTML = `<span class="ctx-item-icon">${iconSvg(iconName, "svg-xs")}</span><span>${label}</span>`;
  btn.appendChild(left);

  if (badgeText) {
    const b = document.createElement("span");
    b.className = "ctx-item-badge";
    b.textContent = badgeText;
    btn.appendChild(b);
  }

  btn.addEventListener("click", (e) => {
    e.stopPropagation();
    hideContextMenu();
    onClick();
  });
  els.contextMenu.appendChild(btn);
}

function addContextDivider() {
  const hr = document.createElement("div");
  hr.className = "ctx-menu-divider";
  els.contextMenu.appendChild(hr);
}

function addContextHeader(iconName, text) {
  const h = document.createElement("div");
  h.className = "ctx-menu-header";
  h.innerHTML = `${iconSvg(iconName, "svg-xxs")}<span>${text}</span>`;
  els.contextMenu.appendChild(h);
}

document.addEventListener("contextmenu", (e) => {
  if (!els.contextMenu) return;
  e.preventDefault();
  closeAllCustomDropdowns();

  els.contextMenu.innerHTML = "";

  const inputEl = e.target.closest("input[type='text'], textarea");
  const dayEl = e.target.closest("[data-item-id]");
  const dayItem = dayEl ? state.proyeccion.find((p) => p.id === dayEl.dataset.itemId) : null;

  if (inputEl) {
    addContextHeader("edit", "Campo de texto");
    addContextMenuItem("copy", "Copiar texto", "", async () => {
      const sel = inputEl.value.substring(inputEl.selectionStart, inputEl.selectionEnd) || inputEl.value;
      if (sel && navigator.clipboard) {
        await navigator.clipboard.writeText(sel).catch(() => {});
        showBanner("Texto copiado al portapapeles.");
      }
    });
    addContextMenuItem("paste", "Pegar texto", "", async () => {
      if (navigator.clipboard && navigator.clipboard.readText) {
        try {
          const clip = await navigator.clipboard.readText();
          if (clip) {
            const start = inputEl.selectionStart ?? inputEl.value.length;
            const end = inputEl.selectionEnd ?? inputEl.value.length;
            inputEl.value = inputEl.value.slice(0, start) + clip + inputEl.value.slice(end);
            inputEl.dispatchEvent(new Event("input", { bubbles: true }));
          }
        } catch (_) {
          inputEl.focus();
        }
      }
    });
    addContextMenuItem("select", "Seleccionar todo", "", () => {
      inputEl.focus();
      inputEl.select();
    });
    addContextMenuItem("trash", "Vaciar este campo", "", () => {
      inputEl.value = "";
      inputEl.dispatchEvent(new Event("input", { bubbles: true }));
      inputEl.focus();
    });
    addContextDivider();
  }

  if (dayItem) {
    const hasSession = state.sesionesById.has(dayItem.id);
    addContextHeader("calendar", `${dayItem.fecha || "Día"} · ${dayItem.titulo ? dayItem.titulo.slice(0, 26) : "Sin título"}`);
    if (hasSession) {
      addContextMenuItem("edit", "Editar sesión completa", "", () => openSessionModal(dayItem.id));
      addContextMenuItem("refresh", "Regenerar propuesta de este día", "Nueva", () => generateSingleItem(dayItem, null, true));
    } else {
      addContextMenuItem("sparkle", "Generar sesión de este día", "", () => generateSingleItem(dayItem, null, false));
    }
    addContextMenuItem("word", "Exportar Word (.docx) de este día", ".docx", () => handleExportSingleDayDocx(dayItem));
    addContextDivider();
  }

  addContextHeader("sparkle", "Acciones del Planificador");
  addContextMenuItem("sparkle", "Generar todas las sesiones", "", () => generateAllWithTitles(false), state.isBatchRunning);
  addContextMenuItem(
    "refresh",
    "Regenerar todas las sesiones",
    "",
    () => generateAllWithTitles(true),
    state.sesionesById.size === 0 || state.isBatchRunning
  );
  addContextMenuItem(
    "word",
    "Descargar Word completo (.docx)",
    `${state.sesionesById.size} ses.`,
    () => handleExportDocx(),
    state.sesionesById.size === 0 || state.isBatchRunning
  );
  addContextMenuItem("book", "Redactar / Regenerar Situación Significativa", "IA", () => handleGenerateSituacion());

  els.contextMenu.hidden = false;
  const menuW = els.contextMenu.offsetWidth || 280;
  const menuH = els.contextMenu.offsetHeight || 260;
  const x = Math.min(e.clientX, window.innerWidth - menuW - 12);
  const y = Math.min(e.clientY, window.innerHeight - menuH - 12);
  els.contextMenu.style.left = `${Math.max(10, x)}px`;
  els.contextMenu.style.top = `${Math.max(10, y)}px`;
});

/* =========================================================================
   TOOLTIPS PERSONALIZADOS INFANTILES
   ========================================================================= */
function hideCustomTooltip() {
  if (els.tooltip) {
    els.tooltip.hidden = true;
  }
}

document.addEventListener("mouseover", (e) => {
  if (!els.tooltip) return;
  const target = e.target.closest("[data-tooltip]");
  if (!target || target.disabled) {
    hideCustomTooltip();
    return;
  }
  const text = target.dataset.tooltip;
  if (!text) return;

  els.tooltip.textContent = text;
  els.tooltip.hidden = false;
  const r = target.getBoundingClientRect();
  const tipW = els.tooltip.offsetWidth || 180;
  const tipH = els.tooltip.offsetHeight || 34;

  let left = r.left + r.width / 2 - tipW / 2;
  left = Math.max(10, Math.min(left, window.innerWidth - tipW - 10));
  let top = r.top - tipH - 8;
  if (top < 8) {
    top = r.bottom + 8;
  }

  els.tooltip.style.left = `${left}px`;
  els.tooltip.style.top = `${top}px`;
});

document.addEventListener("mouseout", (e) => {
  if (e.target.closest("[data-tooltip]")) {
    hideCustomTooltip();
  }
});

document.addEventListener("click", (e) => {
  hideContextMenu();
  hideCustomTooltip();
  if (!e.target.closest(".custom-select-wrap")) {
    closeAllCustomDropdowns();
  }
});

document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") {
    hideContextMenu();
    hideCustomTooltip();
    closeAllCustomDropdowns();
  }
});

window.addEventListener("scroll", () => {
  hideContextMenu();
  hideCustomTooltip();
}, { passive: true });

async function init() {
  state.proyeccion = createEmptyWeek(1);
  renderWeeks();

  try {
    const resp = await fetch("/api/health");
    const data = await resp.json();
    state.competencias = data.competencias || [];

    if (data.default_template_exists) {
      await loadDefaultTemplate();
    } else {
      renderWeeks();
    }
  } catch (err) {
    showBanner(`Error conectando al servidor local: ${err.message}`, true);
  }
}

const duracionInput = document.getElementById("duracion");
if (duracionInput) {
  duracionInput.addEventListener("change", () => {
    const m = duracionInput.value.match(/DEL\s+(\d{1,2})\s+DE/i);
    if (m && state.proyeccion.length > 0) {
      state.proyeccion[0].fecha = `LUNES ${parseInt(m[1], 10)}`;
      propagateChronologyFrom(0);
      renderWeeks();
      renderSessionsTable();
    }
  });
}

els.btnNewBlank.addEventListener("click", handleNewBlank);
els.docxUpload.addEventListener("change", (e) => {
  const file = e.target.files && e.target.files[0];
  handleUploadDocx(file);
  e.target.value = "";
});
els.btnGenSituacion.addEventListener("click", handleGenerateSituacion);

els.btnAddWeek.addEventListener("click", () => {
  const nextWeek = Math.ceil(state.proyeccion.length / 5) + 1;
  state.proyeccion.push(...createEmptyWeek(nextWeek));
  updateDuracionFromProyeccion();
  renderWeeks();
});

els.btnRemoveWeek.addEventListener("click", () => {
  if (state.proyeccion.length <= 5) return;
  const removed = state.proyeccion.splice(-5, 5);
  for (const r of removed) {
    state.sesionesById.delete(r.id);
    state.statusById.delete(r.id);
    state.variantById.delete(r.id);
  }
  updateDuracionFromProyeccion();
  renderWeeks();
  renderSessionsTable();
});

els.btnGenerateAll.addEventListener("click", () => generateAllWithTitles(false));

if (els.btnRegenerateAllTop) {
  els.btnRegenerateAllTop.addEventListener("click", () => generateAllWithTitles(true));
}
if (els.btnRegenerateAllBottom) {
  els.btnRegenerateAllBottom.addEventListener("click", () => generateAllWithTitles(true));
}

if (els.btnStopGeneration) {
  els.btnStopGeneration.addEventListener("click", () => {
    state.stopRequested = true;
    els.progressLabel.textContent = "Deteniendo después de la sesión actual...";
  });
}

if (els.btnExportDocx) {
  els.btnExportDocx.addEventListener("click", handleExportDocx);
}
if (els.btnExportDocxBottom) {
  els.btnExportDocxBottom.addEventListener("click", handleExportDocx);
}

if (els.btnModalRegenerate) {
  els.btnModalRegenerate.addEventListener("click", handleRegenerateInsideModal);
}

const btnModalGenTaller = document.getElementById("btn-modal-gen-taller");
if (btnModalGenTaller) {
  let tallerVariantCounter = 0;
  btnModalGenTaller.addEventListener("click", async () => {
    const tallerTituloEl = document.getElementById("edit-taller-titulo");
    const tallerDetalleEl = document.getElementById("edit-taller-detalle");
    const secEl = document.getElementById("edit-secuencia");
    const tName = (tallerTituloEl && tallerTituloEl.value.trim()) || "";
    if (!tName) {
      showBanner("Escribe primero el título del Taller para que la IA genere su Inicio, Desarrollo y Cierre.", true);
      if (tallerTituloEl) tallerTituloEl.focus();
      return;
    }
    btnModalGenTaller.disabled = true;
    try {
      const datos = getDatosForm();
      const resp = await fetch("/api/generate/taller", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          taller: tName,
          edad: datos.edad_seccion || "4 años",
          variant: tallerVariantCounter++,
        }),
      });
      const data = await resp.json();
      if (!resp.ok) throw new Error(data.detail || "No se pudo generar el taller.");
      if (tallerDetalleEl) {
        tallerDetalleEl.value = data.bloque || "";
      }
      if (secEl && data.bloque) {
        secEl.value = mergeTallerIntoSecuencia(secEl.value, data.bloque);
      }
      showBanner(`¡Apartados de INICIO, DESARROLLO y CIERRE generados para el taller "${tName}"!`);
    } catch (err) {
      showBanner(err.message, true);
    } finally {
      btnModalGenTaller.disabled = false;
    }
  });
}

if (els.btnModalExportDay) {
  els.btnModalExportDay.addEventListener("click", async () => {
    const id = document.getElementById("edit-session-id").value;
    const prev = state.sesionesById.get(id);
    const cardItem = state.proyeccion.find((p) => p.id === id);
    if (!prev || !cardItem) return;

    const newFecha = document.getElementById("edit-fecha").value.trim();
    const newTitulo = document.getElementById("edit-titulo").value.trim();
    const newTaller = (document.getElementById("edit-taller-titulo")?.value || prev.taller || "").trim();
    const newTallerDetalle = (document.getElementById("edit-taller-detalle")?.value || "").trim();
    let newSecuencia = document.getElementById("edit-secuencia").value.trim();
    if (newTallerDetalle) {
      newSecuencia = mergeTallerIntoSecuencia(newSecuencia, newTallerDetalle);
      document.getElementById("edit-secuencia").value = newSecuencia;
    }
    cardItem.fecha = newFecha;
    cardItem.titulo = newTitulo;
    cardItem.taller = newTaller;
    state.sesionesById.set(id, {
      ...prev,
      fecha: newFecha,
      titulo: newTitulo,
      taller: newTaller,
      taller_detalle: newTallerDetalle,
      area: document.getElementById("edit-area").value.trim(),
      competencia: document.getElementById("edit-competencia").value.trim(),
      proposito: document.getElementById("edit-proposito").value.trim(),
      estandar: document.getElementById("edit-estandar").value.trim(),
      capacidades: document.getElementById("edit-capacidades").value.trim(),
      desempeno: document.getElementById("edit-desempeno").value.trim(),
      criterio_evaluacion: document.getElementById("edit-criterio").value.trim(),
      evidencias: document.getElementById("edit-evidencias").value.trim(),
      secuencia_didactica: newSecuencia,
      recursos: document.getElementById("edit-recursos").value.trim(),
    });
    renderWeeks();
    renderSessionsTable();
    await handleExportSingleDayDocx(cardItem, els.btnModalExportDay);
  });
}
if (els.btnModalClose) {
  els.btnModalClose.addEventListener("click", () => els.modal.close("close"));
}
if (els.btnModalCancel) {
  els.btnModalCancel.addEventListener("click", () => els.modal.close("cancel"));
}

// Impedir que la tecla Escape cierre la ventana; solo se cierra con el botón Cerrar / Cancelar o Guardar
els.modal.addEventListener("cancel", (e) => {
  e.preventDefault();
});

els.modal.addEventListener("close", () => {
  els.modal.returnValue = "";
});

els.modalEditForm.addEventListener("submit", (e) => {
  e.preventDefault();
  const id = document.getElementById("edit-session-id").value;
  const prev = state.sesionesById.get(id);
  if (!prev) return;

  const newFecha = document.getElementById("edit-fecha").value.trim();
  const newTitulo = document.getElementById("edit-titulo").value.trim();
  const newTaller = (document.getElementById("edit-taller-titulo")?.value || prev.taller || "").trim();
  const newTallerDetalle = (document.getElementById("edit-taller-detalle")?.value || "").trim();
  let newSecuencia = document.getElementById("edit-secuencia").value.trim();
  if (newTallerDetalle) {
    newSecuencia = mergeTallerIntoSecuencia(newSecuencia, newTallerDetalle);
  }

  const cardItem = state.proyeccion.find((p) => p.id === id);
  if (cardItem) {
    cardItem.fecha = newFecha;
    cardItem.titulo = newTitulo;
    cardItem.taller = newTaller;
  }

  state.sesionesById.set(id, {
    ...prev,
    fecha: newFecha,
    titulo: newTitulo,
    taller: newTaller,
    taller_detalle: newTallerDetalle,
    area: document.getElementById("edit-area").value.trim(),
    competencia: document.getElementById("edit-competencia").value.trim(),
    proposito: document.getElementById("edit-proposito").value.trim(),
    estandar: document.getElementById("edit-estandar").value.trim(),
    capacidades: document.getElementById("edit-capacidades").value.trim(),
    desempeno: document.getElementById("edit-desempeno").value.trim(),
    criterio_evaluacion: document.getElementById("edit-criterio").value.trim(),
    evidencias: document.getElementById("edit-evidencias").value.trim(),
    secuencia_didactica: newSecuencia,
    recursos: document.getElementById("edit-recursos").value.trim(),
  });
  state.lastUpdatedId = id;
  renderWeeks();
  renderSessionsTable();
  els.modal.close("save");
  showBanner("Cambios de la sesión guardados.");
});

const regenPreviewState = {
  item: null,
  prevSesion: null,
  prevVariant: 0,
  newSesion: null,
  newVariant: 0,
};

function extractSectionFromSecuencia(secText, startLabels, stopLabels) {
  const lines = String(secText || "").split(/\r?\n/);
  const norm = (s) => s.trim().toUpperCase();
  const sIdx = lines.findIndex((l) => startLabels.some((lbl) => norm(l).startsWith(lbl)));
  if (sIdx === -1) return "";
  const firstLine = lines[sIdx].trim();
  const colonPos = firstLine.indexOf(":");
  const inlineAfter = colonPos !== -1 ? firstLine.slice(colonPos + 1).trim() : "";
  const body = [];
  if (inlineAfter) body.push(inlineAfter);
  for (let i = sIdx + 1; i < lines.length; i++) {
    const u = norm(lines[i]);
    if (stopLabels.some((lbl) => u.startsWith(lbl))) break;
    body.push(lines[i]);
  }
  return body.join("\n").trim();
}

function escapeHtml(str) {
  return String(str || "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

function renderRegenPreviewModal() {
  const modal = document.getElementById("modal-regen-preview");
  const body = document.getElementById("regen-preview-body");
  const titleEl = document.getElementById("regen-preview-title");
  const kickerEl = document.getElementById("regen-preview-kicker");
  if (!modal || !body || !regenPreviewState.newSesion) return;

  const { item, prevSesion, prevVariant, newSesion, newVariant } = regenPreviewState;
  const oldNum = (prevVariant % 4) + 1;
  const newNum = (newVariant % 4) + 1;

  if (kickerEl) kickerEl.textContent = `${newSesion.fecha || item.fecha || "SESIÓN"} · Propuesta #${oldNum} → Propuesta #${newNum}`;
  if (titleEl) titleEl.textContent = `Vista previa: «${newSesion.titulo || item.titulo}»`;

  const oldSeq = prevSesion?.secuencia_didactica || "";
  const newSeq = newSesion.secuencia_didactica || "";

  const fields = [
    {
      label: "Propósito de la sesión",
      oldVal: prevSesion?.proposito || "",
      newVal: newSesion.proposito || "",
    },
    {
      label: "Inicio · Motivación",
      oldVal: extractSectionFromSecuencia(oldSeq, ["MOTIVACIÓN:", "MOTIVACION:"], ["SABERES PREVIOS:", "PREGUNTA RETADORA:", "PROPÓSITO", "PROPOSITO", "DUA:", "DESARROLLO:"]),
      newVal: extractSectionFromSecuencia(newSeq, ["MOTIVACIÓN:", "MOTIVACION:"], ["SABERES PREVIOS:", "PREGUNTA RETADORA:", "PROPÓSITO", "PROPOSITO", "DUA:", "DESARROLLO:"]),
    },
    {
      label: "Inicio · Pregunta retadora",
      oldVal: extractSectionFromSecuencia(oldSeq, ["PREGUNTA RETADORA:"], ["PROPÓSITO", "PROPOSITO", "DUA:", "DESARROLLO:"]),
      newVal: extractSectionFromSecuencia(newSeq, ["PREGUNTA RETADORA:"], ["PROPÓSITO", "PROPOSITO", "DUA:", "DESARROLLO:"]),
    },
    {
      label: "Desarrollo · Procesos didácticos",
      oldVal: extractSectionFromSecuencia(oldSeq, ["DESARROLLO:"], ["DUA:", "CIERRE:"]),
      newVal: extractSectionFromSecuencia(newSeq, ["DESARROLLO:"], ["DUA:", "CIERRE:"]),
    },
    {
      label: "Cierre · Socialización y metacognición",
      oldVal: extractSectionFromSecuencia(oldSeq, ["CIERRE:"], ["COMAMOS ALIMENTOS", "TALLER:", "ACTIVIDADES DE SALIDA"]),
      newVal: extractSectionFromSecuencia(newSeq, ["CIERRE:"], ["COMAMOS ALIMENTOS", "TALLER:", "ACTIVIDADES DE SALIDA"]),
    },
    {
      label: "Recursos y Materiales",
      oldVal: prevSesion?.recursos || "",
      newVal: newSesion.recursos || "",
    },
  ];

  if (prevSesion?.taller_detalle || newSesion.taller_detalle) {
    fields.push({
      label: "Taller",
      oldVal: prevSesion?.taller_detalle || "",
      newVal: newSesion.taller_detalle || "",
    });
  }

  const changedCount = fields.filter((f) => f.oldVal.trim() !== f.newVal.trim()).length;

  body.innerHTML = `
    <div class="regen-preview-summary">
      <span>Se actualizaron <strong>${changedCount} de ${fields.length}</strong> secciones con la Propuesta #${newNum}.</span>
      <span>Área: ${escapeHtml(newSesion.area || "")}</span>
    </div>
    ${fields
      .map((f) => {
        const changed = f.oldVal.trim() !== f.newVal.trim();
        return `
          <div class="regen-diff-card">
            <div class="regen-diff-card-head">
              <span>${escapeHtml(f.label)}</span>
              <span class="regen-change-badge ${changed ? "" : "is-same"}">${changed ? "Actualizado" : "Sin cambios"}</span>
            </div>
            <div class="regen-diff-grid">
              <div class="regen-col regen-col-old">
                <span class="regen-col-label">Antes (Propuesta #${oldNum})</span>
                ${escapeHtml(f.oldVal || "—")}
              </div>
              <div class="regen-col regen-col-new">
                <span class="regen-col-label">Ahora (Propuesta #${newNum})</span>
                ${escapeHtml(f.newVal || "—")}
              </div>
            </div>
          </div>
        `;
      })
      .join("")}
  `;

  if (!modal.open) modal.showModal();
}

async function regenerateWithPreview(item) {
  const prevSesion = state.sesionesById.get(item.id)
    ? JSON.parse(JSON.stringify(state.sesionesById.get(item.id)))
    : null;
  const prevVariant = state.variantById.get(item.id) ?? 0;

  const ok = await generateSingleItem(item, null, true, false);
  if (!ok) return;

  const newSesion = state.sesionesById.get(item.id);
  const newVariant = state.variantById.get(item.id) ?? 0;
  if (!newSesion) return;

  regenPreviewState.item = item;
  regenPreviewState.prevSesion = prevSesion;
  regenPreviewState.prevVariant = prevVariant;
  regenPreviewState.newSesion = newSesion;
  regenPreviewState.newVariant = newVariant;
  renderRegenPreviewModal();
}

(function bindRegenPreviewEvents() {
  const modal = document.getElementById("modal-regen-preview");
  const btnClose = document.getElementById("btn-regen-preview-close");
  const btnAccept = document.getElementById("btn-regen-preview-accept");
  const btnRevert = document.getElementById("btn-regen-preview-revert");
  const btnAgain = document.getElementById("btn-regen-preview-again");
  if (!modal) return;

  modal.addEventListener("cancel", (e) => e.preventDefault());

  const closeKeepNew = () => {
    if (modal.open) modal.close("accept");
  };
  if (btnClose) btnClose.addEventListener("click", closeKeepNew);
  if (btnAccept) btnAccept.addEventListener("click", closeKeepNew);

  if (btnRevert) {
    btnRevert.addEventListener("click", () => {
      const { item, prevSesion, prevVariant } = regenPreviewState;
      if (item && prevSesion) {
        state.sesionesById.set(item.id, prevSesion);
        state.variantById.set(item.id, prevVariant);
        state.lastUpdatedId = item.id;
        renderWeeks();
        renderSessionsTable();
        showBanner(`Se mantuvo la Propuesta #${(prevVariant % 4) + 1} de "${item.titulo}".`);
      }
      if (modal.open) modal.close("revert");
    });
  }

  if (btnAgain) {
    btnAgain.addEventListener("click", async () => {
      const { item } = regenPreviewState;
      if (!item) return;
      btnAgain.disabled = true;
      try {
        await regenerateWithPreview(item);
      } finally {
        btnAgain.disabled = false;
      }
    });
  }
})();

init();
