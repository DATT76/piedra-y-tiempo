import rioja from "./data/rioja.json";

/** Contorno de La Rioja (OpenStreetMap, ODbL; simplificado). Anillo exterior [lon, lat]. */
export const RIOJA_RING = (rioja as { geometry: { coordinates: number[][][] } }).geometry.coordinates[0] as [number, number][];
export const RIOJA_FEATURE = rioja as unknown as { type: "Feature"; properties: Record<string, unknown>; geometry: { type: "Polygon"; coordinates: number[][][] } };

/** Caja del contorno: [oeste, sur, este, norte]. */
export const RIOJA_BBOX = RIOJA_RING.reduce(
  (b, [x, y]) => [Math.min(b[0], x), Math.min(b[1], y), Math.max(b[2], x), Math.max(b[3], y)],
  [180, 90, -180, -90],
) as [number, number, number, number];

/** Margen pequeño (grados) alrededor del contorno: el mapa no puede salir de aquí. */
const MARGIN = { x: 0.16, y: 0.12 };
export const MAX_BOUNDS: [[number, number], [number, number]] = [
  [RIOJA_BBOX[0] - MARGIN.x, RIOJA_BBOX[1] - MARGIN.y],
  [RIOJA_BBOX[2] + MARGIN.x, RIOJA_BBOX[3] + MARGIN.y],
];
export const RIOJA_VIEW: [[number, number], [number, number]] = [
  [RIOJA_BBOX[0], RIOJA_BBOX[1]],
  [RIOJA_BBOX[2], RIOJA_BBOX[3]],
];

/** ¿Está el punto (lat, lon) dentro de La Rioja? Ray casting. */
export function inRioja(lat: number, lon: number): boolean {
  let inside = false;
  const r = RIOJA_RING;
  for (let i = 0, j = r.length - 1; i < r.length; j = i++) {
    const [xi, yi] = r[i];
    const [xj, yj] = r[j];
    if (yi > lat !== yj > lat && lon < ((xj - xi) * (lat - yi)) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}
