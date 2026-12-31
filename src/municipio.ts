import { MUNICIPIOS, PIECES } from "./data";
import type { LngBounds } from "./geo";
import { slugify } from "./slug";

const BY_SLUG = new Map(MUNICIPIOS.map((m) => [slugify(m), m]));

/** Acepta el slug o el nombre del municipio, sin distinguir mayúsculas ni tildes. */
export function resolveMunicipio(value: string | null | undefined): string {
  if (!value) return "";
  return BY_SLUG.get(slugify(value)) ?? "";
}

export function municipioFromSearch(search: string): string {
  return resolveMunicipio(new URLSearchParams(search).get("municipio"));
}

export type MunicipalityFrame =
  | { kind: "point"; center: [number, number]; zoom: number }
  | { kind: "bounds"; bounds: LngBounds; maxZoom: number; center: [number, number]; core: LngBounds };

type Coord = { la: number; lo: number };
function km(a: Coord, b: Coord): number {
  const x = (a.lo - b.lo) * 111.32 * Math.cos((a.la * Math.PI) / 180);
  const y = (a.la - b.la) * 111.32;
  return Math.hypot(x, y);
}
function median(values: number[]): number {
  const a = [...values].sort((x, y) => x - y);
  const n = a.length;
  return n % 2 ? a[(n - 1) / 2] : (a[n / 2 - 1] + a[n / 2]) / 2;
}
function boundsOf(ps: Coord[]): LngBounds {
  return [
    [Math.min(...ps.map((p) => p.lo)), Math.min(...ps.map((p) => p.la))],
    [Math.max(...ps.map((p) => p.lo)), Math.max(...ps.map((p) => p.la))],
  ];
}

export function municipalityFrame(municipio: string): MunicipalityFrame | null {
  if (!municipio) return null;
  const ps = PIECES.filter((p) => p.m === municipio && Number.isFinite(p.la) && Number.isFinite(p.lo));
  if (!ps.length) return null;
  const bounds = boundsOf(ps);
  if (bounds[0][0] === bounds[1][0] && bounds[0][1] === bounds[1][1]) {
    return { kind: "point", center: [ps[0].lo, ps[0].la], zoom: 14 };
  }

  // Centrar en el núcleo del pueblo: los lugares alejados no deben desplazar la vista.
  let anchor = ps[0];
  let best = Infinity;
  for (const p of ps) {
    const sum = ps.reduce((total, q) => total + km(p, q), 0);
    if (sum < best) { best = sum; anchor = p; }
  }
  const distances = ps.map((p) => km(anchor, p));
  const limit = Math.max(0.8, Math.min(4, median(distances) * 3));
  let corePieces = ps.filter((p) => km(anchor, p) <= limit);
  const minimum = Math.ceil(ps.length * 0.6);
  if (corePieces.length < minimum) {
    corePieces = [...ps].sort((a, b) => km(anchor, a) - km(anchor, b)).slice(0, minimum);
  }
  const center: [number, number] = [
    median(corePieces.map((p) => p.lo)),
    median(corePieces.map((p) => p.la)),
  ];
  return { kind: "bounds", bounds, maxZoom: 15, center, core: boundsOf(corePieces) };
}
