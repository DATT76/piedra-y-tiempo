# Piedra y Tiempo – La Rioja · Dataset v1 (5 dic 2026)

Patrimonio de La Rioja (España) desde la Edad Media (s. V) hasta el s. XVIII: iglesias, ermitas, monasterios, castillos y torres, arquitectura civil (palacios, puentes, murallas, hospitales de peregrinos, cruceros/rollos). Excluidos: yacimientos arqueológicos, época romana y anterior, y obras posteriores al s. XVIII.

## Archivos
- `pieces.json` – dataset principal (lista de objetos). `pieces.geojson` – igual, en GeoJSON (Point).
- `pieces_revision.csv` – para revisar a mano (columna `notas_revisor` vacía); se abre bien en Excel/LibreOffice (UTF‑8).
- `excluidos.csv` – todo lo descartado y por qué (se puede rescatar algo si hace falta).
- `stats.md` / `stats.json` – estadísticas. `raw/` – respuestas originales de las fuentes. `build.py`, `finalize.py`, `stats.py` – scripts reproducibles (`python3 build.py && python3 finalize.py && python3 stats.py`).

## Campos
id, nombre, nombre_en, nombre_fr (solo si existe en Wikidata/OSM), tipo, estilos[], siglos[] (números), fecha_fuente (de dónde sale el siglo), municipio (por polígono IDERioja), comarca + comarca_metodo, lat, lon, proteccion (BIC/BIR/ninguna), proteccion_extra[], codigo_bic[], wikidata, wikipedia_es (solo enlace), osm[], fuentes[] (con licencia), foto {commons_archivo, autor, licencia, url_ficha, url_imagen, url_miniatura_1000, url_licencia}, por_revisar (bool) + motivo, ruinas.

## Fuentes y licencias
| Fuente | Uso | Licencia / obligación |
|---|---|---|
| Wikidata (query.wikidata.org, wbgetentities) | elementos, etiquetas es/en/fr, estilo, fecha, protección, imagen | CC0, sin obligación |
| OpenStreetMap (Overpass API) | iglesias/ermitas/castillos etc. con coordenadas | ODbL 1.0: mostrar «© colaboradores de OpenStreetMap»; si se publica una base derivada, compartirla bajo ODbL. El mapa base de teselas también necesita su atribución |
| IDERioja, Gobierno de La Rioja (GitHub `iderioja/base_datos_geografica`) | polígonos de municipios; 22 BIC «Camino de Santiago, monumentos asociados» | CC BY 4.0: citar «Gobierno de La Rioja – IDERioja» |
| Wikimedia Commons (vía P18 de Wikidata) | fotos (solo referencia/URL, no descargadas) | Cada foto tiene su licencia (ver `foto.licencia`): CC BY‑SA 4.0/3.0/2.x, CC BY, CC0, dominio público. Hay que mostrar autor + licencia + enlace; las CC BY‑SA exigen compartir igual la imagen (no «contagia» al resto de la app si se muestra como imagen) |
| Wikipedia (es) | solo el enlace y, para ~24 piezas, siglos extraídos automáticamente de la introducción (hecho, no texto) | CC BY‑SA para el texto; no se copia ningún texto |
| Comarcas | listas de municipios por comarca de es.wikipedia («Comarca de …») | datos factuales; **La Rioja no tiene comarcas oficiales**: es una aproximación (`comarca_metodo`) |

No disponibles/limitaciones: la base de bienes inmuebles del Ministerio de Cultura (Registro de BIC) no ofrece descarga masiva (solo consulta ficha a ficha); el servicio WFS INSPIRE de La Rioja (inspire.larioja.org/request) devolvió error 522 durante la prueba; el mapa temático BIC del Gobierno de La Rioja (datos abiertos opd‑1124) no tiene descarga directa accesible. El código BIC (RI‑51‑…) solo aparece si Wikidata/OSM lo tienen.

