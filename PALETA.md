# Paleta de color de Piedra y Tiempo

Intermedia entre dos paletas de referencia (mezcla de tonos, no copia).

## Paletas de origen
**Caminos y Ecos de La Rioja** (caminosyecosdelarioja.com): vino `#6b1f2a`, vino oscuro `#4a141c`, oro `#c9a35a`, oro claro `#e7c98a`, piedra `#f4eee4`, piedra 2 `#e9dfcf`, tierra `#3b2a20`, texto `#2c221c`, gris `#6d6258`.

**Asociación Música y Patrimonio** (datt76.github.io/musica-patrimonio-app): fondo `#f6f6f6`, papel `#ffffff`, papel 2 `#eef1f4`, tinta/navy `#13182e`, petróleo `#3b5e7a`, línea `#d5dbe1`, ocre `#ca894b`, ocre claro `#e8c9a4`, ok `#2d6a4f`, aviso `#7a4e1c`, error `#a3322f`, violeta `#5b3d86`.

## Paleta resultante
| Rol (variable CSS) | Hex | Origen / uso |
|---|---|---|
| `--lime` (fondo) | `#f5f2ed` | piedra + fondo gris frío |
| `--lime-2` | `#ece8e2` | superficies secundarias |
| `--lime-3` | `#d7d3cc` | bordes |
| `--ink` (texto) | `#201d25` | tierra/texto + navy |
| `--ink-2` (texto suave) | `#546069` | gris cálido + petróleo |
| `--noche` (cabecera, portada, clústeres) | `#2e1625` | vino oscuro + navy |
| `--vino` (títulos, acentos) | `#612c3a` | vino + navy |
| `--petroleo` | `#3b5e7a` | Música y Patrimonio |
| `--oro` (botón, acentos) | `#ca9652` | oro + ocre |
| `--oro-c` | `#e8c997` | oro claro + ocre claro |
| texto ocre | `#7b5b36` | ocre oscurecido para texto |
| `--study` / fondo | `#634e88` / `#efedf3` | violeta, «en proceso de estudio» |

Marcadores por grupo: religioso `#833a32`, monástico `#60346a`, militar `#3b5e7a`, civil `#a67b46`. Punto de usuario `#356699`.
`theme_color` del manifiesto/Capacitor/Electron: `#2e1625`; `background_color`: `#f5f2ed`.

## Contraste (WCAG)
Texto (mín. 4,5): ink/fondo 14,88; ink-2/fondo 5,78; ink-2/blanco 6,45; ink-2/lime-2 5,29; fondo/noche 14,95; oro/noche 6,36; vino/fondo 9,75; ocre/fondo 5,54; ocre/blanco 6,19; ocre/lime-2 5,07; study/study-bg 6,08.
Gráficos (mín. 3): marcador civil 3,04; religioso 6,43; monástico 7,66; militar 5,48 (frente al mapa).
