import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
# Ojacastro
m=M('Ojacastro');W='https://www.ojacastro.es/'
m.src(W+'ojacastro-arte/','web municipal: arte y patrimonio');m.src(B+'search?q=Ojacastro','blog Por La Rioja (incluye aldeas)')
m.ok('Iglesia de San Julián y Santa Basilisa','osm-w-98659773',[W+'portfolio-item/iglesia-de-san-julian-y-de-santa-basilisa-2/'],'web: s. XVI con restos románicos; la ficha dice ss. XV-XVI. El blog le asigna por error las coordenadas de la ermita del Ángel')
m.ok('Ermita de la Ascensión (Santasensio de los Cantos)','osm-w-836362668',[W+'portfolio-item/ermita-de-la-ascension-2/'],'ss. XII-XIII, románico tardío: coincide')
m.ok('Ermita del Ángel','osm-w-835566913',[W+'ojacastro-arte/']);m.ok('Ermita de Santa Bárbara (en ruinas)','osm-w-836072916',[W+'portfolio-item/ermita-de-santa-barbara/'],'en ruinas: coincide; sin fecha en la web')
m.ok('Rollo o picota','Q56190506',[B+'search?q=Ojacastro']);m.ok('Ermita de San Quílez (ruinas)','osm-n-7803645002',[])
m.alta('iglesia-la-antigua-ojacastro','Antigua iglesia de La Antigua','iglesia',42.347948,-3.007519,[15],[],'media',[B+'2025/09/ojacastro-ex-iglesia-de-la-antigua.html'],
  'Antigua iglesia de la población, del s. XV, hoy convertida en vivienda particular (calle Nuza, 20), según el blog Por La Rioja. Coordenadas: centroide de la parcela catastral 9485414VM9898N (calle Nuza, 20), 42.347948,-3.007519, la misma dirección que da el blog. Una sola fuente de datación.',
  [catc('9485414VM9898N','CL NUZA 20'),blogc(B+'2025/09/ojacastro-ex-iglesia-de-la-antigua.html','42.347894,-3.007432')])
m.duda('Iglesia de Santa Marta (Arviza)','s. XVII, restaurada en 1927 (blog); el punto cae en parcela agraria y cerca solo hay ruinas sin nombre en OSM',[B+'2025/02/arviza-ojacastro.html'])
m.desc('Iglesia de Santa María (Amunartia)','obra del s. XIX',[B+'2025/02/amunartia-ojacastro.html']);m.desc('Nevera','no es edificio del alcance',[B+'2025/09/ojacastro-nevera.html'])
m.save()
# Pazuengos
m=M('Pazuengos');m.src(B+'search?q=Pazuengos','blog Por La Rioja');m.src('https://es.wikipedia.org/wiki/Pazuengos','Wikipedia')
m.d['fuentes'].append({'url':'(sin web municipal en el Excel)','tipo':'web municipal','leida':False,'nota':'el Excel no recoge web ni redes'})
m.ok('Iglesia de San Martín','osm-n-4195511421',[B+'search?q=Pazuengos'],'s. XVI; el nombre de la ficha incluye «Siglo XVI» copiado de OSM')
m.corr('osm-n-4195511421','Iglesia de San Martín','el nombre llevaba «. Siglo XVI.» pegado (procedía de la etiqueta OSM)',['https://www.openstreetmap.org/node/4195511421'],set={'nombre':'Iglesia de San Martín'})
m.d['lugares']=[x for x in m.d['lugares'] if x['accion']!='existe']
m.duda('Iglesia de San Miguel (Ollora), en ruinas','s. XVIII (blog); sin parcela catastral ni edificio OSM en el punto',[B+'2021/03/ollora-pazuengos.html'])
m.desc('Despoblado de Villanueva de Pazuengos','yacimiento/despoblado, excluido antes como arqueológico',[])
m.save()
# Valgañón
m=M('Valgañón');W='https://www.valganon.es/'
m.src(B+'search?q=Valgañón','blog Por La Rioja')
for n,i in [('Iglesia de San Andrés Apóstol','osm-w-1324401308'),('Iglesia de Nuestra Señora de Tres Fuentes','Q109422875'),('Ermita de San Roque','osm-w-1408558816')]: m.ok(n,i,[B+'search?q=Valgañón'],'coordenadas a menos de 25 m de las del blog')
m.alta('casa-grande-valganon','La Casa Grande','casa_senorial',42.317376,-3.067525,[18],[],'media',[B+'2021/05/valganon.html'],
  'Casona del s. XVIII de mampostería y sillería en la plaza de Don Pedro Gonzalo del Río, 3 (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/1324546908 («La Casa Grande», historic=manor), 42.317376,-3.067525, en la parcela catastral 4552802VM9845S de esa misma dirección. Una sola fuente de datación.',
  [osmc('way/1324546908'),catc('4552802VM9845S','PZ DON PEDRO GONZALO DEL RIO 3')],osm=['way/1324546908'])
m.duda('Iglesia de la Asunción (Anguta), en ruinas','«pudiera ser del s. XVII» (blog); el punto cae en parcela agraria, sin edificio en OSM',[B+'2025/02/anguta-valganon.html'])
m.desc('Fuente Tres Fuentes','fuente, no es edificio del alcance',[])
m.save()
# Zorraquín
m=M('Zorraquín');W='https://www.zorraquin.es/arte/';m.src(W,'web municipal: arte')
m.src(B+'search?q=Zorraquín','blog Por La Rioja')
m.corr('Q142340910','Iglesia de San Esteban','la web municipal describe fases posteriores: presbiterio gótico de los ss. XV-XVI y espadaña ampliada en el s. XVII sobre la fábrica románica',[W],
  datacion={'siglos':[12,15,16,17],'estilos':['románico','gótico'],'conf':'alta','src':[W],'nota':'Iglesia románica (puerta de medio punto con capitel que se identifica con San Vítores) con presbiterio gótico de los ss. XV-XVI y espadaña convertida en falsa torre en el s. XVII. Conserva una celosía mozárabe de piedra calada del s. X sobre el altar mayor (web municipal).'})
m.duda('Ermita de San Sebastián, en ruinas','s. XVI (blog); el punto cae en parcela agraria, sin edificio en OSM',[B+'2025/08/zorraquin-ermita-de-san-sebastian.html'])
m.duda('Ermita de San Vítores (restos)','origen desconocido y sin coordenadas (blog)',[B+'2025/08/zorraquin-ermita-de-san-vitores.html'])
m.save()
