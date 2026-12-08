import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
def nowe(m): m.d['fuentes'].append({'url':'(sin web municipal en el Excel)','tipo':'web municipal','leida':False})
# Huércanos
m=M('Huércanos');P='https://www.huercanos.org/turismo/patrimonio';C='https://www.huercanos.org/municipio/cultura'
m.src(P,'web municipal: patrimonio');m.src(C,'web municipal: cultura');m.src(B+'search?q=Huércanos','blog Por La Rioja')
m.corr('Q106610654','Iglesia de San Pedro','la web municipal añade las capillas del s. XVII y la portada barroca de principios del XVIII',[P,C,B+'2025/07/huercanos-iglesia-de-san-pedro.html'],
  datacion={'siglos':[16,17,18],'estilos':[],'conf':'alta','src':[P,C],'nota':'Obras iniciadas en junio de 1554 por Pedro de Rasines y Rodrigo de Ezquerra, retrasadas por la peste; capillas cubiertas en el s. XVII y portada barroca de principios del XVIII; muy reformada en el XX (web municipal).'})
m.ok('Rollo de Huércanos','Q56190301',[P],'privilegio de 1443, rehecho en los años 90: coincide');m.ok('Hospital de San Antón','osm-n-2308363014',[],'sin datos nuevos')
m.alta('ermita-san-pantaleon-huercanos','Ermita de San Pantaleón','ermita',42.42758,-2.69744,[17],[],'alta',[C,B+'2025/07/huercanos-ermita-de-san-pantaleon.html'],
  'Ermita del patrono de la villa, erigida tras la creación de la cofradía de San Pantaleón en 1657 (web municipal), de mampostería con sillería en las esquinas (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 5074207WM2957C (avenida San Pantaleón, 37 A), 42.42758,-2.69744, donde cae el punto del blog.',
  [catc('5074207WM2957C','AV SAN PANTALEON 37(A), uso religioso')])
m.duda('Casa de los García Baquero (primera mitad del s. XVI)','fecha confirmada por la web municipal y el blog (doctor Diego Marín); el blog no da coordenadas y la ficha excluida de Wikidata (Q106610692, calle García Baquero, 2) no tiene parcela en Catastro',[P,B+'2025/07/huercanos-casa-de-los-garcia-baquero.html'])
m.duda('Ayuntamiento (calle García Baquero, 15)','la web lo da de la segunda mitad del s. XVII y el blog del XVI; el n.º 15 no aparece en Catastro y el punto cae en otra parcela',[P,B+'2025/07/huercanos-ayuntamiento.html'])
m.save()
# Manjarrés
m=M('Manjarrés');nowe(m);m.src(B+'search?q=Manjarrés','blog Por La Rioja')
m.alta('iglesia-asuncion-manjarres','Iglesia de la Asunción (Manjarrés)','iglesia',42.39217,-2.67546,[16],[],'media',[B+'2021/02/manjarres.html'],
  'Iglesia de sillería de la primera mitad del s. XVI, con retablo mayor romanista de 1575 atribuido a Pedro de Arbulo (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 6836815WM2963N (calle de la Iglesia, 4), 42.39217,-2.67546. Una sola fuente.',
  [catc('6836815WM2963N','CL DE LA IGLESIA 4, uso religioso')])
m.duda('Palacio de los Ramírez de Arellano (calle de la Iglesia, 12; s. XVIII)','el punto del blog cae en la iglesia; la parcela del n.º 12 es una nave de 108 m²',[B+'2025/09/manjarres-palacio-de-los-ramirez-de.html'])
m.desc('Ermita de San Mamés','edificio del s. XIX',[B+'2025/06/manjarres.html']);m.desc('Ermita de la Virgen de la Almedaña','2008',[B+'2025/09/manjarres-ermita-de-la-virgen-de-la.html'])
m.save()
# Santa Coloma
m=M('Santa Coloma');m.d['fuentes'].append({'url':'https://aytosantacoloma.larioja.org/','tipo':'web municipal','leida':False,'nota':'sin páginas de patrimonio legibles en el rastreo'});m.src(B+'search?q=Santa+Coloma','blog Por La Rioja')
m.corr('Q41262642','Iglesia de Santa María de la Asunción','el blog añade la torre de principios del s. XVII; nombre con mayúscula inicial',[B+'2021/04/santa-coloma.html'],
  set={'nombre':'Iglesia de Santa María de la Asunción'},
  datacion={'siglos':[6,7,10,16,17],'estilos':['visigodo'],'conf':'alta','src':[B+'2021/04/santa-coloma.html'],'nota':'Martyrium anejo de finales del s. VI o primera mitad del VII (Pyrenae 55(2), 2024); iglesia acabada en 1546 por el cantero Juan Martínez de Mutio y torre de principios del XVII (blog Por La Rioja). BIC desde 1982.'})
