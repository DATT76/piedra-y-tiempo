import { DATA, PIECES, name, openExternal } from "./data";
import { tr, type Lang } from "./i18n";

const L = (url: string, text?: string) => (
  <a href={url} onClick={(e) => { e.preventDefault(); openExternal(url); }}>{text ?? url}</a>
);

const TXT: Record<Lang, { intro: string; study: string; privacy: string; data: string; map: string; photos: string; wiki: string; gen: string }> = {
  es: {
    intro: "Piedra y Tiempo reúne iglesias, ermitas, monasterios, castillos, torres y edificios civiles de La Rioja desde la Edad Media (siglo V) hasta el siglo XVIII. No incluye yacimientos arqueológicos ni obras romanas o anteriores.",
    study: "«En proceso de estudio» indica que el siglo o el estilo de ese lugar todavía no está documentado con una fuente fiable, o que las fuentes discrepan. Esos lugares se muestran igualmente y se irán completando.",
    privacy: "Sin cuentas, sin anuncios y sin pagos. Solo cuando abres el mapa desde caminosyecosdelarioja.com se cuenta la visita de forma anónima: sin cookies, sin guardar tu dirección IP y sin identificarte. Los favoritos y el idioma se guardan solo en este dispositivo. La ubicación («Cerca de mí») se usa solo en el dispositivo y no se envía a ningún servidor.",
    data: "Datos",
    map: "Mapa",
    photos: "Fotografías (Wikimedia Commons y Flickr, licencia indicada en cada foto)",
    wiki: "Los enlaces a Wikipedia se ofrecen como referencia; sus textos (CC BY-SA) no se reproducen. Las descripciones de cada ficha se generan a partir de los campos del propio conjunto de datos.",
    gen: "Datos generados el {d}. Lugares: {n}.",
  },
  en: {
    intro: "Piedra y Tiempo (Stone and Time) maps churches, hermitages, monasteries, castles, towers and civil buildings in La Rioja from the Middle Ages (5th century) to the 18th century. Archaeological sites and Roman or earlier works are not included.",
    study: "“Under study” means that the century or style of that place is not yet documented by a reliable source, or that sources disagree. These places are still shown and will be completed over time.",
    privacy: "No accounts, ads or payments. Only when you open the map from caminosyecosdelarioja.com is the visit counted anonymously: no cookies, no IP address stored and no way to identify you. Favourites and language are stored only on this device. Your location (“Near me”) is used on the device only and never sent to any server.",
    data: "Data",
    map: "Map",
    photos: "Photos (Wikimedia Commons and Flickr, licence shown for each photo)",
    wiki: "Wikipedia links are given for reference; their text (CC BY-SA) is not reproduced. Each place's description is generated from the dataset's own fields.",
    gen: "Data generated on {d}. Places: {n}.",
  },
  fr: {
    intro: "Piedra y Tiempo (Pierre et Temps) recense églises, ermitages, monastères, châteaux, tours et édifices civils de La Rioja, du Moyen Âge (Ve siècle) au XVIIIe siècle. Les sites archéologiques et les ouvrages romains ou antérieurs ne sont pas inclus.",
    study: "« En cours d'étude » signifie que le siècle ou le style de ce lieu n’est pas encore documenté par une source fiable, ou que les sources divergent. Ces lieux restent affichés et seront complétés.",
    privacy: "Pas de compte, de publicité ni de paiement. Seule l’ouverture de la carte depuis caminosyecosdelarioja.com est comptée, de façon anonyme : sans cookies, sans enregistrer votre adresse IP et sans vous identifier. Les favoris et la langue sont enregistrés uniquement sur cet appareil. Votre position (« Autour de moi ») reste sur l’appareil et n’est envoyée à aucun serveur.",
    data: "Données",
    map: "Carte",
    photos: "Photos (Wikimedia Commons et Flickr, licence indiquée pour chaque photo)",
    wiki: "Les liens vers Wikipédia sont donnés à titre de référence ; leurs textes (CC BY-SA) ne sont pas reproduits. La description de chaque lieu est générée à partir des champs du jeu de données.",
    gen: "Données générées le {d}. Lieux : {n}.",
  },
};

export function Credits({ lang, onClose }: { lang: Lang; onClose: () => void }) {
  const t = TXT[lang];
  const photos = PIECES.filter((p) => p.ph);
  return (
    <article className="credits" data-testid="credits">
      <div className="ficha-top">
        <button className="btn ghost" onClick={onClose}>← {tr(lang, "back")}</button>
      </div>
      <h2>{tr(lang, "about")}</h2>
      <p>{t.intro}</p>
      <p className="study-box"><span className="study">{tr(lang, "study")}</span> {t.study}</p>
      <p>{t.privacy}</p>
      <p className="muted">{tr(lang, "install")}</p>
      <p className="muted">{t.gen.replace("{d}", DATA.meta.generado).replace("{n}", String(DATA.meta.total))}</p>

      <h2>{tr(lang, "credits")}</h2>
      <h3>{t.data}</h3>
      <ul>
        <li>Wikidata — CC0 1.0 · {L("https://www.wikidata.org/")}</li>
        <li>© OpenStreetMap contributors — ODbL 1.0 · {L("https://www.openstreetmap.org/copyright")}</li>
        <li>IDERioja, Gobierno de La Rioja (BIC, municipal boundaries) — CC BY 4.0 · {L("https://www.iderioja.larioja.org/")}</li>
        <li>Ministerio de Cultura — BIC codes · {L("https://www.cultura.gob.es/")}</li>
        <li>Wikipedia (es) — CC BY-SA 4.0 (links/facts only) · {L("https://es.wikipedia.org/")}</li>
        <li>Dataset: ODbL 1.0 (contains OpenStreetMap data) · {L("https://github.com/DATT76/piedra-y-tiempo/tree/main/data", "github.com/DATT76/piedra-y-tiempo/data")}</li>
      </ul>
      <p className="muted">{t.wiki}</p>
      <h3>{t.map}</h3>
      <ul>
        <li>{tr(lang, "riojaBoundary")}: © Instituto Geográfico Nacional de España (IGN) · {L("https://api-features.ign.es/collections/administrativeunit", "IGN – Unidades administrativas")}</li>
        <li>{tr(lang, "coverPhoto")} — CC BY 2.0 · {L("https://commons.wikimedia.org/wiki/File:Monasterio_de_Yuso_2.jpg", "File:Monasterio_de_Yuso_2.jpg")}</li>
        <li>MapLibre GL JS (BSD-3) · {L("https://maplibre.org/")}</li>
        <li>OpenFreeMap · {L("https://openfreemap.org/")} — © OpenMapTiles · {L("https://www.openmaptiles.org/")} — © OpenStreetMap contributors</li>
      </ul>
      <h3>{t.photos} ({photos.length})</h3>
      <ul className="photo-credits">
        {photos.map((p) => (
          <li key={p.id}>
            <strong>{name(p, lang)}</strong> — {p.ph!.loc ? tr(lang, "photoCourtesy") : <>{p.ph!.a || "—"} · {p.ph!.licu ? L(p.ph!.licu, p.ph!.lic) : p.ph!.lic}</>}{p.ph!.page ? <> · {L(p.ph!.page, p.ph!.file ?? undefined)}</> : null}
          </li>
        ))}
      </ul>
    </article>
  );
}
