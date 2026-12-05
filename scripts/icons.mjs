// Generates PNG icons from public/favicon.svg (run: node scripts/icons.mjs)
import sharp from "sharp";
import { readFileSync, mkdirSync } from "node:fs";
const svg = readFileSync("public/favicon.svg");
const out = async (size, file, pad = 0) => {
  const inner = await sharp(svg).resize(size - pad * 2, size - pad * 2).png().toBuffer();
  await sharp({ create: { width: size, height: size, channels: 4, background: pad ? "#2b2926" : { r: 0, g: 0, b: 0, alpha: 0 } } })
    .composite([{ input: inner, top: pad, left: pad }]).png().toFile(file);
};
await out(192, "public/icon-192.png");
await out(512, "public/icon-512.png");
await out(512, "public/icon-maskable-512.png", 56);
await out(180, "public/apple-touch-icon.png", 0);
mkdirSync("assets", { recursive: true });
await out(1024, "assets/icon-only.png", 0);
await out(1024, "assets/icon-foreground.png", 160);
console.log("icons ok");
