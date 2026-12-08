import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
NOTA='Municipio revisado en una tarea anterior; repaso ligero contra el blog Por La Rioja, OSM y Catastro.'
# Ábalos
m=M('Ábalos');m.src(B+'search?q=Ábalos','blog Por La Rioja')
m.alta('ermita-san-roque-abalos','Ermita de San Roque (Ábalos)','ermita',42.56487,-2.715534,[18],[],'media',[B+'2025/06/abalos-ermita-de-san-roque.html'],
  'Ermita de mampostería, de tres tramos con puerta adintelada y pórtico; «parece del s. XVIII», con bóvedas de lunetos y arcos de medio punto ya caídos (blog Por La Rioja). Coordenadas: centroide de la ruina OSM way/1165427749, 42.56487,-2.715534, en el paraje catastral San Roque (polígono 12, parcela 93); el blog da 42.564860,-2.715503 (a 2 m). Una sola fuente.',
  [osmc('way/1165427749'),blogc(B+'2025/06/abalos-ermita-de-san-roque.html','42.564860,-2.715503')],osm=['way/1165427749'],ruinas=True,estado='Parcialmente en ruinas',
  segun=None)
m.alta('casa-familia-hornillos-abalos','Casa de la Familia Hornillos','casa_senorial',42.572907,-2.70975,[17],[],'media',[B+'2025/06/abalos-casa-de-la-familia-hornillos.html'],
  'Casa de dos plantas de sillería del s. XVII, recrecida al rehabilitarla como hotel (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 3936001WN2133N (plaza Fermín Gurbindo, 2; uso hostelería), 42.572907,-2.70975. Una sola fuente.',[catc('3936001WN2133N','PZ FERMIN GURBINDO 2')])
m.alta('casa-de-guardia-abalos','Casa de Guardia o de las Verjas','casa_senorial',42.573532,-2.710003,[18],[],'media',[B+'2025/06/abalos-casa-de-guardia-o-de-las-verjas.html'],
  'Casa de sillería del s. XVIII de los Guardia Angulo, con escudo en esquina y un calado bajo la plaza (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 3937013WN2133N (plaza Martín Fernández de Navarrete, 3), 42.573532,-2.710003. Una sola fuente.',[catc('3937013WN2133N','PZ MARTIN FDEZ DE NAVARRETE 3')])
for n,u,w in [('Puente del Ramal (s. XVI)','2025/06/abalos-puente-del-ramal.html','punto en vial, sin puente en OSM'),('Puente de Zarabel (ss. XV-XVI)','2025/06/abalos-puente-de-zarabel.html','punto en vial, sin puente en OSM'),('Puente Longrande (s. XVIII)','2025/02/abalos.html','punto en vial, sin puente en OSM'),('Casa plaza de la Constitución, 2 (s. XVII)','2025/06/abalos-casa-plaza-de-la-constitucion-n-2.html','el punto no cae en la parcela de la dirección'),('Bodega de la Real Divisa (s. XIV)','2025/06/abalos-bodega-de-la-real-divisa.html','bodega: falta decidir si entra como edificio civil')]:
  m.duda(n,w,[B+u])
m.ok('Ermita de San Felices','osm-w-624383958',[B+'2025/06/abalos-ermita-de-san-felices-o-san-felix.html']);m.ok('Ermita San Bartolomé','osm-w-399247130',[B+'2025/06/abalos-ermita-de-san-bartolome.html'])
m.save('repasado',NOTA)
# Briones
m=M('Briones');m.src(B+'search?q=Briones','blog Por La Rioja')
m.alta('ermita-san-andres-briones','Ermita de San Andrés (Briones)','ermita',42.550023,-2.787673,[16],[],'media',[B+'2025/07/briones-ermita-de-san-andres.html'],
  'Ermita de sillería de arenisca del s. XVI, de planta rectangular en tres tramos con arcos fajones rebajados y cubierta de madera a dos aguas (blog Por La Rioja). OSM la registra como ruina (way/1575595658), junto al molino de San Andrés. Coordenadas: centroide de ese edificio OSM, 42.550023,-2.787673; el blog da 42.549867,-2.787974 (a 30 m). Una sola fuente de datación.',
  [osmc('way/1575595658'),blogc(B+'2025/07/briones-ermita-de-san-andres.html','42.549867,-2.787974')],osm=['way/1575595658'],ruinas=True,estado='Ruinas sin datos')
for n,u,w in [('Puerta de la Villa','2025/07/briones-puerta-de-la-villa.html','sin fecha y sin elemento en OSM'),('Puerta de la Media Luna (1076?, documentada en 1236)','2025/07/briones-puerta-de-la-media-luna.html','sin elemento en OSM; fecha «probable»'),('Ermita de los Santos Mártires (gótica, s. XV)','2025/07/briones-ermita-de-los-santos-martires.html','paraje catastral Mártires, pero sin edificio en OSM ni Catastro'),('Ermita de San Bartolomé (semirrupestre)','2025/07/briones-ermita-de-san-bartolome.html','sin fecha')]:
  m.duda(n,w,[B+u])
