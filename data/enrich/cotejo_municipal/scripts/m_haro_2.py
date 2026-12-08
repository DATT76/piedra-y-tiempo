import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
# Anguciana
m=M('Anguciana');m.src(B+'search?q=Anguciana','blog Por La Rioja')
m.d['fuentes'][0]['nota']='la web municipal no tiene apartado de patrimonio legible'
m.ok('Torre fuerte de Anguciana (de los Salcedo)','Q56189859',[B+'search?q=Anguciana'],'a 34 m del punto del blog');m.ok('Iglesia de San Martín','Q131438801',[B+'search?q=Anguciana'])
m.alta('osm-w-1573228001','Ermita de la Concepción','ermita',42.572282,-2.897845,[18],['barroco'],'media',[B+'2025/07/anguciana-ermita-de-la-concepcion.html'],
  'Ermita barroca del s. XVIII, de sillería y nave de dos tramos (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/1573228001 (building=church), 42.572282,-2.897845; el blog da 42.572282,-2.898058 (a 17 m). Una sola fuente.',
  [osmc('way/1573228001'),blogc(B+'2025/07/anguciana-ermita-de-la-concepcion.html','42.572282,-2.898058')],osm=['way/1573228001'])
m.duda('Ermita de Oreca (s. XVII)','el punto del blog cae en una vivienda de 1987; no hay ermita en OSM ni parcela religiosa',[B+'2025/07/anguciana-ermita-de-oreca.html'])
m.desc('Puente','s. XIX',[B+'2025/07/anguciana-puente.html'])
m.save()
# Briñas
m=M('Briñas');W='https://www.brinas.es/arquitectura-y-patrimonio/';m.src(W,'web municipal: arquitectura y patrimonio');m.src('https://www.brinas.es/el-puente-de-brinas-y-su-azarosa-vida/','web municipal: Puente de Briñas');m.src(B+'search?q=Briñas','blog Por La Rioja')
for n,i in [('Iglesia de Nuestra Señora de la Asunción','Q107156766'),('Humilladero','Q107156738'),('Crucero','Q56190011'),('Cruz de piedra','Q107156948')]: m.ok(n,i,[W])
m.alta('casa-plaza-constitucion-1-brinas','Casa de la Plaza de la Constitución, 1','casa_senorial',42.601172,-2.831352,[18],[],'media',[B+'2025/07/brinas-casa-plaza-de-la-constitucion-n-1.html',W],
  'Casa hidalga del s. XVIII (blog Por La Rioja); la web municipal sitúa las casonas hidalgas de piedra arenisca del casco en los ss. XVII y XVIII. Coordenadas: centroide de la parcela catastral 3867901WN1136N (plaza de la Constitución, 1), 42.601172,-2.831352.',
  [catc('3867901WN1136N','PZ CONSTITUCION 1')])
m.alta('casona-calle-real-12-brinas','Casona de la Calle Real, 12','casa_senorial',42.601189,-2.831897,[17],[],'media',[B+'2025/07/brinas-casona-calle-real-n-12.html',W],
  'Casona de sillería del s. XVII (blog Por La Rioja); la web municipal sitúa las casonas del casco en los ss. XVII y XVIII. Coordenadas: centroide de la parcela catastral 3867605WN1136N (calle Real, 12), 42.601189,-2.831897; el blog da 42.601229,-2.831875 (a 5 m).',
  [catc('3867605WN1136N','CL REAL 12')])
m.alta('ermita-san-marcelo-brinas','Ermita de San Marcelo','ermita',42.60071,-2.832786,[17,18],[],'media',[B+'2025/07/brinas-ermita-de-san-marcelo.html',W],
  'Ruinas de una ermita de sillería de los ss. XVII y XVIII (blog Por La Rioja); la web municipal recoge las «ruinas de la ermita». Coordenadas: centroide de la parcela catastral 3867022WN1136N (calle San Marcelo; solar sin edificar), 42.60071,-2.832786, donde cae el punto del blog.',
  [catc('3867022WN1136N','CL SAN MARCELO 10, solar'),blogc(B+'2025/07/brinas-ermita-de-san-marcelo.html','42.600727,-2.832806')],ruinas=True,estado='Ruinas sin datos',wikidata='Q126708667')
