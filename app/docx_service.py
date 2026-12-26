"""
Motor de lectura y generación de documentos Word (.docx) para Experiencias de Aprendizaje (EDA)
de Educación Inicial. Clona exactamente los estilos, colores, bordes, fuentes, cuadros de texto,
líneas divisorias y tablas de la plantilla original 'EDA TODOS JUNTOS APRENDEMOS Y CELEBRAMOS.docx'.
"""

from __future__ import annotations

import copy
import io
import re
import unicodedata
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

DEFAULT_TEMPLATE_NAME = "EDA TODOS JUNTOS APRENDEMOS Y CELEBRAMOS.docx"


def get_default_template_path() -> Path:
    base = Path(__file__).resolve().parent.parent
    return base / DEFAULT_TEMPLATE_NAME


def _read_bytes_safe(path: Path) -> bytes:
    with open(path, "rb") as f:
        return f.read()


def _norm_key(text: str) -> str:
    t = unicodedata.normalize("NFD", (text or "").lower())
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def _el_text(el) -> str:
    txbxs = el.findall(".//" + qn("w:txbxContent"))
    if txbxs:
        ps = txbxs[0].findall(qn("w:p"))
        lines = ["".join(t.text for t in p.iter(qn("w:t")) if t.text).strip() for p in ps]
        return "\n".join(line for line in lines if line).strip()
    ps = el.findall(qn("w:p"))
    if ps:
        lines = []
        for p in ps:
            run_texts = []
            for r in p.findall(qn("w:r")):
                # Ignore hidden yellow-on-yellow runs left as invisible notes in the template
                c_el = r.find(".//" + qn("w:color"))
                if c_el is not None and (c_el.get(qn("w:val")) or "").upper() == "FFFF00":
                    continue
                run_texts.append("".join(t.text for t in r.findall(qn("w:t")) if t.text))
            line = "".join(run_texts).strip()
            if line:
                lines.append(line)
        return "\n".join(lines).strip()
    return "".join(t.text for t in el.iter(qn("w:t")) if t.text).strip()


DAY_NAMES_ES = ("LUNES", "MARTES", "MIÉRCOLES", "JUEVES", "VIERNES")

MONTH_DAYS_ES = {
    "ENERO": 31,
    "FEBRERO": 28,
    "MARZO": 31,
    "ABRIL": 30,
    "MAYO": 31,
    "JUNIO": 30,
    "JULIO": 31,
    "AGOSTO": 31,
    "SETIEMBRE": 30,
    "SEPTIEMBRE": 30,
    "OCTUBRE": 31,
    "NOVIEMBRE": 30,
    "DICIEMBRE": 31,
}


def _clean_day_date_label(raw_fecha: str, dia_idx: int) -> str:
    """Limpia y normaliza la etiqueta del día (ej. 'LUNES 12') respetando el día de la semana."""
    expected_day = DAY_NAMES_ES[dia_idx % 5]
    text = re.sub(r"\s+", " ", (raw_fecha or "").strip()).upper()
    m_num = re.search(r"\b(\d{1,2})\b", text)
    if m_num:
        return f"{expected_day} {int(m_num.group(1))}"
    return text or expected_day


def _expand_date_with_month(fecha_short: str, duracion: str) -> str:
    """
    Si la fecha es corta (ej. 'LUNES 12' o 'MARTES 3') y la duración indica el mes o meses
    (ej. 'DEL 12 DE OCTUBRE AL 6 DE NOVIEMBRE'), devuelve 'LUNES 12 DE OCTUBRE' o 'MARTES 3 DE NOVIEMBRE'
    tal como aparece en el encabezado de sesión de la plantilla Word.
    """
    f_up = re.sub(r"\s+", " ", (fecha_short or "").strip()).upper()
    if not f_up or " DE " in f_up:
        return f_up

    m_day = re.search(r"\b(\d{1,2})\b", f_up)
    if not m_day:
        return f_up
    day_num = int(m_day.group(1))

    dur_up = (duracion or "").upper()
    months_found = re.findall(
        r"(\d{1,2})?\s*DE\s+(ENERO|FEBRERO|MARZO|ABRIL|MAYO|JUNIO|JULIO|AGOSTO|SETIEMBRE|SEPTIEMBRE|OCTUBRE|NOVIEMBRE|DICIEMBRE)",
        dur_up,
    )
    if not months_found:
        return f_up

    start_day_str, start_month = months_found[0]
    start_day = int(start_day_str) if start_day_str else 1
    end_month = months_found[1][1] if len(months_found) > 1 else start_month

    chosen_month = start_month
    if end_month != start_month and day_num < start_day:
        chosen_month = end_month

    return f"{f_up} DE {chosen_month}"