m.desc('Ermita del Calvario','s. XIX',[B+'2025/07/briones-ermita-del-calvario.html']);m.desc('Ermita de la Virgen de las Viñas','s. XXI',[B+'2025/07/briones-ermita-de-la-virgen-de-las-vinas.html'])
m.save('repasado',NOTA)
# San Asensio
m=M('San Asensio');m.src(B+'search?q=San+Asensio','blog Por La Rioja')
m.duda('Monasterio de La Estrella','el blog lo da del s. XV (obras acabadas hacia 1430); se excluyó antes como edificio neo y el Catastro fecha la construcción en 1945: revisar',[B+'2025/10/san-asensio-monasterio-de-la-estrella.html'])
m.duda('Casa calle Horno Nuevo, 11 (s. XVIII)','el punto cae en una parcela de 2004 de otra calle',[B+'2025/10/san-asensio-casa-calle-horno-nuevo-n-11.html'])
m.ok('Castillo de Davalillo','Q5757275',[B+'2025/08/san-asensio-castillo-de-davalillo.html']);m.ok('Ermita de Nuestra Señora de Davalillo','Q120483356',[B+'2025/10/san-asensio-ermita-de-davalillo.html'])
m.save('repasado',NOTA)
# San Vicente de la Sonsierra
m=M('San Vicente de la Sonsierra');m.src(B+'search?q=San+Vicente+de+la+Sonsierra','blog Por La Rioja')
m.alta('casa-juan-xxiii-1-san-vicente','Casa blasonada de la Calle Juan XXIII, 1','casa_senorial',42.562263,-2.757816,[17],[],'media',[B+'2025/11/san-vicente-de-la-sonsierra-casa.html'],
  'Casa blasonada de tres plantas en sillería, del s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9924604WN1192S (calle Juan XXIII, 1), 42.562263,-2.757816. Una sola fuente.',[catc('9924604WN1192S','CL JUAN XXIII 1')])
m.alta('casa-juan-xxiii-2-san-vicente','Casa blasonada de la Calle Juan XXIII, 2','casa_senorial',42.562186,-2.757675,[17],[],'media',[B+'2025/11/san-vicente-de-la-sonsierra-casa_2.html'],
  'Casa blasonada de tres plantas en sillería, del s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 0025916WN2102S (calle Juan XXIII, 2), 42.562186,-2.757675. Una sola fuente.',[catc('0025916WN2102S','CL JUAN XXIII 2')])
m.alta('casa-consistorial-san-vicente','Casa consistorial de San Vicente de la Sonsierra','palacio',42.562554,-2.759017,[17],[],'media',[B+'2025/11/san-vicente-de-la-sonsierra-ayuntamiento.html'],
  'Edificio de dos plantas en sillería del s. XVII que alberga el Ayuntamiento (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9825019WN1192N (plaza Mayor, 1), 42.562554,-2.759017. Una sola fuente.',[catc('9825019WN1192N','PZ MAYOR 1')])
m.alta('eremitorios-gobate','Eremitorios de Gobate (Rivas de Tereso)','ermita',42.600655,-2.740642,[9,10],[],'media',[B+'2025/06/rivas-de-tereso-san-vicente-de-la.html'],
  'Dos pequeñas cuevas excavadas en la roca, con tumbas antropomorfas también excavadas en su interior, datadas en los ss. IX-X (blog Por La Rioja). Coordenadas: nodo OSM 7875367183 «Eremitorio de Gobate I», 42.600655,-2.740642; el blog da 42.600688,-2.740686 (a 5 m). Una sola fuente de datación.',
  [osmc('node/7875367183'),blogc(B+'2025/06/rivas-de-tereso-san-vicente-de-la.html','42.600688,-2.740686')],osm=['node/7875367183'])
m.duda('Palacio de los Davalillo (plaza Mayor, 4; s. XVIII)','el punto cae en la parcela de plaza Mayor, 3',[B+'2025/06/san-vicente-de-la-sonsierra-palacio-de.html'])
m.duda('Muralla (ss. XII-XVI)','recinto lineal: sin trazado preciso en OSM',[B+'2025/11/san-vicente-de-la-sonsierra-muralla.html'])
m.duda('Iglesia de San Miguel (Rivas de Tereso)','demolida en 1940, quedan restos de una ermita del s. XIII; sin coordenadas',[B+'2021/03/rivas-de-tereso-san-vicente-de-la.html'])
m.ok('Ermita de San Juan','osm-w-503176281',[B+'2025/11/san-vicente-de-la-sonsierra-ermita-de.html'],'1385, gótica: coincide');m.ok('Ermita de Orzales','Q52856584',[B+'2025/07/rivas-de-tereso-san-vicente-de-la.html'])
m.save('repasado',NOTA)
