import raw from "./data/regiones.geojson?raw";
import muniMap from "./data/regiones-municipios.json";
import type { Lang } from "./i18n";

/** Las seis regiones de La Rioja (valle / sierra de Rioja Alta, Media y Baja). Los nombres propios no se traducen. */
export const REGIONS = [
  { id: "valle-alta", area: "Alta", kind: "valle", color: "#d4553a" },
  { id: "sierra-alta", area: "Alta", kind: "sierra", color: "#c8a47a" },
  { id: "valle-media", area: "Media", kind: "valle", color: "#7fbf4d" },
  { id: "sierra-media", area: "Media", kind: "sierra", color: "#f68e2a" },
  { id: "valle-baja", area: "Baja", kind: "valle", color: "#f5e94e" },
  { id: "sierra-baja", area: "Baja", kind: "sierra", color: "#86a38c" },
] as const;

const KIND: Record<string, Record<Lang, string>> = {
  valle: { es: "Valle", en: "Valley", fr: "Vallée" },
  sierra: { es: "Sierra", en: "Mountains", fr: "Montagne" },
};
export const regionName = (lang: Lang, id: string) => {
  const r = REGIONS.find((x) => x.id === id);
  return r ? "La Rioja " + r.area + " – " + KIND[r.kind][lang] : "";
};
export const regionColor = (id: string) => REGIONS.find((x) => x.id === id)?.color ?? "#999999";

export const REGION_GEOJSON = JSON.parse(raw) as { type: "FeatureCollection"; features: { type: "Feature"; properties: { id: string }; geometry: { type: string; coordinates: unknown } }[] };
export const REGION_MATCH = ["match", ["get", "id"], ...REGIONS.flatMap((r) => [r.id, r.color]), "#999999"] as unknown as string[];

const BY_MUNI = new Map<string, string>();
for (const [id, names] of Object.entries((muniMap as { regiones: Record<string, string[]> }).regiones)) for (const n of names) BY_MUNI.set(n, id);
/** Región de un municipio (vacío si se desconoce). */
export const regionOf = (municipio: string) => BY_MUNI.get(municipio) ?? "";

export function regionBounds(id: string): [[number, number], [number, number]] | null {
  const f = REGION_GEOJSON.features.find((x) => x.properties.id === id);
  if (!f) return null;
  let x0 = 180, y0 = 90, x1 = -180, y1 = -90;
  const walk = (c: unknown): void => {
    if (Array.isArray(c) && typeof c[0] === "number") {
      const [x, y] = c as number[];
      x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y);
    } else if (Array.isArray(c)) c.forEach(walk);
  };
  walk(f.geometry.coordinates);
  return [[x0, y0], [x1, y1]];
}
