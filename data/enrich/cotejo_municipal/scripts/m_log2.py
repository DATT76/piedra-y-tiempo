import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
import ct
B='https://porlarioja.blogspot.com/'
def D(s,conf,src,nota,est=()): return {'siglos':s,'estilos':list(est),'conf':conf,'src':src,'nota':nota}
NOWEB='la web no responde desde esta máquina (error TLS); leída con el buscador y el lector web'
SIN='el punto del blog cae en una parcela rústica sin edificio en OSM; no se puede verificar la ubicación'
NOV='sin edificio en OSM ni parcela catastral que confirme el punto del blog'
def rest(m,nota='coincide con la ficha'):
    used={l.get('id') for l in m.d['lugares']}
    for x in ct.have(m.d['municipio']):
        if x['id'] not in used: m.ok(x['nombre'],x['id'],[],nota)
def q(m,s): m.src(B+'search?q='+s.replace(' ','+'),'blog Por La Rioja');return m
# Lagunilla del Jubera
m=q(M('Lagunilla del Jubera'),'Lagunilla del Jubera')
m.alta('osm-w-459865314','Iglesia de San Andrés (Lagunilla del Jubera)','iglesia',42.333773,-2.321963,[16],[],'baja',[B+'2025/08/lagunilla-del-jubera-iglesia-de-san.html'],
 'Iglesia de sillería y mampostería con crucería estrellada y portada de medio punto de estilo Reyes Católicos; el blog no da siglo expreso, la datación en el s. XVI se deduce de ese estilo (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/459865314 (building=church), a 14 m del punto del blog. Una sola fuente y datación indirecta.',[osmc('way/459865314')],osm=['way/459865314'])
m.alta('priorato-san-prudencio-lagunilla','Antiguo priorato de San Prudencio (Lagunilla del Jubera)','monasterio',42.334308,-2.321297,[17],[],'media',[B+'2025/08/lagunilla-del-jubera-antiguo-priorato.html'],
 'Edificio de mampostería con esquinas de sillar del s. XVII (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/97901290, que contiene el punto del blog (Catastro: calle Cárcel, 3). Una sola fuente.',[osmc('way/97901290')],osm=['way/97901290'])
m.alta('osm-w-97900792','Iglesia de la Santa Cruz (Ventas Blancas)','iglesia',42.349478,-2.300358,[16,17,18],[],'media',[B+'2025/07/ventas-blancas-lagunilla-del-jubera.html'],
 'Templo del s. XVIII de una nave de tres tramos con estribos interiores del XVI; el cuerpo bajo de la torre es obra de Diego del Prado en 1642 (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/97900792 (building=church), a 12 m del punto del blog, que cae en la parcela catastral de uso religioso 7790801WM5879S (plaza de la Iglesia, 6). Una sola fuente.',[osmc('way/97900792'),catc('7790801WM5879S','PZ IGLESIA-AG VENT 6')],osm=['way/97900792'])
m.alta('osm-w-97901103','Iglesia de la Asunción (Zenzano)','iglesia',42.312472,-2.368915,[13,16],[],'media',[B+'2025/08/zenzano-lagunilla-del-jubera-iglesia-de.html'],
 'Iglesia en estado ruinoso del s. XIII, con entrada y sacristía del XVI y arco triunfal del XIX (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/97901103 (building=church), a 21 m del punto del blog. Una sola fuente.',[osmc('way/97901103')],osm=['way/97901103'],ruinas=True,estado='En ruinas')
