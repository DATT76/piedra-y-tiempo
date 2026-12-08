import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
import ct
B='https://porlarioja.blogspot.com/'
def rest(m,nota='coincide con la ficha'):
    used={l.get('id') for l in m.d['lugares']}
    for x in ct.have(m.d['municipio']):
        if x['id'] not in used: m.ok(x['nombre'],x['id'],[],nota)
L=B+'2025/08/logrono-'
m=M('Logroño');m.src(B+'search?q=Logroño','blog Por La Rioja',nota='182 entradas de Logroño, Varea y El Cortijo revisadas una a una')
m.ok('Antigua Tabacalera, exconvento de la Merced (Parlamento y Biblioteca de La Rioja)','ide-337142',[B+'2025/07/logrono-parlamento-de-la-rioja.html',L+'biblioteca-de-la-rioja.html'],'convento del s. XVI sobre una iglesia anterior: coincide')
m.ok('Concatedral de Santa María de la Redonda','Q1627991',[B+'2025/06/logrono-concatedral-de-santa-maria-de.html'])
m.ok('Iglesia de San Bartolomé','Q5117082',[L+'iglesia-de-san-bartolome.html'])
m.ok('Iglesia de Santiago el Real','Q5912161',[L+'iglesia-de-santiago-el-real.html'])
m.ok('Palacio del Espartero (Museo de La Rioja)','Q57305557',[L+'museo-de-la-rioja.html'],'1752, Pedro Ruiz de la Porta: coincide')
m.ok('Palacio de los Chapiteles','Q36667627',[L+'palacio-de-los-chapiteles.html'])
m.ok('Palacio del Marqués de Monesterio','Q106612098',[B+'2026/12/logrono-palacio-monesterio.html'])
m.ok('Palacio Legarda (Colegio de Arquitectos)','osm-w-490973094',[L+'casa-palacio-de-los-marqueses.html'],'s. XVIII, quizá ya existente en el XVI: coincide')
m.ok('Iglesia de San Cosme y San Damián (Varea)','osm-w-93795654',[B+'2025/08/varea-logrono-iglesia-de-san-cosme-y.html'],'gótica, hacia 1490: coincide')
m.alta('Q43179359','Palacio de los Orive (Archivo Histórico Provincial)','palacio',42.467811,-2.442527,[18],['neoclásico'],'media',[L+'archivo-historico-provincial.html'],
 'Edificio neoclásico del último tercio del s. XVIII diseñado por Valerio de Ascorbe y Beitia para la familia Orive; hoy Archivo Histórico Provincial (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5920901WM4052S (calle Rodríguez Paterna, 24, la dirección del blog), que contiene el punto del blog. Una sola fuente.',[catc('5920901WM4052S','CL RODRIGUEZ PATERNA 24')],wikidata='Q43179359')
m.alta('ermita-cristo-humilladero-logrono','Ermita del Cristo del Humilladero (Logroño)','ermita',42.474767,-2.466065,[17],[],'media',[L+'ermita-del-cristo-del.html'],
 'Ermita edificada en el s. XVII; sus muros se restauraron en 1878 y entre 1880 y 1890 se le añadió el pórtico y se prolongó el vestíbulo (blog Por La Rioja). Coordenadas: centroide del elemento OSM way/1292414318 («Ermita del Cristo»), a 11 m del punto del blog. Una sola fuente.',[osmc('way/1292414318')],osm=['way/1292414318'])
m.alta('Q3754535','Puente de Mantible (tramo riojano)','puente',42.510005,-2.507916,[11],['románico'],'baja',[B+'2025/07/el-cortijo-logrono-puente-mantible.html'],
 'Puente de sillería del que quedan dos de sus siete arcos. Se tuvo por romano (s. II), pero tras la restauración del tramo riojano y el estudio arqueológico se piensa que pudiera ser del s. XI (blog Por La Rioja). Coordenadas: centroide de las ruinas OSM way/1040561726 («Puente Mantible (zona Riojana)»), a 30 m del punto del blog; el tramo alavés queda fuera. Una sola fuente y datación discutida.',[osmc('way/1040561726')],osm=['way/1040561726'],ruinas=True,estado='En ruinas',wikidata='Q3754535',
 segun=SG('Según algunas fuentes, es un puente romano del s. II; según otras, tras el estudio arqueológico reciente, del s. XI.','According to some sources, it is a 2nd-century Roman bridge; according to others, following recent archaeological study, it dates from the 11th century.','Selon certaines sources, c’est un pont romain du IIe siècle ; selon d’autres, après l’étude archéologique récente, il daterait du XIe siècle.'))
m.alta('casa-de-los-cabredo-logrono','Casa de los Cabredo (Logroño)','casa_senorial',42.467762,-2.445173,[16],[],'media',[L+'casa-de-los-cabredo.html'],
 'Edificio datado en el s. XVI, cuando lo adquirió Rodrigo de Cabredo, quizá anterior; fachada restaurada y balcones de comienzos del s. XX (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5720127WN4052S (calle Marqués de San Nicolás, 46, la dirección del blog), que contiene el punto del blog. Una sola fuente.',[catc('5720127WN4052S','CL MARQUES DE SAN NICOLAS 46')])
m.alta('casa-de-la-virgen-logrono','Casa de la Virgen (Logroño)','casa_senorial',42.467731,-2.445857,[16],[],'media',[L+'casa-de-la-virgen.html'],
 'Edificio de mediados del s. XVI de la familia de mercaderes Yanguas (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5620929WN4052S (calle Mercaderes, 9, la dirección del blog), a unos 33 m del punto del blog. Una sola fuente.',[catc('5620929WN4052S','CL MERCADERES 9')])
