import { DEFAULT_TEMPLATE_PARSED } from "../../_educaEngine.js";

export async function onRequestGet() {
  return new Response(JSON.stringify(DEFAULT_TEMPLATE_PARSED), {
    status: 200,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
    },
  });
}
