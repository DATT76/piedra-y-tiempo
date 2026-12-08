from t5_head import *
# Tanda 5 · comarca de Cervera: Aguilar del Río Alhama, Cervera del Río Alhama, Cornago, Igea, Navajún, Valdemadera

# Aguilar del Río Alhama
AW='https://aytoaguilar-inestrillas.larioja.org/aguilar-del-rio-alhama/arte'
m=q(M('Aguilar del Río Alhama'),'Aguilar del Río Alhama');webr(m,AW)
m.ok('Ermita Nuestra Señora de la Antigua','osm-w-1260701998',[U('aguilar-del-rio-alhama-ermita-de-santa'),AW])
m.ok('Ermita de San Antonio (Inestrillas)','osm-w-1286453226',[U('inestrillas-aguilar-del-rio-alhama_42'),AW])
m.ok('Ermita de la Virgen del Prado','osm-w-528557986',[U('inestrillas-aguilar-del-rio-alhama_10'),AW])
m.ok('Iglesia de la Natividad (Inestrillas)','osm-w-1097676445',[U('inestrillas-aguilar-del-rio-alhama_14')])
m.ok('La Iglesia de la Asunción','osm-w-1097680972',[U('aguilar-del-rio-alhama'),AW])
m.ok('Palacio de Inestrillas','Q6058043',[])
m.alta('castillo-aguilar-rio-alhama','Castillo de Aguilar del Río Alhama','castillo',41.959405,-1.995428,[12,14],[],'media',[U('aguilar-del-rio-alhama-castillo')],
 'Castillo de planta trapezoidal levantado en mampostería en el s. XII; quedan parte de la muralla y la torre del homenaje, del XIV. Bien de Interés Cultural (blog Por La Rioja). Coordenadas: centroide del recinto OSM way/1287455459 («Castillo de Aguilar del Río Alhama»), a 5 m del punto del blog.'+UNA,[osmc('way/1287455459')],osm=['way/1287455459'],ruinas=True,estado='En ruinas')
m.duda('Torre medieval (Inestrillas)','torre de los ss. X-XIII según el blog; está a 17 m del elemento OSM «Palacio de Inestrillas» (node/3825608458), mientras que la ficha del palacio (Q6058043) está a unos 330 m; hay que aclarar si torre y palacio son el mismo edificio antes de dar alta o mover la ficha',[U('inestrillas-aguilar-del-rio-alhama_22')])
m.duda('Ermita de la Virgen de los Remedios (Gutur)','del s. XVIII según el blog y la web municipal; '+SIN,[U('gutur-aguilar-del-rio-alhama'),AW])
m.desc('Viviendas rupestres (Inestrillas)','viviendas excavadas en la roca: no es un edificio del alcance',[U('inestrillas-aguilar-del-rio-alhama_5')])
m.desc('Contrebia Leukade','yacimiento arqueológico celtíbero y romano: fuera de alcance',[U('inestrillas-aguilar-del-rio-alhama')])
rest(m);m.save()

# Cervera del Río Alhama
CW='https://aytocerveradelrioalhama.larioja.org/turismo/arte-y-cultura/patrimonio-y-lugares-de-interes-para-visitar'
m=q(M('Cervera del Río Alhama'),'Cervera del Río Alhama');webr(m,CW)
m.ok('Basílica de la Virgen del Monte','osm-w-1096846336',[U('cervera-del-rio-alhama-basilica-de'),CW])
m.ok('Castillo de Cervera','Q56190069',[U('cervera-del-rio-alhama-castillo'),CW])
m.ok('Iglesia Santa María de la Antigua (Rincón de Olivedo)','osm-w-1284387693',[U('rincon-de-olivedo-cervera-del-rio-alhama')])
m.ok('Iglesia de Santa Ana','osm-w-1096846364',[U('cervera-del-rio-alhama-iglesia-de-santa'),CW])
m.alta('iglesia-san-gil-cervera','Iglesia de San Gil (Cervera del Río Alhama)','iglesia',42.00883,-1.94850,[15,17],['gótico'],'alta',[U('cervera-del-rio-alhama-iglesia-de-san'),CW],
 'Iglesia gótica del s. XV en sillería y sillarejo; la sacristía y las capillas del lado derecho son del XVII (blog Por La Rioja). La web municipal recoge su fundación en 1123 y su transformación gótica posterior. Coordenadas: centroide de la parcela catastral de uso religioso 7214302WM8571C (cantón de San Gil, 4; año de construcción 1400 en el Catastro), que contiene el punto del blog.',[catc('7214302WM8571C','CJ SAN GIL 4')])