def _split_titulo_taller(raw: str) -> Tuple[str, str]:
    text = re.sub(r"\s+", " ", (raw or "").strip())
    if not text:
        return "", ""
    m = re.search(r"\btaller\s*:?\s*", text, flags=re.IGNORECASE)
    if not m:
        return text, ""
    titulo = text[: m.start()].strip(" -–—:")
    taller = text[m.end() :].strip(" -–—:")
    return titulo, taller


def _set_paragraph_text_preserve_style(p_el, text: str) -> None:
    """Reemplaza el texto de un w:p manteniendo su pPr y el rPr del primer run."""
    rPr_template = None
    first_r = p_el.find(qn("w:r"))
    if first_r is not None:
        rPr = first_r.find(qn("w:rPr"))
        if rPr is not None:
            rPr_template = copy.deepcopy(rPr)

    for child in list(p_el):
        if child.tag != qn("w:pPr"):
            p_el.remove(child)

    r = OxmlElement("w:r")
    if rPr_template is not None:
        r.append(copy.deepcopy(rPr_template))
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    p_el.append(r)


def _strip_numpr(pPr_el) -> None:
    """Elimina w:numPr de una copia de w:pPr para evitar viñetas no deseadas."""
    if pPr_el is None:
        return
    num_pr = pPr_el.find(qn("w:numPr"))
    if num_pr is not None:
        pPr_el.remove(num_pr)


def _make_run(
    text: str,
    base_rPr=None,
    bold: Optional[bool] = None,
    underline: bool = False,
    italic: bool = False,
    color_hex: Optional[str] = None,
):
    r = OxmlElement("w:r")
    rPr = copy.deepcopy(base_rPr) if base_rPr is not None else OxmlElement("w:rPr")

    if bold is True:
        if rPr.find(qn("w:b")) is None:
            rPr.append(OxmlElement("w:b"))
    elif bold is False:
        b_el = rPr.find(qn("w:b"))
        if b_el is not None:
            rPr.remove(b_el)

    if underline:
        u_el = rPr.find(qn("w:u"))
        if u_el is None:
            u_el = OxmlElement("w:u")
            rPr.append(u_el)
        u_el.set(qn("w:val"), "single")
    else:
        u_el = rPr.find(qn("w:u"))
        if u_el is not None:
            rPr.remove(u_el)

    if italic:
        if rPr.find(qn("w:i")) is None:
            rPr.append(OxmlElement("w:i"))
    else:
        i_el = rPr.find(qn("w:i"))
        if i_el is not None:
            rPr.remove(i_el)

    if color_hex:
        c_el = rPr.find(qn("w:color"))
        if c_el is None:
            c_el = OxmlElement("w:color")
            rPr.append(c_el)
        c_el.set(qn("w:val"), color_hex)
    else:
        c_el = rPr.find(qn("w:color"))
        if c_el is not None:
            rPr.remove(c_el)

    if len(rPr) > 0:
        r.append(rPr)

    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def _set_cell_multiline_preserve_style(
    tc_el,
    text: str,
    bold_prefixes: Optional[Tuple[str, ...]] = None,
    keep_numpr: bool = False,
) -> None:
    """
    Reemplaza el contenido de una celda w:tc preservando tcPr, pPr y rPr del primer párrafo/run.
    """
    existing_ps = tc_el.findall(qn("w:p"))
    pPr_template = None
    rPr_template = None

    if existing_ps:
        p0 = existing_ps[0]
        pPr = p0.find(qn("w:pPr"))
        if pPr is not None:
            pPr_template = copy.deepcopy(pPr)
            if not keep_numpr:
                _strip_numpr(pPr_template)
        for p in existing_ps:
            r0 = p.find(qn("w:r"))
            if r0 is not None:
                rPr = r0.find(qn("w:rPr"))
                if rPr is not None:
                    rPr_template = copy.deepcopy(rPr)
                    break

    for p in existing_ps:
        tc_el.remove(p)

    lines = (text or "").splitlines()
    if not lines:
        lines = [""]

    for line in lines:
        p = OxmlElement("w:p")
        if pPr_template is not None:
            p.append(copy.deepcopy(pPr_template))

        stripped = line.strip()
        make_bold = None
        if bold_prefixes is not None:
            if stripped:
                upper = stripped.upper()
                make_bold = any(upper.startswith(pref) for pref in bold_prefixes)
            else:
                make_bold = False

        r = _make_run(line, base_rPr=rPr_template, bold=make_bold)
        p.append(r)
        tc_el.append(p)


