// Comprobación de enlaces y encuadre por municipio. Uso: node scripts/municipio-check.mjs
import assert from "node:assert/strict";
import fs from "node:fs";
import http from "node:http";
import path from "node:path";
import { createServer } from "vite";
import { chromium } from "playwright";

const pieces = JSON.parse(fs.readFileSync("src/data/pieces.json", "utf8")).pieces;
const vite = await createServer({ configFile: false, appType: "custom", logLevel: "error", server: { middlewareMode: true, hmr: false, ws: false }, optimizeDeps: { noDiscovery: true } });
const mod = await vite.ssrLoadModule("/src/municipio.ts");
const { slugify } = await vite.ssrLoadModule("/src/slug.ts");
const towns = [...new Set(pieces.map((p) => p.m))];
const langs = [
  ["es", "lugares/municipio", "", "Ver en el mapa interactivo"],
  ["en", "en/places/town", "en/", "View on the interactive map"],
  ["fr", "fr/lieux/commune", "fr/", "Voir sur la carte interactive"],
];
let pages = 0;
for (const m of towns) {
  const ps = pieces.filter((p) => p.m === m);
  for (const variant of [slugify(m), m, m.toUpperCase(), slugify(m).toUpperCase(), "  " + m + "  "]) {
    assert.equal(mod.municipioFromSearch("?" + new URLSearchParams({ municipio: variant })), m);
  }
  const frame = mod.municipalityFrame(m);
  assert(frame, m);
  if (new Set(ps.map((p) => p.la + "," + p.lo)).size === 1) {
    assert.equal(frame.kind, "point");
    assert.deepEqual(frame.center, [ps[0].lo, ps[0].la]);
    assert(frame.zoom <= 15);
  } else {
    assert.equal(frame.kind, "bounds");
    const [[w, s], [e, n]] = frame.bounds;
    for (const p of ps) assert(p.lo >= w && p.lo <= e && p.la >= s && p.la <= n);
    assert(frame.maxZoom <= 15);
  }
  for (const [lang, dir, home, label] of langs) {
    const file = path.join("dist", dir, slugify(m), "index.html");
    const html = fs.readFileSync(file, "utf8");
    assert(html.startsWith("<!doctype html>") && html.trimEnd().endsWith("</html>"), file);
    assert(html.includes('<html lang="' + lang + '">') && html.includes("<h1>"), file);
    const buttons = [...html.matchAll(/<a class="btn" href="([^"]+)">([^<]*)<\/a>/g)].filter((x) => x[2] === label);
    assert.equal(buttons.length, 1, file);
    assert.equal(buttons[0][1], "/piedra-y-tiempo/" + home + "?municipio=" + slugify(m), file);
    const list = html.match(/<ul>([\s\S]*?)<\/ul>/);
    assert.equal((list?.[1].match(/<li>/g) ?? []).length, ps.length, file);
    pages++;
  }
}
for (const bad of ["", "?municipio=", "?municipio=no-existe", "?municipio=%25mal", "?municipio=constructor", "?municipio=__proto__"]) {
  assert.equal(mod.municipioFromSearch(bad), "");
}
assert.equal(mod.municipalityFrame("no-existe"), null);
const expectedCenters = new Map(towns.map((m) => [m, mod.municipalityFrame(m).center]));
await vite.close();
console.log("ok: " + pages + " páginas y encuadres de " + towns.length + " municipios");

