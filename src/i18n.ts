export type Lang = "es" | "en" | "fr";
export const LANGS: Lang[] = ["es", "en", "fr"];

type Dict = Record<string, string>;
const es: Dict = {
  tagline: "Patrimonio de La Rioja · siglos V–XVIII",
  search: "Buscar por nombre o municipio",
  filters: "Filtros",
  list: "Lista",
  map: "Mapa",
  near: "Cerca de mí",
  nearOff: "Quitar ubicación",
  locating: "Buscando tu ubicación…",
  geoError: "No se pudo obtener tu ubicación.",
  results: "{n} lugares",
  clear: "Limpiar filtros",
  type: "Tipo",
  style: "Estilo",
  century: "Siglo",
  from: "Desde",
  to: "Hasta",
  includeStudy: "Incluir los que están en proceso de estudio",
  comarca: "Comarca (aprox.)",
  municipio: "Municipio",
  all: "Todos",
  allf: "Todas",
  protection: "Protección",
  onlyBic: "Solo BIC",
  noBic: "Sin declaración BIC",
  photo: "Foto",
  withPhoto: "Con foto",
  withoutPhoto: "Sin foto",
  favorites: "Favoritos",
  onlyFav: "Solo favoritos",
  addFav: "Guardar en favoritos",
  removeFav: "Quitar de favoritos",
  study: "En proceso de estudio",
  dating: "Datación",
  bic: "Bien de Interés Cultural (BIC)",
  noProtection: "Sin declaración BIC",
  directions: "Cómo llegar",
  links: "Enlaces y fuentes",
  datingNote: "Nota de datación",
  confidence: "Confianza de la datación",
  conf_alta: "alta",
  conf_media: "media",
  conf_baja: "baja",
  photoBy: "Foto",
  noPhoto: "Sin foto disponible",
  close: "Cerrar",
  back: "Volver",
  credits: "Créditos y fuentes",
  about: "Acerca de",
  km: "{d} km",
  empty: "Ningún lugar coincide con estos filtros.",
  mapError: "El mapa no se ha podido cargar (¿sin conexión?). La lista sigue disponible.",
  ruins: "en ruinas",
  condition: "Estado de conservación",
  styleFilterStudy: "Estilo en estudio",
  share: "Compartir",
  copied: "Enlace copiado",
  install: "Instalar en el iPhone/iPad: Compartir → «Añadir a pantalla de inicio».",
  centuries: "siglos",
  centuryOne: "siglo",
  geoOutside: "Estás fuera de La Rioja. El mapa solo muestra la región, así que «Cerca de mí» funciona dentro de ella.",
  help: "Ayuda",
  guide: "Guía de uso",
  skip: "Saltar",
  explore: "Explorar",
  next: "Siguiente",
  prev: "Anterior",
  start: "Empezar",
  closeGuide: "Cerrar",
  coverKicker: "Patrimonio de La Rioja · siglos V–XVIII",
  coverSub: "Iglesias, ermitas, monasterios y castillos riojanos, de la Edad Media al siglo XVIII, en un solo mapa.",
  coverPhoto: "Monasterio de San Millán de Yuso · Foto: horrapics",
  riojaBoundary: "Límite de La Rioja",
};
const en: Dict = {
  tagline: "Heritage of La Rioja · 5th–18th centuries",
  search: "Search by name or town",
  filters: "Filters",
  list: "List",
  map: "Map",
  near: "Near me",
  nearOff: "Hide my location",
  locating: "Finding your location…",
  geoError: "Your location could not be found.",
  results: "{n} places",
  clear: "Clear filters",
  type: "Type",
  style: "Style",
  century: "Century",
  from: "From",
  to: "To",
  includeStudy: "Include places still under study",
  comarca: "District (approx.)",
  municipio: "Town",
  all: "All",
  allf: "All",
  protection: "Protection",
  onlyBic: "BIC only",
  noBic: "Not declared BIC",
  photo: "Photo",
  withPhoto: "With photo",
  withoutPhoto: "Without photo",
  favorites: "Favourites",
  onlyFav: "Favourites only",
  addFav: "Save to favourites",
  removeFav: "Remove from favourites",
  study: "Under study",
  dating: "Dating",
  bic: "Site of Cultural Interest (BIC)",
  noProtection: "Not declared BIC",
  directions: "Directions",
  links: "Links and sources",
  datingNote: "Dating note (in Spanish)",
  confidence: "Dating confidence",
  conf_alta: "high",
  conf_media: "medium",
  conf_baja: "low",
  photoBy: "Photo",
  noPhoto: "No photo available",
  close: "Close",
  back: "Back",
  credits: "Credits and sources",
  about: "About",
  km: "{d} km",
  empty: "No place matches these filters.",
  mapError: "The map could not load (offline?). The list is still available.",
  ruins: "in ruins",
  condition: "Condition",
  styleFilterStudy: "Style under study",
  share: "Share",
  copied: "Link copied",
  install: "Install on iPhone/iPad: Share → “Add to Home Screen”.",
  centuries: "centuries",
  centuryOne: "century",
  geoOutside: "You are outside La Rioja. The map only shows the region, so “Near me” works inside it.",
  help: "Help",
  guide: "How to use",
  skip: "Skip",
  explore: "Explore",
  next: "Next",
  prev: "Back",
  start: "Get started",
  closeGuide: "Close",
  coverKicker: "Heritage of La Rioja · 5th–18th centuries",
  coverSub: "Churches, hermitages, monasteries and castles of La Rioja, from the Middle Ages to the 18th century, on one map.",
  coverPhoto: "Monastery of San Millán de Yuso · Photo: horrapics",
  riojaBoundary: "La Rioja boundary",
};
const fr: Dict = {
  tagline: "Patrimoine de La Rioja · Ve–XVIIIe siècles",
  search: "Rechercher par nom ou commune",
  filters: "Filtres",
  list: "Liste",
  map: "Carte",
  near: "Autour de moi",
  nearOff: "Masquer ma position",
  locating: "Recherche de votre position…",
  geoError: "Impossible d’obtenir votre position.",
  results: "{n} lieux",
  clear: "Effacer les filtres",
  type: "Type",
  style: "Style",
  century: "Siècle",
  from: "De",
  to: "À",
  includeStudy: "Inclure les lieux en cours d’étude",
  comarca: "Comarque (approx.)",
  municipio: "Commune",
  all: "Tous",
  allf: "Toutes",
  protection: "Protection",
  onlyBic: "BIC uniquement",
  noBic: "Non déclaré BIC",
  photo: "Photo",
  withPhoto: "Avec photo",
  withoutPhoto: "Sans photo",
  favorites: "Favoris",
  onlyFav: "Favoris uniquement",
  addFav: "Ajouter aux favoris",
  removeFav: "Retirer des favoris",
  study: "En cours d'étude",
  dating: "Datation",
  bic: "Bien d’intérêt culturel (BIC)",
  noProtection: "Non déclaré BIC",
  directions: "Itinéraire",
  links: "Liens et sources",
  datingNote: "Note de datation (en espagnol)",
  confidence: "Fiabilité de la datation",
  conf_alta: "élevée",
  conf_media: "moyenne",
  conf_baja: "faible",
  photoBy: "Photo",
  noPhoto: "Pas de photo disponible",
  close: "Fermer",
  back: "Retour",
  credits: "Crédits et sources",
  about: "À propos",
  km: "{d} km",
  empty: "Aucun lieu ne correspond à ces filtres.",
  mapError: "La carte n’a pas pu se charger (hors ligne ?). La liste reste disponible.",
  ruins: "en ruines",
  condition: "État de conservation",
  styleFilterStudy: "Style en cours d'étude",
  share: "Partager",
  copied: "Lien copié",
  install: "Installer sur iPhone/iPad : Partager → « Sur l’écran d’accueil ».",
  centuries: "siècles",
  centuryOne: "siècle",
  geoOutside: "Vous êtes hors de La Rioja. La carte n’affiche que la région : « Autour de moi » fonctionne à l’intérieur.",
  help: "Aide",
  guide: "Guide d’utilisation",
  skip: "Passer",
  explore: "Explorer",
  next: "Suivant",
  prev: "Retour",
  start: "Commencer",
  closeGuide: "Fermer",
  coverKicker: "Patrimoine de La Rioja · Ve–XVIIIe siècles",
  coverSub: "Églises, ermitages, monastères et châteaux de La Rioja, du Moyen Âge au XVIIIe siècle, sur une seule carte.",
  coverPhoto: "Monastère de San Millán de Yuso · Photo : horrapics",
  riojaBoundary: "Limite de La Rioja",
};
export const DICTS: Record<Lang, Dict> = { es, en, fr };

