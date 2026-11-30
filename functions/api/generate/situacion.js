import { generateSituacionEdge } from "../../_educaEngine.js";

export async function onRequestPost(context) {
  try {
    const body = await context.request.json();
    const situacion_significativa = generateSituacionEdge({
      nombre_proyecto: body.nombre_proyecto || "",
      edad: body.edad || "4 años",
      titulos: body.titulos || [],
      variant: body.variant || 0,
    });
    return new Response(JSON.stringify({ ok: true, situacion_significativa }), {
      status: 200,
      headers: {
        "Content-Type": "application/json; charset=utf-8",
        "Cache-Control": "no-store",
      },
    });
  } catch (err) {
    return new Response(
      JSON.stringify({ detail: `Error al generar situación significativa: ${err.message}` }),
      {
        status: 500,
        headers: { "Content-Type": "application/json; charset=utf-8" },
      }
    );
  }
}