m.desc('Monumento a la Convención de Santa Coloma','escultura de 2008',[B+'2025/06/santa-coloma-monumento-la-convencion-de.html'])
m.save()
# Torrecilla sobre Alesanco
m=M('Torrecilla sobre Alesanco');W='https://aytotorrecillasobrealesanco.larioja.org/torrecilla-sobre-alesanco/monumentos';m.src(W,'web municipal: monumentos');m.src(B+'2021/05/torrecilla-sobre-alesanco.html','blog Por La Rioja')
m.ok('Iglesia de Nuestra Señora de la Asunción','Q106595900',[W,B+'2021/05/torrecilla-sobre-alesanco.html'],'ss. XVI-XVII: coincide (ahora con fuente municipal)')
m.save()
# Tricio
m=M('Tricio');nowe(m);m.src(B+'search?q=Tricio','blog Por La Rioja')
m.ok('Basílica de Santa María de Arcos','Q16489562',[B+'2022/04/tricio-ermita-de-santa-maria-de-los.html'])
m.corr('osm-n-13410845565','Iglesia de San Miguel (Tricio)','el nombre de OSM («Iglesia de Tricio») no da la advocación',[B+'2025/10/tricio-iglesia-de-san-miguel.html'],set={'nombre':'Iglesia de San Miguel (Tricio)'})
m.save()
# Uruñuela
m=M('Uruñuela');U='https://aytourunuela.larioja.org/urunuela/patrimonio/'
m.src(U+'iglesia-de-san-servando-y-san-german','web municipal: iglesia');m.src(U+'ermita-de-nuestra-senora-del-patrocinio','web municipal: ermita');m.src(U+'rollo-jurisdiccional','web municipal: rollo');m.src(B+'search?q=Uruñuela','blog Por La Rioja (incluye Somalo)')
m.corr('osm-w-285569749','Iglesia de San Servando y San Germán','la web municipal la da de los ss. XVI y XVII, renacentista y clasicista, con torre hacia 1650 reconstruida en 1714',[U+'iglesia-de-san-servando-y-san-german',B+'2025/10/urunuela-iglesia-de-san-servando-y-san.html'],
  datacion={'siglos':[16,17,18],'estilos':['renacentista','clasicista'],'conf':'alta','src':[U+'iglesia-de-san-servando-y-san-german',B+'2025/10/urunuela-iglesia-de-san-servando-y-san.html'],'nota':'Edificada sobre la primitiva iglesia de San Sebastián entre los ss. XVI y XVII, renacentista y clasicista; coro hacia 1620; torre hacia 1650, reconstruida en 1714, con remate de 1937; retablo churrigueresco de Francisco de la Cueva, de 1718 (web municipal y blog Por La Rioja).'})
m.ok('Rollo de Uruñuela','Q56190682',[U+'rollo-jurisdiccional'],'segunda mitad del s. XVI: coincide')
m.alta('ermita-patrocinio-urunuela','Ermita de Nuestra Señora del Patrocinio','ermita',42.43855,-2.71007,[18],[],'alta',[U+'ermita-de-nuestra-senora-del-patrocinio',B+'2025/10/urunuela-ermita-del-patrocinio.html'],
  'Ermita a las afueras, junto a la carretera de Nájera, de principios del s. XVIII (web municipal), de cruz latina y una nave, de mampostería y sillería; retablo mayor de 1760 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 3986205WM2938F (paseo de la Ermita, 1 A), 42.43855,-2.71007; templo OSM way/285569747 a 15 m.',
  [catc('3986205WM2938F','PS DE LA ERMITA 1(A), uso religioso'),osmc('way/285569747')],osm=['way/285569747'])
m.duda('Palacio de Somalo','«origen en la Edad Media», sin fecha precisa; punto en parcela agraria',[B+'2021/04/somalo-urunuela.html'])
m.save()
# Villar de Torre
m=M('Villar de Torre');nowe(m);m.src(B+'2021/05/villar-de-torre.html','blog Por La Rioja')
m.alta('iglesia-asuncion-villar-de-torre','Iglesia de Nuestra Señora de la Asunción (Villar de Torre)','iglesia',42.37062,-2.8665,[16],[],'media',[B+'2021/05/villar-de-torre.html'],
  'Iglesia del s. XVI de mampostería con esquinazos de sillería; retablo mayor de la época de la construcción (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 1212001WM1911S (plaza del Ayuntamiento, 18), 42.37062,-2.8665. Una sola fuente.',
  [catc('1212001WM1911S','PZ AYUNTAMIENTO 18, uso religioso')])
m.corr('Q126831112','casa consistorial de Villar de Torre','estaba clasificada como «torre» solo por el nombre del pueblo; es una casa consistorial (se pone tipo palacio, como las demás). Sigue sin fecha',['https://www.wikidata.org/wiki/Q126831112'],set={'tipo':'palacio'})
m.save()
# Villarejo
m=M('Villarejo');m.d['fuentes'].append({'url':'https://aytovillarejo.larioja.org/','tipo':'web municipal','leida':True,'nota':'sin información de patrimonio'});m.src(B+'search?q=Villarejo','blog Por La Rioja')
m.duda('Iglesia de la Concepción (ss. XVII-XIX)','el punto del blog cae en un solar sin edificar y no hay templo en OSM',[B+'2021/05/villarejo.html'])
m.duda('Ermita de Santa Ana (s. XVIII)','punto en parcela agraria, sin edificio en OSM ni en Catastro',[B+'2025/09/villarejo-ermita-de-santa-ana.html'])
m.save()
