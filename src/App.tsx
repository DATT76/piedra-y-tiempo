import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { MapView } from "./MapView";
import { Ficha } from "./Ficha";
import { NavOverlay } from "./Directions";
import { useDirections } from "./nav";
import { Credits } from "./Credits";
import { Cover } from "./Cover";
import { Guide } from "./Guide";
import { inRioja } from "./geo";
import { municipioFromSearch, resolveMunicipio } from "./municipio";
import { slugify } from "./slug";
import { REGIONS, regionBounds, regionName } from "./regions";
import { navigate, parseLocation, urlFor, type Route } from "./urls";
import {
  applyFilters, BY_ID, COMARCAS, TARGET, datingText, distanceKm, EMPTY, ESTILOS_PRESENT, isEmpty, MUNICIPIOS, name, openExternal, PIECES, styleText, TIPOS_PRESENT,
  type Filters, type Piece,
} from "./data";
import { centuryLabel, ESTILO_ORDER, ESTILOS, GROUP_COLORS, LANGS, TIPOS, tr, detectLang, type Lang } from "./i18n";

const INITIAL_TITLE = document.title;

const store = {
  get: (k: string) => {
    try {
      return localStorage.getItem(k);
    } catch {
      return null;
    }
  },
  set: (k: string, v: string) => {
    try {
      localStorage.setItem(k, v);
    } catch {
      /* private mode */
    }
  },
};

function loadFavs(): Set<string> {
  try {
    return new Set(JSON.parse(localStorage.getItem("pyt-favs") || "[]"));
  } catch {
    return new Set();
  }
}

const CENTURIES = Array.from({ length: 14 }, (_, i) => i + 5);

function linkedMunicipio(): string {
  if (TARGET !== "web" || parseLocation().route.kind !== "home") return "";
  return municipioFromSearch(location.search);
}