m.corr('osm-w-1017823949','Ermita de San Cristóbal (Lagunilla del Jubera)','el blog la da hacia 1662 y «en ruina total»; nombre sin el añadido «(Restos)» y marcada como ruina',[B+'2025/07/lagunilla-del-jubera-ermita-de-san.html'],set={'nombre':'Ermita de San Cristóbal','ruinas':True})
m.corr('osm-w-519662213','Ermita de San Cristóbal (Zenzano)','el blog la da del s. XVI, reformada en el XVII y el XIX, y en estado ruinoso',[B+'2025/08/zenzano-lagunilla-del-jubera-ermita-de.html'],set={'ruinas':True})
m.duda('Ermita del Santo Cristo (quizá del s. XVII)',SIN,[B+'2025/08/lagunilla-del-jubera-ermita-del-santo.html'])
m.duda('Ermita de San Gregorio (Ventas Blancas, 1756-1757)',SIN,[B+'2025/08/ventas-blancas-lagunilla-del-jubera_25.html'])
m.duda('Iglesia de Nuestra Señora de la Esclavitud (Villanueva de San Prudencio, ruinas, ss. XVI-XVII)',SIN,[B+'2025/08/villanueva-de-san-prudencio-lagunilla_15.html'])
m.duda('Ermita de la Virgen de los Dolores (Villanueva de San Prudencio, s. XVIII)',SIN,[B+'2025/08/villanueva-de-san-prudencio-lagunilla.html'])
m.desc('Dolina La Covaza','elemento natural',[B+'2025/07/zenzano-lagunilla-del-jubera-dolina-la.html'])
rest(m);m.save()
# Lardero
m=q(M('Lardero'),'Lardero');m.src('https://www.aytolardero.org/','web municipal',leida=False,nota=NOWEB)
m.alta('casa-gallarza-19-lardero','Casa de la calle González Gallarza, 19 (Lardero)','casa_senorial',42.42718,-2.46309,[16],[],'baja',[B+'2025/09/lardero-casa-de-la-calle-gallarza-n-19.html'],
 'Casa con entrada en arco de medio punto del s. XVI (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 4275611WM4947N (calle González Gallarza, 19, la dirección del blog), que contiene el punto del blog. Una sola fuente y texto breve.',[catc('4275611WM4947N','CL GONZALEZ GALLARZA 19')])
m.alta('casa-gallarza-13-lardero','Casa de la calle González Gallarza, 13 (Lardero)','casa_senorial',42.42711,-2.46346,[18],[],'baja',[B+'2025/09/lardero-casa-de-la-calle-gallarza-n-13.html'],
 'Casa de mampostería, sillería y adobe del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 4275907WM4947N (calle González Gallarza, 13, la dirección del blog), que contiene el punto del blog. Una sola fuente y texto breve.',[catc('4275907WM4947N','CL GONZALEZ GALLARZA 13')])
m.alta('basilica-san-marcial-lardero','Basílica de San Marcial (Lardero)','iglesia',42.42464,-2.46519,[18],['barroco'],'media',[B+'2025/07/lardero-basilica-de-san-marcial.html'],
 'Templo construido hacia 1716 por Gregorio de Alzola, de una nave de dos tramos con crucero y cúpula; puertas y reja del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 4173304WM4947S (avenida de Entrena, 20 A), que contiene el punto del blog. Una sola fuente.',[catc('4173304WM4947S','AV ENTRENA 20(A)')])
