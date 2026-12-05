// Genera los PNG de icono a partir de public/favicon.svg (node scripts/icons.mjs)
import sharp from "sharp";
import { readFileSync, mkdirSync, existsSync } from "node:fs";

const NOCHE = "#2e1625";
const svg = readFileSync("public/favicon.svg");

/** Icono cuadrado a sangre, fondo noche opaco, sin alfa ni esquinas redondeadas. */
async function opaqueIcon(size, file, padRatio = 0.16) {
  const pad = Math.round(size * padRatio);
  const inner = Math.max(1, size - pad * 2);
  const logo = await sharp(svg).resize(inner, inner).png().toBuffer();
  await sharp({ create: { width: size, height: size, channels: 3, background: NOCHE } })
    .composite([{ input: logo, top: pad, left: pad }])
    .flatten({ background: NOCHE })
    .removeAlpha()
    .png()
    .toFile(file);
}

await opaqueIcon(180, "public/apple-touch-icon.png");
await opaqueIcon(167, "public/apple-touch-icon-167.png");
await opaqueIcon(152, "public/apple-touch-icon-152.png");
await opaqueIcon(192, "public/icon-192.png");
await opaqueIcon(512, "public/icon-512.png");
await opaqueIcon(32, "public/favicon-32.png", 0.12);
// Zona segura de iconos maskable (~20 % de margen).
await opaqueIcon(512, "public/icon-maskable-512.png", 0.2);

mkdirSync("assets", { recursive: true });
// Primer plano nativo: opaco. El recorte «solo logo» puede llevar alfa (se compone sobre fondo).
await opaqueIcon(1024, "assets/icon-foreground.png", 160 / 1024);
const logoOnly = await sharp(svg).resize(1024, 1024).png().toBuffer();
await sharp({ create: { width: 1024, height: 1024, channels: 4, background: { r: 0, g: 0, b: 0, alpha: 0 } } })
  .composite([{ input: logoOnly, top: 0, left: 0 }])
  .png()
  .toFile("assets/icon-only.png");

// AppIcon de iOS: RGB sin canal alfa (Apple lo rechaza si tiene transparencia).
const ios = "ios/App/App/Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png";
if (existsSync(ios)) {
  await opaqueIcon(1024, ios, 160 / 1024);
}

console.log("icons ok");
