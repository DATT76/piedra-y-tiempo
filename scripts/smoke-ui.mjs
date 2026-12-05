// Pruebas headless: panel plegable, maxBounds en tablet, trackpad (wheel).
import { chromium } from "playwright";

const url = process.argv[2] || "http://localhost:4173/piedra-y-tiempo/";
const browser = await chromium.launch({
  executablePath: process.env.CHROME_PATH || undefined,
  args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"],
});

const skip = () => {
  localStorage.setItem("pyt-cover", "1");
  localStorage.setItem("pyt-guide", "1");
  sessionStorage.setItem("pyt-rotate", "1");
};
const IPAD_UA = "Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1";
const MAC_IPAD_UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15";
const RIOJA = { w: -3.1343, s: 41.9191, e: -1.679, n: 42.6443 };
let failed = 0;
const report = [];

function check(label, cond, extra) {
  report.push({ label, ok: !!cond, ...extra });
  if (!cond) {
    failed++;
    console.error("FAIL", label, extra || "");
  } else console.log("ok  ", label, extra && JSON.stringify(extra));
}

async function openPage(opts) {
  const ctx = await browser.newContext({
    viewport: opts.viewport,
    locale: "es-ES",
    userAgent: opts.ua,
    hasTouch: !!opts.hasTouch,
    isMobile: !!opts.isMobile,
  });
  const page = await ctx.newPage();
  await page.addInitScript(skip);
  if (opts.touchPoints) {
    const n = opts.touchPoints;
    await page.addInitScript((pts) => {
      Object.defineProperty(navigator, "maxTouchPoints", { get: () => pts, configurable: true });
    }, n);
  }
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  await page.goto(url + (url.includes("?") ? "&" : "?") + "debug", { waitUntil: "load" });
  await page.waitForFunction(() => document.body.dataset.mapReady === "1", null, { timeout: 60000 });
  await page.waitForTimeout(1500);
  return { ctx, page, errors };
}

const state = () => window.__pytMap && (() => {
  const m = window.__pytMap;
  const b = m.getBounds();
  const mb = m.getMaxBounds();
  return {
    zoom: +m.getZoom().toFixed(3),
    minZoom: m.getMinZoom(),
    center: m.getCenter().toArray().map((v) => +v.toFixed(5)),
    sw: b.getSouthWest().toArray().map((v) => +v.toFixed(4)),
    ne: b.getNorthEast().toArray().map((v) => +v.toFixed(4)),
    hasMax: !!mb,
    max: mb ? [mb.getSouthWest().toArray(), mb.getNorthEast().toArray()] : null,
  };
})();

const containsRioja = (st) =>
  st && st.sw[0] <= RIOJA.w && st.sw[1] <= RIOJA.s && st.ne[0] >= RIOJA.e && st.ne[1] >= RIOJA.n;

const viewInsideMax = (st) => {
  if (!st?.max) return false;
  const [[mw, ms], [me, mn]] = st.max;
  const eps = 0.02;
  return st.sw[0] >= mw - eps && st.sw[1] >= ms - eps && st.ne[0] <= me + eps && st.ne[1] <= mn + eps;
};

// --- Panel escritorio ---
{
  const { ctx, page, errors } = await openPage({ viewport: { width: 1280, height: 800 } });
  const fold = page.locator('[data-testid="panel-fold"]');
  check("desktop-panel-visible", await fold.isVisible());
  check("desktop-panel-open", (await fold.getAttribute("aria-expanded")) === "true");
  const leftOpen = await page.evaluate(() => getComputedStyle(document.querySelector(".map-wrap")).left);
  await fold.click();
  await page.waitForTimeout(400);
  check("desktop-panel-closed", (await fold.getAttribute("aria-expanded")) === "false");
  const leftClosed = await page.evaluate(() => getComputedStyle(document.querySelector(".map-wrap")).left);
  const stored = await page.evaluate(() => localStorage.getItem("pyt-panel"));
  check("desktop-panel-map-grows", parseFloat(leftClosed) < parseFloat(leftOpen) - 100, { leftOpen, leftClosed, stored });
  check("desktop-panel-stored", stored === "0");
  // dragPan con ratón, tras ampliar
  await page.evaluate(() => {
    const m = window.__pytMap;
    m.jumpTo({ center: m.getCenter(), zoom: Math.max(m.getZoom() + 2, 11) });
  });
  await page.waitForTimeout(200);
  const before = await page.evaluate(state);
  const box = await page.locator(".maplibregl-canvas").boundingBox();
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  await page.mouse.down();
  await page.mouse.move(box.x + box.width / 2 + 90, box.y + box.height / 2, { steps: 10 });
  await page.mouse.up();
  await page.waitForTimeout(200);
  const after = await page.evaluate(state);
  check("desktop-mouse-drag-pans", Math.abs(after.center[0] - before.center[0]) > 0.002, { before: before.center, after: after.center });
  // rueda clásica (deltaY grande entero, sin deltaX) = zoom en escritorio
  const z0 = after.zoom;
  await page.evaluate(() => {
    const root = document.querySelector("[data-testid=map]");
    root.dispatchEvent(new WheelEvent("wheel", { deltaX: 0, deltaY: 120, deltaMode: 0, bubbles: true, cancelable: true, clientX: 800, clientY: 400 }));
  });
  await page.waitForTimeout(150);
  const z1 = (await page.evaluate(state)).zoom;
  check("desktop-mouse-wheel-zooms", z1 < z0 - 0.05, { z0, z1, errors });
  check("desktop-no-pageerror", errors.length === 0, { errors });
  await ctx.close();
}

