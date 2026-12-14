// Piezas SEO compartidas entre vite.config.ts (portada) y scripts/seo.mjs (páginas por lugar). Texto plano, sin dependencias.
export const SITE = "https://caminosyecosdelarioja.com/piedra-y-tiempo/";
export const ORG = { "@type": "Organization", name: "Caminos y Ecos de La Rioja", url: "https://caminosyecosdelarioja.com/" };
export const LANGS = ["es", "en", "fr"];
export const OG_IMAGE = SITE + "og-piedra-y-tiempo.jpg";
export const OG_LOCALE = { es: "es_ES", en: "en_GB", fr: "fr_FR" };

export const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
export const jsonScript = (o) => `<script type="application/ld+json">${JSON.stringify(o).replace(/</g, "\\u003c")}<\/script>`;
export const homeUrl = (lang) => SITE + (lang === "es" ? "" : lang + "/");
export const trunc = (s, n) => {
  if (s.length <= n) return s;
  const cut = s.slice(0, n - 1);
  return cut.slice(0, cut.lastIndexOf(" ") > n * 0.6 ? cut.lastIndexOf(" ") : cut.length).replace(/[\s,;:.]+$/, "") + "…";
};

export const HOME = (lang, total) => ({
  es: {
    title: "Patrimonio de La Rioja: mapa de iglesias, ermitas y castillos | Piedra y Tiempo",
    desc: `Mapa interactivo con ${total} iglesias, ermitas, monasterios, castillos y casas señoriales de La Rioja (siglos V–XVIII). Románico, fotos con créditos y rutas.`,
    h1: "Piedra y Tiempo: patrimonio de La Rioja",
    intro: "Mapa del patrimonio medieval y moderno de La Rioja: iglesias, ermitas, monasterios, castillos, palacios, puentes y casas señoriales entre los siglos V y XVIII, con fotos y créditos, datación, estilo y cómo llegar.",
    hub: "Todos los lugares por municipio", map: "Mapa interactivo (requiere JavaScript)",
  },
  en: {
    title: "La Rioja heritage map: churches, hermitages and castles | Piedra y Tiempo",
    desc: `Interactive map of ${total} churches, hermitages, monasteries, castles and manor houses in La Rioja, Spain (5th–18th c.). Romanesque, photos with credits and directions.`,
    h1: "Piedra y Tiempo: heritage of La Rioja",
    intro: "Map of the medieval and early modern heritage of La Rioja, Spain: churches, hermitages, monasteries, castles, palaces, bridges and manor houses from the 5th to the 18th century, with photos and credits, dating, style and directions.",
    hub: "All places by town", map: "Interactive map (requires JavaScript)",
  },
  fr: {
    title: "Patrimoine de La Rioja : carte des églises, ermitages et châteaux | Piedra y Tiempo",
    desc: `Carte interactive de ${total} églises, ermitages, monastères, châteaux et demeures seigneuriales de La Rioja, Espagne (Ve–XVIIIe s.). Roman, photos créditées et itinéraires.`,
    h1: "Piedra y Tiempo : patrimoine de La Rioja",
    intro: "Carte du patrimoine médiéval et moderne de La Rioja, en Espagne : églises, ermitages, monastères, châteaux, palais, ponts et demeures seigneuriales du Ve au XVIIIe siècle, avec photos et crédits, datation, style et itinéraires.",
    hub: "Tous les lieux par commune", map: "Carte interactive (JavaScript requis)",
  },
})[lang];

export const HUB_PATH = { es: "lugares/", en: "en/places/", fr: "fr/lieux/" };

export const CSS = `body{margin:0;font:16px/1.6 system-ui,-apple-system,Segoe UI,sans-serif;background:#f5f2ed;color:#2b2128}.seo-w{max-width:860px;margin:0 auto;padding:24px 18px 60px}.seo-w h1,.seo-w h2{font-family:Georgia,serif;color:#2e1625;line-height:1.25}.seo-w a{color:#7a2d45}.seo-w .btn{display:inline-block;background:#2e1625;color:#fff;padding:.5em 1em;border-radius:6px;text-decoration:none;margin:.5em 0}.seo-w img{max-width:100%;height:auto;border-radius:6px}.seo-w figcaption,.seo-w .small{font-size:.85rem;color:#5c4a55}.seo-w ul.cols{columns:2 280px;list-style:none;padding:0}.seo-w dt{font-weight:600}.seo-w dd{margin:0 0 .5em}.seo-w nav.bc{font-size:.9rem}.seo-links{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}`;

