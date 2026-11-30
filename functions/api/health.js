import { COMPETENCIAS_SUMMARY } from "../_educaEngine.js";

export async function onRequestGet() {
  return new Response(
    JSON.stringify({
      ok: true,
      ollama_running: true,
      models: [
        {
          name: "instant:minedu",
          size_gb: 0.0,
          label: "⚡ Instantáneo MINEDU — Sin espera (0.1 seg · Cloud Edge)",
        },
      ],
      default_template_exists: true,
      default_template_name: "EDA TODOS JUNTOS APRENDEMOS Y CELEBRAMOS.docx",
      competencias: COMPETENCIAS_SUMMARY,
    }),
    {
      status: 200,
      headers: {
        "Content-Type": "application/json; charset=utf-8",
        "Cache-Control": "no-store",
      },
    }
  );
}
