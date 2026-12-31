import { useEffect, useRef, useState } from "react";
import maplibregl, { type GeoJSONSource, type Map as MLMap } from "maplibre-gl";
import "maplibre-gl/dist/maplibre-gl.css";
import type { Piece } from "./data";
import { GROUP_COLORS, TIPOS, tr, type Lang } from "./i18n";
import { boundsEqual, mapPadding, maxBoundsForViewport, RIOJA_FEATURE, RIOJA_HOLES, RIOJA_RING, RIOJA_VIEW, type LngBounds } from "./geo";
import { attachTrackpadNav } from "./trackpad";
import { REGION_GEOJSON, REGION_MATCH } from "./regions";
import { RegionLegend } from "./RegionLegend";
import { municipalityFrame, type MunicipalityFrame } from "./municipio";

const STYLE = "https://tiles.openfreemap.org/styles/positron";
/** Fuera del contorno de La Rioja el mapa se atenúa con el tono «noche» de la paleta. */
const MASK = {
  type: "Feature" as const,
  properties: {},
  geometry: {
    // Mundo menos La Rioja; los huecos interiores (enclaves de Miranda de Ebro) se vuelven a atenuar.
    type: "MultiPolygon" as const,
    coordinates: [[[[-180, -85], [180, -85], [180, 85], [-180, 85], [-180, -85]], RIOJA_RING], ...RIOJA_HOLES.map((h) => [h])],
  },
};

/** Base-map place names in the UI language, falling back to the local name. */
function localizeLabels(m: MLMap, lang: Lang) {
  for (const layer of m.getStyle().layers ?? []) {
    if (layer.type !== "symbol" || layer.id === "cluster-count") continue;
    const tf = m.getLayoutProperty(layer.id, "text-field");
    if (!tf || !JSON.stringify(tf).includes("name") || m.getLayoutProperty(layer.id, "icon-image")) continue;
    if (/road|highway|shield|transport/.test(layer.id) && !/place/.test(layer.id)) continue;
    m.setLayoutProperty(layer.id, "text-field", ["coalesce", ["get", `name:${lang}`], ["get", "name"]]);
  }
}

function toGeoJSON(pieces: Piece[]) {
  return {
    type: "FeatureCollection" as const,
    features: pieces.map((p) => ({
      type: "Feature" as const,
      geometry: { type: "Point" as const, coordinates: [p.lo, p.la] },
      properties: { id: p.id, color: GROUP_COLORS[TIPOS[p.t]?.group ?? "civil"], bic: p.bic ? 1 : 0 },
    })),
  };
}

function focusMunicipio(m: MLMap, frame: MunicipalityFrame, mobile: boolean, bottom: number, duration = 0) {
  const c = m.getContainer();
  const w = c.clientWidth;
  const h = c.clientHeight;
  // El panel de escritorio desplaza el lienzo entero. En móvil solo tapa el mapa si la lista está abierta.
  const covered = mobile && bottom > 0 ? Math.min(bottom, Math.round(h * 0.72)) : 0;
  const padding = { top: 0, right: 0, bottom: covered, left: 0 };
  let zoom: number;
  if (frame.kind === "point") {
    zoom = frame.zoom;
  } else {
    const [lon, lat] = frame.center;
    const [[west, south], [east, north]] = frame.core;
    const merc = (v: number) => Math.log(Math.tan(Math.PI / 4 + (v * Math.PI) / 360));
    const dx = Math.max(Math.abs(west - lon), Math.abs(east - lon)) / 360;
    const dy = Math.max(Math.abs(merc(south) - merc(lat)), Math.abs(merc(north) - merc(lat))) / (2 * Math.PI);
    // Margen simétrico para que el núcleo quede dentro y exactamente en el centro.
    const verticalMargin = Math.min(mobile ? 110 : 76, Math.max(12, (h - covered) * 0.25));
    const halfW = Math.max(20, w / 2 - Math.min(40, w * 0.1));
    const halfH = Math.max(20, (h - covered) / 2 - verticalMargin);
    zoom = Math.min(
      frame.maxZoom,
      dx > 0 ? Math.log2(halfW / (512 * dx)) : Infinity,
      dy > 0 ? Math.log2(halfH / (512 * dy)) : Infinity,
    );
  }
  zoom = Math.max(m.getMinZoom(), Math.min(m.getMaxZoom(), zoom));
  m.easeTo({ center: frame.center, zoom, padding, bearing: 0, duration });
}