def _set_secuencia_didactica_cell_preserve_template(tc_el, text: str) -> None:
    """
    Construye la celda de SECUENCIA DIDÁCTICA clonando exactamente la tipografía, viñetas,
    subrayados, colores rojo ('FF0000') en INICIO/DESARROLLO/CIERRE y líneas divisorias (w:pict)
    de la plantilla original 'EDA TODOS JUNTOS APRENDEMOS Y CELEBRAMOS.docx'.
    """
    existing_ps = tc_el.findall(qn("w:p"))
    bullet_pPr = None
    plain_pPr = None
    base_rPr = None
    divider_p_template = None

    if existing_ps:
        p0 = existing_ps[0]
        p0_pPr = p0.find(qn("w:pPr"))
        if p0_pPr is not None:
            bullet_pPr = copy.deepcopy(p0_pPr)
            plain_pPr = copy.deepcopy(p0_pPr)
            _strip_numpr(plain_pPr)
        for p in existing_ps:
            if divider_p_template is None and len(p.findall(".//" + qn("w:pict"))) > 0:
                divider_p_template = copy.deepcopy(p)
            if base_rPr is None:
                r0 = p.find(qn("w:r"))
                if r0 is not None and r0.find(qn("w:rPr")) is not None:
                    base_rPr = copy.deepcopy(r0.find(qn("w:rPr")))

    for p in existing_ps:
        tc_el.remove(p)

    lines = (text or "").splitlines()
    if not lines:
        lines = [""]

    bullet_headers = (
        "NOS SALUDAMOS",
        "PARTICIPAMOS EN LAS ACTIVIDADES",
        "(ASISTENCIA",
        "JUEGO COMPARTIENDO",
    )
    underlined_prefixes = (
        "Organización:",
        "Ejecución o Desarrollo:",
        "Orden:",
        "Socialización:",
        "Representación y metacognición:",
    )
    red_section_headers = (
        "INICIO:",
        "DESARROLLO:",
        "CIERRE:",
    )
    bold_full_lines = (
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
    )
    bold_didactic_prefixes = (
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
    )
    in_taller = False

    for line in lines:
        stripped = line.strip()
        upper = stripped.upper()

        if upper.startswith("TALLER:"):
            in_taller = True
            if divider_p_template is not None:
                tc_el.append(copy.deepcopy(divider_p_template))
        elif upper.startswith("CIERRE:") and not in_taller:
            if divider_p_template is not None:
                tc_el.append(copy.deepcopy(divider_p_template))

        p = OxmlElement("w:p")

        # 1. Bulleted initial routine lines
        if any(upper.startswith(bh) for bh in bullet_headers):
            if bullet_pPr is not None:
                p.append(copy.deepcopy(bullet_pPr))
            is_bold = not upper.startswith("(ASISTENCIA")
            p.append(_make_run(stripped, base_rPr=base_rPr, bold=is_bold))
            tc_el.append(p)
            continue

        if plain_pPr is not None:
            p.append(copy.deepcopy(plain_pPr))

        if not stripped:
            p.append(_make_run("", base_rPr=base_rPr, bold=False))
            tc_el.append(p)
            continue

        # 2. Underlined prefixes (Juego libre en sectores: Organización:, Ejecución:, etc.)
        matched_u = next((upref for upref in underlined_prefixes if stripped.startswith(upref)), None)
        if matched_u:
            label_part = matched_u[:-1]
            rest_part = stripped[len(matched_u) :]
            p.append(_make_run(label_part, base_rPr=base_rPr, bold=True, underline=True))
            p.append(_make_run(f":{rest_part}", base_rPr=base_rPr, bold=False))
            tc_el.append(p)
            continue

        # 3. Red section headers (INICIO:, DESARROLLO:, CIERRE:) in main activity
        matched_red = next((rh for rh in red_section_headers if upper.startswith(rh)), None)
        if matched_red:
            rest_part = stripped[len(matched_red) :]
            if not in_taller:
                p.append(_make_run(matched_red, base_rPr=base_rPr, bold=True, color_hex="FF0000"))
                if rest_part:
                    p.append(_make_run(rest_part, base_rPr=base_rPr, bold=True))
            else:
                # Inside Taller, INICIO: / DESARROLLO: / CIERRE: are bold black prefix + normal body
                p.append(_make_run(matched_red, base_rPr=base_rPr, bold=True))
                if rest_part:
                    p.append(_make_run(rest_part, base_rPr=base_rPr, bold=False))
            tc_el.append(p)
            continue

        # 4. DUA: or Taller: prefix bold + rest normal
        if upper.startswith("DUA:"):
            rest_part = stripped[4:]
            p.append(_make_run("DUA:", base_rPr=base_rPr, bold=True))
            p.append(_make_run(rest_part, base_rPr=base_rPr, bold=False))
            tc_el.append(p)
            continue

        if upper.startswith("TALLER:"):
            rest_part = stripped[7:]
            p.append(_make_run("Taller:", base_rPr=base_rPr, bold=True))
            if rest_part:
                p.append(_make_run(rest_part, base_rPr=base_rPr, bold=False))
            tc_el.append(p)
            continue

        # 4b. Subapartados del Taller: a) Identificación..., b) ..., c) ...
        m_sub = re.match(r"^([a-d]\)\s+[^:]{2,45}:)(.*)$", stripped, flags=re.IGNORECASE)
        if m_sub:
            p.append(_make_run(m_sub.group(1), base_rPr=base_rPr, bold=True))
            if m_sub.group(2):
                p.append(_make_run(m_sub.group(2), base_rPr=base_rPr, bold=False))
            tc_el.append(p)
            continue

        # 4c. Procesos didácticos oficiales (etiqueta en negrita + descripción normal)
        matched_dp = next((dp for dp in bold_didactic_prefixes if stripped.startswith(dp)), None)
        if matched_dp:
            rest_part = stripped[len(matched_dp) :]
            p.append(_make_run(matched_dp, base_rPr=base_rPr, bold=True))
            if rest_part:
                p.append(_make_run(rest_part, base_rPr=base_rPr, bold=False))
            tc_el.append(p)
            continue

        # 5. Full bold headings
        if any(upper.startswith(bfl) for bfl in bold_full_lines):
            p.append(_make_run(stripped, base_rPr=base_rPr, bold=True))
            tc_el.append(p)
            continue

        # 6. Quoted purpose or normal body line
        is_quote = stripped.startswith("«") or stripped.startswith('"') or "«Hoy trabajaremos" in stripped
        p.append(_make_run(stripped, base_rPr=base_rPr, bold=is_quote, italic=is_quote))
        tc_el.append(p)


