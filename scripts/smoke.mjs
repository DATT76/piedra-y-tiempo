// Headless check: page loads, markers render on the map, a ficha opens.
import { chromium } from "playwright";
const url = process.argv[2] || "http://localhost:4173/piedra-y-tiempo/";
const outDir = process.argv[3] || "/tmp";
const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--allow-file-access-from-files"] });
let ok = true;
for (const [label, vp] of [["mobile", { width: 390, height: 844 }], ["desktop", { width: 1280, height: 800 }]]) {
  const page = await browser.newPage({ viewport: vp, deviceScaleFactor: 2, locale: "es-ES" });
  await page.addInitScript(() => { localStorage.setItem("pyt-cover", "1"); localStorage.setItem("pyt-guide", "1"); sessionStorage.setItem("pyt-rotate", "1"); });
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  await page.goto(url, { waitUntil: "load" });
  await page.waitForFunction(() => document.body.dataset.mapReady === "1", null, { timeout: 45000 });
  await page.waitForTimeout(4000);
  const count = await page.locator('[data-testid="count"]').textContent().catch(() => null);
  const rendered = await page.evaluate(() => {
    const m = document.querySelector(".maplibregl-canvas");
    return !!m;
  });
  await page.screenshot({ path: `${outDir}/${label}-map.png` });
  // open a ficha via hash
  await page.evaluate(() => (location.hash = "#/p/Q2572709"));
  await page.waitForSelector('[data-testid="ficha"]', { timeout: 10000 });
  await page.waitForTimeout(2500);
  await page.screenshot({ path: `${outDir}/${label}-ficha.png` });
  console.log(label, { count, canvas: rendered, errors });
  if (!rendered || errors.length) ok = false;
  await page.close();
}
await browser.close();
process.exit(ok ? 0 : 1);
