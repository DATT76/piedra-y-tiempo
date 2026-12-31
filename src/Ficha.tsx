import type { Piece } from "./data";
import { datingText, describe, name, openExternal, photoSrc, styleText, type Photo } from "./data";
import { RouteCard } from "./Directions";
import type { Directions } from "./nav";
import { regionColor, regionName, regionOf } from "./regions";
import { tr, TIPOS, type Lang } from "./i18n";
import { canonicalFor } from "./urls";

const ext = (url: string) => (e: React.MouseEvent) => {
  e.preventDefault();
  openExternal(url);
};

function PhotoCredit({ ph, lang }: { ph: Photo; lang: Lang }) {
  return (
    <>
      {ph.loc ? tr(lang, "photoCourtesy") : <>{tr(lang, "photoBy")}: {ph.a || "—"} ·{" "}</>}
      {!ph.loc && (ph.licu ? <a href={ph.licu} onClick={ext(ph.licu)}>{ph.lic}</a> : ph.lic)}
      {ph.page && (
        <>
          {" · "}
          <a href={ph.page} onClick={ext(ph.page)}>{ph.page.startsWith("https://www.flickr.com/") ? "Flickr" : "Wikimedia Commons"}</a>
        </>
      )}
    </>
  );
}

function Study({ lang }: { lang: Lang }) {
  return <span className="study">{tr(lang, "study")}</span>;
}

export function Ficha({ p, lang, fav, onFav, onClose, dist, dir, onStart }: { dir: Directions; onStart: () => void; p: Piece; lang: Lang; fav: boolean; onFav: () => void; onClose: () => void; dist: number | null }) {
  const T = TIPOS[p.t];
  const tipo = T ? (lang === "es" ? T.es : lang === "en" ? T.en : T.fr) : p.t;
  const share = async () => {
    const url = canonicalFor({ kind: "piece", id: p.id }, lang);
    try {
      if (navigator.share) await navigator.share({ title: name(p, lang), url });
      else {
        await navigator.clipboard.writeText(url);
        alert(tr(lang, "copied"));
      }
    } catch {
      /* cancelled */
    }
  };
  return (
    <article className="ficha" data-testid="ficha">
      <div className="ficha-top">
        <button className="btn ghost" onClick={onClose} aria-label={tr(lang, "close")}>← {tr(lang, "back")}</button>
        <div className="row gap">
          <button className={`btn ghost fav ${fav ? "on" : ""}`} onClick={onFav} aria-pressed={fav} title={tr(lang, fav ? "removeFav" : "addFav")}>
            {fav ? "★" : "☆"} <span className="sr">{tr(lang, fav ? "removeFav" : "addFav")}</span>
          </button>
          {typeof navigator !== "undefined" && (navigator.share || navigator.clipboard) && (
            <button className="btn ghost" onClick={share}>{tr(lang, "share")}</button>
          )}
        </div>
      </div>
      {p.ph && p.gal?.length ? (
        <div className="gallery" data-testid="gallery">
          {[p.ph, ...p.gal].map((ph, i) => (
            <figure className="photo" key={ph.th}>
              <img src={photoSrc(ph, 960)} alt={`${name(p, lang)} (${p.m}, La Rioja) – ${i + 1}/${p.gal!.length + 1}`} width={960} height={720} fetchPriority={i === 0 ? "high" : "auto"} loading={i === 0 ? undefined : "lazy"} decoding="async" referrerPolicy="no-referrer" />
              <figcaption>
                <PhotoCredit ph={ph} lang={lang} />
              </figcaption>
            </figure>
          ))}
        </div>
      ) : p.ph ? (
        <figure className="photo">
          <img src={photoSrc(p.ph, 960)} alt={`${name(p, lang)} (${p.m}, La Rioja)`} width={960} height={720} fetchPriority="high" decoding="async" referrerPolicy="no-referrer" />
          <figcaption>
            <PhotoCredit ph={p.ph} lang={lang} />
          </figcaption>
        </figure>
      ) : (
        <div className="photo none">{tr(lang, "noPhoto")}</div>
      )}
      <p className="kicker">{tipo}{p.ru ? ` · ${tr(lang, "ruins")}` : ""}{dist != null ? ` · ${tr(lang, "km", { d: dist.toFixed(1) })}` : ""}</p>
      <h2>{name(p, lang)}</h2>
      <p className="place">{p.m}{p.c ? ` · ${tr(lang, "comarca")}: ${p.c}` : ""}</p>

      <dl className="facts">
        {regionOf(p.m) && (
          <>
            <dt>{tr(lang, "regionLabel")}</dt>
            <dd><i className="reg-dot" style={{ background: regionColor(regionOf(p.m)) }} />{regionName(lang, regionOf(p.m))}</dd>
          </>
        )}
        <dt>{tr(lang, "dating")}</dt>
        <dd>{p.sc && p.s.length ? datingText(p, lang) : <Study lang={lang} />}</dd>
        <dt>{tr(lang, "style")}</dt>
        <dd>{p.ec && p.e.length ? styleText(p, lang) : <Study lang={lang} />}</dd>
        <dt>{tr(lang, "protection")}</dt>
        <dd>{p.bic ? <>{tr(lang, "bic")}{p.code.length ? <small className="code"> {p.code.join(", ")}</small> : null}</> : tr(lang, "noProtection")}</dd>
        {p.est && (
          <>
            <dt>{tr(lang, "condition")}</dt>
            <dd>{p.est[lang]}</dd>
          </>
        )}
        {p.conf && (p.sc || p.ec) && (
          <>
            <dt>{tr(lang, "confidence")}</dt>
            <dd>{tr(lang, "conf_" + p.conf)}</dd>
          </>
        )}
      </dl>
      {p.sg && (
        <p className="nota segun" data-testid="segun"><strong>ⓘ</strong> {p.sg[lang]}</p>
      )}
      <p className="desc">{describe(p, lang)}</p>
      {p.nota && (
        <p className="nota"><strong>{tr(lang, "datingNote")}:</strong> {p.nota}</p>
      )}
      <div className="actions">
        <button className="btn primary" onClick={() => dir.request(p)} data-testid="directions">{tr(lang, "directions")}</button>
        {p.wp && <a className="btn" href={p.wp} onClick={ext(p.wp)}>Wikipedia</a>}
        {p.wd && <a className="btn" href={`https://www.wikidata.org/wiki/${p.wd}`} onClick={ext(`https://www.wikidata.org/wiki/${p.wd}`)}>Wikidata</a>}
      </div>
      <RouteCard p={p} lang={lang} dir={dir} onStart={onStart} />
      <details className="sources">
        <summary>{tr(lang, "links")}</summary>
        <ul>
          {p.src.map((s) => (
            <li key={s.u}>
              <a href={s.u} onClick={ext(s.u)}>{s.l}</a>
              {s.lic ? <small> · {s.lic}</small> : null}
            </li>
          ))}
        </ul>
      </details>
    </article>
  );
}