def _make_page_break_paragraph():
    p = OxmlElement("w:p")
    r = OxmlElement("w:r")
    br = OxmlElement("w:br")
    br.set(qn("w:type"), "page")
    r.append(br)
    p.append(r)
    return p


def _make_empty_paragraph():
    return OxmlElement("w:p")


def parse_eda_docx(raw_bytes: bytes) -> Dict[str, Any]:
    """Extrae los Datos Informativos, Situación Significativa y Proyección de Actividades de un .docx."""
    doc = Document(io.BytesIO(raw_bytes))
    body = list(doc.element.body)

    datos = {
        "numero_eda": "10",
        "nombre_proyecto": "",
        "duracion": "",
        "edad_seccion": "4 AÑOS",
        "docente": "",
        "directora": "",
    }

    early_text = "\n".join(_el_text(el) for el in body[:12] if el.tag == qn("w:p"))
    m_num = re.search(r"APRENDIZAJE\s*N[°º]?\s*(\d+)", early_text, flags=re.IGNORECASE)
    if m_num:
        datos["numero_eda"] = m_num.group(1).strip()

    m_nom = re.search(
        r"NOMBRE DEL PROYECTO\s*:\s*[“\"']?([^”\"'\n]+?)[”\"']?(?:\s*TIEMPO|\s*\n|\s*$)",
        early_text,
        flags=re.IGNORECASE,
    )
    if m_nom:
        datos["nombre_proyecto"] = re.sub(r"\s+", " ", m_nom.group(1)).strip(" “”\"'")

    m_dur = re.search(
        r"TIEMPO DE DURACIÓN\s*:\s*([^\n]+?)(?:\s*EDAD\s+Y\s+SECCIÓN|\s*\n|\s*$)",
        early_text,
        flags=re.IGNORECASE,
    )
    if m_dur:
        datos["duracion"] = re.sub(r"\s+", " ", m_dur.group(1)).strip()

    m_edad = re.search(
        r"EDAD\s+Y\s+SECCIÓN\s*:\s*([^\n]+?)(?:\s*DOCENTE|\s*\n|\s*$)",
        early_text,
        flags=re.IGNORECASE,
    )
    if m_edad:
        datos["edad_seccion"] = re.sub(r"\s+", " ", m_edad.group(1)).strip()

    m_doc = re.search(
        r"DOCENTE\s*:\s*([^\n]+?)(?:\s*DIRECTORA|\s*\n|\s*$)",
        early_text,
        flags=re.IGNORECASE,
    )
    if m_doc:
        datos["docente"] = re.sub(r"\s+", " ", m_doc.group(1)).strip()

    m_dir = re.search(r"DIRECTORA\s*:\s*([^\n]+?)(?:\n|$)", early_text, flags=re.IGNORECASE)
    if m_dir:
        datos["directora"] = re.sub(r"\s+", " ", m_dir.group(1)).strip()

    sit_lines: List[str] = []
    in_sit = False
    for el in body:
        if el.tag != qn("w:p"):
            if in_sit:
                break
            continue
        t = _el_text(el)
        if not t:
            continue
        if "SITUACIÓN SIGNI" in t.upper() or "SITUACION SIGNI" in t.upper():
            in_sit = True
            continue
        if in_sit:
            if "PROPÓSITOS DE APRENDIZAJE" in t.upper() or "PROPOSITOS DE APRENDIZAJE" in t.upper():
                break
            sit_lines.append(re.sub(r"\s+", " ", t))

    situacion_significativa = "\n\n".join(sit_lines)

    proyeccion: List[Dict[str, Any]] = []
    found_proy_header = False
    proy_tbl = None
    for el in body:
        if el.tag == qn("w:p") and "PROYECCIÓN DE ACTIVIDADES" in _el_text(el).upper():
            found_proy_header = True
            continue
        if found_proy_header and el.tag == qn("w:tbl"):
            proy_tbl = el
            break

    if proy_tbl is not None:
        rows = proy_tbl.findall(qn("w:tr"))
        for r_idx in range(0, len(rows) - 1, 2):
            date_cells = rows[r_idx].findall(qn("w:tc"))
            act_cells = rows[r_idx + 1].findall(qn("w:tc"))
            semana = (r_idx // 2) + 1
            for c_idx in range(min(len(date_cells), len(act_cells))):
                raw_fecha = re.sub(r"\s+", " ", _el_text(date_cells[c_idx])).strip()
                fecha = _clean_day_date_label(raw_fecha, c_idx)
                raw_act = _el_text(act_cells[c_idx])
                titulo, taller = _split_titulo_taller(raw_act)
                proyeccion.append(
                    {
                        "id": f"s{semana}_d{c_idx + 1}",
                        "semana": semana,
                        "dia_idx": c_idx,
                        "fecha": fecha,
                        "titulo": titulo,
                        "taller": taller,
                    }
                )

    return {
        "datos": datos,
        "situacion_significativa": situacion_significativa,
        "proyeccion": proyeccion,
    }


def _update_propositos_table(children: List[Any], sesiones: List[Dict[str, Any]]) -> None:
    """
    Actualiza la tabla 'III-PROPÓSITOS DE APRENDIZAJE:' de la plantilla con los Desempeños,
    Criterios de Evaluación y Evidencias generados para las sesiones, conservando intactos
    los bordes, colores, fuentes y celdas combinadas (vMerge).
    """
    if not sesiones:
        return

    prop_tbl = None
    found_header = False
    for el in children:
        if el.tag == qn("w:p") and "PROPÓSITOS DE APRENDIZAJE" in _el_text(el).upper():
            found_header = True
            continue
        if found_header and el.tag == qn("w:tbl"):
            prop_tbl = el
            break

    if prop_tbl is None:
        return

    # Agrupar desempeños, criterios y evidencias por competencia normalizada y por área
    by_comp: Dict[str, Dict[str, List[str]]] = {}
    by_area: Dict[str, Dict[str, Any]] = {}
    for s in sesiones:
        comp_key = _norm_key(str(s.get("competencia", "")))
        area_key = _norm_key(str(s.get("area", "")))
        des = str(s.get("desempeno", "") or "").strip()
        crit = str(s.get("criterio_evaluacion", "") or "").strip()
        evid = str(s.get("evidencias", "") or "").strip()

        if comp_key:
            entry = by_comp.setdefault(comp_key, {"des": [], "crit": [], "evid": []})
            if des and des not in entry["des"]:
                entry["des"].append(des)
            if crit and crit not in entry["crit"]:
                entry["crit"].append(crit)
            if evid and evid not in entry["evid"]:
                entry["evid"].append(evid)

        if area_key and area_key not in by_area:
            by_area[area_key] = s

    rows = prop_tbl.findall(qn("w:tr"))
    for r in rows[1:]:
        cells = r.findall(qn("w:tc"))
        if len(cells) < 7:
            continue
        row_area_key = _norm_key(_el_text(cells[0]))
        row_comp_key = _norm_key(_el_text(cells[1]))

        matched_entry = None
        for ck, val in by_comp.items():
            if ck and row_comp_key and (ck in row_comp_key or row_comp_key in ck):
                matched_entry = val
                break

        if matched_entry is not None:
            _set_cell_multiline_preserve_style(cells[4], "\n".join(matched_entry["des"][:2]))
            _set_cell_multiline_preserve_style(cells[5], "\n".join(matched_entry["crit"][:2]))
            _set_cell_multiline_preserve_style(cells[6], "\n".join(matched_entry["evid"][:2]))
        elif len(sesiones) == 1 and row_area_key and row_area_key in by_area:
            # Si se exporta un solo día cuya competencia es otra de la misma área (ej. Forma en Matemática),
            # actualizar esa fila de área con la competencia y datos generados del día.
            s0 = by_area[row_area_key]
            _set_cell_multiline_preserve_style(cells[1], str(s0.get("competencia", "")))
            _set_cell_multiline_preserve_style(cells[2], str(s0.get("estandar", "")))
            _set_cell_multiline_preserve_style(cells[3], str(s0.get("capacidades", "")))
            _set_cell_multiline_preserve_style(cells[4], str(s0.get("desempeno", "")))
            _set_cell_multiline_preserve_style(cells[5], str(s0.get("criterio_evaluacion", "")))
            _set_cell_multiline_preserve_style(cells[6], str(s0.get("evidencias", "")))


def build_eda_docx(
    datos: Dict[str, str],
    situacion_significativa: str,
    proyeccion: List[Dict[str, Any]],
    sesiones: List[Dict[str, Any]],
    estudiantes: Optional[List[str]] = None,
    template_bytes: Optional[bytes] = None,
) -> bytes:
    """
    Construye el archivo .docx final clonando exactamente las tablas, figuras, bordes y estilos
    de la plantilla 'EDA TODOS JUNTOS APRENDEMOS Y CELEBRAMOS.docx'.
    """
    if template_bytes is None:
        tpl_path = get_default_template_path()
        if not tpl_path.exists():
            raise FileNotFoundError(f"No se encontró la plantilla Word en {tpl_path}")
        template_bytes = _read_bytes_safe(tpl_path)

    doc = Document(io.BytesIO(template_bytes))
    body = doc.element.body
    children = list(body)

    # 0. Actualizar Datos Informativos dentro del cuadro de texto de la página 1 (ambas ramas Choice y Fallback)
    num_eda = (datos.get("numero_eda") or "10").strip()
    for el in children[:6]:
        for txbx in el.findall(".//" + qn("w:txbxContent")):
            for p in txbx.findall(qn("w:p")):
                ptxt = "".join(t.text for t in p.iter(qn("w:t")) if t.text).strip()
                up = ptxt.upper()
                if "EXPERIENCIA DE APRENDIZAJE" in up:
                    _set_paragraph_text_preserve_style(p, f"EXPERIENCIA DE APRENDIZAJE N° {num_eda}")
                elif up.startswith("NOMBRE DEL PROYECTO") and datos.get("nombre_proyecto"):
                    _set_paragraph_text_preserve_style(
                        p, f"NOMBRE DEL PROYECTO          : “{datos['nombre_proyecto'].strip(' “”\"')}”"
                    )
                elif up.startswith("TIEMPO DE DURACIÓN") and datos.get("duracion"):
                    _set_paragraph_text_preserve_style(
                        p, f"TIEMPO DE DURACIÓN          : {datos['duracion'].strip()}"
                    )
                elif up.startswith("EDAD Y SECCIÓN") and datos.get("edad_seccion"):
                    _set_paragraph_text_preserve_style(
                        p, f"EDAD Y SECCIÓN                    : {datos['edad_seccion'].strip()}"
                    )
                elif up.startswith("DOCENTE") and datos.get("docente"):
                    _set_paragraph_text_preserve_style(
                        p, f"DOCENTE          : {datos['docente'].strip()}"
                    )
                elif up.startswith("DIRECTORA") and datos.get("directora"):
                    _set_paragraph_text_preserve_style(
                        p, f"DIRECTORA          : {datos['directora'].strip()}"
                    )

    # 1. Actualizar tabla III-PROPÓSITOS DE APRENDIZAJE con los nuevos datos generados
    _update_propositos_table(children, sesiones)

    # 2. Actualizar tabla PROYECCIÓN DE ACTIVIDADES
    found_proy = False
    proy_tbl = None
    for el in children:
        if el.tag == qn("w:p") and "PROYECCIÓN DE ACTIVIDADES" in _el_text(el).upper():
            found_proy = True
            continue
        if found_proy and el.tag == qn("w:tbl"):
            proy_tbl = el
            break

    if proy_tbl is not None and proyeccion:
        rows = proy_tbl.findall(qn("w:tr"))
        if len(rows) >= 2:
            tpl_date_row = copy.deepcopy(rows[0])
            tpl_act_row = copy.deepcopy(rows[1])
            for r in rows:
                proy_tbl.remove(r)

            for start in range(0, len(proyeccion), 5):
                chunk = proyeccion[start : start + 5]
                r_date = copy.deepcopy(tpl_date_row)
                r_act = copy.deepcopy(tpl_act_row)
                d_cells = r_date.findall(qn("w:tc"))
                a_cells = r_act.findall(qn("w:tc"))

                for i in range(min(5, len(d_cells), len(a_cells))):
                    if i < len(chunk):
                        item = chunk[i]
                        _set_cell_multiline_preserve_style(d_cells[i], item.get("fecha", ""))
                        titulo = (item.get("titulo") or "").strip()
                        taller = (item.get("taller") or "").strip()
                        cell_txt = f"{titulo}\n\nTaller: {taller}" if taller else titulo
                        _set_cell_multiline_preserve_style(a_cells[i], cell_txt)
                    else:
                        _set_cell_multiline_preserve_style(d_cells[i], "")
                        _set_cell_multiline_preserve_style(a_cells[i], "")

                proy_tbl.append(r_date)
                proy_tbl.append(r_act)

    # 3. Actualizar párrafos de II. SITUACIÓN SIGNIFICATIVA
    if situacion_significativa and situacion_significativa.strip():
        sit_idx_start = None
        sit_idx_end = None
        for idx, el in enumerate(children):
            if el.tag == qn("w:p"):
                u = _el_text(el).upper()
                if "SITUACIÓN SIGNI" in u or "SITUACION SIGNI" in u:
                    sit_idx_start = idx + 1
                elif sit_idx_start is not None and ("PROPÓSITOS DE APRENDIZAJE" in u or "PROPOSITOS DE APRENDIZAJE" in u):
                    sit_idx_end = idx
                    break
        if sit_idx_start is not None and sit_idx_end is not None and sit_idx_end > sit_idx_start:
            sample_p = None
            for idx in range(sit_idx_start, sit_idx_end):
                if children[idx].tag == qn("w:p") and _el_text(children[idx]):
                    sample_p = copy.deepcopy(children[idx])
                    break
            if sample_p is not None:
                anchor_el = children[sit_idx_end]
                for idx in range(sit_idx_start, sit_idx_end):
                    if children[idx].tag == qn("w:p"):
                        # Keep decorative drawings if any paragraph has an embedded picture
                        if len(children[idx].findall(".//" + qn("w:drawing"))) == 0:
                            body.remove(children[idx])
                for para_text in [p.strip() for p in situacion_significativa.split("\n\n") if p.strip()]:
                    new_p = copy.deepcopy(sample_p)
                    _set_paragraph_text_preserve_style(new_p, para_text)
                    anchor_el.addprevious(new_p)

    children = list(body)

    # 4. Localizar el primer bloque "DESARROLLO DE LAS ACTIVIDADES DE APRENDIZAJE"
    dev_start_idx = None
    for idx, el in enumerate(children):
        if el.tag == qn("w:p") and "DESARROLLO DE LAS ACTIVIDADES" in _el_text(el).upper():
            dev_start_idx = idx
            break

    if dev_start_idx is None:
        raise ValueError("La plantilla no contiene la sección 'DESARROLLO DE LAS ACTIVIDADES DE APRENDIZAJE'.")

    tpl_title_p = copy.deepcopy(children[dev_start_idx])
    tpl_date_p = None
    tpl_t1 = None
    tpl_t2 = None
    tpl_t3 = None

    for el in children[dev_start_idx + 1 :]:
        if el.tag == qn("w:p") and tpl_date_p is None and _el_text(el):
            tpl_date_p = copy.deepcopy(el)
        elif el.tag == qn("w:tbl"):
            if tpl_t1 is None:
                tpl_t1 = copy.deepcopy(el)
            elif tpl_t2 is None:
                tpl_t2 = copy.deepcopy(el)
            elif tpl_t3 is None:
                tpl_t3 = copy.deepcopy(el)
                break

    if tpl_t1 is None or tpl_t2 is None or tpl_t3 is None:
        raise ValueError("No se encontraron las 3 tablas de plantilla de sesión en el documento Word.")

    if tpl_date_p is None:
        tpl_date_p = copy.deepcopy(tpl_title_p)

    sect_pr = body.find(qn("w:sectPr"))
    for el in list(body)[dev_start_idx:]:
        if el is sect_pr:
            continue
        body.remove(el)

    def _append_to_body(el):
        if sect_pr is not None:
            sect_pr.addprevious(el)
        else:
            body.append(el)

    student_names = [s.strip() for s in (estudiantes or []) if s and s.strip()]
    total_student_rows = max(len(student_names), 10)

    # 5. Clonar las 3 tablas oficiales para cada sesión exportada
    for s_idx, sesion in enumerate(sesiones):
        if s_idx > 0:
            _append_to_body(_make_page_break_paragraph())

        p_title = copy.deepcopy(tpl_title_p)
        _set_paragraph_text_preserve_style(
            p_title, f"DESARROLLO DE LAS ACTIVIDADES DE APRENDIZAJE N° {num_eda}"
        )
        _append_to_body(p_title)

        raw_fecha_txt = (sesion.get("fecha") or "").strip().upper()
        full_fecha_txt = _expand_date_with_month(raw_fecha_txt, datos.get("duracion", ""))
        p_date = copy.deepcopy(tpl_date_p)
        _set_paragraph_text_preserve_style(p_date, full_fecha_txt)
        _append_to_body(p_date)

        # Tabla 1: 9 columnas (Matriz de Propósitos de la Sesión)
        t1 = copy.deepcopy(tpl_t1)
        t1_rows = t1.findall(qn("w:tr"))
        if len(t1_rows) >= 2:
            cells = t1_rows[1].findall(qn("w:tc"))
            values_t1 = [
                sesion.get("titulo", ""),
                sesion.get("proposito", ""),
                sesion.get("area", ""),
                sesion.get("competencia", ""),
                sesion.get("estandar", ""),
                sesion.get("capacidades", ""),
                sesion.get("desempeno", ""),
                sesion.get("criterio_evaluacion", ""),
                sesion.get("evidencias", ""),
            ]
            for c_i, val in enumerate(values_t1):
                if c_i < len(cells):
                    _set_cell_multiline_preserve_style(cells[c_i], str(val or ""))
        _append_to_body(t1)
        _append_to_body(_make_empty_paragraph())

        # Tabla 2: 3 columnas (FECHA | SECUENCIA DIDÁCTICA | RECURSOS)
        t2 = copy.deepcopy(tpl_t2)
        t2_rows = t2.findall(qn("w:tr"))
        if len(t2_rows) >= 2:
            cells2 = t2_rows[1].findall(qn("w:tc"))
            if len(cells2) >= 3:
                # En la columna angosta FECHA, colocar cada palabra en su línea como en la plantilla (ej. LUNES\n12\nDE\nOCTUBRE)
                fecha_vertical = "\n".join(full_fecha_txt.split()) if full_fecha_txt else ""
                _set_cell_multiline_preserve_style(cells2[0], fecha_vertical)
                _set_secuencia_didactica_cell_preserve_template(
                    cells2[1],
                    str(sesion.get("secuencia_didactica", "") or ""),
                )
                _set_cell_multiline_preserve_style(
                    cells2[2], str(sesion.get("recursos", "") or "")
                )
        _append_to_body(t2)
        _append_to_body(_make_empty_paragraph())

        # Tabla 3: Lista de Cotejo (Competencia, Criterios, Estudiantes)
        t3 = copy.deepcopy(tpl_t3)
        t3_rows = t3.findall(qn("w:tr"))
        if len(t3_rows) >= 5:
            r0_cells = t3_rows[0].findall(qn("w:tc"))
            if len(r0_cells) >= 2:
                _set_cell_multiline_preserve_style(r0_cells[1], str(sesion.get("competencia", "") or ""))
            r1_cells = t3_rows[1].findall(qn("w:tc"))
            if len(r1_cells) >= 2:
                _set_cell_multiline_preserve_style(
                    r1_cells[1], str(sesion.get("criterio_evaluacion", "") or "")
                )

            tpl_student_row = copy.deepcopy(t3_rows[4])
            for old_r in t3_rows[4:]:
                t3.remove(old_r)

            for st_i in range(total_student_rows):
                st_row = copy.deepcopy(tpl_student_row)
                st_cells = st_row.findall(qn("w:tc"))
                if len(st_cells) >= 2:
                    _set_cell_multiline_preserve_style(st_cells[0], f"{st_i + 1:02d}")
                    st_name = student_names[st_i] if st_i < len(student_names) else ""
                    _set_cell_multiline_preserve_style(st_cells[1], st_name)
                    for rest_c in st_cells[2:]:
                        _set_cell_multiline_preserve_style(rest_c, "")
                t3.append(st_row)

        _append_to_body(t3)

    out = io.BytesIO()
    doc.save(out)
    return out.getvalue()