// --- Tablet: límites y trackpad ---
for (const [label, viewport, ua, touchPoints] of [
  ["tablet-portrait", { width: 820, height: 1180 }, IPAD_UA, 5],
  ["tablet-landscape", { width: 1180, height: 820 }, IPAD_UA, 5],
  ["tablet-ipados-mac", { width: 1180, height: 820 }, MAC_IPAD_UA, 5],
]) {
  const { ctx, page, errors } = await openPage({ viewport, ua, hasTouch: true, isMobile: true, touchPoints });
  const st0 = await page.evaluate(state);
  check(`${label}-has-maxBounds`, st0?.hasMax, st0);
  check(`${label}-view-in-limits`, viewInsideMax(st0), st0);
  check(`${label}-rioja-fits`, containsRioja(st0) || (st0 && st0.max && st0.max[0][1] <= RIOJA.s && st0.max[1][1] >= RIOJA.n), st0);

  // Intento de salir a Madrid y de alejar al máximo
  const stJump = await page.evaluate(async () => {
    const m = window.__pytMap;
    m.jumpTo({ center: [-3.7, 40.42], zoom: 3 });
    await new Promise((r) => setTimeout(r, 400));
    const b = m.getBounds();
    const c = m.getCenter();
    return { zoom: +m.getZoom().toFixed(2), center: c.toArray().map((v) => +v.toFixed(3)), sw: b.getSouthWest().toArray().map((v) => +v.toFixed(3)), ne: b.getNorthEast().toArray().map((v) => +v.toFixed(3)) };
  });
  const stillInRiojaArea = stJump.center[1] > 41.5 && stJump.center[1] < 43.8 && stJump.center[0] > -4.3 && stJump.center[0] < -0.5;
  check(`${label}-no-jump-to-madrid`, stillInRiojaArea && stJump.zoom >= (st0.minZoom || 5) - 0.2, stJump);

  // Trackpad: ampliar (ctrl+wheel), luego desplazar (wheel sin ctrl)
  await page.evaluate(() => {
    const m = window.__pytMap;
    m.jumpTo({ center: [-2.45, 42.3], zoom: Math.max(m.getZoom() + 2.2, 11) });
  });
  await page.waitForTimeout(250);
  const zBefore = (await page.evaluate(state)).zoom;
  await page.evaluate(() => {
    const root = document.querySelector("[data-testid=map]");
    const r = root.getBoundingClientRect();
    root.dispatchEvent(new WheelEvent("wheel", { deltaX: 0, deltaY: -80, deltaMode: 0, ctrlKey: true, bubbles: true, cancelable: true, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2 }));
  });
  await page.waitForTimeout(150);
  const zAfterPinch = (await page.evaluate(state)).zoom;
  check(`${label}-ctrl-wheel-zooms-in`, zAfterPinch > zBefore + 0.05, { zBefore, zAfterPinch });

  const cBefore = (await page.evaluate(state)).center;
  await page.evaluate(() => {
    const root = document.querySelector("[data-testid=map]");
    const r = root.getBoundingClientRect();
    root.dispatchEvent(new WheelEvent("wheel", { deltaX: 90, deltaY: 50, deltaMode: 0, ctrlKey: false, bubbles: true, cancelable: true, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2 }));
  });
  await page.waitForTimeout(150);
  const cAfter = (await page.evaluate(state)).center;
  const moved = Math.hypot(cAfter[0] - cBefore[0], cAfter[1] - cBefore[1]) > 0.001;
  check(`${label}-wheel-pans`, moved, { cBefore, cAfter });

  const stPan = await page.evaluate(state);
  check(`${label}-pan-stays-in-bounds`, viewInsideMax(stPan), stPan);

  // Alejar con ctrl+wheel hasta el mínimo, no más allá
  await page.evaluate(() => {
    const root = document.querySelector("[data-testid=map]");
    const r = root.getBoundingClientRect();
    for (let i = 0; i < 20; i++) {
      root.dispatchEvent(new WheelEvent("wheel", { deltaX: 0, deltaY: 200, deltaMode: 0, ctrlKey: true, bubbles: true, cancelable: true, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2 }));
    }
  });
  await page.waitForTimeout(200);
  const stMin = await page.evaluate(state);
  check(`${label}-pinch-out-stops-at-min`, stMin.zoom >= stMin.minZoom - 0.05, stMin);
  check(`${label}-minzoom-still-limited`, viewInsideMax(stMin), stMin);
  check(`${label}-no-pageerror`, errors.length === 0, { errors });
  await ctx.close();
}


