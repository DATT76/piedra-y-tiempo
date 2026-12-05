import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { VitePWA } from "vite-plugin-pwa";

/**
 * mode "production" (default) -> web / GitHub Pages (base /piedra-y-tiempo/, PWA + offline cache)
 * mode "native"  -> Capacitor (dist-native, base "/", no service worker)
 * mode "desktop" -> Electron   (dist-desktop, base "./", no service worker)
 */
export default defineConfig(({ mode }) => {
  const native = mode === "native";
  const desktop = mode === "desktop";
  const web = !native && !desktop;
  return {
    base: desktop ? "./" : native ? "/" : process.env.PAGES_BASE ?? "/piedra-y-tiempo/",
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
      react(),
      web &&
        VitePWA({
          registerType: "autoUpdate",
          injectRegister: "auto",
          includeAssets: ["favicon.svg", "apple-touch-icon.png"],
          manifest: {
            name: "Piedra y Tiempo – La Rioja",
            short_name: "Piedra y Tiempo",
            description: "Mapa del patrimonio medieval y moderno de La Rioja (siglos V–XVIII).",
            lang: "es",
            theme_color: "#2e1625",
            background_color: "#f5f2ed",
            display: "standalone",
            orientation: "any",
            icons: [
              { src: "icon-192.png", sizes: "192x192", type: "image/png" },
              { src: "icon-512.png", sizes: "512x512", type: "image/png" },
              { src: "icon-maskable-512.png", sizes: "512x512", type: "image/png", purpose: "maskable" },
            ],
          },
          workbox: {
            globPatterns: ["**/*.{js,css,html,svg,png,woff2,json}"],
            maximumFileSizeToCacheInBytes: 4 * 1024 * 1024,
            navigateFallback: "index.html",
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
