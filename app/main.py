"""
Servidor local FastAPI para el Asistente IA de Experiencias de Aprendizaje (Educación Inicial).
Optimizado con streaming en tiempo real y pre-carga de modelo en RAM.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, Response, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.curriculum import list_competencias_summary
from app.docx_service import (
    build_eda_docx,
    get_default_template_path,
    parse_eda_docx,
)
from app.ollama_service import (
    _contextual_taller_for_title,
    ensure_ollama_running,
    generate_session_with_ollama,
    generate_situacion_with_ollama,
    get_groq_api_key,
    is_ollama_running,
    list_models,
    save_local_config,
    stream_session_with_ollama,
    warmup_model,
)

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(
    title="Asistente IA de Educación Inicial (EDA + Ollama)",
    version="1.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class GenerateSessionRequest(BaseModel):
    titulo: str = Field(..., min_length=2)
    fecha: str = ""
    taller: str = ""
    edad: str = "4 años"
    nombre_proyecto: str = ""
    situacion_significativa: str = ""
    competencia_id: Optional[str] = None
    model: str = "instant:minedu"
    variant: int = 0


class GenerateSituacionRequest(BaseModel):
    nombre_proyecto: str
    edad: str = "4 años"
    titulos: List[str] = []
    model: str = "instant:minedu"
    variant: int = 0


class GenerateTallerRequest(BaseModel):
    taller: str
    edad: str = "4 años"
    variant: int = 0


class WarmupRequest(BaseModel):
    model: str = "educa-rapido:latest"


class ExportDocxRequest(BaseModel):
    datos: Dict[str, str]
    situacion_significativa: str = ""
    proyeccion: List[Dict[str, Any]] = []
    sesiones: List[Dict[str, Any]] = []
    estudiantes: List[str] = []


@app.middleware("http")
async def disable_static_cache(request, call_next):
    response = await call_next(request)
    if request.url.path == "/" or request.url.path.startswith("/static"):
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
    return response


@app.get("/api/health")
def health() -> Dict[str, Any]:
    running = is_ollama_running(timeout=0.5)
    models = list_models()
    tpl = get_default_template_path()
    return {
        "ok": True,
        "ollama_running": running,
        "models": models,
        "default_template_exists": tpl.exists(),
        "default_template_name": tpl.name,
        "competencias": list_competencias_summary(),
    }


@app.post("/api/warmup")
async def api_warmup(req: WarmupRequest) -> Dict[str, Any]:
    ok = await warmup_model(req.model)
    return {"ok": ok}


@app.get("/api/template/default")
def load_default_template() -> Dict[str, Any]:
    tpl = get_default_template_path()
    if not tpl.exists():
        raise HTTPException(status_code=404, detail="No se encontró la plantilla Word por defecto.")
    with open(tpl, "rb") as f:
        raw = f.read()
    parsed = parse_eda_docx(raw)
    parsed["filename"] = tpl.name
    return parsed


@app.post("/api/template/upload")
async def upload_template(file: UploadFile = File(...)) -> Dict[str, Any]:
    if not file.filename or not file.filename.lower().endswith(".docx"):
        raise HTTPException(status_code=400, detail="Por favor sube un archivo Word (.docx).")
    raw = await file.read()
    try:
        parsed = parse_eda_docx(raw)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"No se pudo leer el archivo Word: {exc}")
    parsed["filename"] = file.filename
    return parsed


@app.post("/api/generate/session")
async def api_generate_session(req: GenerateSessionRequest) -> Dict[str, Any]:
    try:
        result = await generate_session_with_ollama(
            titulo=req.titulo.strip(),
            fecha=req.fecha.strip(),
            taller=req.taller.strip(),
            edad=req.edad.strip() or "4 años",
            nombre_proyecto=req.nombre_proyecto.strip(),
            situacion_significativa=req.situacion_significativa.strip(),
            competencia_id=req.competencia_id or None,
            model=req.model or "instant:minedu",
            variant=req.variant,
        )
        return {"ok": True, "sesion": result}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Error al generar sesión: {exc}")


@app.post("/api/generate/session/stream")
async def api_stream_session(req: GenerateSessionRequest):
    gen = stream_session_with_ollama(
        titulo=req.titulo.strip(),
        fecha=req.fecha.strip(),
        taller=req.taller.strip(),
        edad=req.edad.strip() or "4 años",
        nombre_proyecto=req.nombre_proyecto.strip(),
        situacion_significativa=req.situacion_significativa.strip(),
        competencia_id=req.competencia_id or None,
        model=req.model or "instant:minedu",
        variant=req.variant,
    )
    return StreamingResponse(gen, media_type="application/x-ndjson")


@app.post("/api/generate/situacion")
async def api_generate_situacion(req: GenerateSituacionRequest) -> Dict[str, Any]:
    try:
        texto = await generate_situacion_with_ollama(
            nombre_proyecto=req.nombre_proyecto.strip(),
            edad=req.edad.strip() or "4 años",
            titulos=req.titulos,
            model=req.model or "instant:minedu",
            variant=req.variant,
        )
        return {"ok": True, "situacion_significativa": texto}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Error al generar situación significativa: {exc}")


@app.post("/api/generate/taller")
async def api_generate_taller(req: GenerateTallerRequest) -> Dict[str, Any]:
    t_name = (req.taller or "").strip()
    if not t_name:
        raise HTTPException(status_code=400, detail="Escribe primero el título del Taller.")
    res = _contextual_taller_for_title(t_name, edad=req.edad.strip() or "4 años", variant=req.variant)
    return {"ok": True, "taller": t_name, **res}


@app.post("/api/export/docx")
def api_export_docx(req: ExportDocxRequest):
    if not req.sesiones:
        raise HTTPException(status_code=400, detail="Genera al menos una sesión antes de exportar el Word.")
    try:
        docx_bytes = build_eda_docx(
            datos=req.datos,
            situacion_significativa=req.situacion_significativa,
            proyeccion=req.proyeccion,
            sesiones=req.sesiones,
            estudiantes=req.estudiantes,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Error al construir el archivo Word: {exc}")

    if len(req.sesiones) == 1:
        s0 = req.sesiones[0]
        f_str = (s0.get("fecha") or "DIA").strip()
        t_str = (s0.get("titulo") or "SESION").strip()
        raw_label = f"{f_str}_{t_str}"
    else:
        raw_label = req.datos.get("nombre_proyecto") or "EDA_GENERADA"

    safe_name = re.sub(r"[^A-Za-z0-9ÁÉÍÓÚÑáéíóúñ _-]+", "", raw_label).strip() or "EDA_GENERADA"
    safe_name = re.sub(r"\s+", "_", safe_name)[:65]
    filename = f"EDA_{safe_name}.docx"

    return Response(
        content=docx_bytes,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/")
def serve_index():
    index_file = STATIC_DIR / "index.html"
    if not index_file.exists():
        raise HTTPException(status_code=404, detail="Interfaz web no encontrada.")
    return FileResponse(index_file)