// --- Panel plegado + clic en un marcador abre la ficha ---
const PIECE = { id: "Q2572709", lo: -2.872694, la: 42.329389 };
async function clickMapPoint(page, { lo, la }, useTouch) {
  await page.evaluate(({ lo, la }) => {
    const m = window.__pytMap;
    m.jumpTo({ center: [lo, la], zoom: 14.2 });
  }, { lo, la });
  await page.waitForTimeout(900);
  const pt = await page.evaluate(({ lo, la }) => {
    const m = window.__pytMap;
    const p = m.project([lo, la]);
    const r = m.getCanvas().getBoundingClientRect();
    return { x: r.left + p.x, y: r.top + p.y };
  }, { lo, la });
  await page.evaluate(() => {
    const m = window.__pytMap;
    window.__resizeCount = 0;
    if (!m.__resizeHooked) {
      const orig = m.resize.bind(m);
      m.resize = (...a) => { window.__resizeCount++; return orig(...a); };
      m.__resizeHooked = true;
    }
  });
  if (useTouch) await page.touchscreen.tap(pt.x, pt.y);
  else await page.mouse.click(pt.x, pt.y);
  return pt;
}

for (const [label, viewport, ua, touchPoints, hasTouch] of [
  ["desktop-marker", { width: 1280, height: 800 }, undefined, 0, false],
  ["tablet-marker", { width: 1180, height: 820 }, "Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1", 5, true],
  ["mobile-marker", { width: 390, height: 844 }, undefined, 0, true],
]) {
  const ctx = await browser.newContext({
    viewport,
    locale: "es-ES",
    userAgent: ua,
    hasTouch: !!hasTouch,
    isMobile: label !== "desktop-marker",
  });
  const page = await ctx.newPage();
  await page.addInitScript(() => {
    localStorage.setItem("pyt-cover", "1");
    localStorage.setItem("pyt-guide", "1");
    sessionStorage.setItem("pyt-rotate", "1");
    localStorage.setItem("pyt-panel", "0");
  });
  if (touchPoints) {
    await page.addInitScript((pts) => {
      Object.defineProperty(navigator, "maxTouchPoints", { get: () => pts, configurable: true });
    }, touchPoints);
  }
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  await page.goto(url + (url.includes("?") ? "&" : "?") + "debug", { waitUntil: "load" });
  await page.waitForFunction(() => document.body.dataset.mapReady === "1", null, { timeout: 60000 });
  await page.waitForTimeout(1500);
  // Asegurar panel plegado (en escritorio/tablet ancha el botón está visible)
  const fold = page.locator('[data-testid="panel-fold"]');
  if (await fold.count()) {
    if ((await fold.getAttribute("aria-expanded")) === "true") {
      await fold.click();
      await page.waitForTimeout(400);
    }
    check(`${label}-starts-folded`, (await fold.getAttribute("aria-expanded")) === "false");
  } else {
    check(`${label}-starts-folded`, await page.evaluate(() => !document.querySelector(".app").classList.contains("panel-open")));
  }
  check(`${label}-no-ficha-yet`, (await page.locator('[data-testid="ficha"]').count()) === 0);
  await clickMapPoint(page, PIECE, hasTouch);
  await page.waitForSelector('[data-testid="ficha"]', { timeout: 10000 });
  await page.waitForTimeout(500);
  const fichaVisible = await page.locator('[data-testid="ficha"]').isVisible();
  const appOpen = await page.evaluate(() => document.querySelector(".app").classList.contains("panel-open"));
  const title = await page.locator('[data-testid="ficha"] h2, [data-testid="ficha"] h1').first().textContent().catch(() => "");
  const resized = await page.evaluate(() => window.__resizeCount > 0);
  check(`${label}-ficha-opens`, fichaVisible && appOpen, { fichaVisible, appOpen, title, resized, errors });
  check(`${label}-resize-after-open`, resized, { resized });
  check(`${label}-no-pageerror`, errors.length === 0, { errors });
  await ctx.close();
}

console.log(JSON.stringify({ failed, report }, null, 2));
await browser.close();
process.exit(failed ? 1 : 0);
