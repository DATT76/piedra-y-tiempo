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
  | { kind: "bounds"; bounds: LngBounds; maxZoom: number };

export function municipalityFrame(municipio: string): MunicipalityFrame | null {
  if (!municipio) return null;
  const ps = PIECES.filter((p) => p.m === municipio && Number.isFinite(p.la) && Number.isFinite(p.lo));
  if (!ps.length) return null;
  let west = ps[0].lo, east = ps[0].lo, south = ps[0].la, north = ps[0].la;
  for (const p of ps) {
    west = Math.min(west, p.lo);
    east = Math.max(east, p.lo);
    south = Math.min(south, p.la);
    north = Math.max(north, p.la);
  }
  if (west === east && south === north) return { kind: "point", center: [west, south], zoom: 14 };
  return { kind: "bounds", bounds: [[west, south], [east, north]], maxZoom: 15 };
}