## Calidad y avisos
- La **fecha es el gran hueco**: casi todo está `por_revisar`. Regla: sin fecha → se conserva con `por_revisar=true` y motivo. Siglos inferidos por estilo o por Wikipedia están marcados en `fecha_fuente`.
- Wikidata P571 con precisión «siglo» tiene convención ambigua (+1200 puede ser s. XII o XIII): se marca como impreciso.
- Deduplicado por Wikidata ID, por etiqueta `wikidata` de OSM y por nombre+distancia (<300 m). Puede quedar algún duplicado o alguna fusión errónea.
- `proteccion`: BIC si Wikidata (BIC, monumento histórico‑artístico, parte de Patrimonio Mundial) / OSM / IDERioja lo indican. No hay categoría BIR (Bien de Interés Regional) en las fuentes abiertas consultadas. Castillos y cruces de término tienen protección genérica por ley (se anota en `proteccion_extra`, a verificar).
- OSM: cobertura de iglesias parciales (solo con nombre); faltan muchas iglesias parroquiales sin etiquetar.
- No se ha escrito ninguna descripción ni traducción: es el siguiente paso (textos propios).

## Enriquecimiento de siglos y estilos (consulta individual)
- Decisiones en `enrich/decisions.jsonl` (id, siglos, estilos, confianza alta/media/baja, fuente, nota); se aplican con `enrich/apply.py` sobre `enrich/pieces_v0.json` (base previa) y regeneran `pieces.json`, `.geojson`, `pieces_revision.csv`, `excluidos.csv` (NO ejecutar `finalize.py` después: sobrescribiría el enriquecimiento; ejecutar `stats.py` tras `apply.py`).
- Fuentes: artículo de es.wikipedia del monumento o del municipio, páginas de ayuntamientos, BOE, castillosnet/monumentalnet, Turismo La Rioja (URLs en `fuentes[]` y `datacion.fuentes`). Solo se anotan datos; no se copia texto.
- Confianza: alta = afirmación explícita en el artículo propio o página oficial; media = viñeta de la página del municipio o una sola fuente secundaria; baja = hipótesis o fuentes incoherentes.
- `por_revisar=false` solo si siglo y estilo están documentados con confianza alta/media. `estilo_pendiente=true` marca piezas con siglo documentado pero sin estilo.
- Excluidas por fábrica posterior al s. XVIII: ver `excluidos.csv` (fuente `enriquecimiento`).

## En este repositorio (v1)
- `raw/` solo contiene los scripts de descarga (`wd.sh`, `ov*.py`, `fetch_ent.py`); las respuestas originales (~53 MB) no se suben: se regeneran ejecutándolos. `build.py` y `finalize.py` las necesitan.
- Flujo para cambios de datos: añadir líneas a `enrich/decisions.jsonl` → `python3 enrich/apply.py` → `cd data && python3 stats.py` → `python3 data/export_app.py` (genera `src/data/pieces.json` para la app). **No ejecutar `finalize.py`.**
- `enrich/foto_fix.json`: autor/licencia de 2 fotos leídos de la API de Commons.
- Decisiones v1 del propietario: San Millán de Suso (Q2572709) y Yuso (Q1775925) tienen ficha propia; la ficha genérica Q2284354 y los duplicados de Patrimonio Mundial Q64957752/Q64957747 van a `excluidos.csv`. La torre exenta de la catedral de Santo Domingo (Q126976021) es ficha aparte de la catedral (Q2942804).
- `siglo_estado` / `estilo_estado` (`confirmado` | `en_estudio`): la app muestra «En proceso de estudio» cuando el valor falta, tiene confianza baja, es inferido o hay una duda abierta (`duda`). Dudas abiertas: Arcos (Tricio), puente de Santo Domingo, castillo de Autol, torreón de Baños de Rioja, Valvanera, ermita de San Pedro (Torrecilla), Casa de los Trastámara, palacio del Espartero.
- Los textos de Wikipedia descargados para el análisis (`enrich/wp/`, `digest.json`) no se incluyen (CC BY‑SA); se regeneran con `fetch_wp.py` y `extract.py`.
- Licencia del conjunto de datos: ver `LICENSE-DATA.md`.
