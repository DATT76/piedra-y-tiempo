// Contador anónimo de visitas, sin cookies ni almacenamiento local y sin guardar la IP.
// Solo cuenta cuando el mapa se abre desde caminosyecosdelarioja.com/piedra-y-tiempo/
// (no en las apps nativas, ni en github.io, ni en desarrollo).
const ENDPOINT = "https://celr-mail.caminosyecosdelarioja.workers.dev/api/hit";

export function countVisit(): void {
  try {
    const h = location.hostname;
    if (h !== "caminosyecosdelarioja.com" && h !== "www.caminosyecosdelarioja.com") return;
    const pv: { type: "pageview"; path: string; ref?: string; utm_source?: string } = {
      type: "pageview",
      path: location.pathname,
    };
    try {
      if (document.referrer) pv.ref = new URL(document.referrer).origin;
    } catch {
      /* sin referente */
    }
    try {
      const u = new URLSearchParams(location.search).get("utm_source");
      if (u) pv.utm_source = u.slice(0, 60);
    } catch {
      /* sin utm */
    }
    const body = JSON.stringify(pv);
    if (navigator.sendBeacon && navigator.sendBeacon(ENDPOINT, new Blob([body], { type: "text/plain" }))) return;
    void fetch(ENDPOINT, {
      method: "POST",
      body,
      keepalive: true,
      mode: "cors",
      credentials: "omit",
      headers: { "Content-Type": "text/plain" },
    }).catch(() => {});
  } catch {
    /* el contador nunca debe romper el mapa */
  }
}