const mime = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".png": "image/png", ".svg": "image/svg+xml", ".webp": "image/webp", ".jpg": "image/jpeg", ".woff2": "font/woff2" };
const server = http.createServer((req, res) => {
  const u = new URL(req.url, "http://localhost");
  let file = path.join(process.cwd(), "dist", decodeURIComponent(u.pathname.replace(/^\/piedra-y-tiempo\/?/, "/")));
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, "index.html");
  if (!fs.existsSync(file)) { res.writeHead(404); res.end("not found"); return; }
  res.writeHead(200, { "Content-Type": mime[path.extname(file)] || "application/octet-stream" });
  fs.createReadStream(file).pipe(res);
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const root = "http://127.0.0.1:" + server.address().port + "/piedra-y-tiempo/";
const live = process.argv[2];
const base = live || root;
const browser = await chromium.launch({
  executablePath: process.env.CHROME_PATH || undefined,
  args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"],
});

async function context(mobile = false) {
  const ctx = await browser.newContext({
    viewport: mobile ? { width: 390, height: 844 } : { width: 1280, height: 800 },
    locale: "es-ES", isMobile: mobile, hasTouch: mobile, serviceWorkers: "block",
  });
  // Mapa base de prueba: no depende de la red externa.
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, async (route) => {
    const u = route.request().url();
    const localLive = live && u.startsWith(live);
    if (localLive && !u.includes("/api/")) return route.continue();
    if (u === "https://tiles.openfreemap.org/styles/positron") {
      return route.fulfill({ contentType: "application/json", body: JSON.stringify({ version: 8, sources: {}, layers: [{ id: "bg", type: "background", paint: { "background-color": "#f5f2ed" } }] }) });
    }
    return route.abort();
  });
  const page = await ctx.newPage();
  page.errors = [];
  page.on("pageerror", (e) => page.errors.push(String(e)));
  return { ctx, page };
}

async function ready(page) {
  await page.waitForFunction(() => document.body?.dataset.mapReady === "1", null, { timeout: 45000 });
  await page.waitForTimeout(700);
}

async function verify(page, m) {
  await ready(page);
  const ps = pieces.filter((p) => p.m === m);
  const st = await page.evaluate((ps) => {
    const map = window.__pytMap;
    if (!map) return null;
    const c = map.getCanvas();
    const r = c.getBoundingClientRect();
    return {
      zoom: map.getZoom(),
      center: map.getCenter().toArray(),
      width: r.width, height: r.height,
      points: ps.map((p) => { const q = map.project([p.lo, p.la]); return [q.x, q.y]; }),
    };
  }, ps);
  assert(st, "mapa de depuración no disponible");
  assert.equal(await page.locator("[data-testid=town-filter] b").textContent(), m);
  const listed = await page.locator(".results small").allTextContents();
  assert.equal(listed.length, Math.min(ps.length, 300));
  for (const t of listed) assert(t.startsWith(m + " ·"), t);
  assert(st.zoom >= 8 && st.zoom <= 15.01, JSON.stringify(st));
  const expected = expectedCenters.get(m);
  assert(Math.abs(st.center[0] - expected[0]) < 0.00001 && Math.abs(st.center[1] - expected[1]) < 0.00001, JSON.stringify(st));
  const visible = st.points.filter(([x, y]) => x >= 0 && x <= st.width && y >= 0 && y <= st.height);
  assert(visible.length >= Math.ceil(ps.length * 0.6), m + " fuera de vista: " + JSON.stringify(st));
  const projected = await page.evaluate((c) => { const p = window.__pytMap.project(c); return [p.x, p.y]; }, expected);
  assert(Math.abs(projected[0] - st.width / 2) < 2 && Math.abs(projected[1] - st.height / 2) < 2, m + " descentrado: " + JSON.stringify(projected));
  if (ps.length === 1) {
    const [x, y] = st.points[0];
    assert(Math.abs(x - st.width / 2) < 80 && Math.abs(y - st.height / 2) < 100, JSON.stringify(st));
    assert(Math.abs(st.zoom - 14) < 0.05, JSON.stringify(st));
  }
  return st;
}

