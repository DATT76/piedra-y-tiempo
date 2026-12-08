from t4_head import *
# Camero Nuevo (2): Torrecilla, Viguera, Villanueva, Villoslada

# Torrecilla en Cameros
m=q(M('Torrecilla en Cameros'),'Torrecilla en Cameros');web(m,'https://aytotorrecillaencameros.larioja.org/',True,NOWEB);webr(m,'https://aytotorrecillaencameros.larioja.org/turismo/70-ermita-de-san-pedro')
for n,i,s in [('Ermita San Lázaro','osm-n-3741076928','torrecilla-en-cameros-ermita-de-san_26'),('Ermita de Nuestra Señora de Tómalos','osm-w-328257079','torrecilla-en-cameros-ermita-de-la'),
 ('Ermita de San Andrés','Q43115597',('torrecilla-en-cameros-ermita-de-san','42.2526')),('Ermita de San Antón','osm-w-514740730','torrecilla-en-cameros-iglesia-de-san'),
 ('Ermita de San Pedro','Q43116127',('torrecilla-en-cameros-ermita-de-san','42.2578')),('Ermita de Santa Águeda','osm-w-101816935','torrecilla-en-cameros-ermita-de-santa'),
 ('Iglesia Parroquial de San Martín','osm-n-3741076789','torrecilla-en-cameros-iglesia-de-san_26'),('Iglesia de Nuestra Señora de las Vegas','osm-w-370403997','torrecilla-en-cameros-iglesia-de-las')]:
    m.ok(n,i,[U(*s) if isinstance(s,tuple) else U(s)])
m.ok('Palacio de los Condes de Superunda (Casona de los Manso de Velasco)','osm-n-5014966796',[U('torrecilla-en-cameros-palacio-del-conde'),U('torrecilla-en-cameros')],'el blog trae el palacio y la casona de los Manso de Velasco como dos entradas del mismo edificio')
m.alta('puente-torrecilla','Puente de Barruelo (Torrecilla en Cameros)','puente',42.255185,-2.629636,[16],[],'media',[U('torrecilla-en-cameros-puente')],
 'Puente del s. XVI, dañado por las riadas de 1739 y 1762 (blog Por La Rioja). Coordenadas: centroide del elemento OSM way/514828755 («Puente de Barruelo», historic=yes), a 22 m del punto del blog.'+UNA,[osmc('way/514828755')],osm=['way/514828755'])
m.desc('Estatua del Sagrado Corazón','escultura de 1952: fuera de alcance',[U('torrecilla-en-cameros-estatua-del')])
m.save()

# Viguera (incluye la Hermedaña, que el blog trae en Sorzano)
m=q(M('Viguera'),'Viguera');web(m,'https://aytoviguera.larioja.org/',True,NOWEB);webr(m,'https://aytoviguera.larioja.org/descubre-viguera/iglesia-parroquial-de-la-asuncion')
m.alta('puente-medieval-viguera','Puente medieval (Viguera)','puente',42.31141,-2.54606,[16],[],'media',[U('viguera-puente-medieval')],
 'Puente de tres arcos del s. XVI (blog Por La Rioja). Coordenadas: centroide del tramo de puente OSM way/276197904 («Puente medieval», bridge=yes), a 8 m del punto del blog.'+UNA,[osmc('way/276197904')],osm=['way/276197904'])
m.duda('Puente de la Central','el blog lo da como otro puente del s. XVI, de cuatro arcos, a 18 m de su punto del Puente medieval; los dos puntos caen junto al mismo tramo OSM (way/276197904) y no se puede separar uno de otro',[U('viguera-puente-de-la-central')])
m.alta('iglesia-asuncion-castanares','Iglesia de la Asunción (Castañares de las Cuevas, Viguera)','iglesia',42.30956,-2.55513,[16],[],'media',[U('castanares-de-las-cuevas-viguera','42.3095')],
 'Iglesia del s. XVI en la aldea de Castañares de las Cuevas (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 6644801WM3864S, que contiene el punto del blog.'+UNA,[catc('6644801WM3864S','Castañares de las Cuevas')])
m.corr('Q52850976','Castillo de Castañares de las Cuevas','las coordenadas de la ficha caían a 1,8 km del castillo; se toman las del elemento OSM node/3090770948 («Cueva-Castillo de Castañares», ruinas), a 9 m del punto del blog (castillo cueva de los Moros, ss. XII-XIV: coincide)',[U('castanares-de-las-cuevas-viguera','42.3120'),'https://www.openstreetmap.org/node/3090770948'],
 set={'lat':42.312111,'lon':-2.556641})
