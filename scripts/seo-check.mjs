// Comprobación local del SEO: node scripts/seo-check.mjs [http://localhost:4173/piedra-y-tiempo/]  (requiere vite preview y Chromium de Playwright)
import { chromium } from "playwright";
import fs from "node:fs";
const root = process.argv[2] || "http://localhost:4173/piedra-y-tiempo/";
const shots = process.env.SHOTS || "/tmp/pyt-shots";
fs.mkdirSync(shots, { recursive: true });
const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"] });
let failed = 0;
const check = (l, c, x) => { if (!c) failed++; console.log(c ? "ok  " : "FAIL", l, x ?? ""); };
const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 }, locale: "es-ES" });
const page = await ctx.newPage();
await page.addInitScript(() => { localStorage.setItem("pyt-cover", "1"); localStorage.setItem("pyt-guide", "1"); sessionStorage.setItem("pyt-rotate", "1"); });
const path = () => new URL(page.url()).pathname + new URL(page.url()).hash;
const ficha = () => page.locator("[data-testid=ficha] h2").first().textContent({ timeout: 8000 }).catch(() => null);

// 1. Enlace directo a un lugar (ES)
await page.goto(root + "lugar/castillo-de-aguas-mansas/");
check("ES: abre la ficha", (await ficha()) === "Castillo de Aguas Mansas");
check("ES: título", (await page.title()).startsWith("Castillo de Aguas Mansas – Agoncillo"), await page.title());
check("ES: URL intacta", path().endsWith("/lugar/castillo-de-aguas-mansas/"), path());
await page.waitForTimeout(2500);
await page.screenshot({ path: shots + "/1-lugar-es.png" });
// 2. Cerrar la ficha -> portada, URL de inicio; atrás -> ficha
await page.locator("[data-testid=ficha] button", { hasText: "Volver" }).first().click();
await page.waitForTimeout(800);
check("cerrar: sin ficha", (await ficha()) === null);
check("cerrar: URL de inicio", path() === "/piedra-y-tiempo/", path());
await page.screenshot({ path: shots + "/2-cerrada.png" });
await page.goBack();
await page.waitForTimeout(500);
check("atrás: vuelve la ficha", (await ficha()) === "Castillo de Aguas Mansas", path());
// 3. Abrir desde el listado -> URL con slug
await page.locator("[data-testid=ficha] button", { hasText: "Volver" }).first().click();
await page.locator("[data-testid=panel] li button, [data-testid=panel] li a").first().click();
await page.waitForTimeout(600);
check("listado: URL /lugar/<slug>/", /\/piedra-y-tiempo\/lugar\/[a-z0-9-]+\/$/.test(path()), path());
// 4. Enlace antiguo con hash -> se convierte en ruta limpia
await page.goto(root + "#/p/Q5050358");
await page.waitForTimeout(1500);
check("hash antiguo: ficha", (await ficha()) === "Castillo de Aguas Mansas");
check("hash antiguo: URL reescrita", path().endsWith("/lugar/castillo-de-aguas-mansas/"), path());
// 5. Inglés y cambio de idioma
await page.goto(root + "en/place/castillo-de-aguas-mansas/");
check("EN: ficha", (await ficha()) === "Castillo de Aguas Mansas");
check("EN: html lang", (await page.getAttribute("html", "lang")) === "en");
await page.waitForTimeout(2000);
await page.screenshot({ path: shots + "/3-lugar-en.png" });
await page.locator(".langs button", { hasText: "FR" }).click();
await page.waitForTimeout(500);
check("FR: URL cambia al idioma", path().endsWith("/fr/lieu/castillo-de-aguas-mansas/"), path());
// 6. Créditos y portada sin romper
await page.goto(root);
await page.waitForTimeout(1500);
await page.locator("a.info").click();
await page.waitForTimeout(500);
check("créditos: hash", path().endsWith("#/creditos"), path());
await page.screenshot({ path: shots + "/4-creditos.png" });
// 7. Portadas EN y rutas inexistentes
await page.goto(root + "en/");
check("EN home: lang", (await page.getAttribute("html", "lang")) === "en");
const r404 = await page.goto(root + "lugar/no-existe/");
await page.waitForTimeout(800);
console.log("info: /lugar/no-existe/ ->", r404?.status(), (await ficha()) ?? "sin ficha (portada)");
await browser.close();
console.log(failed ? "FALLOS: " + failed : "TODO OK");
process.exit(failed ? 1 : 0);
