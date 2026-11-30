/* Motor local en el navegador para Cloudflare Pages (educa.pages.dev).
   En localhost se usa el servidor FastAPI; en cualquier otro dominio se atienden las rutas /api/* aquí. */
(function () {
  var h = location.hostname;
  if (h === "127.0.0.1" || h === "localhost") return;
  var E = window.EDUCA_ENGINE;
  if (!E) return;
  var orig = window.fetch.bind(window);
  function json(o, s) {
    return new Response(JSON.stringify(o), {
      status: s || 200,
      headers: { "Content-Type": "application/json; charset=utf-8" },
    });
  }
  window.fetch = async function (input, init) {
    var url = typeof input === "string" ? input : input.url;
    var path = new URL(url, location.href).pathname;
    if (path.indexOf("/api/") !== 0) return orig(input, init);
    var body = {};
    try {
      body = JSON.parse((init && init.body) || "{}");
    } catch (e) {}
    try {
      if (path === "/api/health") {
        return json({
          ok: true,
          ollama_running: true,
          models: [{ name: "instant:minedu", size_gb: 0, label: "⚡ Instantáneo MINEDU — Sin espera (Web)" }],
          default_template_exists: true,
          default_template_name: "EDA TODOS JUNTOS APRENDEMOS Y CELEBRAMOS.docx",
          competencias: E.COMPETENCIAS_SUMMARY,
        });
      }
      if (path === "/api/warmup") return json({ ok: true });
      if (path === "/api/template/default") return json(E.DEFAULT_TEMPLATE_PARSED);
      if (path === "/api/generate/session") {
        return json({ ok: true, sesion: E.generateSessionEdge(body) });
      }
      if (path === "/api/generate/session/stream") {
        var ses = E.generateSessionEdge(body);
        return new Response(JSON.stringify({ type: "done", elapsed: 0.01, sesion: ses }) + "\n", {
          status: 200,
          headers: { "Content-Type": "application/x-ndjson" },
        });
      }
      if (path === "/api/generate/situacion") {
        return json({ ok: true, situacion_significativa: E.generateSituacionEdge(body) });
      }
      if (path === "/api/generate/taller") {
        var t = String(body.taller || "").trim();
        if (!t) return json({ detail: "Escribe primero el título del Taller." }, 400);
        var r = E.contextualTallerForTitle(t, body.edad || "4 años", body.variant || 0);
        return json(Object.assign({ ok: true, taller: t }, r));
      }
    } catch (err) {
      return json({ detail: String(err && err.message ? err.message : err) }, 500);
    }
    // /api/export/docx y /api/template/upload: la app usa el motor Word del navegador
    return json({ detail: "Procesado en el navegador" }, 404);
  };
})();