m.alta('ermita-hermedana-viguera','Ermita de la Hermedaña (Viguera)','ermita',42.325137,-2.597079,[14],[],'baja',[U('sorzano-hermita-de-la-hermedana')],
 'Ermita de fecha desconocida, anterior a 1398, cuando se celebró en ella un acuerdo de pastos; hacia 1836 se hundió la cubierta (blog Por La Rioja, que la trae en Sorzano). Coordenadas: elemento OSM node/11642951684 («Ermita de La Hermedaña»), a 10 m del punto del blog, dentro del término de Viguera según Catastro. Una sola fuente y datación por una sola mención documental.',[osmc('node/11642951684')],osm=['node/11642951684'],ruinas=True,estado='En ruinas')
m.desc('Ermita de la Virgen del Rosario','reedificada sobre una ermita de 1700 y reconstruida en 1890 según el blog: la obra actual queda fuera de alcance',[U('viguera-ermita-de-la-virgen-del-rosario')])
m.desc('Ermita de Santa Lucía (Panzares)','obra del s. XVI reconstruida en 1968 según el blog: la obra actual queda fuera de alcance',[U('panzares-viguera')])
m.desc('Chorrón de Viguera','paraje natural: fuera de alcance',[U('viguera-chorron-de-viguera')])
m.corr('Q43078786','Iglesia Parroquial de Nuestra Señora de la Asunción','la web municipal añade obras del s. XVII (capilla del primer tramo y cuerpo bajo de la torre); la ficha tenía XVI y XVIII',[U('viguera-iglesia-de-la-asuncion'),'https://aytoviguera.larioja.org/descubre-viguera/iglesia-parroquial-de-la-asuncion'],
 datacion=D([16,17,18],'alta',['https://aytoviguera.larioja.org/descubre-viguera/iglesia-parroquial-de-la-asuncion',U('viguera-iglesia-de-la-asuncion')],'Iniciada a comienzos del s. XVI; capilla del primer tramo de la Epístola y cuerpo bajo de la torre del XVII, cuerpos altos de ladrillo del XVIII, cuando también se rehicieron la cabecera y el presbiterio (web municipal)'))
m.ok('San Esteban de Viguera','Q85877488',[U('viguera-ermita-de-san-esteban')])
m.ok('Ermita de San Marcos','osm-n-5007358780',[U('viguera-ermita-de-san-marcos')])
rest(m)
m.save(nota='la Ermita de la Hermedaña, que el blog trae en Sorzano (duda de la tanda 3), cae en el término de Viguera y se da de alta aquí')

# Villanueva de Cameros
m=q(M('Villanueva de Cameros'),'Villanueva de Cameros');web(m,'https://aytovillanuevadecameros.larioja.org/',True,NOINF);webr(m,'https://aytovillanuevadecameros.larioja.org/villanueva-de-cameros/28-historia',NOINF)
m.alta('ermita-san-miguel-villanueva','Ermita de San Miguel (Villanueva de Cameros)','ermita',42.167798,-2.651166,[18],[],'media',[U('villanueva-de-cameros-ermita-de-san','42.1677')],
 'Ermita del s. XVIII (blog Por La Rioja). Coordenadas: centroide del elemento OSM way/101815205 (historic=wayside_shrine), a 7 m del punto del blog, que cae en la parcela catastral de uso religioso 8960301WM2686S.'+UNA,[osmc('way/101815205'),catc('8960301WM2686S','Villanueva de Cameros')],osm=['way/101815205'])
m.alta('ermita-san-anton-villanueva','Ermita de San Antón (Villanueva de Cameros)','ermita',42.16626,-2.65053,[16],[],'media',[U('villanueva-de-cameros-ermita-de-san','42.1662')],
 'Ermita del s. XVI con crucero de 1535 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 9085303WM2698N, que contiene el punto del blog.'+UNA,[catc('9085303WM2698N','Villanueva de Cameros')])
m.alta('iglesia-san-martin-villanueva','Iglesia de San Martín (Villanueva de Cameros)','iglesia',42.16927,-2.64960,[16],[],'media',[U('villanueva-de-cameros-iglesia-de-san')],
 'Iglesia de mediados del s. XVI (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 9080901WM2698S, que contiene el punto del blog.'+UNA,[catc('9080901WM2698S','Villanueva de Cameros')])
m.alta('puente-chico-villanueva','Puente Chico (Villanueva de Cameros)','puente',42.166988,-2.651181,[18],[],'media',[U('villanueva-de-cameros-puente-chico')],
 'Puente del s. XVIII sobre el arroyo de los Albercos (blog Por La Rioja). Coordenadas: elemento OSM node/11903889071 (historic=puente, «Puente Chico sobre el arroyo de los Albercos»), a 5 m del punto del blog.'+UNA,[osmc('node/11903889071')],osm=['node/11903889071'])
