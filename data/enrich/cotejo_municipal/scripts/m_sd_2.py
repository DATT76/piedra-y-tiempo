import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
def nowe(m): m.d['fuentes'].append({'url':'(sin web municipal en el Excel)','tipo':'web municipal','leida':False})
# Leiva
m=M('Leiva');m.src(B+'search?q=Leiva','blog Por La Rioja');m.src('https://es.wikipedia.org/wiki/Castillo_de_Leiva','Wikipedia: castillo')
m.d['fuentes'].append({'url':'https://aytoleiva.larioja.org/','tipo':'web municipal','leida':False,'nota':'sin páginas de patrimonio legibles en el rastreo'})
m.alta('iglesia-purificacion-leiva','Iglesia de la Purificación (Leiva)','iglesia',42.50359,-3.04644,[16,17],['gótico'],'alta',[B+'2025/09/leiva-iglesia-de-la-purificacion.html'],
  'Iglesia de sillería en estilo Reyes Católicos, comenzada hacia 1529 por Martín de Arteaga y terminada por Juan de Arteaga en 1573; portada de Hernando de Elorriaga de 1611; retablo mayor romanista (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 6258501VN9065N (calle Iglesia, 39), 42.50359,-3.04644; templo OSM way/98654980 a 22 m. Una sola fuente de datación.',
  [catc('6258501VN9065N','CL IGLESIA 39, uso religioso'),osmc('way/98654980')],osm=['way/98654980'])
m.alta('Q5757402','Castillo de Leiva','castillo',42.501515,-3.047794,[15,17],[],'alta',['https://es.wikipedia.org/wiki/Castillo_de_Leiva',B+'2025/09/leiva-castillo.html'],
  'Palacio fuerte de planta rectangular con cuatro torres en las esquinas, comenzado en 1478 por Ladrón de Leiva sobre una torre fuerte de hacia 1335, y terminado por su hijo Juan de Leiva; muy transformado desde el s. XVII y en el XX; en restauración desde 2000 (Wikipedia y blog Por La Rioja). Estaba excluido por error como «fecha posterior al s. XVIII». Coordenadas: centroide del castillo OSM way/180534988, 42.501515,-3.047794 (el punto del blog repite el del crucero y no vale).',
  [osmc('way/180534988')],osm=['way/180534988'],wikidata='Q5757402')
m.alta('puente-leiva','Puente de Leiva','puente',42.50492,-3.04221,[18],[],'media',[B+'2021/02/leiva.html'],
  'Puente de sillería arenisca trazado en 1758; de sus tres ojos solo queda uno a la vista; restaurado en 1991 (blog Por La Rioja). Coordenadas: puente OSM way/176692999, a 4 m del punto del blog (42.505322,-3.042493). Una sola fuente.',
  [osmc('way/176692999'),blogc(B+'2021/02/leiva.html','42.505322,-3.042493')],osm=['way/176692999'])
m.ok('Ermita de la Virgen Peregrina','osm-w-187816565',[B+'2025/09/leiva-ermita-de-la-virgen-peregrina.html']);m.ok('Crucero de Leiva','Q56190332',[B+'2025/09/leiva-crucero.html'])
m.desc('Embalse de Leiva','1992',[B+'2025/11/leiva-embalse.html'])
m.save()
# Manzanares de Rioja
m=M('Manzanares de Rioja');nowe(m);m.src(B+'search?q=Manzanares+de+Rioja','blog Por La Rioja (incluye Gallinero)')
m.alta('iglesia-asuncion-manzanares','Iglesia de la Asunción (Manzanares de Rioja)','iglesia',42.39517,-2.89484,[16],[],'media',[B+'2021/02/manzanares-de-rioja.html'],
  'Iglesia del s. XVI de mampostería y sillarejo, reedificada en el s. XIX, con torre de dos cuerpos (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 8839001WM0983N (plaza de la Iglesia, 9), 42.39517,-2.89484; templo OSM way/99076702 a 9 m. Una sola fuente.',
  [catc('8839001WM0983N','PZ LA IGLESIA 9, uso religioso'),osmc('way/99076702')],osm=['way/99076702'])