m.ok('Humilladero crucero','Q56190320',[B+'2025/06/lardero-humilladero-crucero.html'],'contratado en 1548 y ampliado desde 1628: coincide')
m.ok('Iglesia de San Pedro','osm-w-98052891',[B+'2025/08/lardero-iglesia-de-san-pedro.html'])
m.desc('Esculturas y murales','obras de los ss. XX-XXI',[B+'2025/11/lardero-escultura-vaso-osmotico.html',B+'2025/07/lardero-escultura-pareja-de-danzantes.html',B+'2025/06/lardero-mural-lardero-por-la-igualdad.html',B+'2025/11/lardero-mural-frutos-de-la-tierra-manos.html'])
rest(m);m.save()
# Medrano
m=q(M('Medrano'),'Medrano');m.src('https://aytomedrano.larioja.org/','web municipal',leida=False,nota=NOWEB)
m.ok('Iglesia de la Natividad','osm-w-788974695',[B+'2025/08/medrano-iglesia-de-la-natividad.html'],'finales del s. XV con ampliaciones: coincide')
m.duda('Casona (s. XVI, muy reformada)','el blog no da dirección; el punto queda a 12 m de un edificio OSM sin nombre en la calle Barrera, 11 (residencial de 1940)',[B+'2025/08/medrano-casona.html'])
m.save()
# Murillo de Río Leza
m=q(M('Murillo de Río Leza'),'Murillo de Río Leza')
m.ok('Iglesia de San Esteban','Q5117088',[B+'2025/07/murillo-de-rio-leza-iglesia-de-san.html'])
m.duda('Casa blasonada de la calle Mayor (arcos del s. XVII, cuerpo del XVIII)','la dirección del blog no da número; el punto cae en la calle Mayor, 58',[B+'2025/09/murillo-de-rio-leza-casa-blasonada.html'])
m.duda('Ermita de Santa Ana (crucero del s. XVI)',SIN,[B+'2025/07/murillo-de-rio-leza-ermita-de-santa-ana.html'])
m.duda('Ermita de San Vicente (restos del s. XIII)',SIN+'; solo queda parte del hastial sur',[B+'2025/07/murillo-de-rio-leza-ermita-de-san.html'])
m.duda('Ermita de la Virgen del Cortijo (ss. XVI-XVII)','el punto cae en una parcela rústica de uso industrial agrario, sin ermita en OSM',[B+'2021/02/murillo-de-rio-leza.html'])
m.save()
# Nalda (repaso ligero)
m=q(M('Nalda'),'Nalda')
m.duda('Ermita de San Roque (desaparecida; queda la cripta de los condes)','el blog no da coordenadas válidas y el edificio ha desaparecido',[B+'2025/08/nalda-ermita-de-san-roque.html'])
m.duda('Capilla del Cementerio (retablo de mediados del s. XVII)','el blog no data el edificio y el punto cae en una parcela pública sin edificio en OSM',[B+'2025/08/nalda-capilla-del-cementerio.html'])
m.duda('Puente del Arca (s. XVI)',SIN,[B+'2025/08/nalda-puente-del-arca.html'])
m.duda('Eremitorio de Los Palomares (cuevas medievales)','cuevas sin fecha concreta en una parcela rústica',[B+'2025/07/nalda-eremitorio-de-los-palomares.html'])
m.desc('Casa Grande','s. XIX',[B+'2025/08/nalda-casa-grande.html'])
m.desc('Dólmenes de Peña Guerra I y II','prehistoria (fuera del periodo)',[B+'2025/06/nalda-dolmen-de-pena-guerra-i.html',B+'2025/07/nalda-dolmen-de-pena-guerra-ii.html'])
m.desc('Puente de Hierro','1879',[B+'2025/07/nalda-puente-de-hierro.html'])
m.desc('Nevera La Campana','nevera (fuera de tipología)',[B+'2025/07/nalda-nevera-la-campana.html'])
rest(m,'coincide con la ficha (repaso ligero)');m.save(nota='Repaso ligero.')
# Navarrete
m=q(M('Navarrete'),'Navarrete');m.src('https://www.navarrete.es/turismo/que-ver/conjunto-historico-artistico','web municipal: conjunto histórico-artístico',nota=NOWEB)
m.corr('Q20966083','Iglesia de Santa María de la Asunción (Navarrete)','el punto de la ficha quedaba a unos 75 m del templo; se usa el centroide del edificio OSM way/40027863 (wikidata Q20966083), que contiene el punto del blog; la web municipal da el inicio en 1533',[B+'2025/06/navarrete-iglesia-de-la-asuncion.html','https://www.navarrete.es/turismo/que-ver/conjunto-historico-artistico','https://www.openstreetmap.org/way/40027863'],set={'lat':42.429698,'lon':-2.56125})
m.corr('osm-w-119226124','Ermita de Santa María de Jesús','obra de comienzos del s. XVII que aprovecha muros de una ermita anterior del XVI (blog y web municipal)',[B+'2025/09/navarrete-ermita-de-santa-maria-de-jesus.html','https://www.navarrete.es/turismo/que-ver/conjunto-historico-artistico'],datacion=D([16,17],'media',[B+'2025/09/navarrete-ermita-de-santa-maria-de-jesus.html'],'De comienzos del s. XVII, con muros de una ermita anterior del XVI'))
m.ok('Hospital de San Juan de Acre','osm-n-8993784130',[B+'2025/09/navarrete-hospital-de-peregrinos-san.html'])
m.ok('Ermita de Santa María del Buen Suceso','osm-n-6702698753',[B+'2025/08/navarrete-ermita-de-santa-maria-del.html'])
m.duda('Portada del Cementerio (románica, s. XIII)','procede del hospital de San Juan de Acre y se trasladó en 1887: ya está recogida en la ficha del hospital; no se da de alta aparte',[B+'2025/06/navarrete-portada-del-cementerio.html'])
m.duda('Ayuntamiento y Casa de Cultura (palacio de mediados del s. XVII)','no hay entrada del blog con coordenadas ni edificio identificado en OSM',['https://www.navarrete.es/turismo/que-ver/conjunto-historico-artistico'])
m.desc('Esculturas','obras contemporáneas',[B+'2025/07/navarrete-escultura-homenaje-al-alfarero.html',B+'2025/07/navarrete-escultura-por-agua-la-fuente.html',B+'2025/11/navarrete-escultura-donantes-de-sangre.html'])
m.save()
# Ocón
m=q(M('Ocón'),'Ocón');m.src('https://elvalledeocon.larioja.org/','web municipal',leida=False,nota=NOWEB)
m.alta('iglesia-santa-lucia-ocon','Iglesia de Santa Lucía (Santa Lucía de Ocón)','iglesia',42.31226,-2.26338,[16],[],'media',[B+'2025/11/santa-lucia-ocon-iglesia-de-santa-lucia.html'],
 'Iglesia de la segunda mitad del s. XVI de una nave de cuatro tramos, con torre de cuatro cuerpos (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 0849403WM6804N (calle Real, 2), que contiene el punto del blog. Una sola fuente.',[catc('0849403WM6804N','CL REAL-SANTA LUCIA 2')])
