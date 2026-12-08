import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
import ct
B='https://porlarioja.blogspot.com/'
def D(s,conf,src,nota,est=()): return {'siglos':s,'estilos':list(est),'conf':conf,'src':src,'nota':nota}
NOWEB='la web no responde desde esta máquina (error TLS); leída con el buscador y el lector web'
SIN='el punto del blog cae en una parcela rústica sin edificio en OSM; no se puede verificar la ubicación'
def rest(m,nota='coincide con la ficha'):
    used={l.get('id') for l in m.d['lugares']}
    for x in ct.have(m.d['municipio']):
        if x['id'] not in used: m.ok(x['nombre'],x['id'],[],nota)
def q(m,s): m.src(B+'search?q='+s.replace(' ','+'),'blog Por La Rioja');return m
# Agoncillo
m=q(M('Agoncillo'),'Agoncillo')
m.ok('Castillo de Aguas Mansas (Ayuntamiento)','Q5050358',[B+'2025/06/agoncillo-castillo-de-aguas-mansas.html'],'ss. XIII-XIV, reconstruido en el XVI: coincide')
m.ok('Iglesia de Santa María la Blanca','Q43115969',[B+'2025/06/agoncillo-iglesia-de-santa-maria-la.html'],'ss. XVI-XVIII: coincide')
m.ok('Ermita de la Virgen de los Dolores','osm-w-539309752',[B+'2025/06/agoncillo-ermita-de-la-virgen-de-los.html'],'s. XVIII, reconstruida hacia 1945 con cemento: coincide (ya anotado)')
m.duda('Puente sobre el río Leza (mochones, proyecto del s. XVIII)','solo quedan los mochones en el cauce; no hay puente en OSM ni parcela que lo recoja',[B+'2025/06/agoncillo-puente-sobre-el-rio-leza.html'])
m.desc('Escudo nobiliario (calle Portales, 6)','escudo suelto, sin texto ni fecha (no es un edificio datado)',[B+'2025/06/agoncillo-escudo-nobiliario.html'])
m.desc('Museo Würth y aeropuerto de Logroño-Agoncillo','edificios de 2003-2007',[B+'2025/06/agoncillo-museo-wurth.html',B+'2025/06/agoncillo-aeropuerto-de-logrono.html'])
m.desc('Yacimiento de Velilla de Aracanta','yacimiento romano y medieval (arqueología, fuera de tipología)',[B+'2025/02/agoncillo.html'])
m.save()
# Albelda de Iregua (repaso ligero)
m=q(M('Albelda de Iregua'),'Albelda de Iregua')
m.corr('osm-w-629467279','Ermita de Santa Fe de Palazuelos','estaba asignada a Albelda de Iregua; el blog la sitúa en un «enclave dentro del término municipal de Clavijo» y el punto cae en Clavijo según Catastro',[B+'2025/06/albelda-de-iregua-ermita-de-santa-fe-de.html'],set={'municipio':'Clavijo'})
m.duda('Ermita de Santa Isabel (s. XVIII, reconstruida en los años 1970)','reconstruida y sin uso religioso; el punto cae en una parcela de la calle Santa Isabel, 15 que no coincide con la dirección del blog (Constitución, 1)',[B+'2025/06/albelda-de-iregua-ermita-de-santa-isabel.html'])
m.desc('Iglesia de San Martín (2012), Teologado de Los Frailes (1928), esculturas y monumento a la Virgen Reina','obras de los ss. XX-XXI',[])
rest(m,'coincide con la ficha (repaso ligero)');m.save(nota='Repaso ligero.')
# Alberite
m=q(M('Alberite'),'Alberite')
m.ok('Iglesia de San Martín','Q5910729',[B+'2025/06/alberite-iglesia-de-san-martin.html'])
m.alta('palacio-jose-maria-trevijano-1-alberite','Palacio de la plaza de José María Trevijano, 1 (Alberite)','palacio',42.405877,-2.441255,[16],['renacentista'],'media',[B+'2025/06/alberite-palacio.html'],
 'Palacio renacentista del s. XVI de cuatro plantas, las dos primeras de sillería y las superiores de ladrillo (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 6051501WM4965S (plaza José M. Trevijano, 1, la dirección del blog); el punto del blog cae en el n.º 2, a unos 29 m. Una sola fuente.',[catc('6051501WM4965S','PZ JOSE M TREVIJANO 1')])