m.desc('Iglesia de San Juan (Gallinero de Rioja)','neoclásica del s. XIX',[B+'2025/05/gallinero-de-rioja-manzanares-de-rioja.html'])
m.save()
# Santurde de Rioja
m=M('Santurde de Rioja');S='https://www.santurdederioja.es/'
m.src(S+'santurde/','web municipal');m.src(S+'historia/','web municipal: historia');m.src(S+'ova_por/iglesia-de-san-andres-galeria/','web municipal: iglesia');m.src(B+'search?q=Santurde+de+Rioja','blog Por La Rioja')
m.corr('osm-n-9942010054','Iglesia de San Andrés','se añaden la construcción hacia 1500 y las capillas, pórtico y torre clasicistas del s. XVII (capilla de Juan de Urizarna hacia 1620)',[S+'ova_por/iglesia-de-san-andres-galeria/',B+'2025/07/santurde-de-rioja-iglesia-de-san-andres.html'],
  set={'nombre':'Iglesia de San Andrés'},
  datacion={'siglos':[16,17],'estilos':['gótico','clasicista'],'conf':'alta','src':[S+'ova_por/iglesia-de-san-andres-galeria/',B+'2025/07/santurde-de-rioja-iglesia-de-san-andres.html'],'nota':'Iglesia del s. XVI (hacia 1500, estilo Reyes Católicos) de sillería y mampostería; capilla sur de principios del XVI; capilla norte de 1614 y la de Juan de Urizarna hacia 1620, con pórtico y torre clasicistas (web municipal y blog Por La Rioja).'})
m.corr('osm-w-442910691','Ermita de la Virgen de la Cuesta','el blog añade reformas del s. XVIII (y reedificación a finales del XIX)',[S+'santurde/',B+'2025/10/santurde-de-rioja-ermita-de-la-virgen.html'],
  datacion={'siglos':[16,18],'estilos':[],'conf':'media','src':[S+'santurde/',B+'2025/10/santurde-de-rioja-ermita-de-la-virgen.html'],'nota':'Ermita del s. XVI (web municipal), con reformas en el s. XVIII y reedificada a finales del XIX (blog Por La Rioja).'})
m.ok('Torre de Santurde de Rioja','Q56190554',[S+'historia/'],'ss. XIV-XV: coincide')
m.alta('residencia-jesus-obrero-santurde','Residencia de Jesús Obrero','casa_senorial',42.389992,-2.98045,[17],[],'media',[B+'2025/10/santurde-de-rioja-residencia-de-jesus.html'],
  'Edificio de sillería y mampostería del s. XVII en la plaza del Fundador, 14 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 1733176WM0913S (plaza del Fundador, 14), 42.389992,-2.98045. Una sola fuente.',[catc('1733176WM0913S','PZ DEL FUNDADOR 14')])
m.save()
# Santurdejo
m=M('Santurdejo');P='https://www.santurdejo.es/turismo/patrimonio/';m.src(P,'web municipal: patrimonio');m.src(B+'search?q=Santurdejo','blog Por La Rioja')
m.alta('iglesia-san-jorge-santurdejo','Iglesia de San Jorge (Santurdejo)','iglesia',42.377776,-2.954489,[18],[],'alta',[P,B+'2025/07/santurdejo-iglesia-de-san-jorge.html'],
  'Iglesia parroquial de tres naves, de mampostería con esquinazos de sillería y torre de dos cuerpos; obra de 1780 (blog Por La Rioja), muy reformada en el último cuarto del s. XIX (web municipal). Coordenadas: punto del blog, 42.377776,-2.954489, sobre el templo OSM way/100219141 (a 13 m de su centroide) y en la parcela catastral 3819609WM0931N (calle La Iglesia, 1).',
  [osmc('way/100219141'),catc('3819609WM0931N','CL LA IGLESIA 1')],osm=['way/100219141'],
  segun=SG('Según algunas fuentes, barroca; según otras, neoclásica.','According to some sources, Baroque; according to others, Neoclassical.','Selon certaines sources, baroque ; selon d’autres, néoclassique.'))
m.save()
# Tormantos
m=M('Tormantos');T='https://www.tormantos.es/'
m.src(T+'portfolio-item/iglesia-parroquial-de-san-esteban/','web municipal: iglesia');m.src(T+'portfolio-item/palacio-de-don-ruy-lopez-davalos/','web municipal: palacio');m.src(T+'portfolio-item/la-torre-de-tormantos/','web municipal: torre');m.src(T+'historia/','web municipal: historia');m.src(B+'search?q=Tormantos','blog Por La Rioja')
m.corr('osm-n-13449134139','Iglesia de San Esteban','nombre truncado en OSM («San Esteb»); se añade el s. XVIII (retablo barroco y torre nueva de 1772-1804)',[T+'portfolio-item/iglesia-parroquial-de-san-esteban/',T+'historia/'],
  set={'nombre':'Iglesia de San Esteban'},
  datacion={'siglos':[16,18],'estilos':[],'conf':'alta','src':[T+'portfolio-item/iglesia-parroquial-de-san-esteban/',T+'historia/'],'nota':'Construida en el s. XVI sobre otra románica; retablos barrocos del XVIII; la torre nueva se decidió en 1772 y se terminó en 1804 (web municipal).'})