m.alta('osm-w-1458538427','Iglesia de San Lorenzo (Oteruelo)','iglesia',42.298128,-2.204683,[16,17],[],'media',[B+'2025/08/oteruelo-ocon-iglesia-de-san-lorenzo.html'],
 'Iglesia en ruinas construida por los Alzaga entre 1590 y 1610, abovedada unos sesenta años después; el último tramo de la torre es de 1690 (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/1458538427 (building=church), a unos 16 m del punto del blog. Una sola fuente.',[osmc('way/1458538427')],osm=['way/1458538427'],ruinas=True,estado='En ruinas')
m.alta('iglesia-santa-barbara-las-ruedas','Iglesia de Santa Bárbara (Las Ruedas de Ocón)','iglesia',42.2914,-2.22127,[17,18],['barroco'],'media',[B+'2021/02/las-ruedas-de-ocon-ocon.html'],
 'Iglesia barroca de los ss. XVII y XVIII de mampostería y ladrillo; altar mayor clasicista de comienzos del XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 4226501WM6842N (calle de Arriba, 1, la dirección del blog), que contiene el punto del blog. Una sola fuente.',[catc('4226501WM6842N','CL ARRIBA-LAS RUEDAS 1')])
m.alta('iglesia-san-miguel-la-villa-ocon','Iglesia de San Miguel (La Villa de Ocón)','iglesia',42.29899,-2.24455,[13,16],['románico'],'media',[B+'2025/08/la-villa-de-ocon-ocon-iglesia-de-san.html'],
 'La parte baja de la torre parece románico tardío del s. XIII; los muros y los tramos centrales son de comienzos del XVI (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 2333302WM6823S (calle Pedrera, 11), que contiene el punto del blog. Una sola fuente.',[catc('2333302WM6823S','CL PEDRERA-LA VILLA 11')])
m.alta('ermita-soledad-pipaona','Ermita de la Soledad (Pipaona)','ermita',42.31097,-2.224,[16,18],['barroco'],'media',[B+'2025/07/pipaona-ocon-ermita-de-la-soledad.html'],
 'Obra barroca del s. XVIII con parte de los muros del XVI; retablo clasicista de mediados del XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 26097A00600286 (paraje La Soledad), que contiene el punto del blog. Una sola fuente.',[catc('26097A00600286','Polígono 6 Parcela 286 LA SOLEDAD')])
m.alta('ermita-cristo-aldealobos','Ermita del Cristo (Aldealobos)','ermita',42.30752,-2.19998,[18],[],'baja',[B+'2025/06/aldealobos-ocon-ermita-del-cristo.html'],
 'Edificio de tapial cuya construcción «puede remontar al s. XVIII» y que ha sido rehecho recientemente (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 26097A02100002 (calle La Ermita, 19 A), que contiene el punto del blog. Una sola fuente y datación aproximada.',[catc('26097A02100002','CL LA ERMITA-ALDEALOBOS 19(A)')])
m.alta('iglesia-san-pedro-aldealobos','Iglesia de San Pedro (Aldealobos)','iglesia',42.30952,-2.20151,[16,18],[],'media',[B+'2025/02/aldealobos-ocon.html'],
 'Iglesia de sillería del primer tercio del s. XVI con abovedado del XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 5946801WM6854N (calle de las Eras, 1, la dirección del blog); el edificio OSM way/98658546 (building=church) está a 12 m del punto del blog. Una sola fuente.',[catc('5946801WM6854N','CL ERAS-ALDEALOBOS 1'),osmc('way/98658546')],osm=['way/98658546'])
m.alta('ermita-santa-maria-velilla-ocon','Ermita de Santa María de Velilla (Los Molinos de Ocón)','ermita',42.314507,-2.204459,[16,18],[],'baja',[B+'2025/07/los-molinos-de-ocon-ocon-ermita-de.html'],
 'Edificio de tapial «probablemente del s. XVI, rehecho en el XVIII y posteriormente», con retablo renacentista de mediados del XVI (blog Por La Rioja). Coordenadas: centroide del elemento OSM way/1458533118 («Santa María de Velilla»), a 16 m del punto del blog. Una sola fuente y datación aproximada.',[osmc('way/1458533118')],osm=['way/1458533118'])