m.alta('casa-palacio-plaza-espana-2-alberite','Casa palacio de la plaza de España, 2 (Alberite)','casa_senorial',42.405846,-2.441126,[16,17],[],'media',[B+'2025/06/alberite-casa-palacio_27.html'],
 'Casa del s. XVI con planta baja de sillería y escudo del s. XVII de la casa y solar de Sáez de Medrano (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 6051502WM4965S (plaza de España, 2, la dirección del blog), a unos 20 m del punto del blog. Una sola fuente.',[catc('6051502WM4965S','PZ ESPAÑA 2')])
m.duda('Casa palacio de la plaza de España, 1 (quizá de Pedro de Aguilera, s. XVII)','la dirección del blog (plaza de España, 1) y su punto no coinciden con la misma parcela; el punto cae junto a la iglesia',[B+'2025/06/alberite-casa-palacio.html'])
m.duda('Torre fuerte de doña Urraca (s. XII)','sobre sus restos se ha construido una vivienda; el punto cae en la calle Torre, 10 (parcela residencial) y no se distingue resto visible',[B+'2025/02/alberite.html'])
m.desc('Ermita de la Antigua','inaugurada en 2009 (ya excluida)',[])
m.desc('Esculturas','obras contemporáneas',[])
m.save()
# Alcanadre
m=q(M('Alcanadre'),'Alcanadre');m.src('https://www.alcanadre.es/','web municipal',leida=False,nota=NOWEB);m.src('https://wikirioja.com/la-rioja-media/alcanadre/','WikiRioja (resumen del buscador)')
m.corr('osm-w-539114671','Ermita de Santa María de Aradón','nombre completo y con tilde («Ermita Santa Maria de Aradón» en la ficha); el blog la da como conjunto del s. XVIII',[B+'2025/06/alcanadre-ermita-de-aradon.html'],set={'nombre':'Ermita de Santa María de Aradón'})
m.corr('Q20016874','Iglesia de Santa María (Alcanadre)','obra de 1550-1590 reformada en el s. XVIII según WikiRioja y Urbipedia (resumen del buscador); la ficha solo tenía el s. XVI',['https://wikirioja.com/la-rioja-media/alcanadre/','https://www.urbipedia.org/hoja/Iglesia_de_Santa_Mar%C3%ADa_(Alcanadre)'],datacion=D([16,18],'media',['https://wikirioja.com/la-rioja-media/alcanadre/'],'Nuevo templo desde 1550, concluido hacia 1590 y reformado en el s. XVIII'))
m.desc('Acueducto romano','obra romana (fuera del periodo)',[])
m.save()
# Arrúbal
m=q(M('Arrúbal'),'Arrúbal')
m.corr('osm-n-5217600416','Iglesia del Salvador','el blog la fecha en la primera mitad del s. XVI, con portada, coro, capillas y sacristía del XVII',[B+'2025/02/arrubal.html'],datacion=D([16,17],'media',[B+'2025/02/arrubal.html'],'Primera mitad del s. XVI; portada, coro, capillas y sacristía del XVII'))
m.save()
# Ausejo
m=q(M('Ausejo'),'Ausejo')
m.alta('osm-w-95524967','Iglesia de Santa María (Ausejo)','iglesia',42.34537,-2.169692,[16,17],[],'media',[B+'2025/02/ausejo.html'],
 'Iglesia del segundo tercio del s. XVI, de una nave de tres tramos; fachada y sacristía del XVII (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/95524967 («Iglesia parroquial de Santa María»); el punto del blog cae en la parcela catastral de uso religioso 8486301WM6888N (plaza Mayor, 10). Una sola fuente.',[osmc('way/95524967'),catc('8486301WM6888N','PZ MAYOR 10')],osm=['way/95524967'])