m.duda('Palacio de Ruy López Dávalos (s. XV)','confirmado por la web municipal, pero el punto del blog cae en una vivienda de 1920 (calle Medio, 5) y no hay dirección',[T+'portfolio-item/palacio-de-don-ruy-lopez-davalos/',B+'2021/04/tormantos.html'])
m.duda('Arco (1738, antigua capilla de San Sebastián)','citado por la web municipal, sin ubicación',[T+'historia/'])
m.save()
# Villalobar de Rioja
m=M('Villalobar de Rioja');nowe(m);m.src(B+'search?q=Villalobar+de+Rioja','blog Por La Rioja')
m.corr('osm-n-7279696275','Iglesia de la Asunción','nombre en minúsculas; el blog añade el torreón-campanario del s. XII',[B+'2025/10/villalobar-de-rioja-iglesia-de-la.html'],
  set={'nombre':'Iglesia de la Asunción'},
  datacion={'siglos':[12,13,16],'estilos':['románico'],'conf':'media','src':[B+'2025/10/villalobar-de-rioja-iglesia-de-la.html'],'nota':'Levantada a finales del s. XII y principios del XIII, de lo que solo queda la portada; el resto es del XVI; el torreón que hace de campanario es del s. XII (blog Por La Rioja).'})
m.alta('casa-solariega-villalobar','Casa solariega de la Avenida Villa Alfovare','casa_senorial',42.4906,-2.96449,[18],[],'media',[B+'2025/10/villalobar-de-rioja-casa-solariega.html'],
  'Obra de sillería del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 2944619WN0024S (avenida Villa Alfovare, 20), 42.4906,-2.96449, donde cae el punto del blog; el blog no da número. Una sola fuente.',[catc('2944619WN0024S','AV VILLA ALFOVARE 20')])
m.duda('Casa de los Bustamante (1742, plaza de España)','el punto cae en una parcela con año de construcción 1995 y el blog no da número',[B+'2025/10/villalobar-de-rioja-casa-de-los.html'])
m.save()
# Villarta-Quintana
m=M('Villarta-Quintana');Q='https://www.villarta-quintana.com/Que-Visitar/';m.src(Q,'web municipal: qué visitar');m.src(B+'search?q=Villarta-Quintana','blog Por La Rioja (incluye Quintana y Quintanar)')
m.alta('iglesia-santa-maria-villarta','Iglesia de Santa María (Villarta)','iglesia',42.43269,-3.04573,[18],[],'alta',[Q,B+'2021/05/villarta-quintana.html'],
  'Iglesia del s. XVIII de sillería bien escuadrada, con torre de cuatro cuerpos cuyos dos últimos son de 1960 (web municipal y blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 6380101VM9968S (plaza de la Iglesia, 2), 42.43269,-3.04573; templo OSM way/102625977 a 24 m.',
  [catc('6380101VM9968S','PZ IGLESIA 2, uso religioso'),osmc('way/102625977')],osm=['way/102625977'])
m.alta('iglesia-san-roman-quintanar','Iglesia de San Román (Quintanar de Rioja)','iglesia',42.40822,-3.0946,[15,17,18],[],'media',[Q,B+'2021/03/quintanar-de-rioja-villarta-quintana.html'],
  'Iglesia de mampostería y sillarejo de la aldea de Quintanar: cabecera del s. XV y resto del XVII, con torre del XX (blog Por La Rioja); la web municipal la describe como iniciada en el s. XV y terminada hacia 1703. Coordenadas: centroide de la parcela catastral de uso religioso 2352902VM9925S (calle Cerro, Quintanar, 24), 42.40822,-3.0946, donde cae el punto del blog.',
  [catc('2352902VM9925S','CL CERRO-QUINTANAR 24, uso religioso'),blogc(B+'2021/03/quintanar-de-rioja-villarta-quintana.html','42.408224,-3.094673')])
m.desc('Ermita de San Esteban (Quintana)','construida en el s. XIX aprovechando muros del XVII',[B+'2021/03/quintana-villarta-quintana.html',Q])
m.save()