for n,u in [('Ermita de San Bartolomé (1742)','2025/08/la-villa-de-ocon-ocon-ermita-de-san.html'),('Ermita de San Juan (románica del s. XIII, muy rehecha)','2025/08/la-villa-de-ocon-ocon.html'),('Ermita de San Julián (Las Ruedas)','2025/09/las-ruedas-de-ocon-ocon-ermita-de-san.html')]: m.duda(n,SIN,[B+u])
for n,u in [('Ermita de la Virgen del Carmen (Santa Lucía)','2025/11/santa-lucia-ocon-ermita-de-la-virgen.html'),('Iglesia de Santa María (La Villa)','2025/08/la-villa-de-ocon-ocon-iglesia-de-santa.html'),('Casa de los Manrique de Lara','2025/08/la-villa-de-ocon-ocon-casa-de-los.html'),('Ermita de Santo Domingo','2025/08/la-villa-de-ocon-ocon-ermita-de-santo.html')]: m.duda(n,NOV,[B+u])
m.desc('Acueducto, molino, fuente de los Mártires y yacimiento de Parpalinas','obras hidráulicas, fuente y arqueología (fuera de tipología)',[B+'2025/09/las-ruedas-de-ocon-ocon-acueducto.html',B+'2021/04/santa-lucia-ocon.html',B+'2025/08/la-villa-de-ocon-ocon-fuente-de-los.html',B+'2025/12/pipaona-ocon-yacimiento-de-parpalinas.html'])
rest(m);m.save()
# Ribafrecha
m=q(M('Ribafrecha'),'Ribafrecha');m.src('https://aytoribafrecha.larioja.org/ribafrecha/arte-y-patrimonio','web municipal: arte y patrimonio',nota=NOWEB)
m.alta('casona-mayor-9-ribafrecha','Casona de la calle Mayor, 9 (Ribafrecha)','palacio',42.35587,-2.38747,[17],[],'media',[B+'2025/10/ribafrecha-casona-de-la-calle-mayor.html'],
 'Palacio de tres plantas y altillo del s. XVII, con planta baja de sillería y el resto de ladrillo (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 0696909WM5809N (calle Mayor, 9 B, la dirección del blog), a 3 m del punto del blog. Una sola fuente.',[catc('0696909WM5809N','CL MAYOR 9(B)')])
m.alta('puente-laidiez-ribafrecha','Puente Laidiez (Ribafrecha)','puente',42.340106,-2.395274,[16],[],'media',[B+'2025/06/ribafrecha-puente-laidiez.html','https://aytoribafrecha.larioja.org/ribafrecha/arte-y-patrimonio'],
 'Puente del s. XVI sobre el río Leza, con dos arcos de medio punto (blog Por La Rioja y web municipal). Coordenadas: centroide del tramo de puente OSM way/1528850158 (bridge=yes), a 5 m del punto del blog.',[osmc('way/1528850158')],osm=['way/1528850158'])
m.corr('Q43118796','Iglesia de San Pedro','comarca según el Excel: Logroño (la ficha decía Camero Viejo); corregido en la tanda 4',[B+'2025/06/ribafrecha-iglesia-de-san-pedro.html','https://aytoribafrecha.larioja.org/ribafrecha/arte-y-patrimonio/iglesia-de-san-pedro-apostol'],set={'comarca':'Logroño'})
m.corr('Q43119029','Ermita de la Virgen de la Cuesta','comarca según el Excel: Logroño (la ficha decía Camero Viejo); corregido en la tanda 4',[B+'2025/07/ribafrecha-ermita-de-la-virgen-de-la.html'],set={'comarca':'Logroño'})
m.duda('Ermita de San Nicolás','sin fecha (hoy es corral) y en una parcela rústica',[B+'2025/10/ribafrecha-ermita-de-san-nicolas.html'])
m.duda('Ermita de Santa María de Beraza','sin fecha de construcción; la web municipal dice que solo quedan escasos restos',[B+'2025/10/ribafrecha-ermita-de-santa-maria-de.html'])
m.duda('Casona de la calle Florentino Hurtado (s. XVII)','la dirección del blog no da número y no se identifica el edificio',[B+'2025/10/ribafrecha-casona-calle-de-florentino.html'])
m.save()