m.alta('ermita-santo-domingo-valdegutur','Ermita de Santo Domingo (Valdegutur)','ermita',41.977888,-1.904166,[10],[],'baja',[U('valdegutur-cervera-del-rio-alhama','41.977870')],
 'Ermita que «data del s. X» y ha sido rehecha en varias ocasiones, hoy en ruinas (blog Por La Rioja). Coordenadas: centroide de las ruinas OSM way/1282586955 («Ermita de Santo Domingo», building=ruins), que contienen el punto del blog. Confianza baja: una sola fuente y varias reconstrucciones sin fechar.',[osmc('way/1282586955')],osm=['way/1282586955'],ruinas=True,estado='En ruinas')
m.duda('Puente del Molino','del s. XVIII según el blog, que no da coordenadas',[U('cervera-del-rio-alhama-puente-del-molino')])
m.duda('Puente de Zamora','«medieval» según el blog, sin siglo; hay un puente OSM (way/1097711560) a 15 m, pero sin datación más precisa no se puede fichar',[U('cervera-del-rio-alhama-puente-de-zamora')])
m.duda('Puente de Valdelalasa','romano-medieval según el blog, que no da coordenadas',[U('cervera-del-rio-alhama-puente-de')])
m.duda('Puente de La Puente','medieval rehecho en el s. XVIII según el blog, que no da coordenadas',[U('cervera-del-rio-alhama-puente-de-la')])
m.duda('Ermita de San Esteban (vieja)','altomedieval según la web municipal; el blog no da fecha y el punto cae en una parcela rústica sin edificio en OSM',[U('cervera-del-rio-alhama-ermita-de-san_30'),CW])
m.duda('Arco de San Gil','de origen medieval según el blog, sin siglo (la imagen de San Gil es del XVII); no hay elemento OSM que lo sitúe',[U('cervera-del-rio-alhama-arco-de-san-gil')])
m.desc('Ermita de San Joaquín (Valdegutur)','de principios del s. XX: fuera de alcance',[U('valdegutur-cervera-del-rio-alhama','41.976513')])
m.desc('Ermita de San Pedro Mártir (Rincón de Olivedo)','de 1907: fuera de alcance',[U('rincon-de-olivedo-ermita-de-san-pedro')])
m.desc('Plaza de Toros','de 1870: fuera de alcance',[U('cervera-del-rio-alhama-plaza-de-toros')])
m.desc('Nevera','nevera de finales del s. XVI: tipo fuera de alcance',[U('cervera-del-rio-alhama-nevera')])
m.desc('Ermita de San Esteban (nueva)','del s. XX: fuera de alcance',[U('cervera-del-rio-alhama-ermita-de-san_2')])
m.desc('Ermita de San Antonio','fachada de 1882 (la web municipal la fecha en 1882): fuera de alcance',[U('cervera-del-rio-alhama-ermita-de-san'),CW])
m.desc('Ermita de la Soledad','del s. XX según el blog y de 1885 según la web municipal: fuera de alcance',[U('cervera-del-rio-alhama-ermita-de-la'),CW])
m.desc('Balneario de la Albotea','de 1858: fuera de alcance',[U('cervera-del-rio-alhama-balneario-de-la')])
m.desc('Convento de las Madres Carmelitas (Cabretón)','fundado en 1942: fuera de alcance',[U('cabreton-cervera-del-rio-alhama','41.989420')])
m.desc('Iglesia de Nuestra Señora del Carmen (Cabretón)','de 1929-1930: fuera de alcance',[U('cabreton-cervera-del-rio-alhama','41.996744')])
m.desc('Iglesia de San Pedro (Ventas del Baño)','ecléctica del s. XX: fuera de alcance',[U('ventas-del-bano-cervera-del-rio-alhama')])
m.desc('Iglesia de Nuestra Señora del Rosario (Valverde)','del s. XX: fuera de alcance',[U('valverde-cervera-del-rio-alhama')])
rest(m);m.save()