m.duda('Castillo (de origen islámico, desmantelado)','fue desmantelado para reparar la iglesia; el punto cae en una parcela sin edificar del barrio de bodegas y no hay restos en OSM',[B+'2025/07/ausejo-castillo.html'])
rest(m);m.save()
# Cenicero
m=q(M('Cenicero'),'Cenicero')
m.alta('palacio-valdeosera-tejada-cenicero','Palacio de Valdeosera y Tejada (Cenicero)','palacio',42.482308,-2.641731,[18],['barroco'],'media',[B+'2025/12/cenicero-palacio-de-valdeosera-y-tejada.html'],
 'Palacio barroco del s. XVIII con fachada de sillería de dos plantas y dos escudos, uno de la casa de Valdeosera (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9535206WN2093N (calle San Roque, 6, la dirección del blog), a unos 17 m del punto del blog. Una sola fuente.',[catc('9535206WN2093N','CL SAN ROQUE 6')])
m.alta('palacio-ruiz-azcarraga-cenicero','Palacio de Bernardino Ruiz de Azcárraga (calle de la Victoria, 19)','palacio',42.481559,-2.643198,[18],[],'media',[B+'2025/08/cenicero-palacio.html'],
 'Palacio mandado construir por Bernardino Ruiz de Azcárraga en el s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9435619WN2093N (calle de la Victoria, 19, la dirección del blog), a unos 22 m del punto del blog. Una sola fuente.',[catc('9435619WN2093N','CL LA VICTORIA 19')])
m.alta('casa-de-las-monjas-cenicero','Casa de las Monjas (Cenicero)','palacio',42.481152,-2.642513,[18],[],'media',[B+'2025/08/cenicero-casa-de-las-monjas.html'],
 'Palacio del s. XVIII con escudo del XVII en la fachada; hoy Casa de Cultura (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9434905WN2093S (calle de la Victoria, 36, la dirección del blog). Una sola fuente.',[catc('9434905WN2093S','CL LA VICTORIA 36')])
m.duda('Picota o rollo (1797, restaurada en 1902)','no hay rollo en OSM y el punto cae en una parcela de la calle de la Victoria, 2, a 11 m de su centro; sin ubicación verificable',[B+'2025/04/cenicero.html'])
m.desc('Relieve','obra decorativa sin edificio',[])
rest(m);m.save()
# Clavijo
m=q(M('Clavijo'),'Clavijo');m.src('https://www.clavijo.es/monumentos/','web municipal: monumentos',nota=NOWEB)
m.alta('osm-w-1290484364','Ermita de Nuestra Señora de San Román (Clavijo)','ermita',42.345989,-2.427471,[17,18],['barroco'],'media',[B+'2025/08/clavijo-ermita-de-san-roman.html','https://www.clavijo.es/ermita-de-nuestra-senora-de-san-roman/'],
 'Ermita de los ss. XVII y XVIII, adosada al cementerio, con pórtico y altar barroco muy deteriorado; la imagen de la Virgen de San Román está hoy en la parroquia (blog Por La Rioja y web municipal). Coordenadas: centroide del edificio OSM way/1290484364 (building=church), que contiene el punto del blog.',[osmc('way/1290484364')],osm=['way/1290484364'])
