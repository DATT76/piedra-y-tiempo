import type { Piece } from "./data";
import { directionsUrl, openExternal } from "./data";
import { tr, type Lang } from "./i18n";
import { fmtDist, fmtTime, type Directions } from "./nav";

/** Bloque de la ficha: modo, resumen de la ruta y botón de navegación. */
export function RouteCard({ p, lang, dir, onStart }: { p: Piece; lang: Lang; dir: Directions; onStart: () => void }) {
  if (!dir.dest || dir.dest.id !== p.id) return null;
  return (
    <section className="route-card" data-testid="route-card" aria-live="polite">
      <div className="seg" role="group" aria-label={tr(lang, "navMode")}>
        {(["car", "foot"] as const).map((m) => (
          <button key={m} className={`btn ${dir.mode === m ? "on" : ""}`} aria-pressed={dir.mode === m} onClick={() => dir.changeMode(m)}>
            {tr(lang, m === "car" ? "dirCar" : "dirFoot")}
          </button>
        ))}
      </div>
      {dir.status === "loading" && <p className="route-msg">{tr(lang, "dirLoading")}</p>}
      {dir.status === "error" && (
        <p className="route-msg err">
          {tr(lang, dir.error)}{" "}
          <a href={directionsUrl(p)} onClick={(e) => { e.preventDefault(); openExternal(directionsUrl(p)); }}>{tr(lang, "openMaps")}</a>
        </p>
      )}
      {dir.status === "ready" && dir.route && (
        <>
          <p className="route-sum"><strong>{fmtDist(dir.route.distance, lang)}</strong> · {fmtTime(dir.route.duration)}</p>
          <div className="actions">
            <button className="btn primary" onClick={onStart}>▶ {tr(lang, "navStart")}</button>
            <button className="btn ghost" onClick={dir.clear}>{tr(lang, "navClear")}</button>
          </div>
        </>
      )}
    </section>
  );
}

/** Banner de navegación sobre el mapa: siguiente maniobra, distancia restante y salida. */
export function NavOverlay({ lang, dir }: { lang: Lang; dir: Directions }) {
  if (!dir.navigating || !dir.route) return null;
  const p = dir.prog;
  return (
    <div className="nav-overlay" data-testid="nav-overlay" role="status" aria-live="polite">
      <div className="nav-top">
        {p && !dir.gpsLost ? (
          <>
            {!p.arrived && <span className="nav-dist">{fmtDist(p.toNext, lang)}</span>}
            <span className="nav-instr">{p.instr}</span>
          </>
        ) : (
          <span className="nav-instr">{tr(lang, "navWaitGps")}</span>
        )}
        {dir.recalc && <span className="nav-sub">{tr(lang, "navRecalc")}</span>}
      </div>
      <div className="nav-bottom">
        <span>{p ? tr(lang, "navRemaining", { d: fmtDist(p.remaining, lang) }) : fmtDist(dir.route.distance, lang)}</span>
        <button className="btn primary" onClick={dir.exitNav}>✕ {tr(lang, "navExit")}</button>
      </div>
    </div>
  );
}