try {
  const cases = [
    ["Haro", 0, false], ["Anguiano", 0, false], ["Soto en Cameros", 0, false],
    ["Briñas", 0, false], ["Alesón", 0, false], ["Logroño", 0, false],
    ["Ábalos", 1, false], ["Cárdenas", 2, false],
    ["Haro", 0, true], ["Alesón", 0, true],
  ];
  for (const [m, li, mobile] of cases) {
    const { ctx, page } = await context(mobile);
    const [, dir, home, label] = langs[li];
    await page.goto(base + dir + "/" + slugify(m) + "/");
    await page.getByRole("link", { name: label, exact: true }).click();
    await ready(page);
    assert.equal(await page.locator("[data-testid=town-filter] b").textContent(), m);
    assert.equal(new URL(page.url()).searchParams.get("municipio"), slugify(m));
    assert.equal(await page.locator("html").getAttribute("lang"), langs[li][0]);
    await page.goto(base + home + "?" + new URLSearchParams({ municipio: m.toUpperCase(), debug: "1" }));
    const st = await verify(page, m);
    if (m === "Haro" && li === 0) {
      fs.mkdirSync("/tmp/pyt-municipio", { recursive: true });
      await page.screenshot({ path: "/tmp/pyt-municipio/" + (mobile ? "mobile" : "desktop") + ".png" });
    }
    assert.deepEqual(page.errors, []);
    console.log("ok:", m, langs[li][0], mobile ? "móvil" : "escritorio", "zoom", st.zoom.toFixed(2));
    await ctx.close();
  }

  {
    const { ctx, page } = await context(false);
    await page.goto(base + "?municipio=haro&debug=1");
    await verify(page, "Haro");
    const before = await page.evaluate(() => window.__pytMap.getCenter().toArray());
    const box = await page.locator(".maplibregl-canvas").boundingBox();
    await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
    await page.mouse.down();
    await page.mouse.move(box.x + box.width / 2 + 100, box.y + box.height / 2 + 30, { steps: 8 });
    await page.mouse.up();
    await page.waitForTimeout(500);
    const after = await page.evaluate(() => window.__pytMap.getCenter().toArray());
    assert.notDeepEqual(before, after);

    await page.locator(".results a").first().click();
    await page.waitForSelector("[data-testid=ficha]");
    await page.waitForTimeout(900);
    await page.locator("[data-testid=ficha] button", { hasText: "Volver" }).first().click();
    await page.waitForTimeout(1000);
    assert.equal(await page.locator("[data-testid=town-filter] b").textContent(), "Haro");

    await page.locator("[data-testid=town-filter] button").click();
    await page.waitForTimeout(1500);
    assert.equal(await page.locator("[data-testid=town-filter]").count(), 0);
    assert.equal(new URL(page.url()).searchParams.has("municipio"), false);
    assert.equal(new URL(page.url()).searchParams.get("debug"), "1");
    assert(await page.evaluate(() => window.__pytMap.getZoom()) < 10);
    await page.reload();
    await ready(page);
    assert.equal(await page.locator("[data-testid=town-filter]").count(), 0);

    for (const suffix of ["?debug=1", "?municipio=desconocido&debug=1"]) {
      await page.goto("about:blank");
      await page.goto(base + suffix);
      await ready(page);
      assert.equal(await page.locator("[data-testid=town-filter]").count(), 0);
      assert(await page.evaluate(() => window.__pytMap.getZoom()) < 10);
    }
    await page.goto(base + "lugar/castillo-de-aguas-mansas/?debug=1");
    await ready(page);
    assert.equal(await page.locator("[data-testid=ficha] h2").first().textContent(), "Castillo de Aguas Mansas");
    const p = pieces.find((x) => x.n === "Castillo de Aguas Mansas");
    const center = await page.evaluate(() => window.__pytMap.getCenter().toArray());
    assert(Math.abs(center[0] - p.lo) < 0.002 && Math.abs(center[1] - p.la) < 0.002);
    assert.deepEqual(page.errors, []);
    await ctx.close();
    console.log("ok: desplazamiento, ficha, volver, quitar filtro, recarga y enlaces anteriores");
  }

  {
    const { ctx, page } = await context(true);
    await page.goto(base + "?municipio=brinas&debug=1");
    await verify(page, "Briñas");
    await page.locator(".sheet-toggle").click();
    await page.locator(".town-filter-inline button").click();
    await page.waitForTimeout(1200);
    assert.equal(new URL(page.url()).searchParams.has("municipio"), false);
    assert.equal(await page.locator("[data-testid=town-filter]").count(), 0);
    assert.deepEqual(page.errors, []);
    await ctx.close();
    console.log("ok: quitar filtro desde la lista móvil");
  }
} finally {
  await browser.close();
  server.close();
}
