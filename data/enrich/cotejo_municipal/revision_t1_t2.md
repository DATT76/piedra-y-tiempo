# Revisión final de asignaciones de municipio y comarca — tandas 1 y 2

Fecha: 8-12-2026 (Europe/Madrid). Script: `scripts/revision_t1_t2.py`; salida: `revision_t1_t2.out`.

Alcance: 279 fichas de los 72 municipios de las tandas 1 (Haro, Ezcaray) y 2 (Nájera, Santo Domingo de la Calzada).

Comprobaciones:
1. Comarca de cada ficha frente a `excel/Municipios.csv`: 279/279 coinciden.
2. Municipio de cada ficha frente al municipio catastral de la parcela en sus coordenadas (Catastro, Consulta_RCCOOR): 277/277 coinciden.
3. Las 2 fichas sin parcela (puentes sobre el río) se comprobaron con los límites administrativos de OSM (Nominatim reverse):
   - Q6091346 Puente de Briñas → Haro (OSM way 24266537). Correcto: el puente está en término de Haro.
   - Q106576711 Puente de Santo Domingo de la Calzada → Santo Domingo de la Calzada (OSM way 1315594621). Correcto.
4. Nombres que citan otro municipio (Puente de Briñas, Palacio de Rodezno en Nájera, Palacio de los Condes de Rodezno en Ollauri, Torreón de Sor María de Leiva, Asunción de Torrecilla sobre Alesanco): son títulos o apellidos, o el municipio correcto. Sin error.

Resultado: ningún error claro; 0 correcciones.
