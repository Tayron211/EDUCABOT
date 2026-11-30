import { generateSessionEdge } from "../../_educaEngine.js";

export async function onRequestPost(context) {
  try {
    const body = await context.request.json();
    const sesion = generateSessionEdge({
      titulo: body.titulo || "",
      fecha: body.fecha || "",
      taller: body.taller || "",
      edad: body.edad || "4 años",
      nombre_proyecto: body.nombre_proyecto || "",
      competencia_id: body.competencia_id || null,
      variant: body.variant || 0,
    });
    return new Response(JSON.stringify({ ok: true, sesion }), {
      status: 200,
      headers: {
        "Content-Type": "application/json; charset=utf-8",
        "Cache-Control": "no-store",
      },
    });
  } catch (err) {
    return new Response(
      JSON.stringify({ detail: `Error al generar sesión: ${err.message}` }),
      {
        status: 500,
        headers: { "Content-Type": "application/json; charset=utf-8" },
      }
    );
  }
}