/** Bloque <head> SEO entre marcadores (seo.mjs lo sustituye al generar las páginas de cada idioma). */
export function headBlock({ lang, title, desc, canonical, alts, image = OG_IMAGE, imageAlt = "", ogType = "website", jsonld = [], css = "" }) {
  const alt = alts ? [...LANGS.map((l) => `<link rel="alternate" hreflang="${l}" href="${alts[l]}">`), `<link rel="alternate" hreflang="x-default" href="${alts.es}">`].join("\n    ") : "";
  return [
    "<!--seo-head-->",
    `<title>${esc(title)}</title>`,
    `<meta name="description" content="${esc(desc)}" />`,
    `<meta name="robots" content="index,follow,max-image-preview:large" />`,
    `<link rel="canonical" href="${canonical}" />`,
    alt,
    `<meta property="og:type" content="${ogType}" />`,
    `<meta property="og:site_name" content="Piedra y Tiempo" />`,
    `<meta property="og:locale" content="${OG_LOCALE[lang]}" />`,
    `<meta property="og:title" content="${esc(title)}" />`,
    `<meta property="og:description" content="${esc(desc)}" />`,
    `<meta property="og:url" content="${canonical}" />`,
    `<meta property="og:image" content="${image}" />`,
    imageAlt ? `<meta property="og:image:alt" content="${esc(imageAlt)}" />` : "",
    `<meta name="twitter:card" content="summary_large_image" />`,
    `<meta name="twitter:title" content="${esc(title)}" />`,
    `<meta name="twitter:description" content="${esc(desc)}" />`,
    `<meta name="twitter:image" content="${image}" />`,
    css ? `<style>${css}</style>` : "",
    ...jsonld.map(jsonScript),
    "<!--/seo-head-->",
  ].filter(Boolean).join("\n    ");
}

export function homeHead(lang, total) {
  const h = HOME(lang, total);
  const alts = { es: homeUrl("es"), en: homeUrl("en"), fr: homeUrl("fr") };
  return headBlock({
    lang, title: h.title, desc: h.desc, canonical: alts[lang], alts, css: CSS,
    jsonld: [
      { "@context": "https://schema.org", "@type": "WebSite", name: "Piedra y Tiempo", url: SITE, inLanguage: LANGS, description: h.desc, publisher: ORG },
      {
        "@context": "https://schema.org", "@type": "WebApplication", name: "Piedra y Tiempo – La Rioja", url: alts[lang], description: h.desc,
        applicationCategory: "TravelApplication", operatingSystem: "Web, Android, iOS, Windows, macOS, Linux", inLanguage: LANGS, isAccessibleForFree: true,
        offers: { "@type": "Offer", price: "0", priceCurrency: "EUR" }, author: ORG,
      },
    ],
  });
}

/** Enlaces rastreables en la portada: visibles para buscadores y lectores de pantalla; <noscript> con texto. */
export function homeBody(lang, total, base) {
  const h = HOME(lang, total);
  const links = LANGS.map((l) => `<a href="${base}${HUB_PATH[l]}">${esc(HOME(l, total).hub)}</a>`).join(" · ");
  return [
    "<!--seo-body-->",
    `<noscript><div class="seo-w"><h1>${esc(h.h1)}</h1><p>${esc(h.intro)}</p><p>${esc(h.map)}</p><p>${links}</p></div></noscript>`,
    `<nav class="seo-links" aria-label="${esc(h.hub)}"><h1>${esc(h.h1)}</h1><p>${esc(h.intro)}</p>${links}</nav>`,
    "<!--/seo-body-->",
  ].join("\n    ");
}
