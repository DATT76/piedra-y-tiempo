import sys;sys.path.insert(0,__import__('os').path.dirname(__file__)+'/../tools');from w import *
m=M('Casalarreina')
T='https://turismocasalarreina.es/recursos/'
m.src('https://www.casalarreina.es/lugares-de-interes/','web municipal: lugares de interés')
m.src('https://turismocasalarreina.es/patrimonio/','web de turismo del Ayuntamiento')
m.src('https://es.wikipedia.org/wiki/Casalarreina','Wikipedia (segunda fuente)')
m.src('https://porlarioja.blogspot.com/search?q=Casalarreina','blog Por La Rioja (coordenadas)')
m.ok('Monasterio de Nuestra Señora de la Piedad','Q6898354',[T+'monasterio-de-nuestra-senora-de-la-piedad/'],'1514-1522, gótico (estilo Reyes Católicos) con portada plateresca: coincide')
m.ok('Iglesia de San Martín','osm-w-1515663770',[T+'iglesia-de-san-martin/','https://porlarioja.blogspot.com/2025/08/casalarreina-iglesia-de-san-martin.html'],'iniciada en 1533: coincide')

m.corr('osm-w-1524552983','Ermita de San Román de Ajuarte','faltaba el estilo: ábside románico de finales del s. XII (nave añadida después)',
  ['https://es.wikipedia.org/wiki/Casalarreina',T+'ermita-de-san-roman-de-ajuarte/','https://porlarioja.blogspot.com/2025/08/casalarreina-ermita-de-san-roman-de.html'],
  datacion={'siglos':[12],'estilos':['románico'],'conf':'alta','src':['https://es.wikipedia.org/wiki/Casalarreina',T+'ermita-de-san-roman-de-ajuarte/','https://porlarioja.blogspot.com/2025/08/casalarreina-ermita-de-san-roman-de.html'],
  'nota':'Antigua iglesia del despoblado de Ajuarte, a unos 700 m al sur del pueblo. Ábside cuadrado románico de finales del s. XII; la nave de mampostería es posterior (el blog Por La Rioja cita un añadido de 1507). El Ayuntamiento la compró en 2023.'})
m.alta('palacio-condestables-casalarreina','Palacio de los Condestables de Castilla','palacio',42.549068,-2.912913,[16],['renacentista'],'alta',
  [T+'palacio-de-los-condestables-de-castilla/','https://www.casalarreina.es/lugar-de-interes/palacio-de-los-condestables-de-castilla/','https://porlarioja.blogspot.com/2025/08/casalarreina-palacio-de-los-condestables.html'],
  'Casa-palacio de los Fernández de Velasco, condestables de Castilla, en la avenida de la Paz. Empezada como casa fuerte por Bernardino Fernández de Velasco; las obras se pararon en 1502 y se reanudaron en 1504 como casa-palacio. La web municipal la data en el s. XVI y la de turismo la califica de renacentista. Propiedad privada, en abandono; en 2008 se derrumbó la parte izquierda. Coordenadas: edificio OSM way/1424852427 (building=ruins), 42.549068,-2.912913, en la parcela catastral 7210007WN0171S (avenida de la Paz, 21). El blog Por La Rioja da 42.549014,-2.912743 (a unos 15 m).',
  [osmc('way/1424852427'),catc('7210007WN0171S','AV DE LA PAZ 21'),blogc('https://porlarioja.blogspot.com/2025/08/casalarreina-palacio-de-los-condestables.html','42.549014,-2.912743')],
  osm=['way/1424852427'],ruinas=True,estado='Parcialmente en ruinas')
m.alta('palacio-pobes-casalarreina','Palacio del Marqués de Pobes-Vargas','palacio',42.547548,-2.912736,[18],['barroco'],'alta',
  [T+'palacio-del-marques-de-pobes-vargas/','https://www.casalarreina.es/lugar-de-interes/palacio-de-pobes-siglo-xviii/','https://porlarioja.blogspot.com/2025/08/casalarreina-palacio-de-los-pobes.html'],
  'Palacio barroco de tres plantas en la plaza de la Florida, levantado en la primera mitad del s. XVIII para Francisco Xavier Gómez de Gayangos y María Luisa Ruiz Morquecho, cuyos escudos lleva. Se le conoce también como Palacio de Pobes. Jovellanos se alojó en él en 1795. Coordenadas: edificio OSM way/674331920 («Palacio de Pobes»), 42.547548,-2.912736, en la parcela catastral 7207401WN0170N (plaza de la Florida, 11). El blog Por La Rioja da 42.547615,-2.912624 (a unos 12 m).',
  [osmc('way/674331920'),catc('7207401WN0170N','PZ DE LA FLORIDA 11'),blogc('https://porlarioja.blogspot.com/2025/08/casalarreina-palacio-de-los-pobes.html','42.547615,-2.912624')],
  osm=['way/674331920'])
m.alta('casa-marques-del-puerto-casalarreina','Casa Palacio Marqués del Puerto','casa_senorial',42.548667,-2.911888,[17,18],[],'media',
  [T+'casa-palacio-marques-del-puerto/'],
  'Casa solariega de sillería, de planta cuadrada de 17 × 17 m, con vanos adintelados, alero de canes tallados y escudo en la fachada del jardín. La web de turismo la sitúa en el s. XVII y dice que pertenece a los ss. XVII y XVIII. Sigue en manos de la familia del marqués del Puerto. Coordenadas: edificio OSM way/1507499257 («Casa Palacio Marqués del Puerto»), 42.548667,-2.911888, en la parcela catastral 7309101WN0170N (calle San Vitores, 1). Solo hay una fuente de datación.',
  [osmc('way/1507499257'),catc('7309101WN0170N','CL SAN VITORES 1')],osm=['way/1507499257'])
m.desc('Puente sobre el río Oja','obra de 1827-1831 (Antonio Bolaño): s. XIX, fuera del alcance',['https://www.casalarreina.es/lugar-de-interes/puente-sobre-el-rio-oja/'])
m.desc('Fuente de Pobes','fuente y merendero, no es edificio del alcance',['https://www.casalarreina.es/lugar-de-interes/fuente-pobes/'])
m.desc('Plaza de la Florida y Portales','espacio urbano, no es una pieza; el palacio de Pobes va aparte',['https://www.casalarreina.es/lugar-de-interes/plaza-de-la-florida/'])
m.desc('Casa consistorial de Casalarreina','sin datación en las fuentes municipales (Wikidata Q126830879)',[])
m.save()
