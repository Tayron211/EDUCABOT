import { contextualTallerForTitle } from "../../_educaEngine.js";

export async function onRequestPost(context) {
  try {
    const body = await context.request.json();
    const tName = String(body.taller || "").trim();
    if (!tName) {
      return new Response(
        JSON.stringify({ detail: "Escribe primero el título del Taller." }),
        { status: 400, headers: { "Content-Type": "application/json; charset=utf-8" } }
      );
    }
    const res = contextualTallerForTitle(tName, body.edad || "4 años", body.variant || 0);
    return new Response(
      JSON.stringify({ ok: true, taller: tName, ...res }),
      {
        status: 200,
        headers: {
          "Content-Type": "application/json; charset=utf-8",
          "Cache-Control": "no-store",
        },
      }
    );
  } catch (err) {
    return new Response(
      JSON.stringify({ detail: `Error al generar taller: ${err.message}` }),
      { status: 500, headers: { "Content-Type": "application/json; charset=utf-8" } }
    );
  }
}