m.ok('Castillo de Clavijo','Q5050375',[B+'2025/08/clavijo-castillo.html'])
m.ok('Iglesia de la Asunción','osm-w-96958183',[B+'2025/04/clavijo.html','https://www.clavijo.es/iglesia-parroquial-de-la-asuncion/'],'primera mitad del s. XVI, terminada en el XVII: coincide')
m.ok('Monasterio de San Prudencio de Monte Laturce','Q1775919',[B+'2025/08/clavijo-monasterio-de-san-prudencio.html'])
m.ok('Ermita de Santa Fe de Palazuelos','osm-w-629467279',[],'la ficha pasa a Clavijo (corrección anotada en Albelda de Iregua)')
m.desc('Templo de Santiago de La Unión','construido en 1965 (ya excluido)',['https://www.clavijo.es/templo-de-la-union-de-los-tres-ejercitos/'])
m.desc('Fuente de Dionisio Cabezón','fuente (fuera de tipología)',[B+'2025/08/clavijo-fuente-de-dionisio-cabezon.html'])
rest(m);m.save()
# Corera
m=q(M('Corera'),'Corera');m.src('http://www.corera.org/','web municipal',leida=False,nota='no responde')
m.ok('Iglesia de San Sebastián','osm-w-97120311',[B+'2025/04/corera.html'],'barroca de los ss. XVII y XVIII: coincide')
m.ok('Crucero de Corera','Q56190080',[B+'2025/07/corera-crucero.html'],'obra de 1655: coincide')
m.duda('Ermita de Santa Bárbara (barroca, s. XVIII)','la parcela del barrio Bodegas, 32 (la dirección del blog) es un pequeño edificio residencial de 25 m² a unos 50 m del punto; ni la parcela ni OSM confirman la ermita',[B+'2025/07/corera-ermita-de-santa-barbara.html'])
m.desc('Casa del marqués de Vargas','el texto la da por «inaugurada» en 1832 (s. XIX); el retablo del XVIII no data el edificio',[B+'2025/07/corera-casa-del-marques-de-vargas.html'])
m.save()
# Daroca de Rioja
m=q(M('Daroca de Rioja'),'Daroca de Rioja');m.src('https://aytodarocaderioja.larioja.org/','web municipal',leida=False,nota=NOWEB)
m.alta('ermita-san-lorenzo-daroca','Ermita de San Lorenzo (Daroca de Rioja)','ermita',42.3729,-2.58319,[16],[],'media',[B+'2025/06/daroca-de-rioja-ermita-de-san-lorenzo.html'],
 'Edificio del s. XVI de mampostería y planta rectangular, con varias modificaciones (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 001500100WM39A, que contiene el punto del blog. Una sola fuente.',[catc('001500100WM39A','DS DAROCA 5')])
m.alta('iglesia-patrocinio-daroca','Iglesia de Nuestra Señora del Patrocinio (Daroca de Rioja)','iglesia',42.37108,-2.581876,[16,18],[],'media',[B+'2025/05/daroca-de-rioja.html'],
 'Iglesia de sillería y ladrillo de una nave de dos tramos, con cabecera cuadrangular y torre a los pies; el texto del blog la sitúa entre los ss. XVI y XVIII. Las coordenadas del blog son erróneas (caen en Cornago); se usa el centroide de la parcela catastral de uso religioso 4513822WM3941S (plaza Mayor, 3), contigua a la dirección del blog (plaza Mayor, 2). Una sola fuente.',[catc('4513822WM3941S','PZ MAYOR 3')])
m.duda('Ermita de San Lamberto','sin edificio en OSM ni parcela catastral que confirme el punto del blog',[])
m.desc('Moral','árbol',[])
m.save()
# El Redal
m=q(M('El Redal'),'El Redal')
m.alta('osm-w-483533484','Iglesia de Nuestra Señora de las Virtudes (El Redal)','iglesia',42.337804,-2.201494,[17],[],'media',[B+'2025/05/el-redal.html'],
 'Iglesia del s. XVII de sillería con una nave de cuatro tramos (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/483533484 (building=church), a 9 m del punto del blog, que cae en la parcela catastral de uso religioso 5979016WM6857N (calle de la Iglesia, 1, año 1680). Una sola fuente.',[osmc('way/483533484'),catc('5979016WM6857N','CL LA IGLESIA 1')],osm=['way/483533484'])