m.alta('ermita-lollano-villanueva','Ermita de Lollano (Villanueva de Cameros)','ermita',42.148017,-2.66316,[18],[],'media',[U('villanueva-de-cameros-ermita-de-lollano')],
 'Ermita del s. XVIII (blog Por La Rioja). Coordenadas: elemento OSM node/11258270733 («De Lollano», historic=wayside_shrine), a 12 m del punto del blog.'+UNA,[osmc('node/11258270733')],osm=['node/11258270733'])
m.ok('Ermita de Nuestra señora de los Nogales','osm-w-101815347',[U('villanueva-de-cameros-ermita-de-la')])
m.ok('iglesia de Santa María del Valle (Aldeanueva de Cameros)','Q126708772',[U('aldeanueva-de-cameros-villanueva-de_60')])
m.duda('Ermita de El Hoyo','el elemento OSM más cercano está a 45 m del punto del blog; no se puede confirmar la ubicación',[U('villanueva-de-cameros-ermita-de-el-hoyo')])
m.duda('Ermita de Santa Ana (Aldeanueva de Cameros)','rehecha en 1775-1778 según el blog; el punto cae en una parcela rústica de uso agrario sin edificio en OSM',[U('aldeanueva-de-cameros-villanueva-de','42.1436')])
m.duda('Puente (Aldeanueva de Cameros)','s. XVI según el blog; '+SIN,[U('aldeanueva-de-cameros-villanueva-de','42.1446')])
m.duda('Escuelas (Aldeanueva de Cameros)','de finales del s. XVIII según el blog, que no da dirección; el punto cae en la parcela residencial de la calle Iglesias, 6 (1661401WM3616S) y no hay forma de confirmar que sea ese edificio',[U('aldeanueva-de-cameros-villanueva-de_21')])
m.desc('Antiguas escuelas','edificio de 1859: fuera de alcance',[U('villanueva-de-cameros-antiguas-escuelas')])
m.save()

# Villoslada de Cameros
VW='https://villosladadecameros.org/historia-arte-villoslada'
m=q(M('Villoslada de Cameros'),'Villoslada de Cameros');web(m,VW,True)
m.alta('iglesia-sagrario-villoslada','Iglesia de Nuestra Señora del Sagrario (Villoslada de Cameros)','iglesia',42.11378,-2.67283,[16,17],[],'media',[U('villoslada-de-cameros-iglesia-del'),VW],
 'Iglesia de una nave con yeserías; el blog la da como obra renacentista de hacia 1560 y la web municipal como construida en el s. XVII aprovechando los muros de una iglesia románica de los ss. XI-XII. Coordenadas: centroide de la parcela catastral 7226901WM2672N (plaza de la Iglesia, 1, la dirección del blog), a 1 m del punto del blog.',[catc('7226901WM2672N','PZ LA IGLESIA 1')],
 segun=SG('Según algunas fuentes, es obra renacentista de hacia 1560; según otras, se construyó en el s. XVII sobre los muros de una iglesia románica de los ss. XI-XII.','According to some sources, it is a Renaissance building from around 1560; according to others, it was built in the 17th century on the walls of an 11th-12th-century Romanesque church.','Selon certaines sources, c’est un édifice Renaissance des environs de 1560 ; selon d’autres, il fut construit au XVIIe siècle sur les murs d’une église romane des XIe-XIIe siècles.'))
m.alta('Q111940358','Casa consistorial, antigua casa de los López Montenegro (Villoslada de Cameros)','casa_senorial',42.11304,-2.67317,[17,18],[],'media',[U('villoslada-de-cameros-ayuntamiento'),VW],
 'Casa de la familia López Montenegro, con ventana renacentista en esquina con parteluz; hoy ayuntamiento (Wikidata Q111940358, que estaba fuera por no tener fecha). El blog la da del s. XVII y la web municipal del XVIII. Coordenadas: centroide de la parcela catastral 7326301WM2672N (calle Francisco Zabala, 2, la dirección del blog), a 2 m del punto del blog.',[catc('7326301WM2672N','CL FRANCISCO ZABALA 2')],wikidata='Q111940358',
 segun=SG('Según algunas fuentes, se construyó en el s. XVII; según otras, en el XVIII.','According to some sources, it was built in the 17th century; according to others, in the 18th.','Selon certaines sources, elle fut construite au XVIIe siècle ; selon d’autres, au XVIIIe.'))