# Cornago
KW='https://aytocornago.larioja.org/cornago/historia'
m=q(M('Cornago'),'Cornago');webr(m,KW);webr(m,'https://aytocornago.larioja.org/cornago/el-convento-de-nuestra-senora-de-campolapuente')
m.ok('Ermita San Blas','osm-n-9680721833',[U('cornago-ermita-de-san-blas')])
m.ok('Ermita Santa Catalina','osm-n-9680721819',[U('cornago-ermita-de-santa-catalina')])
m.ok('Iglesia San Pedro','osm-w-97235928',[U('cornago')])
m.corr('Q5757257','castillo de Cornago','la web municipal lo da de principios del s. XIII y el blog del XIV sobre otro del XII; la ficha solo tenía el XIII',[U('cornago-castillo'),KW],
 set={'segun':SG('Según algunas fuentes, se construyó a principios del s. XIII; según otras, el castillo actual es del s. XIV, levantado sobre otro del XII.','According to some sources, it was built in the early 13th century; according to others, the present castle dates from the 14th century, built on an earlier 12th-century one.','Selon certaines sources, il fut construit au début du XIIIe siècle ; selon d’autres, le château actuel date du XIVe siècle, bâti sur un autre du XIIe.')},
 datacion=D([13,14],'media',[U('cornago-castillo'),KW],'Castillo de planta cuadrangular con cuatro torres, en sillería: de principios del s. XIII según la web municipal; del XIV sobre otro del XII según el blog Por La Rioja'))
m.alta('puente-matadero-cornago','Puente del Matadero (Cornago)','puente',42.062925,-2.095123,[16],[],'media',[U('cornago-puente-del-matadero')],
 'Puente de finales del s. XVI (blog Por La Rioja). Coordenadas: centroide del puente OSM way/283874040 (bridge=yes), a 17 m del punto del blog.'+UNA,[osmc('way/283874040')],osm=['way/283874040'])
m.duda('Palacio de los Baroja','palacio del s. XVI según el blog, en la calleja Laurel, 1; la parcela catastral con esa dirección (4876509WM7547F) está a unos 125 m del punto del blog, así que no se puede confirmar el edificio',[U('cornago-palacio-de-los-baroja')])
m.duda('Ermita de Santa Ana','de finales del s. XVI según el blog; '+SIN,[U('cornago-ermita-de-santa-ana')])
m.duda('Ermita de San Sebastián','de finales del s. XVI según el blog; '+SIN,[U('cornago-ermita-de-san-sebastian')])
m.duda('Ermita de San Roque','de finales del s. XVI según el blog; '+SIN,[U('cornago-ermita-de-san-roque')])
m.duda('Ermita de la Piedad','el blog no da fecha (se asienta sobre un arco que pudo ser una puerta medieval); está en una parcela de uso religioso, pero sin datación no se puede fichar',[U('cornago-ermita-de-la-piedad')])
m.duda('Convento de Nuestra Señora de Campolapuente','fundado a mediados del s. XV según el blog y la web municipal; el punto cae en una parcela rústica («Convento») sin edificio en OSM ni uso catastral que lo confirme',[U('cornago-convento-de-nuestra-senora-de'),'https://aytocornago.larioja.org/cornago/el-convento-de-nuestra-senora-de-campolapuente'])
m.duda('Iglesia de San Antón (Valdeperillo)','del s. XVI con altar del XVII según el blog; el punto cae en un edificio OSM sin nombre (way/97235351) cuya parcela es de uso industrial según el Catastro',[U('valdeperillo-cornago')])
m.desc('Yacimiento paleontológico Los Cayos','yacimiento de icnitas: fuera de alcance',[U('cornago-yacimiento-paleontologico-los')])
m.desc('Nevero','nevero: tipo fuera de alcance',[U('cornago-nevero')])
rest(m);m.save()

