#!/usr/bin/env python3
"""Genera src/data/regiones.geojson y src/data/regiones-municipios.json.
Uso: python3 scripts/build_regiones.py osm_admin8.json   (Overpass: rel admin_level=8 de La Rioja, 'out geom').
Límites municipales: © OpenStreetMap contributors (ODbL). Asignación: ver NOTAS en el propio fichero."""
import json, sys, shapely
from shapely.geometry import LineString, mapping
from shapely.ops import unary_union, polygonize

# Región por comarca (es.wikipedia «Organización territorial de La Rioja (España)»: sierra = Ezcaray, Anguiano, Cameros; Rioja Baja sierra = Arnedo/Cervera).
BY_COMARCA = {
 "Haro": "valle-alta", "Santo Domingo de la Calzada": "valle-alta", "Nájera": "valle-alta",
 "Ezcaray": "sierra-alta", "Anguiano": "sierra-alta",
 "Logroño": "valle-media", "Camero Nuevo": "sierra-media", "Camero Viejo": "sierra-media",
 "Calahorra": "valle-baja", "Alfaro": "valle-baja", "Arnedo": "valle-baja", "Cervera": "sierra-baja",
}
# Municipios sin ficha (no figuran en pieces.json): comarca asignada a mano.
SIN_COMARCA = {"Cordovín": "valle-alta", "Villarejo": "valle-alta", "Berceo": "sierra-alta", "Santa Eulalia Bajera": "sierra-baja"}
# Ajustes sobre la división por comarcas, según el mapa de referencia del usuario (descripción) y la geografía.
AJUSTES = {
 # límite oriental del valle de Rioja Alta (Cenicero – Hornos de Moncalvillo – Sotés)
 "Cenicero": "valle-alta", "Torremontalbo": "valle-alta", "Ventosa": "valle-alta", "Sotés": "valle-alta", "Hornos de Moncalvillo": "valle-alta",
 # Rioja Baja: valle desde Alcanadre/Ausejo
 "Alcanadre": "valle-baja", "Ausejo": "valle-baja", "El Redal": "valle-baja", "Corera": "valle-baja", "Galilea": "valle-baja",
 # sierra de Rioja Media: cuenca alta del Jubera/Leza al sur de Nalda–Ribafrecha
 "Ocón": "sierra-media", "Santa Engracia del Jubera": "sierra-media", "Robres del Castillo": "sierra-media",
 # sierra de Rioja Baja: Cidacos y Alhama altos
 "Zarzosa": "sierra-baja", "Munilla": "sierra-baja", "Enciso": "sierra-baja", "Arnedillo": "sierra-baja", "Préjano": "sierra-baja",
 "Herce": "sierra-baja", "Muro de Aguas": "sierra-baja", "Villarroya": "sierra-baja",
 # valle de Rioja Baja: sureste (Grávalos, Aguilar del Río Alhama), al este de la banda de sierra
 "Grávalos": "valle-baja", "Aguilar del Río Alhama": "valle-baja",
 # Corrección tras comparar con el mapa de referencia del usuario (2026-12-13)
 "Sotés": "valle-media", "Hornos de Moncalvillo": "valle-media",
 "Alcanadre": "valle-media", "Ausejo": "valle-media", "El Redal": "valle-media", "Corera": "valle-media", "Galilea": "valle-media",
 "Ocón": "valle-media", "Santa Engracia del Jubera": "valle-media", "Robres del Castillo": "valle-media",
 "Tudelilla": "valle-baja", "Bergasa": "valle-baja", "Bergasillas Bajera": "valle-baja", "Herce": "valle-baja", "Santa Eulalia Bajera": "valle-baja",
 "Igea": "valle-baja", "Cervera del Río Alhama": "valle-baja", "Cornago": "sierra-baja", "Valdemadera": "sierra-baja", "Navajún": "sierra-baja",
}
# Territorios que no son municipio y que los límites municipales dejan como hueco (relación OSM sin ref:ine).
# La Mancomunidad de Nalda, Sorzano y Viguera (monte común entre sierra y valle de Rioja Media) quedaba en blanco;
# el usuario pidió pintarla con el color de la sierra de La Rioja Media (2026-12-17).
TERRITORIOS_EXTRA = {"Mancomunidad de Nalda, Sorzano y Viguera": "sierra-media"}
DUDOSOS = ["Cenicero","Hornos de Moncalvillo","Sotés","Ventosa","Galilea","Ocón","Santa Engracia del Jubera","Herce","Bergasa","Bergasillas Bajera","Santa Eulalia Bajera","Muro de Aguas","Villarroya","Grávalos","Aguilar del Río Alhama","Igea","Valdemadera","Navajún","Berceo","Villarejo","Cordovín","Lagunilla del Jubera"]

def main(osm, out_geo, out_map, pieces):
    d = json.load(open(osm))
    names, geoms = {}, {}
    for e in d["elements"]:
        t = e["tags"]; ine = t.get("ref:ine") or t.get("ine:municipio") or ""
        if not ine.startswith("26"): continue
        ways = [LineString([(p["lon"], p["lat"]) for p in m["geometry"]]) for m in e["members"] if m["type"] == "way" and m["role"] == "outer" and "geometry" in m]
        geoms[ine] = unary_union(list(polygonize(unary_union(ways)))); names[ine] = t["name"]
    extra = {}
    for e in d["elements"]:
        t = e["tags"]
        if t.get("name") in TERRITORIOS_EXTRA and not (t.get("ref:ine") or t.get("ine:municipio")):
            ways = [LineString([(p["lon"], p["lat"]) for p in m["geometry"]]) for m in e["members"] if m["type"] == "way" and m["role"] in ("outer", "") and "geometry" in m]
            extra[t["name"]] = unary_union(list(polygonize(unary_union(ways))))
    assert set(extra) == set(TERRITORIOS_EXTRA), set(extra)
    com = {p["m"]: p["c"] for p in json.load(open(pieces))["pieces"]}
    mapping_ = {}
    for ine, n in names.items():
        r = SIN_COMARCA.get(n) or BY_COMARCA[com[n]]
        mapping_[n] = AJUSTES.get(n, r)
    assert len(mapping_) == 174, len(mapping_)
    order = ["valle-alta","sierra-alta","valle-media","sierra-media","valle-baja","sierra-baja"]
    diss = [unary_union([geoms[i] for i in names if mapping_[names[i]] == r] + [extra[n] for n, x in TERRITORIOS_EXTRA.items() if x == r]) for r in order]
    simp = shapely.coverage_simplify(diss, 0.0007)
    feats = []
    for r, g in zip(order, simp):
        g = shapely.set_precision(g, 0.0001)
        feats.append({"type": "Feature", "properties": {"id": r}, "geometry": json.loads(json.dumps(mapping(g)))})
    json.dump({"type": "FeatureCollection", "features": feats}, open(out_geo, "w"), separators=(",", ":"))
    json.dump({"fuente": "es.wikipedia.org «Organización territorial de La Rioja (España)» + ajustes municipales según el mapa de referencia; límites OSM (ODbL)",
               "dudosos": DUDOSOS, "regiones": {r: sorted(n for n, x in mapping_.items() if x == r) for r in order}},
              open(out_map, "w"), ensure_ascii=False, separators=(",", ":"), indent=None)

if __name__ == "__main__":
    main(sys.argv[1], "src/data/regiones.geojson", "src/data/regiones-municipios.json", "src/data/pieces.json")