export function App() {
  const [lang, setLang] = useState<Lang>(() => parseLocation().lang ?? detectLang());
  const [route, setRoute] = useState<Route>(() => parseLocation().route);
  const [initialMunicipio] = useState(linkedMunicipio);
  const [filters, setFilters] = useState<Filters>(() => {
    const municipio = linkedMunicipio();
    return municipio ? { ...EMPTY, municipio } : EMPTY;
  });
  const [showFilters, setShowFilters] = useState(false);
  const [panel, setPanel] = useState(() => {
    if (linkedMunicipio() && !matchMedia("(min-width: 900px)").matches) return false;
    const saved = store.get("pyt-panel");
    if (saved === "0") return false;
    if (saved === "1") return true;
    return matchMedia("(min-width: 900px)").matches;
  });
  const [regionsOn, setRegionsOn] = useState(() => store.get("pyt-regions") !== "0");
  const [favs, setFavs] = useState<Set<string>>(loadFavs);
  const [userPos, setUserPos] = useState<[number, number] | null>(null);
  const [geoMsg, setGeoMsg] = useState<string | null>(null);
  // Portada: completa la primera vez, destello breve después; nada si se abre un enlace directo a una ficha.
  const [cover, setCover] = useState<null | "full" | "brief">(() =>
    parseLocation().route.kind !== "home" || linkedMunicipio() ? null : store.get("pyt-cover") ? "brief" : "full",
  );
  const [guide, setGuide] = useState(false);
  const [wide, setWide] = useState(() => matchMedia("(min-width: 900px)").matches);

  useEffect(() => {
    const on = () => {
      const loc = parseLocation();
      setRoute(loc.route);
      if (loc.lang) setLang(loc.lang);
      if (TARGET === "web") {
        const params = new URLSearchParams(location.search);
        if (params.has("municipio")) {
          const municipio = resolveMunicipio(params.get("municipio"));
          if (municipio) setFilters((f) => f.municipio === municipio ? f : { ...f, municipio });
        }
      }
    };
    window.addEventListener("hashchange", on);
    window.addEventListener("popstate", on);
    const mq = matchMedia("(min-width: 900px)");
    const onMq = () => setWide(mq.matches);
    mq.addEventListener("change", onMq);
    return () => {
      window.removeEventListener("hashchange", on);
      window.removeEventListener("popstate", on);
      mq.removeEventListener("change", onMq);
    };
  }, []);
  // Web: la barra de direcciones refleja la ficha abierta (/lugar/<slug>/, /en/place/<slug>/, /fr/lieu/<slug>/) y su idioma; también
  // convierte los enlaces antiguos #/p/<id>. En apps nativas y de escritorio se mantiene el hash.
  useEffect(() => {
    if (TARGET !== "web") return;
    if (route.kind === "piece") {
      const want = urlFor(route, lang);
      if (location.pathname + location.search + location.hash !== want) history.replaceState(history.state, "", want);
      const p = BY_ID.get(route.id);
      document.title = p ? `${p.n} – ${p.m} | Piedra y Tiempo` : INITIAL_TITLE;
    } else document.title = INITIAL_TITLE;
  }, [route, lang]);
  // Mantener la URL del enlace municipal al día para que recargar o volver no restaure un filtro quitado.
  const previousMunicipio = useRef(filters.municipio);
  useEffect(() => {
    if (TARGET !== "web" || !initialMunicipio) return;
    if (previousMunicipio.current === filters.municipio) return;
    previousMunicipio.current = filters.municipio;
    const params = new URLSearchParams(location.search);
    if (filters.municipio) params.set("municipio", slugify(filters.municipio));
    else params.delete("municipio");
    const search = params.toString();
    history.replaceState(history.state, "", location.pathname + (search ? "?" + search : "") + location.hash);
  }, [filters.municipio, initialMunicipio]);

  useEffect(() => {
    localStorage.setItem("pyt-lang", lang);
    document.documentElement.lang = lang;
  }, [lang]);
  useEffect(() => {
    localStorage.setItem("pyt-favs", JSON.stringify([...favs]));
  }, [favs]);
  useEffect(() => {
    store.set("pyt-regions", regionsOn ? "1" : "0");
  }, [regionsOn]);
  useEffect(() => {
    store.set("pyt-panel", panel ? "1" : "0");
  }, [panel]);
  // Al abrir una ficha o créditos, sacar el panel para que se vean.
  useEffect(() => {
    if (route.kind !== "home") setPanel(true);
  }, [route.kind, route.kind === "piece" ? route.id : ""]);

  const endCover = () => {
    const first = cover === "full";
    store.set("pyt-cover", "1");
    setCover(null);
    if (first && !store.get("pyt-guide")) setGuide(true);
  };
  const closeGuide = () => {
    store.set("pyt-guide", "1");
    setGuide(false);
  };

  const filtered = useMemo(() => applyFilters(filters, favs), [filters, favs]);
  const sorted = useMemo(() => {
    const arr = filtered.map((p) => ({ p, d: userPos ? distanceKm(userPos, [p.la, p.lo]) : null }));
    if (userPos) arr.sort((a, b) => a.d! - b.d!);
    else arr.sort((a, b) => a.p.m.localeCompare(b.p.m, "es") || name(a.p, lang).localeCompare(name(b.p, lang), "es"));
    return arr;
  }, [filtered, userPos, lang]);

  const go = (r: Route) => {
    navigate(r, lang);
    if (TARGET === "web") setRoute(r);
  };
  const selected: Piece | null = route.kind === "piece" ? BY_ID.get(route.id)! : null;
  const dir = useDirections(lang);
  const dirClear = dir.clear;
  const dirDest = dir.dest?.id;
  const dirNav = dir.navigating;
  useEffect(() => {
    // La ruta calculada pertenece a la ficha que se está viendo; durante la navegación se conserva.
    if (!dirNav && dirDest && dirDest !== selected?.id) dirClear();
  }, [selected?.id, dirDest, dirNav, dirClear]);
  const startNav = () => {
    setPanel(false);
    void dir.startNav();
  };
  const set = <K extends keyof Filters>(k: K, v: Filters[K]) => setFilters((f) => ({ ...f, [k]: v }));
  const toggle = (k: "tipos" | "estilos", v: string) =>
    setFilters((f) => ({ ...f, [k]: f[k].includes(v) ? f[k].filter((x) => x !== v) : [...f[k], v] }));

  const toggleFav = useCallback((id: string) => {
    setFavs((s) => {
      const n = new Set(s);
      if (n.has(id)) n.delete(id);
      else n.add(id);
      return n;
    });
  }, []);

  const locate = () => {
    if (userPos) {
      setUserPos(null);
      return;
    }
    if (!navigator.geolocation) {
      setGeoMsg(tr(lang, "geoError"));
      return;
    }
    setGeoMsg(tr(lang, "locating"));
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        const { latitude: la, longitude: lo } = pos.coords;
        if (!inRioja(la, lo)) {
          setGeoMsg(tr(lang, "geoOutside"));
          return;
        }
        setUserPos([la, lo]);
        setGeoMsg(null);
        setPanel(true);
      },
      () => setGeoMsg(tr(lang, "geoError")),
      { enableHighAccuracy: false, timeout: 15000, maximumAge: 300000 },
    );
  };

  const muniOptions = filters.comarca ? MUNICIPIOS.filter((m) => PIECES.some((p) => p.m === m && p.c === filters.comarca)) : MUNICIPIOS;
  const tiposOrdered = Object.keys(TIPOS).filter((t) => TIPOS_PRESENT.includes(t));
  const estilosOrdered = ESTILO_ORDER.filter((e) => ESTILOS_PRESENT.includes(e));
  const tipoLabel = (t: string) => (lang === "es" ? TIPOS[t].esPl : lang === "en" ? TIPOS[t].en : TIPOS[t].fr);

  const panelOpen = panel;
  const togglePanel = () => setPanel((v) => !v);
  const filterPanel = (
    <section className="filters" aria-label={tr(lang, "filters")}>
      <fieldset>
        <legend>{tr(lang, "type")}</legend>
        <div className="chips">
          {tiposOrdered.map((t) => (
            <button key={t} className={`chip ${filters.tipos.includes(t) ? "on" : ""}`} onClick={() => toggle("tipos", t)}>
              <i style={{ background: GROUP_COLORS[TIPOS[t].group] }} />
              {tipoLabel(t)}
            </button>
          ))}
        </div>
      </fieldset>
      <fieldset>
        <legend>{tr(lang, "style")}</legend>
        <div className="chips">
          {estilosOrdered.map((e) => (
            <button key={e} className={`chip ${filters.estilos.includes(e) ? "on" : ""}`} onClick={() => toggle("estilos", e)}>
              {ESTILOS[e][lang]}
            </button>
          ))}
          <button className={`chip ${filters.estilos.includes("__study") ? "on" : ""}`} onClick={() => toggle("estilos", "__study")}>
            {tr(lang, "styleFilterStudy")}
          </button>
        </div>
      </fieldset>
      <fieldset>
        <legend>{tr(lang, "century")}</legend>
        <div className="row gap">
          <label>
            {tr(lang, "from")}{" "}
            <select value={filters.from} onChange={(e) => set("from", Math.min(+e.target.value, filters.to))}>
              {CENTURIES.map((c) => <option key={c} value={c}>{centuryLabel(lang, c)}</option>)}
            </select>
          </label>
          <label>
            {tr(lang, "to")}{" "}
            <select value={filters.to} onChange={(e) => set("to", Math.max(+e.target.value, filters.from))}>
              {CENTURIES.map((c) => <option key={c} value={c}>{centuryLabel(lang, c)}</option>)}
            </select>
          </label>
        </div>
        <label className="check">
          <input type="checkbox" checked={filters.study} onChange={(e) => set("study", e.target.checked)} /> {tr(lang, "includeStudy")}
        </label>
      </fieldset>
      <div className="grid2">
        <label>
          {tr(lang, "comarca")}
          <select value={filters.comarca} onChange={(e) => setFilters((f) => ({ ...f, comarca: e.target.value, municipio: "" }))}>
            <option value="">{tr(lang, "allf")}</option>
            {COMARCAS.map((c) => <option key={c}>{c}</option>)}
          </select>
        </label>
        <label>
          {tr(lang, "municipio")}
          <select value={filters.municipio} onChange={(e) => set("municipio", e.target.value)}>
            <option value="">{tr(lang, "all")}</option>
            {muniOptions.map((m) => <option key={m}>{m}</option>)}
          </select>
        </label>
        <label>
          {tr(lang, "regionLabel")}
          <select value={filters.region} onChange={(e) => set("region", e.target.value)}>
            <option value="">{tr(lang, "allf")}</option>
            {REGIONS.map((r) => <option key={r.id} value={r.id}>{regionName(lang, r.id)}</option>)}
          </select>
        </label>
        <label>
          {tr(lang, "protection")}
          <select value={filters.bic} onChange={(e) => set("bic", e.target.value as Filters["bic"])}>
            <option value="">{tr(lang, "all")}</option>
            <option value="bic">{tr(lang, "onlyBic")}</option>
            <option value="no">{tr(lang, "noBic")}</option>
          </select>
        </label>
        <label>
          {tr(lang, "photo")}
          <select value={filters.foto} onChange={(e) => set("foto", e.target.value as Filters["foto"])}>
            <option value="">{tr(lang, "allf")}</option>
            <option value="con">{tr(lang, "withPhoto")}</option>
            <option value="sin">{tr(lang, "withoutPhoto")}</option>
          </select>
        </label>
      </div>
      <label className="check">
        <input type="checkbox" checked={filters.fav} onChange={(e) => set("fav", e.target.checked)} /> ★ {tr(lang, "onlyFav")} ({favs.size})
      </label>
      {!isEmpty(filters) && (
        <button className="btn" onClick={() => setFilters(EMPTY)}>{tr(lang, "clear")}</button>
      )}
    </section>
  );

  return (
    <div className={`app ${panelOpen ? "panel-open" : ""} ${wide ? "wide" : "narrow"}`}>
      <header className="topbar">
        <div className="brand-lockup">
          <a className="brand" href="#/" onClick={() => { if (!wide) setPanel(false); }}>
            <img src={`${import.meta.env.BASE_URL}favicon.svg`} alt="" width={34} height={34} />
            <span>
              <b><span>Piedra y</span> <span>Tiempo</span></b>
              <small>{tr(lang, "tagline")}</small>
            </span>
          </a>
          <span className="brand-sep" aria-hidden="true" />
          <a
            className="brand-site"
            href="https://caminosyecosdelarioja.com/"
            target="_blank"
            rel="noopener noreferrer"
            onClick={(e) => { e.preventDefault(); openExternal("https://caminosyecosdelarioja.com/"); }}
          >
            <small className="site-pre">{tr(lang, "projectBy")}</small>
            <span className="site-l1"><span>Caminos</span> <span>y Ecos</span></span> <span className="site-l2">de La Rioja</span>
          </a>
        </div>
        <div className="row gap">
          <div className="langs" role="group" aria-label="Idioma / Language / Langue">
            {LANGS.map((l) => (
              <button key={l} className={l === lang ? "on" : ""} onClick={() => setLang(l)}>{l.toUpperCase()}</button>
            ))}
          </div>
          <button className="btn ghost info" onClick={() => setGuide(true)} title={tr(lang, "guide")} data-testid="help">?<span className="sr">{tr(lang, "help")}</span></button>
          <a className="btn ghost info" href="#/creditos" onClick={(e) => { e.preventDefault(); go({ kind: "credits" }); }} title={tr(lang, "credits")}>ⓘ<span className="sr">{tr(lang, "credits")}</span></a>
        </div>
      </header>

      <MapView
        pieces={filtered}
        selected={selected}
        initialMunicipio={initialMunicipio}
        municipio={filters.municipio}
        searchActive={!!filters.q.trim()}
        areaKey={[filters.q.trim(), filters.comarca, filters.municipio, filters.region].filter(Boolean).join("|")}
        regionsOn={regionsOn}
        onToggleRegions={setRegionsOn}
        activeRegion={filters.region}
        regionFit={filters.region && !filters.q.trim() && !filters.comarca && !filters.municipio ? regionBounds(filters.region) : null}
        onPickRegion={(id) => { setFilters((f) => ({ ...f, region: f.region === id ? "" : id })); if (route.kind !== "home") go({ kind: "home" }); }}
        onSelect={(id) => {
          setPanel(true);
          go({ kind: "piece", id });
        }}
        userPos={userPos}
        dirRoute={dir.route && dir.dest ? dir.route.coords : null}
        navFix={dir.navigating ? dir.fix : null}
        lang={lang}
        padding={{ left: wide && panelOpen ? 420 : 0, bottom: wide || !panelOpen ? 0 : Math.round(window.innerHeight * 0.7) }}
        panelOpen={panelOpen}
      />

      {filters.municipio && route.kind === "home" && (wide || !panelOpen) && (
        <div className="town-filter" data-testid="town-filter">
          <b>{filters.municipio}</b>
          <button type="button" onClick={() => set("municipio", "")}>
            <span aria-hidden="true">×</span> {({ es: "Quitar filtro", en: "Remove filter", fr: "Retirer le filtre" })[lang]}
          </button>
        </div>
      )}

      <NavOverlay lang={lang} dir={dir} />

      <aside className="panel" id="pyt-panel" data-testid="panel">
        {route.kind === "piece" && selected ? (
          <Ficha
            p={selected}
            lang={lang}
            fav={favs.has(selected.id)}
            onFav={() => toggleFav(selected.id)}
            onClose={() => go({ kind: "home" })}
            dist={userPos ? distanceKm(userPos, [selected.la, selected.lo]) : null}
            dir={dir}
            onStart={startNav}
          />
        ) : route.kind === "credits" ? (
          <Credits lang={lang} onClose={() => go({ kind: "home" })} />
        ) : (
          <>
            <div className="searchbar">
              <input
                type="search"
                value={filters.q}
                placeholder={tr(lang, "search")}
                aria-label={tr(lang, "search")}
                onChange={(e) => set("q", e.target.value)}
                onFocus={() => setPanel(true)}
              />
              <button className={`btn ${showFilters ? "primary" : ""}`} onClick={() => setShowFilters((s) => !s)} aria-expanded={showFilters}>
                {tr(lang, "filters")}{!isEmpty({ ...filters, q: "" }) ? " •" : ""}
              </button>
            </div>
            <div className="row gap between meta">
              <span data-testid="count">{tr(lang, "results", { n: filtered.length })}</span>
              <button className={`btn ghost ${userPos ? "on" : ""}`} onClick={locate}>◎ {tr(lang, userPos ? "nearOff" : "near")}</button>
            </div>
            {filters.municipio && !wide && (
              <div className="town-filter-inline">
                <b>{filters.municipio}</b>
                <button type="button" className="btn ghost" onClick={() => set("municipio", "")}>
                  × {({ es: "Quitar filtro", en: "Remove filter", fr: "Retirer le filtre" })[lang]}
                </button>
              </div>
            )}
            {geoMsg && <p className="muted small">{geoMsg}</p>}
            {showFilters && filterPanel}
            <ul className="results">
              {sorted.slice(0, 300).map(({ p, d }) => (
                <li key={p.id}>
                  <a href={`#/p/${encodeURIComponent(p.id)}`} onClick={(e) => {
                    // La base de la página haría perder el parámetro municipal del enlace relativo.
                    if (TARGET !== "web" || !filters.municipio || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
                    e.preventDefault();
                    setPanel(true);
                    go({ kind: "piece", id: p.id });
                  }}>
                    <i className="dot" style={{ background: GROUP_COLORS[TIPOS[p.t]?.group ?? "civil"] }} />
                    <span className="r-main">
                      <b>{name(p, lang)}</b>
                      <small>
                        {p.m} · {p.sc && p.s.length ? datingText(p, lang) : <em className="study-s">{tr(lang, "study")}</em>}
                        {p.ec && p.e.length ? ` · ${styleText(p, lang)}` : ""}
                      </small>
                    </span>
                    <span className="r-side">
                      {favs.has(p.id) && "★"}
                      {p.bic && <span className="bic">BIC</span>}
                      {d != null && <small>{tr(lang, "km", { d: d.toFixed(1) })}</small>}
                    </span>
                  </a>
                </li>
              ))}
              {sorted.length > 300 && <li className="muted small more">+{sorted.length - 300}</li>}
              {!sorted.length && <li className="muted">{tr(lang, "empty")}</li>}
            </ul>
          </>
        )}
      </aside>

      {guide && <Guide lang={lang} onClose={closeGuide} />}
      {cover && <Cover lang={lang} setLang={setLang} brief={cover === "brief"} onDone={endCover} />}

      {wide && (
        <button
          type="button"
          className="panel-fold"
          data-testid="panel-fold"
          aria-expanded={panelOpen}
          aria-controls="pyt-panel"
          title={tr(lang, panelOpen ? "panelHide" : "panelShow")}
          onClick={togglePanel}
        >
          <span aria-hidden="true">{panelOpen ? "‹" : "›"}</span>
          <span className="sr">{tr(lang, panelOpen ? "panelHide" : "panelShow")}</span>
        </button>
      )}

      {!wide && route.kind === "home" && (
        <button
          type="button"
          className="sheet-toggle btn primary"
          data-testid="panel-fold"
          aria-expanded={panelOpen}
          aria-controls="pyt-panel"
          onClick={togglePanel}
        >
          {panelOpen ? tr(lang, "map") : `${tr(lang, "list")} · ${filtered.length}`}
        </button>
      )}

      <div className="watermark" aria-hidden="true">{tr(lang, "createdBy")} DATT</div>
    </div>
  );
}
