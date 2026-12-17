import rioja from "./data/rioja.json";

type Ring = [number, number][];
/** Límite oficial de La Rioja (IGN, Unidades administrativas INSPIRE; sin simplificar). Un polígono con dos huecos: los enclaves de Miranda de Ebro (Burgos). */
const RIOJA_POLYS = (rioja as unknown as { geometry: { type: "MultiPolygon"; coordinates: Ring[][] } }).geometry.coordinates;
/** Anillo exterior [lon, lat]. */
export const RIOJA_RING = RIOJA_POLYS[0][0];
/** Huecos interiores (enclaves de otros territorios dentro de La Rioja). */
export const RIOJA_HOLES: Ring[] = RIOJA_POLYS.flatMap((p) => p.slice(1));
export const RIOJA_FEATURE = rioja as unknown as { type: "Feature"; properties: Record<string, unknown>; geometry: { type: "MultiPolygon"; coordinates: Ring[][] } };

/** Caja del contorno: [oeste, sur, este, norte]. */
export const RIOJA_BBOX = RIOJA_RING.reduce(
  (b, [x, y]) => [Math.min(b[0], x), Math.min(b[1], y), Math.max(b[2], x), Math.max(b[3], y)],
  [180, 90, -180, -90],
) as [number, number, number, number];

/** Margen pequeño (grados) alrededor del contorno en horizontal / escritorio. */
const MARGIN = { x: 0.16, y: 0.12 };
export type LngBounds = [[number, number], [number, number]]; // SO, NE
export const MAX_BOUNDS: LngBounds = [
  [RIOJA_BBOX[0] - MARGIN.x, RIOJA_BBOX[1] - MARGIN.y],
  [RIOJA_BBOX[2] + MARGIN.x, RIOJA_BBOX[3] + MARGIN.y],
];
export const RIOJA_VIEW: LngBounds = [
  [RIOJA_BBOX[0], RIOJA_BBOX[1]],
  [RIOJA_BBOX[2], RIOJA_BBOX[3]],
];

const DEG = Math.PI / 180;
const lonToX = (lon: number) => lon * DEG;
const latToY = (lat: number) => Math.log(Math.tan(Math.PI / 4 + (lat * DEG) / 2));
const xToLon = (x: number) => x / DEG;
const yToLat = (y: number) => (2 * Math.atan(Math.exp(y)) - Math.PI / 2) / DEG;

function boxToMerc(b: LngBounds) {
  return { x0: lonToX(b[0][0]), y0: latToY(b[0][1]), x1: lonToX(b[1][0]), y1: latToY(b[1][1]) };
}
function mercToBox(x0: number, y0: number, x1: number, y1: number): LngBounds {
  return [
    [xToLon(x0), yToLat(y0)],
    [xToLon(x1), yToLat(y1)],
  ];
}

export type MapPad = { top: number; right: number; bottom: number; left: number };

/** Reserva para controles (zoom, «Lista») al encajar el contorno. */
export function mapPadding(width: number): MapPad {
  if (width >= 900) return { top: 8, right: 8, bottom: 8, left: 8 };
  return { top: 10, right: 10, bottom: 72, left: 10 };
}

function unionBox(a: LngBounds, b: LngBounds): LngBounds {
  return [
    [Math.min(a[0][0], b[0][0]), Math.min(a[0][1], b[0][1])],
    [Math.max(a[1][0], b[1][0]), Math.max(a[1][1], b[1][1])],
  ];
}

/**
 * maxBounds según el tamaño del mapa (CSS px).
 * Si con los límites estrictos (MAX_BOUNDS) ya cabe el contorno en el área
 * útil (descontando controles), se dejan. Si no (p. ej. un móvil en vertical),
 * se expanden en el eje necesario el mínimo para encajar La Rioja al zoom
 * mínimo: se verá solo lo imprescindible de las comunidades vecinas.
 * MapLibre no tiene maxBoundsViscosity (es de Leaflet); maxBounds es ya un
 * tope duro (equivale a 1).
 */
export function maxBoundsForViewport(width: number, height: number, pad: MapPad = mapPadding(width)): LngBounds {
  if (width < 8 || height < 8) return MAX_BOUNDS;
  const uw = Math.max(8, width - pad.left - pad.right);
  const uh = Math.max(8, height - pad.top - pad.bottom);
  const m = boxToMerc(MAX_BOUNDS);
  const r = boxToMerc(RIOJA_VIEW);
  const bw = m.x1 - m.x0;
  const bh = m.y1 - m.y0;
  const rw = r.x1 - r.x0;
  const rh = r.y1 - r.y0;
  // ¿Cabe el contorno en la zona útil al alejar al máximo con MAX_BOUNDS?
  const avFull = width / height;
  const k = Math.min(bh, bw / avFull);
  const usableW = k * avFull * (uw / width);
  const usableH = k * (uh / height);
  if (usableW >= rw && usableH >= rh) return MAX_BOUNDS;
  // Cámara que encaja el contorno en la zona útil; maxBounds cubre el lienzo entero.
  const scale = Math.max(rw / uw, rh / uh);
  const cx = (r.x0 + r.x1) / 2;
  const cy = (r.y0 + r.y1) / 2;
  const fitted = mercToBox(
    cx - (pad.left + uw / 2) * scale,
    cy - (pad.bottom + uh / 2) * scale,
    cx + (pad.right + uw / 2) * scale,
    cy + (pad.top + uh / 2) * scale,
  );
  return unionBox(MAX_BOUNDS, fitted);
}

export function boundsEqual(a: LngBounds, b: LngBounds, eps = 1e-6): boolean {
  return (
    Math.abs(a[0][0] - b[0][0]) < eps &&
    Math.abs(a[0][1] - b[0][1]) < eps &&
    Math.abs(a[1][0] - b[1][0]) < eps &&
    Math.abs(a[1][1] - b[1][1]) < eps
  );
}

function inRing(ring: Ring, lat: number, lon: number): boolean {
  let inside = false;
  for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
    const [xi, yi] = ring[i];
    const [xj, yj] = ring[j];
    if (yi > lat !== yj > lat && lon < ((xj - xi) * (lat - yi)) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}

/** ¿Está el punto (lat, lon) dentro de La Rioja? Ray casting (los huecos, como los enclaves de Miranda de Ebro, quedan fuera). */
export function inRioja(lat: number, lon: number): boolean {
  if (!inRing(RIOJA_RING, lat, lon)) return false;
  return !RIOJA_HOLES.some((h) => inRing(h, lat, lon));
}
