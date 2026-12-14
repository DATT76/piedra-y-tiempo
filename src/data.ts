import raw from "./data/pieces.json";
import { regionOf } from "./regions";
import { centuriesText, ESTILOS, TIPOS, tr, type Lang } from "./i18n";

export type Piece = {
  id: string; n: string; t: string;
  e: string[]; s: number[]; sc: boolean; ec: boolean;
  m: string; c: string | null; la: number; lo: number;
  bic: boolean; code: string[]; ru: boolean;
  wd: string | null; wp: string | null;
  src: { l: string; u: string; lic: string }[];
  ph: Photo | null;
  /** Fotos adicionales (galería); la primera foto de la ficha es \`ph\`. */
  gal?: Photo[];
  conf: "alta" | "media" | "baja" | null; nota: string | null;
  /** «Según algunas fuentes…» (ES/EN/FR) when sources disagree on date or name. */
  sg: Record<Lang, string> | null;
  /** Conservation state (ES/EN/FR), when known. */
  est: Record<Lang, string> | null;
};
export const DATA = raw as unknown as { meta: { generado: string; total: number }; pieces: Piece[] };
export const PIECES = DATA.pieces;
export const BY_ID = new Map(PIECES.map((p) => [p.id, p]));

/** Miniatura de Wikimedia Commons a un ancho estándar (500, 960, 1280…): evita descargar 1280 px para una foto de ~400 px. */
export type Photo = { th: string; page: string | null; a: string; lic: string; licu: string; file: string | null; loc?: boolean };
/** URL de la foto: las de Commons se piden al tamaño w; las propias (public/fotos) se resuelven respecto a la base de la app. */
export const photoSrc = (ph: { th: string; loc?: boolean }, w = 960) => (ph.loc ? import.meta.env.BASE_URL + ph.th.replace(/^\//, "") : thumbAt(ph.th, w));
export const thumbAt = (url: string, w: number) => url.replace(/\/1280px-(?=[^\/]*$)/, `/${w}px-`);
export const name = (p: Piece, _lang?: Lang) => p.n;

export const norm = (s: string) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();

export function datingText(p: Piece, lang: Lang) {
  return p.sc && p.s.length ? centuriesText(lang, p.s) : tr(lang, "study");
}
export function styleText(p: Piece, lang: Lang) {
  return p.ec && p.e.length ? p.e.map((x) => ESTILOS[x]?.[lang] ?? x).join(", ") : tr(lang, "study");
}

/** Short description generated only from our own structured fields (no copied prose). */
export function describe(p: Piece, lang: Lang) {
  const T = TIPOS[p.t];
  const cw = { es: "comarca de", en: "district of", fr: "comarque de" }[lang];
  const where = p.c ? `${p.m} (${cw} ${p.c})` : p.m;
  const parts: string[] = [];
  if (lang === "es") {
    const sit = T?.g === "f" ? "situada" : "situado";
    parts.push(`${T?.es ?? p.t}${p.ru ? " en ruinas" : ""} ${sit} en ${where}, La Rioja.`);
    parts.push(p.sc && p.s.length ? `Su fábrica documentada corresponde ${new Set(p.s).size > 1 ? "a los" : "al"} ${centuriesText(lang, p.s)}.` : "Su datación está en proceso de estudio.");
    parts.push(p.ec && p.e.length ? `Estilo: ${styleText(p, lang)}.` : "Su estilo está en proceso de estudio.");
    parts.push(p.bic ? `${T?.g === "f" ? "Está declarada" : "Está declarado"} Bien de Interés Cultural.` : "");
  } else if (lang === "en") {
    parts.push(`${T?.en ?? p.t}${p.ru ? " (in ruins)" : ""} in ${where}, La Rioja.`);
    parts.push(p.sc && p.s.length ? `Its documented fabric dates from the ${centuriesText(lang, p.s)}.` : "Its dating is under study.");
    parts.push(p.ec && p.e.length ? `Style: ${styleText(p, lang)}.` : "Its style is under study.");
    parts.push(p.bic ? "It is a listed Site of Cultural Interest (BIC)." : "");
  } else {
    const f = T?.frG === "f";
    parts.push(`${T?.fr ?? p.t}${p.ru ? " en ruines" : ""} ${f ? "située" : "situé"} à ${where}, La Rioja.`);
    parts.push(p.sc && p.s.length ? `Sa construction documentée date ${new Set(p.s).size > 1 ? "des" : "du"} ${centuriesText(lang, p.s)}.` : "Sa datation est en cours d'étude.");
    parts.push(p.ec && p.e.length ? `Style : ${styleText(p, lang)}.` : "Son style est en cours d'étude.");
    parts.push(p.bic ? `${f ? "Elle est classée" : "Il est classé"} Bien d’intérêt culturel (BIC).` : "");
  }
  return parts.filter(Boolean).join(" ");
}

export type Filters = {
  q: string; tipos: string[]; estilos: string[]; from: number; to: number; study: boolean;
  comarca: string; municipio: string; region: string; bic: "" | "bic" | "no"; foto: "" | "con" | "sin"; fav: boolean;
};
export const EMPTY: Filters = { q: "", tipos: [], estilos: [], from: 5, to: 18, study: true, comarca: "", municipio: "", region: "", bic: "", foto: "", fav: false };
export const isEmpty = (f: Filters) => JSON.stringify(f) === JSON.stringify(EMPTY);

export function applyFilters(f: Filters, favs: Set<string>) {
  const q = norm(f.q.trim());
  const fullRange = f.from === 5 && f.to === 18;
  return PIECES.filter((p) => {
    if (q && !norm(`${p.n} ${p.m}`).includes(q)) return false;
    if (f.tipos.length && !f.tipos.includes(p.t)) return false;
    if (f.estilos.length) {
      const ok = f.estilos.some((e) => (e === "__study" ? !p.ec : p.ec && p.e.includes(e)));
      if (!ok) return false;
    }
    if (!fullRange || !f.study) {
      if (p.sc && p.s.length) {
        if (!p.s.some((s) => s >= f.from && s <= f.to)) return false;
      } else if (!f.study) return false;
    }
    if (f.comarca && p.c !== f.comarca) return false;
    if (f.municipio && p.m !== f.municipio) return false;
    if (f.region && regionOf(p.m) !== f.region) return false;
    if (f.bic === "bic" && !p.bic) return false;
    if (f.bic === "no" && p.bic) return false;
    if (f.foto === "con" && !p.ph) return false;
    if (f.foto === "sin" && p.ph) return false;
    if (f.fav && !favs.has(p.id)) return false;
    return true;
  });
}

export const COMARCAS = [...new Set(PIECES.map((p) => p.c).filter(Boolean) as string[])].sort((a, b) => a.localeCompare(b, "es"));
export const MUNICIPIOS = [...new Set(PIECES.map((p) => p.m))].sort((a, b) => a.localeCompare(b, "es"));
export const TIPOS_PRESENT = [...new Set(PIECES.map((p) => p.t))];
export const ESTILOS_PRESENT = [...new Set(PIECES.flatMap((p) => (p.ec ? p.e : [])))];

export function distanceKm(a: [number, number], b: [number, number]) {
  const R = 6371, toR = Math.PI / 180;
  const dLat = (b[0] - a[0]) * toR, dLon = (b[1] - a[1]) * toR;
  const h = Math.sin(dLat / 2) ** 2 + Math.cos(a[0] * toR) * Math.cos(b[0] * toR) * Math.sin(dLon / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(h));
}

export const TARGET = import.meta.env.VITE_TARGET as "web" | "native" | "desktop";
export function isIOS() {
  return /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
}
export function directionsUrl(p: Piece) {
  return isIOS()
    ? `https://maps.apple.com/?daddr=${p.la},${p.lo}&dirflg=d`
    : `https://www.google.com/maps/dir/?api=1&destination=${p.la},${p.lo}`;
}
/** Opens an external URL: system browser on desktop (Electron) and native (Capacitor hands it to the OS). */
export function openExternal(url: string) {
  if (TARGET === "native") window.location.href = url;
  else window.open(url, "_blank", "noopener,noreferrer");
}