m.alta('puente-villoslada','Puente (Villoslada de Cameros)','puente',42.11254,-2.672996,[16,18],[],'media',[U('villoslada-de-cameros-puente'),VW],
 'Puente de seis arcos de medio punto y 97 m de longitud, del s. XVI restaurado en el XVIII según el blog; la web municipal lo llama puente medieval. Coordenadas: centroide del tramo de puente OSM way/692939996 (bridge=yes), a 5 m del punto del blog.',[osmc('way/692939996')],osm=['way/692939996'],
 segun=SG('Según algunas fuentes, es un puente medieval; según otras, del s. XVI restaurado en el XVIII.','According to some sources, it is a medieval bridge; according to others, it dates from the 16th century and was restored in the 18th.','Selon certaines sources, c’est un pont médiéval ; selon d’autres, il date du XVIe siècle et fut restauré au XVIIIe.'))
m.alta('casa-san-miguel-11-villoslada','Casa solariega de la calle San Miguel, 11 (Villoslada de Cameros)','casa_senorial',42.11454,-2.67254,[16,17],[],'baja',[U('villoslada-de-cameros-casa-solariega_29')],
 'Casa solariega de los ss. XVI-XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 7227503WM2672N (calle San Miguel, 11, la dirección del blog). Una sola fuente y datación aproximada.',[catc('7227503WM2672N','CL SAN MIGUEL 11')])
m.alta('casa-san-miguel-12-villoslada','Casa solariega de la calle San Miguel, 12 (Villoslada de Cameros)','casa_senorial',42.11461,-2.67190,[18],[],'media',[U('villoslada-de-cameros-casa-solariega')],
 'Casa solariega del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 7227902WM2672N (calle San Miguel, 12, la dirección del blog).'+UNA,[catc('7227902WM2672N','CL SAN MIGUEL 12')])
m.alta('ermita-san-roque-villoslada','Ermita de San Roque (Villoslada de Cameros)','ermita',42.11195,-2.67166,[17],[],'media',[U('villoslada-de-cameros-ermita-de-san_71')],
 'Ermita del s. XVII (blog Por La Rioja; el párrafo de la web municipal sobre San Roque repite el de la ermita de Lomos de Orios). Coordenadas: centroide de la parcela catastral de uso religioso 7324901WM2672S, que contiene el punto del blog.'+UNA,[catc('7324901WM2672S','Villoslada de Cameros')])
m.ok('Ermita de San Pedro','osm-w-551680010',[U('villoslada-de-cameros-ermita-de-san_29'),VW],'hoy panteón familiar según la web municipal')
m.corr('osm-w-551675443','Ermita de Santa María','la web municipal dice que está en ruinas (la ficha no lo indicaba)',[VW,U('villoslada-de-cameros-ermita-de-santa')],set={'ruinas':True,'estado':'En ruinas'})
m.corr('osm-w-152038474','Ermita de la Virgen de Lomos de Orios','el blog la da del s. XVII (con retablo rococó de 1770) y la web municipal del XVIII',[U('villoslada-de-cameros-ermita-de-lomos'),VW],
 set={'segun':SG('Según algunas fuentes, se construyó en el s. XVII; según otras, en el XVIII.','According to some sources, it was built in the 17th century; according to others, in the 18th.','Selon certaines sources, elle fut construite au XVIIe siècle ; selon d’autres, au XVIIIe.')},
 datacion=D([17,18],'media',[U('villoslada-de-cameros-ermita-de-lomos'),VW],'s. XVII según el blog Por La Rioja (retablo de 1770); s. XVIII según la web municipal'))
m.duda('Hostal Hoyos de Iregua','casa de comienzos del s. XVIII con escudo de los Ochoa de Tejada (blog y web municipal); el blog no da dirección y el punto cae en la parcela de la calle Francisco Zabala, 10, sin uso catastral que lo confirme',[U('villoslada-de-cameros-hostal-hoyos-de'),VW])
m.duda('Casa de Fray Sebastián','casa del s. XVI según el blog, que no da dirección; el punto cae en la parcela industrial de la calle San Miguel, 1',[U('villoslada-de-cameros-casa-de-fray')])
m.duda('Real Fábrica de Telas','fábrica del s. XVII, en ruinas (blog y web municipal); la parcela de la calle San Roque, 4 es de uso industrial. No se da de alta: es el mismo caso que la Real Fábrica de Paños de Ezcaray, que sigue fuera por decisión del usuario',[U('villoslada-de-cameros-real-fabrica-de'),VW])
m.desc('Ermita de San Miguel','reconstruida en el s. XX según el blog (hoy panteón según la web): la obra actual queda fuera de alcance',[U('villoslada-de-cameros-ermita-de-san'),VW])
m.desc('Fuente Chilena','fuente de 1912: fuera de alcance',[U('villoslada-de-cameros-fuente-chilena')])
m.save()
