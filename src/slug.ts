import { PIECES } from "./data";

export const slugify = (s: string) =>
  s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/&/g, " y ").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");

/** Slug estable por lugar: nombre; si se repite, nombre + municipio; si aún se repite, + id. Lo usan la app y el generador SEO. */
const first = PIECES.map((p) => slugify(p.n) || "lugar");
const cnt1 = new Map<string, number>();
first.forEach((s) => cnt1.set(s, (cnt1.get(s) ?? 0) + 1));
const second = PIECES.map((p, i) => ((cnt1.get(first[i]) ?? 0) > 1 ? `${first[i]}-${slugify(p.m)}` : first[i]));
const cnt2 = new Map<string, number>();
second.forEach((s) => cnt2.set(s, (cnt2.get(s) ?? 0) + 1));
const final = PIECES.map((p, i) => ((cnt2.get(second[i]) ?? 0) > 1 ? `${second[i]}-${slugify(p.id)}` : second[i]));

export const SLUG_OF = new Map(PIECES.map((p, i) => [p.id, final[i]]));
export const ID_OF_SLUG = new Map(PIECES.map((p, i) => [final[i], p.id]));
