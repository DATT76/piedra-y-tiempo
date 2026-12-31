// Postbuild SEO: páginas estáticas por lugar (ES/EN/FR), índices por municipio y tipo, portadas EN/FR, sitemap.xml y robots.txt.
// Uso: node scripts/seo.mjs   (después de vite build; lee dist/index.html como plantilla)
import fs from "node:fs";
import path from "node:path";
import { createServer } from "vite";
import { CSS, esc, headBlock, homeBody, homeHead, HUB_PATH, jsonScript, LANGS, ORG, OG_IMAGE, SITE, trunc } from "./seo-lib.mjs";

const DIST = "dist";
const BASE = process.env.PAGES_BASE ?? "/piedra-y-tiempo/";
const vite = await createServer({ configFile: false, appType: "custom", logLevel: "error", server: { middlewareMode: true, hmr: false, ws: false }, optimizeDeps: { noDiscovery: true } });
const data = await vite.ssrLoadModule("/src/data.ts");
const i18n = await vite.ssrLoadModule("/src/i18n.ts");
const regions = await vite.ssrLoadModule("/src/regions.ts");
const slugs = await vite.ssrLoadModule("/src/slug.ts");
const { PIECES, DATA, describe, datingText, styleText, distanceKm, thumbAt } = data;
const { TIPOS, tr, centuriesText } = i18n;
const { SLUG_OF, slugify } = slugs;
const TOTAL = PIECES.length;
const LASTMOD = DATA.meta.generado;

const tpl = fs.readFileSync(path.join(DIST, "index.html"), "utf8");
const headRe = /<!--seo-head-->[\s\S]*?<!--\/seo-head-->/;
const bodyRe = /<!--seo-body-->[\s\S]*?<!--\/seo-body-->/;
if (!headRe.test(tpl) || !bodyRe.test(tpl)) throw new Error("dist/index.html no tiene los marcadores SEO (¿build en modo web?)");

// ---------- URLs ----------
const PLACE = { es: "lugar", en: "en/place", fr: "fr/lieu" };
const HUB = { es: "lugares", en: "en/places", fr: "fr/lieux" };
const TOWN = { es: "municipio", en: "town", fr: "commune" };
const TYPE_SEG = { es: "tipo", en: "type", fr: "type" };
const TYPE_SLUG = {
  es: Object.fromEntries(Object.entries(TIPOS).map(([k, v]) => [k, slugify(v.esPl)])),
  en: { iglesia: "churches", ermita: "hermitages", capilla: "chapels", santuario: "sanctuaries", catedral: "cathedrals", colegiata: "collegiate-churches", monasterio: "monasteries", convento: "convents", castillo: "castles", torre: "towers", muralla_puerta: "walls-and-gates", palacio: "palaces", casa_senorial: "manor-houses", edificio_civil: "civil-buildings", hospital: "hospitals", puente: "bridges", cruz_rollo: "wayside-crosses-and-pillories" },
  fr: { iglesia: "eglises", ermita: "ermitages", capilla: "chapelles", santuario: "sanctuaires", catedral: "cathedrales", colegiata: "collegiales", monasterio: "monasteres", convento: "couvents", castillo: "chateaux", torre: "tours", muralla_puerta: "remparts-et-portes", palacio: "palais", casa_senorial: "demeures-seigneuriales", edificio_civil: "edifices-civils", hospital: "hopitaux", puente: "ponts", cruz_rollo: "croix-et-pilori" },
};
const TYPE_PL = {
  es: Object.fromEntries(Object.entries(TIPOS).map(([k, v]) => [k, v.esPl])),
  en: { iglesia: "Churches", ermita: "Hermitages", capilla: "Chapels", santuario: "Sanctuaries", catedral: "Cathedrals", colegiata: "Collegiate churches", monasterio: "Monasteries", convento: "Convents", castillo: "Castles", torre: "Towers", muralla_puerta: "Walls and gates", palacio: "Palaces", casa_senorial: "Manor houses", edificio_civil: "Civil buildings", hospital: "Hospitals", puente: "Bridges", cruz_rollo: "Wayside crosses and pillories" },
  fr: { iglesia: "Églises", ermita: "Ermitages", capilla: "Chapelles", santuario: "Sanctuaires", catedral: "Cathédrales", colegiata: "Collégiales", monasterio: "Monastères", convento: "Couvents", castillo: "Châteaux", torre: "Tours", muralla_puerta: "Remparts et portes", palacio: "Palais", casa_senorial: "Demeures seigneuriales", edificio_civil: "Édifices civils", hospital: "Hôpitaux", puente: "Ponts", cruz_rollo: "Croix et piloris" },
};
const relPlace = (lang, p) => `${PLACE[lang]}/${SLUG_OF.get(p.id)}/`;
const relHub = (lang) => HUB[lang] + "/";
const relType = (lang, t) => `${HUB[lang]}/${TYPE_SEG[lang]}/${TYPE_SLUG[lang][t]}/`;
const relTown = (lang, m) => `${HUB[lang]}/${TOWN[lang]}/${slugify(m)}/`;
const abs = (rel) => SITE + rel;
const href = (rel) => BASE + rel;
const altsOf = (fn) => Object.fromEntries(LANGS.map((l) => [l, abs(fn(l))]));
const sitemapEntries = []; // { alts: {es,en,fr}, pri }