# Igea
IW='https://aytoigea.larioja.org/arte/arquitectura-civil/palacio-del-marques-de-casa-torre'
IW2='https://aytoigea.larioja.org/arte/arquitectura-religiosa/iglesia-parroquial-de-la-asuncion'
m=q(M('Igea'),'Igea');webr(m,IW);webr(m,IW2)
m.ok('Ermita de San Roque','osm-w-1482732250',[U('igea-ermita-de-san-roque')])
m.ok('Ermita de Santa Ana','osm-w-526448408',[U('igea-ermita-de-santa-ana')])
m.ok('Ermita de la Vírgen del Pilar','osm-w-1482710557',[U('igea-ermita-de-la-virgen-del-pilar')])
m.ok('Iglesia de Nuestra Señora de la Asunción','osm-w-97238192',[U('igea-iglesia-de-la-asuncion'),IW2])
m.ok('Palacio del Marqués de Casa Torre','Q43117564',[U('igea-palacio-de-los-marqueses-de'),IW])
m.ok('Santuario de la Virgen del Villar','osm-w-1482710575',[U('igea-ermita-de-la-virgen-del-villar')])
m.alta('casa-plaza-minguella-23-igea','Casa de la plaza del Arzobispo Minguella, 23 (Igea)','casa_senorial',42.070977,-2.009664,[17],[],'media',[U('igea-casa-de-la-plaza-del-arzobispo')],
 'Casa de cuatro plantas, la primera de alabastro y mampostería y las demás de ladrillo, con escudo de Manuel Cruz González; todo del s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 2083214WM8528C (plaza Obispo Minguella, 23), la dirección que da el blog.'+UNA,[catc('2083214WM8528C','PZ OBISPO MINGUELLA 23')])
m.alta('casa-calle-iglesia-20-igea','Casa de la calle de la Iglesia, 20 (Igea)','casa_senorial',42.070802,-2.009127,[17,18],[],'media',[U('igea-casa-de-la-calle-de-la-iglesia-n3'),U('igea')],
 'Casa del s. XVII de tres plantas, la primera de mampostería y sillarejo y el resto de ladrillo, con escudo de alabastro del XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 2083401WM8528C (calle Iglesia, 20), la dirección que da el blog, a 17 m de su punto.'+UNA,[catc('2083401WM8528C','CL IGLESIA 20')])
m.duda('Puente medieval','el blog no da fecha ni descripción; el único elemento OSM cercano es la carretera Igea-Grávalos',[U('igea-puente-medieval')])
rest(m);m.save()

# Navajún (sin web municipal)
m=q(M('Navajún'),'Navajún');m.src('https://es.wikipedia.org/wiki/Navaj%C3%BAn','Wikipedia')
m.ok('Ermita de Santa María de Atisca','osm-w-1328912040',[U('navajun-ermita-de-santa-maria-de-atisca')])
m.ok('Iglesia de San Blas','osm-w-335145265',[U('navajun')],'coincide con la ficha, que ya recoge la discrepancia de fechas (s. XVI / s. XVII) en el campo «según»')
rest(m);m.save()

# Valdemadera (sin web municipal)
m=q(M('Valdemadera'),'Valdemadera');m.src('https://es.wikipedia.org/wiki/Valdemadera','Wikipedia')
m.corr('osm-w-100893504','Iglesia de Santa María de la Concepción','el blog la da construida entre los ss. XIII y XV, cuando se acabó; la ficha solo tenía XIII-XIV',[U('valdemadera')],
 datacion=D([13,14,15],'media',[U('valdemadera')],'Comprende desde el s. XIII hasta el XV, cuando se acabó; mampostería y sillería, torre de tres cuerpos con el último de ladrillo (blog Por La Rioja); origen a finales del XIII o en el XIV según un estudio de la Universidad de La Rioja',['románico']))
m.duda('Ermita de San Pelayo','del s. XVIII según el blog; '+SIN,[U('valdemadera-ermita-de-san-pelayo')])
rest(m);m.save()
