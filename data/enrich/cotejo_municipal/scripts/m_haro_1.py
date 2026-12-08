import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
# Gimileo
m=M('Gimileo');W='https://aytogimileo.larioja.org/gimileo/arte';m.src(W,'web municipal: arte');m.src(B+'2025/05/gimileo.html','blog Por La Rioja')
m.alta('osm-w-464760429','Iglesia de San Martín','iglesia',42.55033,-2.821462,[16,17,18],[],'alta',[W,B+'2025/05/gimileo.html'],
  'Iglesia de sillería de la primera mitad del s. XVI, de nave de dos tramos y cabecera cuadrada con bóvedas de crucería estrelladas; la torre, de dos cuerpos, es de entre los ss. XVII y XVIII, y la portada adintelada está fechada en 1886 (web municipal y blog Por La Rioja). Coordenadas: centroide del edificio OSM way/464760429 («Iglesia de San Martín»), 42.55033,-2.821462; el blog da 42.550323,-2.821703 (a 20 m).',
  [osmc('way/464760429'),blogc(B+'2025/05/gimileo.html','42.550323,-2.821703')],osm=['way/464760429'])
m.save(nota='No tenía ninguna ficha.')
# Ochánduri
m=M('Ochánduri');W='https://ochanduri.es/';m.src(W+'ermita-de-la-virgen-de-legarda/','web municipal');m.src(B+'search?q=Ochánduri','blog Por La Rioja')
m.ok('Iglesia de Santa María de la Concepción','osm-w-1082526205',[W+'iglesia-de-santa-maria-de-la-concepcion/'],'románico tardío de finales del s. XII o comienzos del XIII: coincide')
m.alta('ermita-legarda-ochanduri','Ermita de la Virgen de Legarda','ermita',42.530071,-2.994176,[13,16,17],[],'media',[W+'ermita-de-la-virgen-de-legarda/',B+'2025/07/ochanduri-ermita-de-la-virgen-de-legarda.html'],
  'Antigua iglesia de un poblado desaparecido, de origen románico, con una esbelta espadaña (web municipal). El blog Por La Rioja la describe como edificio de una nave del s. XIII de estilo gótico, con la nave del XVI, la cabecera y la sacristía del XVII y el retablo de 1690. Coordenadas: centroide de la parcela catastral de uso religioso 001100100WN00G (diseminado de Ochánduri), 42.530071,-2.994176; el blog da 42.529985,-2.994169.',
  [catc('001100100WN00G','DS OCHANDURI, uso religioso'),blogc(B+'2025/07/ochanduri-ermita-de-la-virgen-de-legarda.html','42.529985,-2.994169')],
  segun=SG('Según algunas fuentes, de origen románico; según otras, gótica del s. XIII, con nave del s. XVI y cabecera del XVII.','According to some sources, Romanesque in origin; according to others, 13th-century Gothic, with a 16th-century nave and 17th-century chevet.','Selon certaines sources, d’origine romane ; selon d’autres, gothique du XIIIe siècle, avec une nef du XVIe et un chevet du XVIIe.'))
m.save()
# Ollauri
m=M('Ollauri');m.src('https://ollauri.com/historia/index.html','web municipal (solo historia)');m.src(B+'search?q=Ollauri','blog Por La Rioja')
m.ok('Iglesia de San Salvador','osm-w-823853684',[B+'search?q=Ollauri']);m.ok('Ermita de Santa Eulalia','osm-w-823861995',[B+'search?q=Ollauri'])
m.alta('palacio-condes-rodezno-ollauri','Palacio de los Condes de Rodezno','palacio',42.542326,-2.834038,[18],[],'media',[B+'2025/09/ollauri-palacio-de-los-condes-de-rodezno.html'],
  'Palacio de sillería del s. XVIII en la calle Carnicería (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 3792006WN1130S (calle Carnicería, 8), 42.542326,-2.834038, donde cae el punto del blog. Una sola fuente.',
  [catc('3792006WN1130S','CL CARNICERIA 8'),blogc(B+'2025/09/ollauri-palacio-de-los-condes-de-rodezno.html','42.542314,-2.833881')])
m.alta('palacio-marques-teran-ollauri','Palacio del Marqués de Terán','palacio',42.542766,-2.832722,[17],[],'media',[B+'2021/03/ollauri.html'],
  'Palacio de sillería del s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 3892901WN1130S (plaza de la Paz, 5; 1.792 m²), 42.542766,-2.832722, donde cae el punto del blog y que contiene el edificio OSM way/823860016 (historic=manor). Una sola fuente.',
  [catc('3892901WN1130S','PZ DE LA PAZ 5'),osmc('way/823860016'),blogc(B+'2021/03/ollauri.html','42.542426,-2.832541')],osm=['way/823860016'])
m.alta('antigua-posada-ollauri','Antigua posada de Ollauri','casa_senorial',42.542109,-2.833544,[18],[],'media',[B+'2025/09/ollauri-antigua-posada.html'],
  'Casa de sillería del s. XVIII que fue la antigua posada, en la calle Groizard, 14 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 3791408WN1130S (calle Groizard, 14), 42.542109,-2.833544. Una sola fuente.',
  [catc('3791408WN1130S','CL GROIZARD 14'),blogc(B+'2025/09/ollauri-antigua-posada.html','42.542085,-2.833418')])