// ---------- textos ----------
const tipoName = (p, lang) => (TIPOS[p.t] ? TIPOS[p.t][lang] : p.t);
const tipoLower = (p, lang) => (lang === "fr" || lang === "en" ? tipoName(p, lang).toLowerCase() : tipoName(p, lang).toLowerCase());
const T = {
  es: { home: "Piedra y Tiempo", hub: "Lugares", map: "Ver en el mapa interactivo", near: "Otros lugares cercanos", coord: "Coordenadas", other: "Otros lugares en", tail: "Mapa, fotos y cómo llegar.", located: "en", comarcaOf: "comarca de", style: "Estilo", bicS: "Bien de Interés Cultural.", noPhoto: "Sin fotografía libre disponible por ahora.", titleSep: "–", all: "Todos los lugares", towns: "Municipios", types: "Tipos de lugar", places: "lugares", nota: "Nota", photoAlt: (p, m) => `${p.n} (${m}, La Rioja)` },
  en: { home: "Piedra y Tiempo", hub: "Places", map: "View on the interactive map", near: "Other places nearby", coord: "Coordinates", other: "Other places in", tail: "Map, photos and directions.", located: "in", comarcaOf: "district of", style: "Style", bicS: "Listed Site of Cultural Interest (BIC).", noPhoto: "No free photograph available yet.", titleSep: "–", all: "All places", towns: "Towns", types: "Types of place", places: "places", nota: "Note", photoAlt: (p, m) => `${p.n} (${m}, La Rioja)` },
  fr: { home: "Piedra y Tiempo", hub: "Lieux", map: "Voir sur la carte interactive", near: "Autres lieux à proximité", coord: "Coordonnées", other: "Autres lieux à", tail: "Carte, photos et itinéraire.", located: "à", comarcaOf: "comarque de", style: "Style", bicS: "Bien d’intérêt culturel (BIC).", noPhoto: "Pas encore de photographie libre.", titleSep: "–", all: "Tous les lieux", towns: "Communes", types: "Types de lieu", places: "lieux", nota: "Note", photoAlt: (p, m) => `${p.n} (${m}, La Rioja)` },
};

