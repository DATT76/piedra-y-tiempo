import { useEffect, useRef, useState } from "react";
import maplibregl, { type GeoJSONSource, type Map as MLMap } from "maplibre-gl";
import "maplibre-gl/dist/maplibre-gl.css";
import type { Piece } from "./data";
import { GROUP_COLORS, TIPOS, tr, type Lang } from "./i18n";
import { MAX_BOUNDS, RIOJA_FEATURE, RIOJA_RING, RIOJA_VIEW } from "./geo";

const STYLE = "https://tiles.openfreemap.org/styles/positron";
/** Fuera del contorno de La Rioja el mapa se atenúa con el tono «noche» de la paleta. */
const MASK = {
  type: "Feature" as const,
  properties: {},
  geometry: {
    type: "Polygon" as const,
    coordinates: [[[-180, -85], [180, -85], [180, 85], [-180, 85], [-180, -85]], RIOJA_RING],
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

export function MapView(props: {
  pieces: Piece[];
  selected: Piece | null;
  onSelect: (id: string) => void;
  userPos: [number, number] | null;
  lang: Lang;
  padding: { left: number; bottom: number };
}) {
  const el = useRef<HTMLDivElement>(null);
  const map = useRef<MLMap | null>(null);
  const ready = useRef(false);
  const userMarker = useRef<maplibregl.Marker | null>(null);
  const [failed, setFailed] = useState(false);
  const onSelect = useRef(props.onSelect);
  onSelect.current = props.onSelect;
  const langRef = useRef(props.lang);
  langRef.current = props.lang;
  const latest = useRef(props.pieces);
  latest.current = props.pieces;

  useEffect(() => {
    if (!el.current) return;
    let m: MLMap;
    try {
      m = new maplibregl.Map({
        container: el.current,
        style: STYLE,
        bounds: RIOJA_VIEW,
        fitBoundsOptions: { padding: 8 },
        // Solo La Rioja (+ margen pequeño): no se puede desplazar ni alejar hasta otras comunidades.
        maxBounds: MAX_BOUNDS,
        minZoom: 7.5,
        attributionControl: { compact: true },
        cooperativeGestures: false,
      });
    } catch {
      setFailed(true);
      return;
    }
    map.current = m;
    if (import.meta.env.DEV || location.search.includes("debug")) (window as unknown as { __pytMap: MLMap }).__pytMap = m; // solo para pruebas
    m.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");
    m.on("error", (e) => {
      if (!ready.current && /style|Failed to fetch|NetworkError/i.test(String(e?.error?.message ?? ""))) setFailed(true);
    });
    m.on("load", () => {
      ready.current = true;
      setFailed(false);
      m.addSource("rioja-mask", { type: "geojson", data: MASK });
      m.addSource("rioja", { type: "geojson", data: RIOJA_FEATURE });
      m.addLayer({ id: "rioja-mask", type: "fill", source: "rioja-mask", paint: { "fill-color": "#2e1625", "fill-opacity": 0.42 } });
      m.addLayer({ id: "rioja-line", type: "line", source: "rioja", paint: { "line-color": "#612c3a", "line-width": 2, "line-opacity": 0.85 } });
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
      m.on("click", "clusters", async (e) => {
        const f = e.features?.[0];
        if (!f) return;
        const src = m.getSource("pieces") as GeoJSONSource;
        const zoom = await src.getClusterExpansionZoom(f.properties!.cluster_id as number);
        m.easeTo({ center: (f.geometry as unknown as { coordinates: [number, number] }).coordinates, zoom });
      });
      m.on("click", "points", (e) => {
        const id = e.features?.[0]?.properties?.id as string | undefined;
        if (id) onSelect.current(id);
      });
      for (const l of ["clusters", "points"]) {
        m.on("mouseenter", l, () => (m.getCanvas().style.cursor = "pointer"));
        m.on("mouseleave", l, () => (m.getCanvas().style.cursor = ""));
      }
      localizeLabels(m, langRef.current);
      document.body.dataset.mapReady = "1";
    });
    return () => {
      m.remove();
      map.current = null;
      ready.current = false;
    };
  }, []);

  useEffect(() => {
    if (map.current && ready.current) localizeLabels(map.current, props.lang);
  }, [props.lang]);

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
      m.setFilter("selected", ["==", ["get", "id"], props.selected?.id ?? ""]);
      if (props.selected) {
        m.easeTo({
          center: [props.selected.lo, props.selected.la],
          zoom: Math.max(m.getZoom(), 13.5),
          padding: { left: props.padding.left, bottom: props.padding.bottom, top: 0, right: 0 },
          duration: 700,
        });
      }
    };
    if (ready.current) apply();
    else m.once("load", apply);
  }, [props.selected?.id]);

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

  return (
    <div className="map-wrap">
      <div ref={el} className="map" data-testid="map" />
      {failed && <div className="map-error">{tr(props.lang, "mapError")}</div>}
    </div>
  );
}