export function tr(lang: Lang, key: string, vars?: Record<string, string | number>) {
  let s = DICTS[lang][key] ?? DICTS.es[key] ?? key;
  if (vars) for (const [k, v] of Object.entries(vars)) s = s.replace(`{${k}}`, String(v));
  return s;
}

/** Type labels with grammatical gender for es/fr generated text. */
export const TIPOS: Record<string, { es: string; esPl: string; g: "m" | "f"; en: string; fr: string; frG: "m" | "f"; group: Group }> = {
  iglesia: { es: "Iglesia", esPl: "Iglesias", g: "f", en: "Church", fr: "Église", frG: "f", group: "religioso" },
  ermita: { es: "Ermita", esPl: "Ermitas", g: "f", en: "Hermitage", fr: "Ermitage", frG: "m", group: "religioso" },
  capilla: { es: "Capilla", esPl: "Capillas", g: "f", en: "Chapel", fr: "Chapelle", frG: "f", group: "religioso" },
  santuario: { es: "Santuario", esPl: "Santuarios", g: "m", en: "Sanctuary", fr: "Sanctuaire", frG: "m", group: "religioso" },
  catedral: { es: "Catedral", esPl: "Catedrales", g: "f", en: "Cathedral", fr: "Cathédrale", frG: "f", group: "religioso" },
  colegiata: { es: "Colegiata", esPl: "Colegiatas", g: "f", en: "Collegiate church", fr: "Collégiale", frG: "f", group: "religioso" },
  monasterio: { es: "Monasterio", esPl: "Monasterios", g: "m", en: "Monastery", fr: "Monastère", frG: "m", group: "monastico" },
  convento: { es: "Convento", esPl: "Conventos", g: "m", en: "Convent", fr: "Couvent", frG: "m", group: "monastico" },
  castillo: { es: "Castillo", esPl: "Castillos", g: "m", en: "Castle", fr: "Château", frG: "m", group: "militar" },
  torre: { es: "Torre", esPl: "Torres", g: "f", en: "Tower", fr: "Tour", frG: "f", group: "militar" },
  muralla_puerta: { es: "Muralla o puerta", esPl: "Murallas y puertas", g: "f", en: "Wall or gate", fr: "Rempart ou porte", frG: "m", group: "militar" },
  palacio: { es: "Palacio", esPl: "Palacios", g: "m", en: "Palace", fr: "Palais", frG: "m", group: "civil" },
  casa_senorial: { es: "Casa señorial", esPl: "Casas señoriales", g: "f", en: "Manor house", fr: "Demeure seigneuriale", frG: "f", group: "civil" },
  hospital: { es: "Hospital", esPl: "Hospitales", g: "m", en: "Hospital", fr: "Hôpital", frG: "m", group: "civil" },
  puente: { es: "Puente", esPl: "Puentes", g: "m", en: "Bridge", fr: "Pont", frG: "m", group: "civil" },
  cruz_rollo: { es: "Cruz o rollo", esPl: "Cruces y rollos", g: "f", en: "Wayside cross or pillory", fr: "Croix ou pilori", frG: "f", group: "civil" },
};
export type Group = "religioso" | "monastico" | "militar" | "civil";
export const GROUP_COLORS: Record<Group, string> = {
  religioso: "#833a32",
  monastico: "#60346a",
  militar: "#3b5e7a",
  civil: "#a67b46",
};
export const GROUP_LABEL: Record<Group, Record<Lang, string>> = {
  religioso: { es: "Templos", en: "Churches & chapels", fr: "Églises et chapelles" },
  monastico: { es: "Monasterios y conventos", en: "Monasteries & convents", fr: "Monastères et couvents" },
  militar: { es: "Castillos, torres y murallas", en: "Castles, towers & walls", fr: "Châteaux, tours et remparts" },
  civil: { es: "Arquitectura civil", en: "Civil architecture", fr: "Architecture civile" },
};

