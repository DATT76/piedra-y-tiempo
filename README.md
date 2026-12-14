# Piedra y Tiempo – La Rioja

Mapa del patrimonio de La Rioja desde la Edad Media (s. V) hasta el s. XVIII: iglesias, ermitas, monasterios, castillos y torres y arquitectura civil (palacios, puentes, murallas, hospitales, cruceros y rollos). Interfaz en español, inglés y francés.

**Web (PWA instalable):** https://datt76.github.io/piedra-y-tiempo/

- Mapa con agrupación de marcadores (MapLibre GL + teselas OpenFreeMap / OpenStreetMap), búsqueda, filtros (tipo, estilo, siglo V–XVIII, comarca, municipio, BIC, foto, favoritos), «Cerca de mí», ficha con foto de Wikimedia Commons (autor y licencia), datación, estilo, protección, enlaces a fuentes y «Cómo llegar».
- Los siglos o estilos no documentados, de confianza baja o con dudas abiertas se muestran como **«En proceso de estudio»** (EN «Under study», FR «En cours d'étude»).
- Sin cuentas, sin anuncios, sin pagos. Un contador anónimo de visitas, sin cookies ni almacenamiento local y sin guardar la IP, que solo cuenta cuando el mapa se abre desde `caminosyecosdelarioja.com/piedra-y-tiempo/` (no en las apps nativas ni en github.io). Favoritos guardados solo en el dispositivo.
- Funciona sin conexión: datos e interfaz van empaquetados; las teselas del mapa y las fotos se guardan en caché a medida que se ven.

## Desarrollo
```bash
npm ci
npm run dev            # servidor local
npm run build          # web -> dist/ (GitHub Pages, base /piedra-y-tiempo/)
npm run native:sync    # Capacitor (Android/iOS) -> dist-native/ + cap sync
cd desktop && npm ci && npm run prepare-app && npm run dist:linux   # Electron
```
Datos: ver [`data/README.md`](data/README.md). Para regenerar los datos de la app: `python3 data/export_app.py`.

## Apps nativas y de escritorio
`.github/workflows/native-apps.yml` genera: APK de Android (debug), iOS sin firmar (.ipa), macOS arm64 (.dmg), Windows (.exe portable + .zip) y Linux (AppImage). Son compilaciones sin firmar para pruebas.

## Licencias
- Datos: ODbL 1.0 (contiene datos de OpenStreetMap); Wikidata CC0; IDERioja CC BY 4.0. Ver [`data/LICENSE-DATA.md`](data/LICENSE-DATA.md).
- Fotos: Wikimedia Commons, cada una con su licencia (créditos en la app, sección ⓘ).
- Mapa base: © OpenFreeMap, © OpenMapTiles, © colaboradores de OpenStreetMap.


## SEO (web)
- `npm run build` ejecuta `scripts/seo.mjs` tras `vite build`: genera en `dist/` una página estática por lugar y por idioma (`lugar/<slug>/`, `en/place/<slug>/`, `fr/lieu/<slug>/`), índices (`lugares/`, por tipo y por municipio en los tres idiomas), portadas `en/` y `fr/`, `sitemap.xml` (con hreflang) y `robots.txt`. Cada página de lugar carga la app y abre su ficha; la barra de direcciones se actualiza al abrir/cerrar fichas (solo web; las apps nativas y de escritorio siguen con `#/p/<id>`).
- El dominio canónico es `https://caminosyecosdelarioja.com/piedra-y-tiempo/` (la copia de github.io lleva el mismo canonical). Textos de la portada: `scripts/seo-lib.mjs`. Slugs: `src/slug.ts`.
- La copia de caminosyecosdelarioja.com es un proxy (`/piedra-y-tiempo/* → https://datt76.github.io/piedra-y-tiempo/:splat 200` en el `_redirects` del sitio principal): todo lo nuevo llega allí al publicar en Pages. Para que Google lo vea hace falta añadir `Sitemap: https://caminosyecosdelarioja.com/piedra-y-tiempo/sitemap.xml` al `robots.txt` de la raíz del sitio principal (el robots.txt de un subdirectorio no se lee) y enviar ese sitemap en Search Console.
- Comprobación local: `npx vite preview --port 4173` y `node scripts/seo-check.mjs` (capturas en /tmp/pyt-shots).
