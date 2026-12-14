import type { IncomingMessage, ServerResponse } from "node:http";
import { defineConfig, type Connect, type ViteDevServer, type PreviewServer } from "vite";
import react from "@vitejs/plugin-react";
import { VitePWA } from "vite-plugin-pwa";
import { readFileSync } from "node:fs";
import { homeBody, homeHead } from "./scripts/seo-lib.mjs";

/** Portada: <head> SEO (título, descripción, canonical, hreflang, OG, JSON-LD) y enlaces rastreables. Solo en la build web; nativa y escritorio llevan un título simple. */
function seoHtml(web: boolean, base: string) {
  const total = (JSON.parse(readFileSync("src/data/pieces.json", "utf8")).pieces as unknown[]).length;
  return {
    name: "seo-html",
    transformIndexHtml(html: string) {
      return html
        .replace("<!--SEO_HEAD-->", () => (web ? homeHead("es", total) : '<title>Piedra y Tiempo – La Rioja</title>\n    <meta name="description" content="Mapa del patrimonio de La Rioja de los siglos V al XVIII." />'))
        .replace("<!--SEO_BODY-->", () => (web ? homeBody("es", total, base) : ""));
    },
  };
}

/** /piedra-y-tiempo (sin barra) → /piedra-y-tiempo/ para que iconos y rutas no resuelvan en la raíz. */
function redirectBareBase(base: string) {
  const bare = base.endsWith("/") ? base.slice(0, -1) : base;
  if (!bare.startsWith("/") || bare === "") return null;
  const middleware: Connect.NextHandleFunction = (req: IncomingMessage, res: ServerResponse, next: Connect.NextFunction) => {
    const url = req.url ?? "";
    const q = url.indexOf("?");
    const path = q === -1 ? url : url.slice(0, q);
    const qs = q === -1 ? "" : url.slice(q);
    if (path === bare) {
      res.statusCode = 301;
      res.setHeader("Location", `${bare}/${qs}`);
      res.end();
      return;
    }
    next();
  };
  const attach = (server: ViteDevServer | PreviewServer) => {
    server.middlewares.use(middleware);
  };
  return {
    name: "redirect-bare-base",
    configureServer: attach,
    configurePreviewServer: attach,
  };
}

/**
 * mode "production" (default) -> web / GitHub Pages (base /piedra-y-tiempo/, PWA + offline cache)
 * mode "native"  -> Capacitor (dist-native, base "/", no service worker)
 * mode "desktop" -> Electron   (dist-desktop, base "./", no service worker)
 */
export default defineConfig(({ mode }) => {
  const native = mode === "native";
  const desktop = mode === "desktop";
  const web = !native && !desktop;
  const base = desktop ? "./" : native ? "/" : process.env.PAGES_BASE ?? "/piedra-y-tiempo/";
  return {
    base,
    define: {
      "import.meta.env.VITE_TARGET": JSON.stringify(desktop ? "desktop" : native ? "native" : "web"),
    },
    build: {
      outDir: desktop ? "dist-desktop" : native ? "dist-native" : "dist",
      emptyOutDir: true,
      target: ["es2022", "safari15", "chrome100"],
      chunkSizeWarningLimit: 1500,
    },
    plugins: [
      web && redirectBareBase(base),
      seoHtml(web, base),
      react(),
      web &&
        VitePWA({
          registerType: "autoUpdate",
          injectRegister: "auto",
          includeAssets: [
            "favicon.svg",
            "favicon-32.png",
            "apple-touch-icon.png",
            "apple-touch-icon-167.png",
            "apple-touch-icon-152.png",
            "icon-192.png",
            "icon-512.png",
            "icon-maskable-512.png",
          ],
          manifest: {
            name: "Piedra y Tiempo – La Rioja",
            short_name: "Piedra y Tiempo",
            description: "Mapa del patrimonio medieval y moderno de La Rioja (siglos V–XVIII).",
            lang: "es",
            theme_color: "#2e1625",
            background_color: "#f5f2ed",
            display: "standalone",
            orientation: "any",
            start_url: base,
            scope: base,
            icons: [
              { src: `${base}icon-192.png`, sizes: "192x192", type: "image/png", purpose: "any" },
              { src: `${base}icon-512.png`, sizes: "512x512", type: "image/png", purpose: "any" },
              { src: `${base}icon-maskable-512.png`, sizes: "512x512", type: "image/png", purpose: "maskable" },
            ],
          },
          workbox: {
            // cacheId nuevo para no reutilizar la precache de iconos antiguos.
            cacheId: "piedra-y-tiempo-v2",
            cleanupOutdatedCaches: true,
            globPatterns: ["**/*.{js,css,html,svg,png,woff2,json}"],
            maximumFileSizeToCacheInBytes: 4 * 1024 * 1024,
            navigateFallback: "index.html",
            // Las páginas índice y el sitemap son archivos estáticos propios: el service worker no debe sustituirlos por la app.
            navigateFallbackDenylist: [/\/(lugares|places|lieux)\//, /\.(xml|txt)$/],
            runtimeCaching: [
              {
                // Vector tiles, style, fonts and sprites (OpenFreeMap): kept for offline use.
                urlPattern: /^https:\/\/tiles\.openfreemap\.org\//,
                handler: "CacheFirst",
                options: {
                  cacheName: "map-tiles",
                  expiration: { maxEntries: 5000, maxAgeSeconds: 60 * 60 * 24 * 30 },
                  cacheableResponse: { statuses: [0, 200] },
                },
              },
              {
                urlPattern: /^https:\/\/(upload|thumb)\.wikimedia\.org\//,
                handler: "CacheFirst",
                options: {
                  cacheName: "commons-photos",
                  expiration: { maxEntries: 400, maxAgeSeconds: 60 * 60 * 24 * 60 },
                  cacheableResponse: { statuses: [0, 200] },
                },
              },
            ],
          },
        }),
    ].filter(Boolean),
  };
});