m.duda('Casona de la Plaza de la Iglesia, 9 (s. XVII)','el punto del blog cae en un solar sin edificar (plaza de la Iglesia, 8)',[B+'2025/07/brinas-casona-plaza-de-la-iglesia-n-9.html'])
m.duda('Casa de la Calle Real, 4 (s. XVII)','el punto del blog cae en la plaza de la Constitución, 4, y la parcela de calle Real, 4 está a 110 m: ubicación contradictoria',[B+'2025/07/brinas-casa-calle-real-n-4.html'])
m.desc('Fuente románica','fuente, no es edificio del alcance',[B+'2025/07/brinas-fuente-romanica.html'])
m.save()
# Cellorigo, Cidamón
for mun,ids in [('Cellorigo',[('Ermita de Santa María del Barrio','osm-w-221370289'),('Iglesia de San Millán','osm-w-338455460')]),('Cidamón',[('Casa Palacio de los Manso de Zúñiga','Q52849279'),('Ermita del Buen Suceso','osm-w-199207751'),('Iglesia de Santo Tomás (ruinas)','osm-w-319282531')])]:
    m=M(mun);m.src(B+'search?q='+mun,'blog Por La Rioja');m.src('https://es.wikipedia.org/wiki/'+mun,'Wikipedia')
    for n,i in ids: m.ok(n,i,[B+'search?q='+mun])
    if mun=='Cidamón': m.desc('Fuente','fuente de 1796, no es edificio del alcance',[B+'2025/07/cidamon-fuente.html']);m.d['lugares'][0]['nota']='el blog llama «Iglesia de los Ángeles» al punto de esta casa palacio (a 7 m); la iglesia de Cidamón es la de Santo Tomás, en ruinas'
    if mun=='Cellorigo': m.d['fuentes'][0]['nota']='web sin apartado de patrimonio legible'; m.d['nota']='El blog no tiene entradas de Cellorigo.'
    m.save()
# Cihuri
m=M('Cihuri');W='https://aytocihuri.larioja.org/cihuri/arte/arte-en-cihuri';m.src(W,'web municipal: arte');m.src(B+'search?q=Cihuri','blog Por La Rioja')
m.ok('Priorato de Cihuri (Casa del Priorato)','osm-w-822867094',[W],'mediados del s. XVII: coincide')
m.alta('Q43115940','Puente del Priorato (puente romano de Cihuri)','puente',42.568485,-2.919573,[13],[],'media',[W,B+'2025/06/cihuri-puente-del-priorato.html'],
  'Puente de sillería arenisca junto a la Casa del Priorato, de tres ojos de distinta luz (dos de medio punto y uno apuntado), de 27,83 m. Declarado BIC en 1982. El blog Por La Rioja lo da por romano del s. II reconstruido en el s. XIII; la web municipal describe el ojo apuntado y dice que el de la orilla derecha «podría ser romano». Coordenadas: centroide del puente OSM way/406149452 («Puente del Priorato»), 42.568485,-2.919573.',
  [osmc('way/406149452'),blogc(B+'2025/06/cihuri-puente-del-priorato.html','42.568507,-2.919664')],osm=['way/406149452'],wikidata='Q43115940',
  segun=SG('Según algunas fuentes, puente romano del s. II reconstruido en el s. XIII; según otras, solo uno de sus ojos podría ser romano.','According to some sources, a 2nd-century Roman bridge rebuilt in the 13th century; according to others, only one of its arches might be Roman.','Selon certaines sources, pont romain du IIe siècle reconstruit au XIIIe ; selon d’autres, une seule de ses arches pourrait être romaine.'))
m.desc('Iglesia de San Juan Bautista','neoclásica del s. XIX',[W]);m.desc('Puente del Molino','s. XIX',[B+'2025/06/cihuri-puente-del-molino.html'])
m.desc('Ermita de la Esclavitud','reconstruida en 2019 (ya excluida)',[]);m.desc('Lavadero de lana (s. XVII)','instalación, no es edificio del alcance',[B+'2025/12/cihuri-lavadero-de-lana.html'])
m.save()
