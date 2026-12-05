// Capturas headless: portada, guía, mapa, ficha y comprobación de límites del mapa.
// Uso: node scripts/capturas.mjs [url] [carpeta]
import { chromium } from "playwright";
const url = process.argv[2] || "http://localhost:4173/piedra-y-tiempo/";
const out = process.argv[3] || "/workspace/piedra-y-tiempo-capturas";
const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
const res = {};
for (const [label, vp] of [["movil", { width: 390, height: 844 }], ["escritorio", { width: 1280, height: 800 }]]) {
  const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 2, locale: "es-ES", permissions: ["geolocation"], geolocation: { latitude: 40.4168, longitude: -3.7038 } });
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  await page.goto(url + "?debug", { waitUntil: "load" });
  await page.waitForSelector('[data-testid="cover"]');
  await page.waitForTimeout(2600);
  await page.screenshot({ path: `${out}/01-portada-${label}.png` });
  // idioma EN en la portada
  await page.locator(".cover .langs button", { hasText: "EN" }).click();
  await page.waitForTimeout(300);
  await page.screenshot({ path: `${out}/01b-portada-en-${label}.png` });
  await page.locator(".cover .langs button", { hasText: "ES" }).click();
  await page.click('[data-testid="cover-go"]');
  await page.waitForSelector('[data-testid="guide"]');
  await page.waitForTimeout(700);
  await page.screenshot({ path: `${out}/02-guia-1-${label}.png` });
  for (let i = 0; i < 4; i++) { await page.locator(".guide-foot .btn.primary").click(); await page.waitForTimeout(450); }
  await page.screenshot({ path: `${out}/02-guia-5-${label}.png` });
  await page.locator(".guide-foot .btn.primary").click(); // Empezar
  await page.waitForFunction(() => document.body.dataset.mapReady === "1", null, { timeout: 60000 });
  await page.waitForTimeout(4000);
  await page.screenshot({ path: `${out}/03-mapa-${label}.png` });
  // límites del mapa: intentar salir de La Rioja (Madrid, Pamplona, Burgos) y alejar al máximo
  const lim = await page.evaluate(async () => {
    const m = window.__pytMap;
    const out = [];
    for (const [name, c, z] of [["Madrid", [-3.70, 40.42], 3], ["Pamplona", [-1.64, 42.82], 8], ["Burgos", [-3.7, 42.34], 8], ["Zaragoza", [-0.88, 41.65], 10], ["Rioja-minZoom", [-2.4, 42.3], 1]]) {
      m.jumpTo({ center: c, zoom: z });
      await new Promise((r) => setTimeout(r, 400));
      const b = m.getBounds();
      out.push({ name, zoom: +m.getZoom().toFixed(2), center: m.getCenter().toArray().map((v) => +v.toFixed(3)), sw: b.getSouthWest().toArray().map((v) => +v.toFixed(3)), ne: b.getNorthEast().toArray().map((v) => +v.toFixed(3)) });
    }
    m.jumpTo({ center: [-2.45, 42.3], zoom: 9 });
    return out;
  });
  res[label + "-limites"] = lim;
  await page.waitForTimeout(800);
  // Cerca de mí desde Madrid (fuera de La Rioja)
  await page.locator("button", { hasText: "Cerca de mí" }).first().click().catch(async () => {
    await page.locator("input[type=search]").focus();
    await page.locator("button", { hasText: "Cerca de mí" }).first().click();
  });
  await page.waitForTimeout(1500);
  const msg = await page.locator("p.muted.small").first().textContent().catch(() => null);
  res[label] = { msg, errors };
  await page.screenshot({ path: `${out}/04-cerca-fuera-${label}.png` });
  // lista + filtros
  if (label === "movil") { await page.locator(".sheet-toggle").click().catch(() => {}); }
  await page.locator("button", { hasText: /^Filtros/ }).first().click().catch(() => {});
  await page.waitForTimeout(700);
  await page.screenshot({ path: `${out}/06-filtros-${label}.png` });
  // ficha con nota «según»
  await page.evaluate(() => (location.hash = "#/p/Q5050375"));
  await page.waitForSelector('[data-testid="ficha"]', { timeout: 10000 });
  await page.waitForTimeout(3000);
  await page.screenshot({ path: `${out}/07-ficha-segun-${label}.png` });
  // ficha
  await page.evaluate(() => (location.hash = "#/p/Q2572709"));
  await page.waitForSelector('[data-testid="ficha"]', { timeout: 10000 });
  await page.waitForTimeout(3500);
  await page.screenshot({ path: `${out}/05-ficha-${label}.png` });
  // segunda visita: destello breve y botón de ayuda
  await page.goto(url + "#/", { waitUntil: "load" });
  await page.reload({ waitUntil: "load" });
  await page.waitForSelector('[data-testid="cover"]');
  await page.waitForTimeout(900);
  await page.screenshot({ path: `${out}/08-portada-breve-${label}.png` });
  await page.waitForSelector('[data-testid="cover"]', { state: "detached", timeout: 5000 });
  await page.locator('[data-testid="help"]').click();
  await page.waitForSelector('[data-testid="guide"]');
  await page.waitForTimeout(600);
  await page.screenshot({ path: `${out}/09-guia-desde-ayuda-${label}.png` });
  await ctx.close();
}
console.log(JSON.stringify(res, null, 1));
await browser.close();