function metaDesc(p, lang, named = false) {
  const t = T[lang];
  const where = p.c ? `${p.m} (${t.comarcaOf} ${p.c})` : p.m;
  const parts = [`${tipoName(p, lang)}${p.ru ? (lang === "es" ? " en ruinas" : lang === "en" ? " (ruins)" : " en ruines") : ""} ${t.located} ${where}, La Rioja`];
  const dating = p.sc && p.s.length ? centuriesText(lang, p.s) : "";
  const sentences = [`${parts[0]}${dating ? ": " + dating : ""}.`];
  if (named) sentences.unshift(p.n + ".");
  if (p.ec && p.e.length) sentences.push(`${t.style}: ${styleText(p, lang)}.`);
  if (p.bic) sentences.push(t.bicS);
  if (lang === "es" && p.nota) sentences.push(p.nota.replace(/\s*\([^)]*\)\s*$/, "").replace(/[.\s]+$/, "") + ".");
  sentences.push(t.tail);
  let out = "";
  for (const s of sentences) if ((out + " " + s).trim().length <= 158) out = (out + " " + s).trim();
  return out || trunc(sentences[0], 158);
}
// Títulos y descripciones únicos: si dos lugares coinciden, la descripción lleva el nombre y el título un ordinal.
const countBy = (fn) => { const m = new Map(); for (const p of PIECES) for (const l of LANGS) { const k = l + "|" + fn(p, l); m.set(k, (m.get(k) ?? 0) + 1); } return m; };
const rawTitle = (p, lang) => {
  const dup = slugify(p.n).includes(slugify(p.m));
  return dup ? `${p.n} | Piedra y Tiempo` : `${p.n} – ${p.m} | Piedra y Tiempo`;
};
const titleCount = countBy(rawTitle), descCount = countBy((p, l) => metaDesc(p, l));
const ordinal = new Map(), seen = new Map();
for (const p of PIECES) { const k = rawTitle(p, "es"); seen.set(k, (seen.get(k) ?? 0) + 1); ordinal.set(p.id, seen.get(k)); }
const finalDesc = (p, lang) => (descCount.get(lang + "|" + metaDesc(p, lang)) > 1 ? metaDesc(p, lang, true) : metaDesc(p, lang));
const pieceTitle = (p, lang) => {
  const t = rawTitle(p, lang);
  return titleCount.get(lang + "|" + t) > 1 ? t.replace(" | Piedra", ` (${ordinal.get(p.id)}) | Piedra`) : t;
};

// ---------- vecinos (enlazado interno) ----------
const byTown = new Map();
for (const p of PIECES) (byTown.get(p.m) ?? byTown.set(p.m, []).get(p.m)).push(p);
const byType = new Map();
for (const p of PIECES) (byType.get(p.t) ?? byType.set(p.t, []).get(p.t)).push(p);
const sortName = (a, b) => a.n.localeCompare(b.n, "es");
function neighbours(p) {
  const same = (byTown.get(p.m) ?? []).filter((q) => q.id !== p.id).sort(sortName).slice(0, 6);
  const ids = new Set([p.id, ...same.map((q) => q.id)]);
  const near = PIECES.filter((q) => !ids.has(q.id)).map((q) => ({ q, d: distanceKm([p.la, p.lo], [q.la, q.lo]) })).sort((a, b) => a.d - b.d).slice(0, Math.max(0, 8 - same.length)).map((x) => x.q);
  return { same, near };
}

// ---------- plantilla ----------
const write = (rel, html) => {
  const file = path.join(DIST, rel, "index.html");
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, html);
};
function spaPage({ lang, head, root = "", body = "" }) {
  return tpl
    .replace(headRe, () => head)
    .replace(bodyRe, () => body)
    .replace(/<html lang="[^"]*"/, `<html lang="${lang}"`)
    .replace('<div id="root"></div>', () => `<div id="root">${root}</div>`);
}
function staticPage({ lang, head, main }) {
  return `<!doctype html>
<html lang="${lang}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <meta name="theme-color" content="#2e1625" />
    <link rel="icon" href="${href("favicon.svg")}" type="image/svg+xml" />
    <link rel="apple-touch-icon" href="${href("apple-touch-icon.png")}" />
    ${head}
  </head>
  <body>
    <main class="seo-w">${main}</main>
  </body>
</html>
`;
}
const langSwitch = (alts, cur) => `<p class="small">${LANGS.map((l) => (l === cur ? `<strong>${l.toUpperCase()}</strong>` : `<a href="${alts[l]}" hreflang="${l}" lang="${l}">${l.toUpperCase()}</a>`)).join(" · ")}</p>`;
const li = (rel, text, extra = "") => `<li><a href="${href(rel)}">${esc(text)}</a>${extra}</li>`;

