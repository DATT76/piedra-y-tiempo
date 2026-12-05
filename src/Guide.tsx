import { useEffect, useRef, useState } from "react";
import { tr, type Lang } from "./i18n";

type Step = { icon: string; title: string; text: string };

const STEPS: Record<Lang, Step[]> = {
  es: [
    { icon: "◉", title: "El mapa y los filtros", text: "Cada punto es un lugar del patrimonio y su color indica el tipo (templos, monasterios, militar, civil). Los círculos con número agrupan puntos: púlsalos para acercar. Con «Filtros» eliges tipo, estilo, siglo, comarca, protección o solo tus favoritos." },
    { icon: "⌕", title: "Buscar", text: "Escribe el nombre de un lugar o de un municipio en el buscador. No hace falta poner tildes." },
    { icon: "◎", title: "Cerca de mí", text: "Ordena la lista por distancia y marca tu posición en el mapa. Funciona dentro de La Rioja y tu ubicación nunca sale de tu dispositivo." },
    { icon: "★", title: "La ficha", text: "Pulsa un punto o un resultado para ver foto, datación, protección y fuentes. «Cómo llegar» abre tu aplicación de mapas y ☆ guarda el lugar en tus favoritos (solo en este dispositivo)." },
    { icon: "ⓘ", title: "Datos en estudio o discutidos", text: "«En proceso de estudio» significa que el siglo o el estilo aún no tiene una fuente fiable. «Según algunas fuentes…» indica que los estudios discrepan y se muestran las dos versiones." },
  ],
  en: [
    { icon: "◉", title: "The map and filters", text: "Each dot is a heritage site and its colour shows the type (churches, monasteries, military, civil). Numbered circles group dots: tap them to zoom in. “Filters” lets you choose type, style, century, district, protection or only your favourites." },
    { icon: "⌕", title: "Search", text: "Type the name of a place or a municipality in the search box. Accents are optional." },
    { icon: "◎", title: "Near me", text: "Sorts the list by distance and marks your position on the map. It works inside La Rioja and your location never leaves your device." },
    { icon: "★", title: "The place sheet", text: "Tap a dot or a result to see photo, dating, protection and sources. “Directions” opens your maps app and ☆ saves the place to your favourites (on this device only)." },
    { icon: "ⓘ", title: "Data under study or disputed", text: "“Under study” means the century or style does not yet have a reliable source. “According to some sources…” means studies disagree, so both versions are shown." },
  ],
  fr: [
    { icon: "◉", title: "La carte et les filtres", text: "Chaque point est un lieu du patrimoine et sa couleur indique le type (églises, monastères, militaire, civil). Les cercles numérotés regroupent les points : touchez-les pour zoomer. « Filtres » permet de choisir type, style, siècle, comarque, protection ou seulement vos favoris." },
    { icon: "⌕", title: "Rechercher", text: "Saisissez le nom d’un lieu ou d’une commune dans la barre de recherche. Les accents sont facultatifs." },
    { icon: "◎", title: "Autour de moi", text: "Trie la liste par distance et marque votre position sur la carte. Cela fonctionne dans La Rioja et votre position ne quitte jamais votre appareil." },
    { icon: "★", title: "La fiche", text: "Touchez un point ou un résultat pour voir photo, datation, protection et sources. « Itinéraire » ouvre votre application de cartes et ☆ enregistre le lieu dans vos favoris (sur cet appareil uniquement)." },
    { icon: "ⓘ", title: "Données à l’étude ou discutées", text: "« En cours d’étude » signifie que le siècle ou le style n’a pas encore de source fiable. « Selon certaines sources… » indique que les études divergent et que les deux versions sont affichées." },
  ],
};

const SAMPLE: Record<Lang, string> = {
  es: "Según algunas fuentes, s. XIII; según otras, s. XIV.",
  en: "According to some sources, 13th century; according to others, 14th century.",
  fr: "Selon certaines sources, XIIIe siècle ; selon d’autres, XIVe siècle.",
};

export function Guide({ lang, onClose }: { lang: Lang; onClose: () => void }) {
  const [i, setI] = useState(0);
  const steps = STEPS[lang];
  const s = steps[i];
  const last = i === steps.length - 1;
  const next = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
      if (e.key === "ArrowRight") setI((n) => Math.min(n + 1, steps.length - 1));
      if (e.key === "ArrowLeft") setI((n) => Math.max(n - 1, 0));
    };
    window.addEventListener("keydown", key);
    return () => window.removeEventListener("keydown", key);
  }, [steps.length, onClose]);
  useEffect(() => next.current?.focus({ preventScroll: true }), [i]);

  return (
    <div className="guide-back" onClick={onClose} data-testid="guide">
      <section className="guide" role="dialog" aria-modal="true" aria-label={tr(lang, "guide")} onClick={(e) => e.stopPropagation()}>
        <header className="guide-head">
          <span className="guide-kicker">{tr(lang, "guide")} · {i + 1}/{steps.length}</span>
          <button className="btn ghost" onClick={onClose} aria-label={tr(lang, "closeGuide")}>✕</button>
        </header>
        <div className="guide-step" key={i}>
          <div className="guide-icon" aria-hidden="true">{s.icon}</div>
          <h2>{s.title}</h2>
          <p>{s.text}</p>
          {i === 4 && (
            <div className="guide-sample">
              <span className="study">{tr(lang, "study")}</span>
              <p className="nota segun"><strong>ⓘ</strong> {SAMPLE[lang]}</p>
            </div>
          )}
        </div>
        <div className="guide-dots" aria-hidden="true">
          {steps.map((_, n) => <i key={n} className={n === i ? "on" : ""} />)}
        </div>
        <footer className="guide-foot">
          <button className="btn ghost" onClick={() => setI(i - 1)} style={{ visibility: i === 0 ? "hidden" : "visible" }}>{tr(lang, "prev")}</button>
          <button ref={next} className="btn primary" onClick={() => (last ? onClose() : setI(i + 1))}>
            {tr(lang, last ? "start" : "next")}
          </button>
        </footer>
      </section>
    </div>
  );
}
