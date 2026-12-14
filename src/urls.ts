import { BY_ID, TARGET } from "./data";
import type { Lang } from "./i18n";
import { ID_OF_SLUG, SLUG_OF } from "./slug";

export type Route = { kind: "home" } | { kind: "piece"; id: string } | { kind: "credits" };

/** Dominio canónico: la copia de github.io apunta aquí. */
export const SITE = "https://caminosyecosdelarioja.com/piedra-y-tiempo/";
/** Segmento de la URL de cada ficha por idioma (el español es el predeterminado). */
export const PLACE_SEG: Record<Lang, string> = { es: "lugar", en: "en/place", fr: "fr/lieu" };
const BASE = import.meta.env.BASE_URL;

/** Ruta y, si la URL lo indica, idioma. Hash antiguo (#/p/id, #/creditos) sigue funcionando; en web también la ruta limpia (/lugar/slug/). */
export function parseLocation(): { route: Route; lang: Lang | null } {
  const h = decodeURIComponent(location.hash.replace(/^#\/?/, ""));
  if (h.startsWith("p/") && BY_ID.has(h.slice(2))) return { route: { kind: "piece", id: h.slice(2) }, lang: null };
  if (h === "creditos") return { route: { kind: "credits" }, lang: null };
  if (TARGET === "web") {
    const path = location.pathname.startsWith(BASE) ? location.pathname.slice(BASE.length) : location.pathname.replace(/^\//, "");
    const seg = path.split("/").filter(Boolean).map((s) => { try { return decodeURIComponent(s); } catch { return s; } });
    const lang: Lang | null = seg[0] === "en" || seg[0] === "fr" ? seg[0] : seg[0] === "lugar" ? "es" : null;
    const [a, b, c] = seg;
    const slug = a === "lugar" ? b : (a === "en" && b === "place") || (a === "fr" && b === "lieu") ? c : null;
    const id = slug ? ID_OF_SLUG.get(slug) : undefined;
    if (id) return { route: { kind: "piece", id }, lang };
    return { route: { kind: "home" }, lang: lang && seg.length === 1 ? lang : null };
  }
  return { route: { kind: "home" }, lang: null };
}

/** Parte relativa (sin base) de la URL web de una ruta. */
function relFor(route: Route, lang: Lang): string {
  if (route.kind === "piece") return `${PLACE_SEG[lang]}/${SLUG_OF.get(route.id)}/`;
  if (route.kind === "credits") return "#/creditos";
  return lang === "es" ? "" : `${lang}/`;
}
/** URL a poner en la barra: ruta limpia en web; hash en apps nativas y de escritorio (cargan desde archivo/localhost). */
export function urlFor(route: Route, lang: Lang): string {
  if (TARGET !== "web") return route.kind === "piece" ? `#/p/${encodeURIComponent(route.id)}` : route.kind === "credits" ? "#/creditos" : "#/";
  const rel = relFor(route, lang);
  return BASE + rel + (route.kind === "credits" || !location.search ? "" : location.search);
}
export const canonicalFor = (route: Route, lang: Lang) => SITE + relFor(route, lang);

export function navigate(route: Route, lang: Lang) {
  if (TARGET === "web") history.pushState(null, "", urlFor(route, lang));
  else location.hash = urlFor(route, lang);
}
