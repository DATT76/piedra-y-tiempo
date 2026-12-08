import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/2025/11/santo-domingo-de-la-calzada-';WP='https://es.wikipedia.org/wiki/Santo_Domingo_de_la_Calzada'
m=M('Santo Domingo de la Calzada');m.src(WP,'Wikipedia: patrimonio');m.src('https://www.santodomingodelacalzada.org/cultura/espacios-para-la-cultura/','web municipal: espacios culturales');m.src('https://porlarioja.blogspot.com/search?q=Santo+Domingo+de+la+Calzada','blog Por La Rioja')
m.src('https://www.openstreetmap.org/node/4090452512','OSM: placas del recorrido monumental con su siglo (nodos 4090452510-4090452517, 4097105026)')
for n,i in [('Catedral de Santo Domingo de la Calzada','Q2942804'),('Torre exenta','Q126976021'),('Hospital de Peregrinos','Q106587787'),('Convento de San Francisco','Q43116068'),('Abadía de Nuestra Señora de la Anunciación','Q106587235'),('Palacio del Secretario de Carlos V','Q106586947'),('Casa de los Trastámara','ide-337075'),('Ermita de las Abejas','osm-w-224659439'),('Rollo o picota','Q56190546'),('Muralla','Q56190543'),('Torreón de Sor María de Leiva','Q131153062'),('Palacio del Corregidor','osm-n-5498740996')]:
  m.ok(n,i,[WP])
m.corr('Q106576692','Ermita de Nuestra Señora de la Plaza','el blog la da comenzada en 1487 y terminada en 1710',[B+'ermita-de_1.html',WP],
  datacion={'siglos':[15,16,17,18],'estilos':['gótico'],'conf':'alta','src':[B+'ermita-de_1.html',WP],'nota':'Comenzada en 1487 y no terminada hasta 1710 (blog Por La Rioja); edificio gótico con fachada barroca.'})
m.corr('Q106576711','Puente de Santo Domingo de la Calzada','el puente actual, de 148 m y dieciséis arcos, es del s. XIX sobre los restos del primitivo',[B+'puente.html'],
  set={'segun':SG('Según algunas fuentes, fundado por Santo Domingo en el s. XI; según otras, el puente actual es del s. XIX, levantado sobre los restos del primitivo.','According to some sources, founded by Saint Dominic in the 11th century; according to others, the present bridge dates from the 19th century, built on the remains of the original one.','Selon certaines sources, fondé par saint Dominique au XIe siècle ; selon d’autres, le pont actuel date du XIXe siècle, bâti sur les restes du premier.')})
def casa(id,nombre,lat,lon,sig,est,conf,src,nota,coord,osm=(),tipo='casa_senorial',**k): m.alta(id,nombre,tipo,lat,lon,sig,est,conf,src,nota,coord,osm=osm,**k)
casa('casa-martinez-de-pison-santo-domingo','Casa del alcalde Martínez de Pisón',42.440901,-2.955998,[17],[],'alta',[WP,B+'casa-del.html'],
  'Mandada edificar por el alcalde Juan Martínez de Pisón hacia 1633, con su escudo en la fachada (Wikipedia; el blog Por La Rioja la fecha en 1633). Coordenadas: centroide de la parcela catastral 3790015WM0939S (calle Mayor, 89), 42.440901,-2.955998; la placa del recorrido monumental (OSM node/4090452512, «s. XVII») está a 15 m.',
  [catc('3790015WM0939S','CL MAYOR 89'),osmc('node/4090452512')])
casa('casa-de-los-ocio-santo-domingo','Casa de los Ocio',42.440709,-2.955482,[17],['barroco'],'alta',[WP,B+'casa-de-los.html'],
  'Edificio barroco construido hacia 1652 por Juan José Esteban de Ocio y Mendoza, con el escudo de los Ocio en la primera planta (Wikipedia; el texto del blog Por La Rioja mezcla el de otra entrada pero da la misma fecha). Coordenadas: centroide de la parcela catastral 3889002WM0938N (calle Mayor, 83), 42.440709,-2.955482; la placa del recorrido monumental (OSM node/4090452513, «s. XVII») está sobre la fachada.',
  [catc('3889002WM0938N','CL MAYOR 83'),osmc('node/4090452513')])