m.duda('Palacio de Pobes (s. XVIII)','el punto del blog cae dentro de la iglesia: no hay ubicación fiable',[B+'2025/09/ollauri-palacio-de-pobes.html'])
m.duda('Palacio del Conde de Portalegre','el texto del blog describe una iglesia (torre, capillas, altar mayor de 1690): datos no fiables',[B+'2025/09/ollauri-palacio-del-conde-de-portalegre.html'])
m.desc('Ayuntamiento','s. XIX',[B+'2025/09/ollauri-ayuntamiento.html']);m.desc('Casa de Federico Paternina','1896',[B+'2025/09/ollauri-casa-de-federico-paternina.html'])
m.save()
# Rodezno
m=M('Rodezno');W='https://aytorodezno.larioja.org/turismo/historia-y-arte';m.src(W,'web municipal: historia y arte');m.src(B+'search?q=Rodezno','blog Por La Rioja (incluye Cuzcurritilla)')
m.ok('Iglesia de Nuestra Señora de la Asunción','osm-w-276178315',[W])
m.alta('osm-w-823853686','Iglesia de San Martín (Cuzcurritilla)','iglesia',42.544938,-2.848085,[16,18],[],'media',[B+'2025/04/cuzcurritilla-rodezno.html'],
  'Iglesia de sillería del barrio de Cuzcurritilla, de la primera mitad del s. XVI, con nave de dos tramos, cabecera rectangular y torre de un cuerpo; la sacristía es del s. XVIII. Está medio abandonada (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/823853686 («Iglesia de San Martín»), 42.544938,-2.848085; el blog da 42.544815,-2.848066 (a 13 m).',
  [osmc('way/823853686'),blogc(B+'2025/04/cuzcurritilla-rodezno.html','42.544815,-2.848066')],osm=['way/823853686'])
m.duda('Monasterio de Santa María (Cuzcurritilla)','edificio de sillería del s. XVI, abandonado (web municipal y blog); el punto del blog no cae en edificio de OSM ni Catastro',[W,B+'2026/03/cuzcurritilla-rodezno-monasterio-santa.html'])
m.duda('Casa palacio (s. XVIII o antes)','la web municipal no da su ubicación',[W])
m.desc('Ermita de la Virgen de Olartia','reconstruida a comienzos del s. XIX (ya excluida)',[W])
m.save()
# Sajazarra
m=M('Sajazarra');W='https://aytosajazarra.larioja.org/municipio/arte/arteensajazarra';m.src(W,'web municipal: arte');m.src(B+'search?q=Sajazarra','blog Por La Rioja')
m.ok('Castillo de Sajazarra','Q29445075',[W],'s. XV: coincide');m.ok('Iglesia de Santa María de la Asunción','Q29446608',[W]);m.ok('Ermita de Cillas','osm-w-222454359',[W],'s. XIII reformada en los ss. XVI-XVIII: coincide')
m.alta('puerta-arco-sajazarra','Puerta del Arco','muralla_puerta',42.589492,-2.959547,[14,15],['gótico'],'alta',[W,B+'2021/03/sajazarra.html'],
  'Única de las cuatro puertas de la muralla (segunda mitad del s. XIII) que se conserva, entre la iglesia y el Ayuntamiento viejo; es gótica de los ss. XIV o XV (web municipal y blog Por La Rioja). Coordenadas: edificio OSM way/1532908978 (historic=city_gate, «Arco Medieval»), 42.589492,-2.959547; el blog da 42.589486,-2.959514 (a 3 m).',
  [osmc('way/1532908978'),blogc(B+'2021/03/sajazarra.html','42.589486,-2.959514')],osm=['way/1532908978'])
m.alta('osm-w-99952447','Casa de los Ruiz de Loizaga','casa_senorial',42.5888,-2.960215,[18],['barroco'],'alta',[W,B+'2025/10/sajazarra-casa-de-ruiz-de-loizaga.html'],
  'Caserón barroco de la segunda mitad del s. XVIII en la plaza Mayor, de tres plantas, con doble ingreso adintelado, reloj de sol y escudo de los Ruiz de Loizaga (web municipal; el blog coincide). Coordenadas: centroide del edificio OSM way/99952447, 42.5888,-2.960215, en la parcela catastral 3353401WN0135S (plaza del Ayuntamiento, 2).',
  [osmc('way/99952447'),catc('3353401WN0135S','PZ DEL AYUNTAMIENTO 2')],osm=['way/99952447'])
m.alta('casa-loma-osorio-sajazarra','Casa de Loma Osorio','casa_senorial',42.5889,-2.959812,[17],['barroco'],'alta',[W,B+'2025/10/sajazarra-casa-de-loma-osorio.html'],
  'Casona barroca del s. XVII en la calle Olmo, 4, con escudo cuartelado en cruz e inscripción de Alonso Loma Osorio (web municipal; el blog coincide). Coordenadas: centroide de la parcela catastral 3453305WN0135S (calle Olmo, 4), 42.5889,-2.959812.',
  [catc('3453305WN0135S','CL OLMO 4')])
m.duda('Puente romano','OSM lo marca como monumento, sin fecha en las fuentes municipales',['https://www.openstreetmap.org/way/285208547'])
m.desc('Ayuntamiento','1893',[B+'2025/10/sajazarra-ayuntamiento.html'])
m.save()
