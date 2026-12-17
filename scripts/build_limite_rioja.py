#!/usr/bin/env python3
"""Genera src/data/rioja.json con el límite oficial de la Comunidad Autónoma de La Rioja y ajusta
el borde exterior de src/data/regiones.geojson a ese límite.

Fuente: Instituto Geográfico Nacional (IGN), API OGC Features «Unidades administrativas» (INSPIRE),
Comunidad autónoma de La Rioja, nationalcode 34170000000:
  https://api-features.ign.es/collections/administrativeunit/items?f=json&nationalcode=34170000000
Sin simplificar; coordenadas redondeadas a 6 decimales (< 0,1 m). Incluye como huecos los dos
enclaves de Miranda de Ebro (Burgos) en el noroeste.

Uso:
  python3 scripts/build_limite_rioja.py [ign_rioja.json]          # descarga si no se da el fichero
  python3 scripts/build_limite_rioja.py --alinear-regiones [...]  # además recorta/rellena el borde de las regiones
Ejecutar build_regiones.py antes de --alinear-regiones (este paso parte de su salida).
"""
import json, sys, urllib.request

URL = "https://api-features.ign.es/collections/administrativeunit/items?f=json&nationalcode=34170000000"
SRC = "Instituto Geográfico Nacional (IGN), Unidades administrativas INSPIRE, Comunidad autónoma de La Rioja (código 34170000000), vía api-features.ign.es; sin simplificar"

def rnd(c, n=6):
    if isinstance(c[0], (int, float)):
        return [round(c[0], n), round(c[1], n)]
    return [rnd(x, n) for x in c]

def main(args):
    align = "--alinear-regiones" in args
    files = [a for a in args if not a.startswith("--")]
    raw = json.load(open(files[0])) if files else json.load(urllib.request.urlopen(URL, timeout=120))
    feats = [f for f in raw["features"] if f["properties"].get("nationalcode") == "34170000000"]
    assert len(feats) == 1, len(feats)
    g = feats[0]["geometry"]
    assert g["type"] == "MultiPolygon"
    geom = {"type": "MultiPolygon", "coordinates": rnd(g["coordinates"])}
    from shapely.geometry import shape
    ign = shape(geom)
    assert ign.is_valid
    out = {"type": "Feature", "properties": {"name": "La Rioja", "source": SRC}, "geometry": geom}
    open("src/data/rioja.json", "w").write(json.dumps(out, separators=(",", ":"), ensure_ascii=False))
    if align:
        import shapely
        from shapely.geometry import mapping
        from shapely.ops import unary_union
        reg = json.load(open("src/data/regiones.geojson"))
        clipped = [shape(f["geometry"]).intersection(ign) for f in reg["features"]]
        gaps = ign.difference(unary_union(clipped))
        for gp in getattr(gaps, "geoms", [gaps]):
            if gp.geom_type != "Polygon" or gp.area == 0:
                continue
            best = max(range(len(clipped)), key=lambda i: clipped[i].boundary.intersection(gp.buffer(1e-7)).length)
            clipped[best] = unary_union([clipped[best], gp])
        for f, c in zip(reg["features"], clipped):
            c = shapely.set_precision(shape({"type": c.geom_type, "coordinates": rnd(mapping(c)["coordinates"])}), 1e-6)
            f["geometry"] = json.loads(json.dumps(mapping(c)))
            f["geometry"]["coordinates"] = rnd(f["geometry"]["coordinates"])
        open("src/data/regiones.geojson", "w").write(json.dumps(reg, separators=(",", ":")))

if __name__ == "__main__":
    main(sys.argv[1:])