export function MapView(props: {
  pieces: Piece[];
  selected: Piece | null;
  /** Búsqueda de sitio o área (texto, comarca, municipio); vacío = sin área. */
  areaKey?: string;
  /** Municipio indicado en el enlace de apertura (?municipio=...). */
  initialMunicipio?: string;
  municipio?: string;
  searchActive?: boolean;
  onSelect: (id: string) => void;
  userPos: [number, number] | null;
  dirRoute: [number, number][] | null;
  navFix: { la: number; lo: number } | null;
  lang: Lang;
  padding: { left: number; bottom: number };
  panelOpen?: boolean;
  regionsOn: boolean;
  onToggleRegions: (v: boolean) => void;
  activeRegion: string;
  regionFit: LngBounds | null;
  onPickRegion: (id: string) => void;
}) {
  const regionsOnRef = useRef(props.regionsOn);
  regionsOnRef.current = props.regionsOn;
  const activeRegionRef = useRef(props.activeRegion);
  activeRegionRef.current = props.activeRegion;
  /** Visibilidad y resalte de las regiones: la activa más intensa, las demás atenuadas. */
  const applyRegions = (m: MLMap) => {
    if (!m.getLayer("regiones-fill")) return;
    const a = activeRegionRef.current;
    const vis = regionsOnRef.current || a ? "visible" : "none";
    for (const l of ["regiones-fill", "regiones-line"]) m.setLayoutProperty(l, "visibility", vis);
    const isA = ["==", ["get", "id"], a];
    m.setPaintProperty("regiones-fill", "fill-opacity", a ? ["case", isA, 0.42, 0.07] : 0.2);
    m.setPaintProperty("regiones-line", "line-width", a ? ["case", isA, 3, 1] : 1);
    m.setPaintProperty("regiones-line", "line-opacity", a ? ["case", isA, 1, 0.35] : 0.75);
  };
  const regionFitRef = useRef(props.regionFit);
  regionFitRef.current = props.regionFit;
  const el = useRef<HTMLDivElement>(null);
  const map = useRef<MLMap | null>(null);
  const ready = useRef(false);
  const userMarker = useRef<maplibregl.Marker | null>(null);
  const [failed, setFailed] = useState(false);
  const [clusterList, setClusterList] = useState<string[] | null>(null);
  const onSelect = useRef(props.onSelect);
  onSelect.current = props.onSelect;
  const langRef = useRef(props.lang);
  langRef.current = props.lang;
  const latest = useRef(props.pieces);
  latest.current = props.pieces;
  const selectedRef = useRef(props.selected);
  selectedRef.current = props.selected;

  const townProps = useRef({ municipio: props.municipio ?? "", bottom: props.padding.bottom, search: !!props.searchActive });
  townProps.current = { municipio: props.municipio ?? "", bottom: props.padding.bottom, search: !!props.searchActive };

  const applyLimits = (m: MLMap, fit: boolean) => {
    const c = m.getContainer();
    const pad = mapPadding(c.clientWidth);
    const next = maxBoundsForViewport(c.clientWidth, c.clientHeight, pad);
    m.setMaxBounds(next);
    const cam = m.cameraForBounds(next, { padding: 0 });
    const floor = cam?.zoom != null ? Math.max(5, cam.zoom - 0.02) : 6;
    m.setMinZoom(floor);
    if (fit && !selectedRef.current) {
      const town = props.initialMunicipio ? municipalityFrame(townProps.current.municipio) : null;
      if (town) focusMunicipio(m, town, !matchMedia("(min-width: 900px)").matches, townProps.current.bottom);
      else m.fitBounds(RIOJA_VIEW, { padding: pad, duration: ready.current ? 400 : 0 });
    }
  };

  useEffect(() => {
    if (!el.current) return;
    let m: MLMap;
    const initialFrame = props.initialMunicipio && !props.selected ? municipalityFrame(props.initialMunicipio) : null;
    try {
      m = new maplibregl.Map({
        container: el.current,
        style: STYLE,
        ...(initialFrame
          ? initialFrame.kind === "point"
            ? { center: initialFrame.center, zoom: initialFrame.zoom }
            : { center: initialFrame.center, zoom: 14 }
          : { bounds: RIOJA_VIEW, fitBoundsOptions: { padding: mapPadding(el.current.clientWidth) } }),
        // Límites duros (MapLibre no tiene maxBoundsViscosity; equivale a 1):
        // en horizontal/escritorio, MAX_BOUNDS; en vertical, el mínimo para encajar La Rioja.
        maxBounds: maxBoundsForViewport(el.current.clientWidth, el.current.clientHeight, mapPadding(el.current.clientWidth)),
        minZoom: 6,
        attributionControl: { compact: true },
        cooperativeGestures: false,
      });
    } catch {
      setFailed(true);
      return;
    }
    map.current = m;
    const detachTrackpad = attachTrackpadNav(m);
    if (import.meta.env.DEV || location.search.includes("debug")) {
      const w = window as unknown as { __pytMap: MLMap; __pytLimits: () => LngBounds };
      w.__pytMap = m;
      w.__pytLimits = () => {
        const b = m.getMaxBounds();
        return b ? [b.getSouthWest().toArray() as [number, number], b.getNorthEast().toArray() as [number, number]] : maxBoundsForViewport(m.getContainer().clientWidth, m.getContainer().clientHeight);
      };
    }
    m.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");
    m.on("error", (e) => {
      if (!ready.current && /style|Failed to fetch|NetworkError/i.test(String(e?.error?.message ?? ""))) setFailed(true);
    });
    m.on("load", () => {
      ready.current = true;
      setFailed(false);
      m.addSource("rioja-mask", { type: "geojson", data: MASK });
      m.addSource("rioja", { type: "geojson", data: RIOJA_FEATURE });
      m.addLayer({ id: "rioja-mask", type: "fill", source: "rioja-mask", paint: { "fill-color": "#2e1625", "fill-opacity": 0.78 } });
      m.addLayer({ id: "rioja-halo", type: "line", source: "rioja", paint: { "line-color": "#2e1625", "line-width": 8, "line-opacity": 0.7, "line-blur": 1.2 } });
      m.addSource("regiones", { type: "geojson", data: REGION_GEOJSON as never });
      // Las regiones van bajo el contorno de La Rioja (y sobre la máscara exterior).
      m.addLayer({ id: "regiones-fill", type: "fill", source: "regiones", paint: { "fill-color": REGION_MATCH as unknown as string } }, "rioja-halo");
      m.addLayer({ id: "regiones-line", type: "line", source: "regiones", paint: { "line-color": REGION_MATCH as unknown as string } }, "rioja-halo");
      applyRegions(m);
      m.addLayer({ id: "rioja-line", type: "line", source: "rioja", paint: { "line-color": "#ca9652", "line-width": 3.4, "line-opacity": 1 } });
      m.addSource("pieces", { type: "geojson", data: toGeoJSON(latest.current), cluster: true, clusterRadius: 44, clusterMaxZoom: 13 });
      m.addLayer({
        id: "clusters", type: "circle", source: "pieces", filter: ["has", "point_count"],
        paint: {
          "circle-color": "#2e1625",
          "circle-opacity": 0.88,
          "circle-stroke-color": "#e8c997",
          "circle-stroke-width": 2,
          "circle-radius": ["step", ["get", "point_count"], 15, 10, 19, 40, 25, 100, 31],
        },
      });
      m.addLayer({
        id: "cluster-count", type: "symbol", source: "pieces", filter: ["has", "point_count"],
        layout: { "text-field": ["get", "point_count_abbreviated"], "text-size": 13, "text-font": ["Noto Sans Bold"] },
        paint: { "text-color": "#f5f2ed" },
      });
      m.addLayer({
        id: "points", type: "circle", source: "pieces", filter: ["!", ["has", "point_count"]],
        paint: {
          "circle-color": ["get", "color"],
          "circle-radius": ["case", ["==", ["get", "bic"], 1], 8, 6.5],
          "circle-stroke-color": ["case", ["==", ["get", "bic"], 1], "#ca9652", "#f5f2ed"],
          "circle-stroke-width": ["case", ["==", ["get", "bic"], 1], 2.6, 1.8],
        },
      });
      m.addLayer({
        id: "selected", type: "circle", source: "pieces", filter: ["==", ["get", "id"], ""],
        paint: { "circle-color": "rgba(0,0,0,0)", "circle-radius": 14, "circle-stroke-color": "#7b5b36", "circle-stroke-width": 3 },
      });
      // Toque/clic sobre el mapa: se busca el número (agrupación) o punto más cercano dentro de un
      // margen amplio, para que el dedo no tenga que acertar justo en el círculo.
      m.on("click", (e) => {
        const coarse = window.matchMedia("(pointer: coarse)").matches;
        void pickAt(m, e.point, coarse ? 22 : 8);
      });
      for (const l of ["clusters", "points"]) {
        m.on("mouseenter", l, () => (m.getCanvas().style.cursor = "pointer"));
        m.on("mouseleave", l, () => (m.getCanvas().style.cursor = ""));
      }
      localizeLabels(m, langRef.current);
      document.body.dataset.mapReady = "1";
    });
    if (initialFrame) {
      let interacted = false;
      const onUserMove = (e: { originalEvent?: unknown }) => { if (e.originalEvent) interacted = true; };
      m.on("movestart", onUserMove);
      m.once("load", () => {
        if (interacted || selectedRef.current) return;
        const current = municipalityFrame(townProps.current.municipio);
        if (!current) return;
        m.resize();
        focusMunicipio(m, current, !matchMedia("(min-width: 900px)").matches, townProps.current.bottom);
      });
    }
    let last: LngBounds = maxBoundsForViewport(m.getContainer().clientWidth, m.getContainer().clientHeight);
    const onSize = () => {
      m.resize();
      const next = maxBoundsForViewport(m.getContainer().clientWidth, m.getContainer().clientHeight, mapPadding(m.getContainer().clientWidth));
      const changed = !boundsEqual(last, next);
      last = next;
      applyLimits(m, changed && ready.current);
    };
    const ro = new ResizeObserver(onSize);
    ro.observe(m.getContainer());
    window.addEventListener("orientationchange", onSize);
    return () => {
      detachTrackpad();
      ro.disconnect();
      window.removeEventListener("orientationchange", onSize);
      m.remove();
      map.current = null;
      ready.current = false;
    };
  }, []);

  useEffect(() => {
    const m = map.current;
    if (!m || !ready.current) return;
    applyRegions(m);
  }, [props.regionsOn, props.activeRegion]);

  useEffect(() => {
    if (map.current && ready.current) localizeLabels(map.current, props.lang);
  }, [props.lang]);

  useEffect(() => {
    const m = map.current;
    if (!m) return;
    const run = () => {
      m.resize();
      if (ready.current) applyLimits(m, false);
    };
    const a = requestAnimationFrame(run);
    const t = window.setTimeout(run, 280);
    return () => {
      cancelAnimationFrame(a);
      clearTimeout(t);
    };
  }, [props.panelOpen]);

  useEffect(() => {
    const m = map.current;
    if (!m || !ready.current) return;
    (m.getSource("pieces") as GeoJSONSource | undefined)?.setData(toGeoJSON(props.pieces));
  }, [props.pieces]);

  useEffect(() => {
    const m = map.current;
    if (!m) return;
    const apply = () => {
      if (!ready.current) return;
      m.resize();
      m.setFilter("selected", ["==", ["get", "id"], props.selected?.id ?? ""]);
      if (props.selected) {
        m.easeTo({
          center: [props.selected.lo, props.selected.la],
          zoom: Math.max(m.getZoom(), 13.5),
          padding: { left: 0, bottom: props.padding.bottom, top: 0, right: 0 },
          duration: 700,
        });
      }
    };
    if (ready.current) apply();
    else m.once("load", apply);
  }, [props.selected?.id, props.padding.left, props.padding.bottom, props.panelOpen]);

  useEffect(() => {
    const m = map.current;
    if (!m) return;
    userMarker.current?.remove();
    userMarker.current = null;
    if (props.userPos) {
      const dot = document.createElement("div");
      dot.className = "user-dot";
      userMarker.current = new maplibregl.Marker({ element: dot }).setLngLat([props.userPos[1], props.userPos[0]]).addTo(m);
      m.easeTo({ center: [props.userPos[1], props.userPos[0]], zoom: Math.max(m.getZoom(), 10.5) });
    }
  }, [props.userPos?.[0], props.userPos?.[1]]);

  // Ruta dibujada dentro del mapa (línea bajo los puntos) y encuadre.
  useEffect(() => {
    const m = map.current;
    if (!m) return;
    const run = () => {
      if (!m.getSource("route")) {
        m.addSource("route", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
        const before = m.getLayer("clusters") ? "clusters" : undefined;
        m.addLayer({ id: "route-casing", type: "line", source: "route", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-color": "#ffffff", "line-width": 9, "line-opacity": 0.9 } }, before);
        m.addLayer({ id: "route-line", type: "line", source: "route", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-color": "#356699", "line-width": 5.5 } }, before);
      }
      const c = props.dirRoute;
      (m.getSource("route") as GeoJSONSource).setData(
        c ? { type: "Feature", properties: {}, geometry: { type: "LineString", coordinates: c } } : { type: "FeatureCollection", features: [] },
      );
      if (c && c.length > 1 && !navRef.current) {
        const b = new maplibregl.LngLatBounds(c[0], c[0]);
        for (const q of c) b.extend(q);
        const h = m.getContainer().clientHeight;
        m.fitBounds(b, {
          padding: { top: 70, left: 40, right: 40, bottom: Math.min(props.padding.bottom + 40, Math.round(h * 0.55)) },
          duration: 700,
        });
      }
    };
    if (ready.current) run();
    else m.once("load", run);
  }, [props.dirRoute]);

  // Al salir de una selección o búsqueda: volver a la vista inicial de La Rioja,
  // salvo que se esté buscando un sitio o área, en cuyo caso se encuadra esa área.
  const areaRef = useRef(props.areaKey ?? "");
  areaRef.current = props.areaKey ?? "";
  const resetView = () => {
    const m = map.current;
    if (!m || !ready.current || selectedRef.current || navRef.current) return;
    const pad = { top: 40, left: 40, right: 40, bottom: props.padding.bottom + 40 };
    const ps = latest.current;
    if (areaRef.current && regionFitRef.current) {
      m.fitBounds(regionFitRef.current, { padding: pad, maxZoom: 14, duration: 600 });
    } else if (areaRef.current && ps.length) {
      const town = municipalityFrame(townProps.current.municipio);
      if (town && props.areaKey && ps.every((p) => p.m === townProps.current.municipio) && !townProps.current.search && !props.regionFit) {
        m.resize();
        focusMunicipio(m, town, !matchMedia("(min-width: 900px)").matches, props.padding.bottom, 600);
        return;
      }
      if (ps.length === 1) {
        m.easeTo({ center: [ps[0].lo, ps[0].la], zoom: 13, padding: { ...pad, top: 0, right: 0 }, duration: 600 });
      } else {
        const b = new maplibregl.LngLatBounds([ps[0].lo, ps[0].la], [ps[0].lo, ps[0].la]);
        for (const p of ps) b.extend([p.lo, p.la]);
        m.fitBounds(b, { padding: pad, maxZoom: 14, duration: 600 });
      }
    } else if (!areaRef.current) {
      m.fitBounds(RIOJA_VIEW, { padding: mapPadding(m.getContainer().clientWidth), duration: 600 });
    }
  };
  const prevSel = useRef<string | null>(props.selected?.id ?? null);
  useEffect(() => {
    const was = prevSel.current;
    prevSel.current = props.selected?.id ?? null;
    if (was && !props.selected) resetView();
  }, [props.selected?.id]);
  const firstArea = useRef(true);
  useEffect(() => {
    if (firstArea.current) { firstArea.current = false; return; }
    const t = setTimeout(resetView, 450);
    return () => clearTimeout(t);
  }, [props.areaKey]);

  // Navegación: marcador de posición y mapa centrado en el usuario.
  const navRef = useRef(false);
  navRef.current = !!props.navFix;
  const navMarker = useRef<maplibregl.Marker | null>(null);
  useEffect(() => {
    const m = map.current;
    if (!m) return;
    if (!props.navFix) {
      navMarker.current?.remove();
      navMarker.current = null;
      return;
    }
    const ll: [number, number] = [props.navFix.lo, props.navFix.la];
    if (!navMarker.current) {
      const dot = document.createElement("div");
      dot.className = "user-dot nav";
      navMarker.current = new maplibregl.Marker({ element: dot }).setLngLat(ll).addTo(m);
    } else navMarker.current.setLngLat(ll);
    m.easeTo({ center: ll, zoom: Math.max(m.getZoom(), 16), padding: { top: 90, bottom: 0, left: 0, right: 0 }, duration: 600 });
  }, [props.navFix?.la, props.navFix?.lo]);
  useEffect(() => {
    // El panel lateral de escritorio ya desplaza el lienzo del mapa (left: 420px), así que no se añade padding izquierdo.
    if (!props.navFix) map.current?.easeTo({ padding: { top: 0, bottom: props.padding.bottom, left: 0, right: 0 }, duration: 0 });
  }, [!!props.navFix]);

  const pickAt = async (m: MLMap, pt: maplibregl.Point, tol: number) => {
    if (!ready.current || !m.getLayer("clusters")) return;
    const box: [maplibregl.PointLike, maplibregl.PointLike] = [[pt.x - tol, pt.y - tol], [pt.x + tol, pt.y + tol]];
    const feats = m.queryRenderedFeatures(box, { layers: ["clusters", "points"] });
    let best: (typeof feats)[number] | null = null;
    let bestD = Infinity;
    const seen = new Set<string>();
    for (const f of feats) {
      const key = f.properties?.cluster_id != null ? "c" + f.properties.cluster_id : "p" + f.properties?.id;
      if (seen.has(key)) continue;
      seen.add(key);
      const q = m.project((f.geometry as unknown as { coordinates: [number, number] }).coordinates);
      const d = Math.hypot(q.x - pt.x, q.y - pt.y);
      // Radio real del círculo más el margen: fuera de eso no cuenta.
      const n = f.properties?.point_count as number | undefined;
      const r = n == null ? 9 : n < 10 ? 15 : n < 40 ? 19 : n < 100 ? 25 : 31;
      if (d > r + tol || d >= bestD) continue;
      bestD = d;
      best = f;
    }
    if (!best) { setClusterList(null); return; }
    const center = (best.geometry as unknown as { coordinates: [number, number] }).coordinates;
    if (best.properties?.cluster_id == null) {
      setClusterList(null);
      const id = best.properties?.id as string | undefined;
      if (id) onSelect.current(id);
      return;
    }
    const src = m.getSource("pieces") as GeoJSONSource;
    const cid = best.properties.cluster_id as number;
    const zoom = await src.getClusterExpansionZoom(cid);
    // Si la agrupación no puede abrirse más (zoom de expansión no mayor que el actual o más allá del máximo), se muestra su lista.
    if (!(zoom > m.getZoom() + 0.01) || zoom > m.getMaxZoom()) {
      const leaves = await src.getClusterLeaves(cid, 200, 0);
      setClusterList(leaves.map((l) => l.properties!.id as string));
      return;
    }
    setClusterList(null);
    m.easeTo({ center, zoom });
  };

  return (
    <div className="map-wrap">
      <div ref={el} className="map" data-testid="map" />
      {clusterList && (
        <div className="cluster-list" data-testid="cluster-list" role="dialog">
          <div className="cluster-list-head">
            <strong>{tr(props.lang, "results", { n: clusterList.length })}</strong>
            <button type="button" onClick={() => setClusterList(null)} aria-label={tr(props.lang, "close")}>×</button>
          </div>
          <ul>
            {clusterList.map((id) => {
              const pc = latest.current.find((x) => x.id === id);
              return pc ? <li key={id}><button type="button" onClick={() => { setClusterList(null); onSelect.current(id); }}>{pc.n}</button></li> : null;
            })}
          </ul>
        </div>
      )}
      <RegionLegend lang={props.lang} on={props.regionsOn} onToggle={props.onToggleRegions} active={props.activeRegion} onPick={props.onPickRegion} />
      {failed && <div className="map-error">{tr(props.lang, "mapError")}</div>}
    </div>
  );
}