m.alta('casa-palacio-salazar-logrono','Casa palacio de los Salazar (Logroño)','palacio',42.468076,-2.443439,[16,18],[],'media',[L+'casa-palacio-de-los-salazar.html'],
 'Edificio levantado en el s. XVIII sobre los restos de otro del XVI; sede del Colegio de Aparejadores (COAATR) desde 2008 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5820108WN4052S (calle Herrerías, 39, la dirección del blog; uso oficinas, 2008). Las coordenadas del blog están mal escritas. Una sola fuente.',[catc('5820108WN4052S','CL HERRERIAS 39')])
m.alta('casa-palacio-juan-de-vergara-logrono','Casa palacio de Juan de Vergara (Logroño)','casa_senorial',42.467886,-2.446228,[15,16],[],'media',[L+'casa-palacio-de-juan-de-vergara.html'],
 'Ruinas consideradas las del edificio civil más antiguo de la ciudad, de hacia el año 1500, de la familia de Juan de Vergara (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5721816WN4052S (calle Ruavieja, 7, la dirección del blog; suelo sin edificar), a unos 15 m del punto del blog. Una sola fuente.',[catc('5721816WN4052S','CL RUAVIEJA 7')],ruinas=True,estado='En ruinas')
m.alta('casa-de-la-imagen-logrono','Casa de la Imagen (Logroño)','casa_senorial',42.467037,-2.443968,[17,18],[],'baja',[L+'casa-de-la-imagen.html'],
 'Edificio de hacia 1700, rehabilitado como sede de la Casa de la Imagen en 2006 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5820714WN4051N (calle San Bartolomé, 3; uso cultural), que contiene el punto del blog (plaza de San Bartolomé, 3). Una sola fuente y datación aproximada.',[catc('5820714WN4051N','CL SAN BARTOLOME 3')])
m.alta('casa-de-los-periodistas-logrono','Casa de los Periodistas (Logroño)','casa_senorial',42.467123,-2.443977,[17],[],'baja',[L+'casa-de-los-periodistas.html'],
 'Edificio de origen medieval con reformas en los ss. XVII, XIX y comienzos del XX; sede de la Asociación de la Prensa de La Rioja desde 1999 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5820713WN4052S (calle San Bartolomé, 5, que corresponde a la plaza de San Bartolomé, 5 del blog), a unos 18 m del punto del blog. Una sola fuente; el siglo de origen no consta.',[catc('5820713WN4052S','CL SAN BARTOLOME 5')])
m.duda('Casa de los Anguiano (hacia 1500)','Catastro no tiene el n.º 24 de la calle Herrerías; el punto cae en la parcela del n.º 17',[L+'casa-de-los-anguiano.html'])
m.duda('Casa palacio del marqués de Covarrubias (1780-1795)','el punto del blog cae en otra parcela y el n.º 109 de Marqués de San Nicolás es una parcela cultural grande que también recoge otros edificios',[L+'casa-palacio-del-marques-de.html'])
m.duda('Albergue municipal de peregrinos (s. XVIII)','la parcela de la calle Ruavieja, 3 queda a unos 150 m del punto del blog',[L+'albergue-municipal-de-peregrinos.html'])
m.duda('Soportales de la calle Rodríguez Paterna (restos de principios del s. XVI)','restos de varias edificaciones (n.º 6-12); no es un edificio concreto',[L+'soportales-de-la-calle.html'])
m.duda('Prisión Correccional (restos de un edificio hospitalario del s. XVI)','el punto cae en la parcela del Hospital Provincial (avenida de Viana, 1) y no se distinguen los restos',[B+'2025/07/logrono-prision-correccional.html'])
m.duda('Espacio Lagares (lagares de los ss. XVI-XVIII)','lagares hallados en un derribo y hoy museo; es del mismo tipo que las bodegas antiguas, que siguen fuera por la consulta pendiente',[B+'2025/07/logrono-espacio-lagares.html'])
m.desc('Iglesia de Madre de Dios','el convento de 1527-1531 ardió en 1936 y la iglesia se reedificó desde 1969 (ya excluida)',[L+'iglesia-de-madre-de-dios.html'])
m.desc('Huerta de las Bolas','finca de los ss. XVII-XVIII cuya puerta se trasladó en 2008; no es un edificio de la tipología',[L+'huerta-de-las-bolas.html'])
m.desc('Escudos, dintel conopial y hornacinas','elementos sueltos (escudo de Antonio del Águila del s. XVI, escudo imperial de Carlos I, dintel del s. XV) u obras de 1877 y 1969',[L+'escudo-colegios-profesionales.html',L+'escudo-imperial.html',L+'dintel-conopial.html',L+'hornacina-de-san-agustin.html',B+'2025/06/logrono-hornacina-del-cristo.html'])
m.desc('Yacimiento de Valbuena y yacimiento romano de Varea','arqueología',[B+'2025/06/logrono-yacimiento-de-valbuena.html'])
m.desc('Ermita de Santa María la Blanca (Varea)','«pudiera ser de 1859»',[])
m.desc('Edificios de los ss. XIX-XXI','Hospital Provincial (1866), Banco de España (1957), Palacio de Correos (1927), Escuela de Diseño (1915), puentes de Piedra y de Hierro, iglesias modernas, Ayuntamiento, Riojaforum y otros',[B+'2025/08/logrono-antiguo-palacio-de-correos.html'])
m.desc('Esculturas, bustos, monumentos y murales','obras contemporáneas',[])
rest(m);m.save()