export const ESTILOS: Record<string, Record<Lang, string>> = {
  paleocristiano: { es: "paleocristiano", en: "Early Christian", fr: "paléochrétien" },
  visigodo: { es: "visigodo", en: "Visigothic", fr: "wisigoth" },
  prerrománico: { es: "prerrománico", en: "Pre-Romanesque", fr: "préroman" },
  mozárabe: { es: "mozárabe", en: "Mozarabic", fr: "mozarabe" },
  románico: { es: "románico", en: "Romanesque", fr: "roman" },
  gótico: { es: "gótico", en: "Gothic", fr: "gothique" },
  mudéjar: { es: "mudéjar", en: "Mudéjar", fr: "mudéjar" },
  renacentista: { es: "renacentista", en: "Renaissance", fr: "Renaissance" },
  plateresco: { es: "plateresco", en: "Plateresque", fr: "plateresque" },
  clasicista: { es: "clasicista", en: "Classicist", fr: "classiciste" },
  barroco: { es: "barroco", en: "Baroque", fr: "baroque" },
  neoclásico: { es: "neoclásico", en: "Neoclassical", fr: "néoclassique" },
};
export const ESTILO_ORDER = Object.keys(ESTILOS);

const ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"];
export const roman = (n: number) => ROMAN[n] ?? String(n);
function ordEn(n: number) {
  const s = n % 100 >= 11 && n % 100 <= 13 ? "th" : ["th", "st", "nd", "rd"][n % 10] ?? "th";
  return n + (["st", "nd", "rd"].includes(s) ? s : "th");
}
export function centuryLabel(lang: Lang, n: number) {
  if (lang === "en") return ordEn(n);
  if (lang === "fr") return roman(n) + "e";
  return roman(n);
}
/** [6,7,10,11,12] -> "VI–VII, X–XII" (es) */
export function centuriesText(lang: Lang, s: number[]) {
  const sorted = [...new Set(s)].sort((a, b) => a - b);
  const runs: [number, number][] = [];
  for (const n of sorted) {
    const last = runs[runs.length - 1];
    if (last && n === last[1] + 1) last[1] = n;
    else runs.push([n, n]);
  }
  const body = runs.map(([a, b]) => (a === b ? centuryLabel(lang, a) : `${centuryLabel(lang, a)}–${centuryLabel(lang, b)}`)).join(", ");
  const plural = sorted.length > 1;
  if (lang === "en") return `${body} ${plural ? "centuries" : "century"}`;
  if (lang === "fr") return `${body} ${plural ? "siècles" : "siècle"}`;
  return `${plural ? "siglos" : "siglo"} ${body}`;
}

export function detectLang(): Lang {
  const saved = localStorage.getItem("pyt-lang") as Lang | null;
  if (saved && LANGS.includes(saved)) return saved;
  const n = (navigator.language || "es").slice(0, 2);
  return (LANGS as string[]).includes(n) ? (n as Lang) : "es";
}