let nPlaces = 0, nIndex = 0;

// ---------- páginas de lugar ----------
for (const p of PIECES) {
  const alts = altsOf((l) => relPlace(l, p));
  sitemapEntries.push({ alts, pri: p.ph ? "0.8" : "0.7" });
  const { same, near } = neighbours(p);
  const region = regions.regionOf(p.m);
  for (const lang of LANGS) {
    const t = T[lang];
    const title = pieceTitle(p, lang);
    const desc = finalDesc(p, lang);
    const canonical = alts[lang];
    const alt = t.photoAlt(p, p.m);
    const psrc = (ph) => (ph.loc ? BASE + ph.th.replace(/^\//, "") : thumbAt(ph.th, 960));
    const pimg = (ph) => (ph.loc ? SITE + ph.th.replace(/^\//, "") : ph.th);
    const credit = (ph) => ph.loc ? esc(tr(lang, "photoCourtesy")) : `${tr(lang, "photoBy")}: ${esc(ph.a || "—")} · ${ph.licu ? `<a href="${esc(ph.licu)}" rel="noopener">${esc(ph.lic)}</a>` : esc(ph.lic)}${ph.page ? ` · <a href="${esc(ph.page)}" rel="noopener">${String(ph.page).startsWith("https://www.flickr.com/") ? "Flickr" : "Wikimedia Commons"}</a>` : ""}`;
    const fig = (ph) => `<figure><img src="${esc(psrc(ph))}" alt="${esc(alt)}" width="960" height="720" style="max-width:100%;height:auto" referrerpolicy="no-referrer" /><figcaption>${credit(ph)}</figcaption></figure>`;
    const phCredit = p.ph ? [p.ph, ...(p.gal || [])].map(fig).join("\n") : "";
    const image = p.ph ? pimg(p.ph) : OG_IMAGE;
    const extra = { iglesia: "Church", ermita: "Church", capilla: "Church", santuario: "Church", catedral: "Church", colegiata: "Church", monasterio: "PlaceOfWorship", convento: "PlaceOfWorship", castillo: "Castle", puente: "Bridge" }[p.t];
    const ld = {
      "@context": "https://schema.org",
      "@type": ["TouristAttraction", "LandmarksOrHistoricalBuildings", ...(extra ? [extra] : [])],
      name: p.n, description: desc, url: canonical, inLanguage: lang,
      geo: { "@type": "GeoCoordinates", latitude: p.la, longitude: p.lo },
      address: { "@type": "PostalAddress", addressLocality: p.m, addressRegion: "La Rioja", addressCountry: "ES" },
      isAccessibleForFree: true,
      ...(p.ph ? { image: { "@type": "ImageObject", contentUrl: pimg(p.ph), creditText: p.ph.loc ? tr(lang, "photoCourtesy") : (p.ph.a || undefined), creator: !p.ph.loc && p.ph.a ? { "@type": "Person", name: p.ph.a } : undefined, license: p.ph.licu || undefined, acquireLicensePage: p.ph.page || undefined } } : {}),
      sameAs: [p.wp, p.wd ? `https://www.wikidata.org/wiki/${p.wd}` : null].filter(Boolean),
      ...(p.bic ? { additionalProperty: { "@type": "PropertyValue", name: "BIC", value: p.code.length ? p.code.join(", ") : "Bien de Interés Cultural" } } : {}),
      ...(p.sc && p.s.length ? { temporalCoverage: `${Math.min(...p.s)}th–${Math.max(...p.s)}th century` } : {}),
    };
    const crumbs = { "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: [
      { "@type": "ListItem", position: 1, name: "Piedra y Tiempo", item: abs(lang === "es" ? "" : lang + "/") },
      { "@type": "ListItem", position: 2, name: t.hub, item: abs(relHub(lang)) },
      { "@type": "ListItem", position: 3, name: p.m, item: abs(relTown(lang, p.m)) },
      { "@type": "ListItem", position: 4, name: p.n, item: canonical },
    ] };
    const head = headBlock({ lang, title, desc, canonical, alts, image, imageAlt: p.ph ? alt : "", ogType: "article", jsonld: [ld, crumbs], css: CSS });
    const facts = [
      [tr(lang, "dating"), datingText(p, lang)],
      [tr(lang, "style"), p.ec && p.e.length ? styleText(p, lang) : tr(lang, "study")],
      [tr(lang, "protection"), p.bic ? tr(lang, "bic") + (p.code.length ? " (" + p.code.join(", ") + ")" : "") : tr(lang, "noProtection")],
      [tr(lang, "regionLabel"), region ? regions.regionName(lang, region) : ""],
      [tr(lang, "comarca"), p.c ?? ""],
      [t.coord, `${p.la.toFixed(5)}, ${p.lo.toFixed(5)}`],
    ].filter(([, v]) => v);
    const root = `<article class="seo-w">
<nav class="bc" aria-label="breadcrumb"><a href="${href(lang === "es" ? "" : lang + "/")}">Piedra y Tiempo</a> › <a href="${href(relHub(lang))}">${t.hub}</a> › <a href="${href(relTown(lang, p.m))}">${esc(p.m)}</a></nav>
<h1>${esc(p.n)}</h1>
<p>${esc(tipoName(p, lang))}${p.ru ? " · " + tr(lang, "ruins") : ""} · ${esc(p.m)}${p.c ? " · " + tr(lang, "comarca") + ": " + esc(p.c) : ""}</p>
${phCredit}
<p>${esc(describe(p, lang))}</p>
${p.sg ? `<p>${esc(p.sg[lang])}</p>` : ""}
<dl>${facts.map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join("")}</dl>
${p.nota ? `<p><strong>${t.nota}:</strong> <span lang="es">${esc(p.nota)}</span></p>` : ""}
<p><a class="btn" href="${href("")}${lang === "es" ? "" : lang + "/"}#/p/${encodeURIComponent(p.id)}">${t.map}</a></p>
<h2>${t.other} ${esc(p.m)} · ${t.near}</h2>
<ul>${[...same, ...near].map((q) => li(relPlace(lang, q), q.n, ` <small>(${esc(q.m)})</small>`)).join("")}</ul>
<p class="small">${p.wp ? `<a href="${esc(p.wp)}" rel="noopener">Wikipedia</a> · ` : ""}<a href="${esc(p.src.find((s) => /openstreetmap/i.test(s.u))?.u ?? "https://www.openstreetmap.org/")}" rel="noopener">OpenStreetMap</a></p>
${langSwitch(alts, lang)}
</article>`;
    write(relPlace(lang, p), spaPage({ lang, head, root }));
    nPlaces++;
  }
}

// ---------- índices: hub, tipos, municipios ----------
const towns = [...byTown.keys()].sort((a, b) => a.localeCompare(b, "es"));
const typesPresent = Object.keys(TIPOS).filter((k) => byType.has(k));
const H = {
  hub: { es: (n) => `Patrimonio de La Rioja: ${n} lugares por municipio y tipo`, en: (n) => `Heritage of La Rioja: ${n} places by town and type`, fr: (n) => `Patrimoine de La Rioja : ${n} lieux par commune et par type` },
  hubD: { es: (n) => `Listado de ${n} iglesias, ermitas, monasterios, castillos, palacios y puentes de La Rioja (siglos V–XVIII), ordenado por municipio, con enlace al mapa interactivo.`, en: (n) => `List of ${n} churches, hermitages, monasteries, castles, palaces and bridges in La Rioja, Spain (5th–18th c.), by town, linked to the interactive map.`, fr: (n) => `Liste de ${n} églises, ermitages, monastères, châteaux, palais et ponts de La Rioja, Espagne (Ve–XVIIIe s.), par commune, avec lien vers la carte interactive.` },
  type: { es: (pl) => `${pl} de La Rioja`, en: (pl) => `${pl} in La Rioja`, fr: (pl) => `${pl} de La Rioja` },
  town: { es: (m) => `Patrimonio en ${m}`, en: (m) => `Heritage in ${m}`, fr: (m) => `Patrimoine à ${m}` },
};
const mapBtn = (lang, municipio = "") => `<p><a class="btn" href="${href(lang === "es" ? "" : lang + "/")}${municipio ? "?municipio=" + encodeURIComponent(slugify(municipio)) : ""}">${T[lang].map}</a></p>`;
const crumbLd = (lang, items) => ({ "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: items.map(([name, item], i) => ({ "@type": "ListItem", position: i + 1, name, item })) });

// Hub
{
  const alts = altsOf(relHub);
  sitemapEntries.push({ alts, pri: "0.9" });
  for (const lang of LANGS) {
    const t = T[lang];
    const title = `${H.hub[lang](TOTAL)} | Piedra y Tiempo`, desc = H.hubD[lang](TOTAL);
    const head = headBlock({ lang, title, desc, canonical: alts[lang], alts, jsonld: [crumbLd(lang, [["Piedra y Tiempo", abs(lang === "es" ? "" : lang + "/")], [t.hub, alts[lang]]])], css: CSS });
    const main = `<nav class="bc"><a href="${href(lang === "es" ? "" : lang + "/")}">Piedra y Tiempo</a> › ${t.hub}</nav>
<h1>${esc(H.hub[lang](TOTAL))}</h1><p>${esc(desc)}</p>${mapBtn(lang)}
<h2>${t.types}</h2><ul class="cols">${typesPresent.map((k) => li(relType(lang, k), TYPE_PL[lang][k], ` (${byType.get(k).length})`)).join("")}</ul>
<h2>${t.towns}</h2>${towns.map((m) => `<h3><a href="${href(relTown(lang, m))}">${esc(m)}</a></h3><ul class="cols">${byTown.get(m).slice().sort(sortName).map((q) => li(relPlace(lang, q), q.n)).join("")}</ul>`).join("")}
${langSwitch(alts, lang)}`;
    write(relHub(lang), staticPage({ lang, head, main })); nIndex++;
  }
}
// Tipos
for (const k of typesPresent) {
  const alts = altsOf((l) => relType(l, k));
  sitemapEntries.push({ alts, pri: "0.8" });
  const list = byType.get(k).slice().sort((a, b) => a.m.localeCompare(b.m, "es") || sortName(a, b));
  for (const lang of LANGS) {
    const t = T[lang];
    const h1 = H.type[lang](TYPE_PL[lang][k]);
    const title = `${h1} (${list.length}) | Piedra y Tiempo`;
    const desc = trunc({
      es: `${list.length} ${TYPE_PL.es[k].toLowerCase()} del patrimonio de La Rioja (siglos V–XVIII), por municipio: ${list.slice(0, 5).map((q) => q.n).join(", ")}… con fotos, datación y mapa.`,
      en: `${list.length} ${TYPE_PL.en[k].toLowerCase()} of La Rioja's heritage (5th–18th c.) by town: ${list.slice(0, 5).map((q) => q.n).join(", ")}… with photos, dating and map.`,
      fr: `${list.length} ${TYPE_PL.fr[k].toLowerCase()} du patrimoine de La Rioja (Ve–XVIIIe s.) par commune : ${list.slice(0, 5).map((q) => q.n).join(", ")}… avec photos, datation et carte.`,
    }[lang], 158);
    const head = headBlock({ lang, title, desc, canonical: alts[lang], alts, jsonld: [crumbLd(lang, [["Piedra y Tiempo", abs(lang === "es" ? "" : lang + "/")], [t.hub, abs(relHub(lang))], [TYPE_PL[lang][k], alts[lang]]])], css: CSS });
    const main = `<nav class="bc"><a href="${href(lang === "es" ? "" : lang + "/")}">Piedra y Tiempo</a> › <a href="${href(relHub(lang))}">${t.hub}</a> › ${esc(TYPE_PL[lang][k])}</nav>
<h1>${esc(h1)}</h1><p>${esc(desc)}</p>${mapBtn(lang)}
<ul class="cols">${list.map((q) => li(relPlace(lang, q), q.n, ` <small>(${esc(q.m)})</small>`)).join("")}</ul>${langSwitch(alts, lang)}`;
    write(relType(lang, k), staticPage({ lang, head, main })); nIndex++;
  }
}
// Municipios
for (const m of towns) {
  const alts = altsOf((l) => relTown(l, m));
  sitemapEntries.push({ alts, pri: "0.8" });
  const list = byTown.get(m).slice().sort(sortName);
  const comarca = list.find((q) => q.c)?.c;
  for (const lang of LANGS) {
    const t = T[lang];
    const h1 = H.town[lang](m);
    const title = `${h1}, La Rioja: ${list.length} ${t.places} | Piedra y Tiempo`;
    const desc = trunc({
      es: `${h1}${comarca ? ` (comarca de ${comarca})` : ""}: ${list.slice(0, 4).map((q) => q.n).join(", ")}… ${list.length} lugares con foto, datación y mapa.`,
      en: `${h1}${comarca ? ` (district of ${comarca})` : ""}: ${list.slice(0, 4).map((q) => q.n).join(", ")}… ${list.length} places with photos, dating and map.`,
      fr: `${h1}${comarca ? ` (comarque de ${comarca})` : ""} : ${list.slice(0, 4).map((q) => q.n).join(", ")}… ${list.length} lieux avec photos, datation et carte.`,
    }[lang], 158);
    const head = headBlock({ lang, title, desc, canonical: alts[lang], alts, jsonld: [crumbLd(lang, [["Piedra y Tiempo", abs(lang === "es" ? "" : lang + "/")], [t.hub, abs(relHub(lang))], [m, alts[lang]]])], css: CSS });
    const main = `<nav class="bc"><a href="${href(lang === "es" ? "" : lang + "/")}">Piedra y Tiempo</a> › <a href="${href(relHub(lang))}">${t.hub}</a> › ${esc(m)}</nav>
<h1>${esc(h1)}</h1><p>${esc(desc)}</p>${mapBtn(lang, m)}
<ul>${list.map((q) => li(relPlace(lang, q), q.n, ` <small>(${esc(tipoName(q, lang))})</small>`)).join("")}</ul>${langSwitch(alts, lang)}`;
    write(relTown(lang, m), staticPage({ lang, head, main })); nIndex++;
  }
}

// ---------- portadas EN / FR (la ES es dist/index.html) ----------
for (const lang of ["en", "fr"]) write(lang + "/", spaPage({ lang, head: homeHead(lang, TOTAL), body: homeBody(lang, TOTAL, BASE) }));
sitemapEntries.unshift({ alts: Object.fromEntries(LANGS.map((l) => [l, SITE + (l === "es" ? "" : l + "/")])), pri: "1.0" });

// ---------- sitemap.xml y robots.txt ----------
const urlEntry = (loc, e) => `  <url><loc>${loc}</loc><lastmod>${LASTMOD}</lastmod><priority>${e.pri}</priority>${LANGS.map((l) => `<xhtml:link rel="alternate" hreflang="${l}" href="${e.alts[l]}"/>`).join("")}<xhtml:link rel="alternate" hreflang="x-default" href="${e.alts.es}"/></url>`;
const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${sitemapEntries.flatMap((e) => LANGS.map((l) => urlEntry(e.alts[l], e))).join("\n")}
</urlset>
`;
fs.writeFileSync(path.join(DIST, "sitemap.xml"), xml);
fs.writeFileSync(path.join(DIST, "robots.txt"), `User-agent: *\nAllow: /\n\nSitemap: ${SITE}sitemap.xml\n`);
await vite.close();
console.log(`SEO: ${nPlaces} páginas de lugar, ${nIndex} índices, 2 portadas, sitemap con ${sitemapEntries.length * 3} URLs`);
