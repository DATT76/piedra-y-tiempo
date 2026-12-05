// Regenera iconos y pantallas de inicio nativas (Android/iOS) con la paleta nueva.
// Uso: node scripts/native-assets.mjs   (tras `node scripts/icons.mjs`)
import sharp from "sharp";
import { readFileSync, readdirSync, statSync, existsSync } from "node:fs";
import { join } from "node:path";

const NOCHE = "#2e1625";
const svg = readFileSync("public/favicon.svg");

// Pantalla de inicio: fondo «noche» con el reloj de sol centrado y un filete oro.
async function splash(file, w, h) {
  const logo = Math.round(Math.min(w, h) * 0.44);
  const inner = await sharp(svg).resize(logo, logo).png().toBuffer();
  const bar = Math.max(2, Math.round(Math.min(w, h) * 0.004));
  const barW = Math.round(logo * 0.9);
  await sharp({ create: { width: w, height: h, channels: 4, background: NOCHE } })
    .composite([
      { input: inner, top: Math.round((h - logo) / 2), left: Math.round((w - logo) / 2) },
      { input: { create: { width: barW, height: bar, channels: 4, background: "#ca9652" } }, top: Math.round((h + logo) / 2 + logo * 0.08), left: Math.round((w - barW) / 2) },
    ])
    .png().toFile(file);
}
const walk = (d, acc = []) => {
  for (const n of readdirSync(d)) {
    if (n === "build" || n === "node_modules") continue;
    const p = join(d, n);
    statSync(p).isDirectory() ? walk(p, acc) : acc.push(p);
  }
  return acc;
};
let n = 0;
for (const f of walk("android/app/src/main/res")) {
  if (/\/splash\.png$/.test(f)) { const m = await sharp(f).metadata(); await splash(f, m.width, m.height); n++; }
}
for (const f of walk("ios/App/App/Assets.xcassets/Splash.imageset")) {
  if (f.endsWith(".png")) { const m = await sharp(f).metadata(); await splash(f, m.width, m.height); n++; }
}
await splash("assets/splash.png", 1024, 1024);

// Iconos Android (mismas medidas que los existentes).
const round = (s) => Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${s}" height="${s}"><circle cx="${s / 2}" cy="${s / 2}" r="${s / 2}"/></svg>`);
for (const f of walk("android/app/src/main/res")) {
  const b = f.split("/").pop();
  if (!/^ic_launcher(_round|_foreground|_background)?\.png$/.test(b)) continue;
  const { width: s } = await sharp(f).metadata();
  if (b === "ic_launcher.png") await sharp(svg).resize(s, s).png().toFile(f);
  else if (b === "ic_launcher_round.png") await sharp(svg).resize(s, s).composite([{ input: round(s), blend: "dest-in" }]).png().toFile(f);
  else if (b === "ic_launcher_foreground.png") {
    const pad = Math.round(s * 0.156);
    const inner = await sharp(svg).resize(s - pad * 2, s - pad * 2).png().toBuffer();
    await sharp({ create: { width: s, height: s, channels: 4, background: NOCHE } }).composite([{ input: inner, top: pad, left: pad }]).png().toFile(f);
  } else await sharp({ create: { width: s, height: s, channels: 4, background: NOCHE } }).png().toFile(f);
  n++;
}
// Icono iOS (opaco).
const ios = "ios/App/App/Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png";
if (existsSync(ios)) {
  const inner = await sharp(svg).resize(1024 - 320, 1024 - 320).png().toBuffer();
  await sharp({ create: { width: 1024, height: 1024, channels: 3, background: NOCHE } }).composite([{ input: inner, top: 160, left: 160 }]).flatten({ background: NOCHE }).removeAlpha().png().toFile(ios);
  n++;
}
console.log("native assets ok:", n);