casa('casa-de-los-salcedo-santo-domingo','Casa de los Salcedo',42.44079,-2.95175,[18],['barroco'],'alta',[B+'casa-de-los_36.html','https://www.openstreetmap.org/node/4090452516'],
  'Casa barroca de mediados del s. XVIII (blog Por La Rioja; placa del recorrido monumental, «s. XVIII»). Coordenadas: centroide de la parcela catastral 4089118WM0948N (calle Mayor, 28), 42.44079,-2.95175; placa OSM node/4090452516 a 5 m.',
  [catc('4089118WM0948N','CL MAYOR 28'),osmc('node/4090452516')])
casa('casa-cofradia-del-santo','Casa de la Cofradía del Santo',42.44106,-2.95256,[16],[],'alta',[WP,B+'casa-de-la.html'],
  'Mandada edificar hacia 1556 por el corregidor Diego de Ocio y Vallejo y su esposa, cuyos escudos lleva en la fachada; desde 1968 es albergue de peregrinos y sede de la cofradía, y en ella se crían el gallo y la gallina de la catedral (Wikipedia y blog Por La Rioja). Coordenadas: centroide de la parcela catastral 4089125WM0948N (calle Mayor, 42), 42.44106,-2.95256.',
  [catc('4089125WM0948N','CL MAYOR 42')])
casa('casa-antiguas-carnicerias-santo-domingo','Casa de las Antiguas Carnicerías',42.440901,-2.954446,[18],[],'media',[B+'casa-de-la_2.html',WP],
  'Edificio de dos plantas de 1759, de sillería abajo y mampostería revocada arriba (blog Por La Rioja); las inscripciones de la puerta recuerdan la canalización del río Molinar en tiempos de Felipe II (Wikipedia). Coordenadas: centroide de la parcela catastral 3889012WM0938N (calle Mayor, 63), 42.440901,-2.954446.',
  [catc('3889012WM0938N','CL MAYOR 63')])
casa('carcel-real-santo-domingo','Cárcel Real',42.441542,-2.952498,[18],[],'media',[B+'carcel-real.html'],
  'Edificio de dos plantas de sillería del s. XVIII en la plaza de España (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 4089104WM0948N (plaza de España, 5; año de construcción 1700), 42.441542,-2.952498, donde cae el punto del blog. Una sola fuente.',
  [catc('4089104WM0948N','PZ ESPAÑA 5')],tipo='palacio')
casa('casa-consistorial-santo-domingo','Casa consistorial de Santo Domingo de la Calzada',42.441777,-2.952351,[18],['barroco'],'alta',[WP,B+'ayuntamiento.html'],
  'Edificio barroco de planta rectangular y dos alturas que cierra la plaza de España por el norte, levantado sobre la muralla del s. XIV; su eje central es la única puerta de la ciudad conservada (Wikipedia); de sillería, del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 4089103WM0948N (plaza de España, 4), 42.441777,-2.952351.',
  [catc('4089103WM0948N','PZ ESPAÑA 4')],tipo='palacio')
m.duda('Alhóndiga (s. XVI)','el blog le da la misma dirección que el Ayuntamiento (plaza de España, 4) y la placa OSM «Alhóndiga. Corregimiento de Rioja (s. XVI)» está en la parcela de la Cárcel Real',[B+'alhondiga.html','https://www.openstreetmap.org/node/4090452517'])
m.duda('Casa de Lorenzo de Tejada','la ficha «Casa de la calle Mayor, 56» (Q106576406) se identificó con ella, pero el blog la sitúa en el n.º 45, al otro lado de la calle; la placa OSM queda entre ambas',[B+'casa-de.html','https://www.openstreetmap.org/node/4097105026'])
m.duda('Centro de Interpretación del Camino de Santiago (calle Mayor, 33; s. XVI)','la parcela es un edificio de 2009 levantado sobre otro gótico: falta saber qué se conserva',[B+'centro-de.html','https://www.santodomingodelacalzada.org/cultura/espacios-para-la-cultura/'])
m.duda('Casa del marqués de la Ensenada (mediados del s. XVIII)','citada en Wikipedia, sin dirección',[WP])
m.desc('Ermita del Puente','1917',[B+'ermita-del.html']);m.desc('Ermita de la Mesa del Santo','1890',[B+'ermita-de.html'])
m.save()