m.duda('Ermita de San Justo y San Pastor (ruinas, s. XVI)',SIN,[B+'2025/06/el-redal-ermita-de-san-justo-y-san.html'])
m.save()
# Entrena
m=q(M('Entrena'),'Entrena');m.src('https://aytoentrena.larioja.org/','web municipal',leida=False,nota=NOWEB)
m.alta('convento-santa-clara-entrena','Convento de Santa Clara (Entrena)','convento',42.389262,-2.53359,[16,17],[],'media',[B+'2025/08/entrena-convento-de-santa-clara.html'],
 'Convento de estilo Reyes Católicos fundado en 1513 por Carlos Ramírez de Arellano y Juana de Zúñiga, condes de Aguilar y señores de Cameros; retablo mayor barroco del s. XVII (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/96957899, que contiene el punto del blog. Una sola fuente.',[osmc('way/96957899')],osm=['way/96957899'])
m.duda('Casa blasonada de la plaza del Coso (s. XVI)','sin número en la dirección; ni la parcela ni OSM permiten identificar el edificio',[B+'2025/08/entrena-casa-blasonada.html'])
rest(m);m.save()
# Fuenmayor
m=q(M('Fuenmayor'),'Fuenmayor')
m.ok('Iglesia de Santa María','Q5117154',[B+'2025/05/fuenmayor.html'],'principios del s. XVI a 1560, torre de los XVII-XVIII: coincide')
m.alta('palacio-marqueses-teran-fuenmayor','Palacio de los marqueses de Terán (Fuenmayor)','palacio',42.46886,-2.55954,[18],[],'media',[B+'2025/08/fuenmayor-palacio-de-los-marqueses-de.html'],
 'Palacio del s. XVIII mandado edificar por Francisco Antonio de Tobía y Ubago, de planta cuadrangular y tres alturas de sillería; fue sede de la Real Junta de Cosecheros de La Rioja (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 6322106WN3062S (calle Palacio, 18, la dirección del blog), que contiene el punto del blog. Una sola fuente.',[catc('6322106WN3062S','CL PALACIO 18')])
m.alta('palacio-mayor-alta-20-fuenmayor','Palacio de la calle Mayor Alta, 20 (Fuenmayor)','palacio',42.46714,-2.56092,[16],[],'media',[B+'2025/08/fuenmayor-palacio-calle-mayor-alta.html'],
 'Edificio de 1530 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 6220221WN3062S (calle Mayor Alta, 20, la dirección del blog), que contiene el punto del blog. Una sola fuente.',[catc('6220221WN3062S','CL MAYOR ALTA 20')])
m.alta('palacio-fernandez-bazan-fuenmayor','Palacio de los Fernández-Bazán (Fuenmayor)','palacio',42.466525,-2.561838,[18],['barroco'],'media',[B+'2025/08/fuenmayor-palacio-de-los-fernandez-bazan.html'],
 'Palacio barroco del s. XVIII de tres plantas de sillería, mandado construir por Antonio Valdés y Fernández Bazán; fue fonda en el s. XX y quedó a medio transformar en sede del Ayuntamiento (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 6119204WN3061N (avenida Ciudad de Cenicero, 1, la dirección del blog; Catastro le da el año 1788), a unos 26 m del punto del blog. Una sola fuente.',[catc('6119204WN3061N','AV CIUDAD DE CENICERO 1')])
m.alta('ermita-san-martin-fuenmayor','Ermita de San Martín (Fuenmayor)','ermita',42.467807,-2.560579,[16],[],'media',[B+'2025/08/fuenmayor-ermita-de-san-martin.html'],
 'Ermita de sillería del s. XVI unida al convento de las Hijas de la Cruz (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 6121713WN3062S (calle Petra Fernández Bobadilla, 8 B, la dirección del blog), a unos 10 m del punto del blog. Una sola fuente.',[catc('6121713WN3062S','CL PETRA FERNANDEZ BOBADILLA 8(B)')])
m.alta('puente-del-cristo-fuenmayor','Puente del Cristo (Fuenmayor)','puente',42.467135,-2.557195,[16],[],'media',[B+'2025/08/fuenmayor-puente-del-cristo.html'],
 'Puente de sillería del s. XVI (blog Por La Rioja). Coordenadas: centroide del tramo de puente OSM way/286598145 (calle Mayor Baja, bridge=yes), a 5 m del punto del blog. Una sola fuente.',[osmc('way/286598145')],osm=['way/286598145'])
