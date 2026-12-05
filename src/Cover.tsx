import { useEffect, useRef, useState } from "react";
import { openExternal } from "./data";
import { LANGS, tr, type Lang } from "./i18n";

const PAGE = "https://commons.wikimedia.org/wiki/File:Monasterio_de_Yuso_2.jpg";
const LIC = "https://creativecommons.org/licenses/by/2.0";

/**
 * Portada de bienvenida. La primera vez es completa (botón «Explorar», se puede saltar);
 * las siguientes es un destello breve de 1,4 s que se cierra solo o con un toque.
 */
export function Cover({ lang, setLang, brief, onDone }: { lang: Lang; setLang: (l: Lang) => void; brief: boolean; onDone: () => void }) {
  const [leaving, setLeaving] = useState(false);
  const go = useRef<HTMLButtonElement>(null);
  const done = useRef(false);

  const finish = () => {
    if (done.current) return;
    done.current = true;
    setLeaving(true);
    window.setTimeout(onDone, 450);
  };

  useEffect(() => {
    if (brief) {
      const t = window.setTimeout(finish, 1400);
      return () => window.clearTimeout(t);
    }
    go.current?.focus({ preventScroll: true });
    const key = (e: KeyboardEvent) => e.key === "Escape" && finish();
    window.addEventListener("keydown", key);
    return () => window.removeEventListener("keydown", key);
  }, []);

  const ext = (url: string) => (e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    openExternal(url);
  };
  const base = import.meta.env.BASE_URL;

  return (
    <div
      className={`cover ${brief ? "brief" : ""} ${leaving ? "leaving" : ""}`}
      role="dialog"
      aria-modal="true"
      aria-label="Piedra y Tiempo – La Rioja"
      data-testid="cover"
      onClick={brief ? finish : undefined}
    >
      <div className="cover-img" style={{ backgroundImage: `url(${base}portada-yuso.jpg)` }} aria-hidden="true" />
      <div className="cover-shade" aria-hidden="true" />
      {!brief && (
        <div className="cover-top">
          <div className="langs" role="group" aria-label="Idioma / Language / Langue">
            {LANGS.map((l) => (
              <button key={l} className={l === lang ? "on" : ""} onClick={() => setLang(l)}>{l.toUpperCase()}</button>
            ))}
          </div>
          <button className="cover-skip" onClick={finish}>{tr(lang, "skip")} ✕</button>
        </div>
      )}
      <div className="cover-body">
        <img className="cover-logo" src={`${base}favicon.svg`} alt="" width={56} height={56} />
        <p className="cover-kicker">{tr(lang, "coverKicker")}</p>
        <h1 className="cover-title">
          <span>Piedra y Tiempo</span> <span>– La Rioja</span>
        </h1>
        {!brief && <p className="cover-sub">{tr(lang, "coverSub")}</p>}
        {!brief && (
          <button ref={go} className="cover-go" onClick={finish} data-testid="cover-go">
            {tr(lang, "explore")} <span aria-hidden="true">→</span>
          </button>
        )}
        <p className="cover-credit">
          {tr(lang, "coverPhoto")} ·{" "}
          <a href={LIC} onClick={ext(LIC)}>CC BY 2.0</a> ·{" "}
          <a href={PAGE} onClick={ext(PAGE)}>Wikimedia Commons</a>
        </p>
      </div>
    </div>
  );
}