m.alta('puente-de-la-plaza-fuenmayor','Puente de la Plaza (Fuenmayor)','puente',42.46727,-2.559377,[16],[],'baja',[B+'2025/08/fuenmayor-puente-de-la-plaza.html'],
 'Puente del s. XVI «que ha tenido muchas reformas» (blog Por La Rioja). Coordenadas: centroide del tramo de puente OSM way/286598149 (calle Mayor Baja, bridge=yes), a 2 m del punto del blog. Una sola fuente y muy reformado.',[osmc('way/286598149')],osm=['way/286598149'])
m.duda('Casa Navajas (s. XVI)','la dirección del blog (calle Manjarrés, 15) y su punto (plaza Félix Azpilicueta, 15) quedan a unos 57 m',[B+'2025/08/fuenmayor-casa-navajas.html'])
m.duda('Palacio de la calle Petra Fernández (escudo y balcón del s. XVII)','sin número en la dirección; el punto cae en la calle Palacio, 1',[B+'2025/08/fuenmayor-palacio-de-la-calle-petra.html'])
m.duda('Palacio de los Urbán del Campo (s. XV)','el blog no da coordenadas (solo «calle del Río»)',[B+'2025/08/fuenmayor-palacio-de-los-urban-del-campo.html'])
m.duda('Ermita del Carmen (s. XVII)',SIN,[B+'2025/08/fuenmayor-ermita-del-carmen.html'])
m.desc('Monumento a Antonio Valdés, fuente y cine','obras posteriores o fuera de tipología',[B+'2025/08/fuenmayor-monumento-antonio-valdes.html'])
rest(m);m.save()
# Galilea
m=q(M('Galilea'),'Galilea');m.src('https://galilea.es/','web municipal',leida=False,nota=NOWEB)
m.alta('iglesia-san-vicente-galilea','Iglesia de San Vicente (Galilea)','iglesia',42.34773,-2.23712,[16,17,18],['barroco'],'media',[B+'2025/05/galilea.html'],
 'Iglesia comenzada en la primera mitad del s. XVI y terminada a fines de ese siglo o comienzos del XVII, con capillas barrocas del XVII y del XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 2887501WM6828N, que contiene el punto del blog. Una sola fuente.',[catc('2887501WM6828N','PZ FERNANDO MUÑOZ SERRANO 1')])
m.alta('osm-w-460637507','Ermita de la Virgen de Gracia (Galilea)','ermita',42.350883,-2.233018,[18],[],'media',[B+'2025/06/galilea-ermita-de-la-virgen-de-gracia.html'],
 'Ermita de mampostería y ladrillo del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la capilla OSM way/460637507, a 16 m del punto del blog, que cae en la parcela catastral de uso religioso 3291401WM6839S (calle Alberto Villanueva, 75, la dirección del blog). Una sola fuente.',[osmc('way/460637507'),catc('3291401WM6839S','CL ALBERTO VILLANUEVA 75')],osm=['way/460637507'])
m.alta('casa-del-arzobispo-galilea','Casa del Arzobispo (Galilea)','casa_senorial',42.34793,-2.23692,[17],[],'media',[B+'2025/06/galilea-casa-del-arzobispo.html'],
 'Casa mandada construir en 1663 por el arzobispo Diego de Tejada (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 2988515WM6828N (calle Alberto Villanueva, 3, la dirección del blog), que contiene el punto del blog. Una sola fuente.',[catc('2988515WM6828N','CL ALBERTO VILLANUEVA 3')])
m.save()
# Hornos de Moncalvillo
m=q(M('Hornos de Moncalvillo'),'Hornos de Moncalvillo')
m.desc('Ermita del Cristo','construcción reciente (1994) sobre restos de otra (ya excluida)',[])
rest(m);m.save()
