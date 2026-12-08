from t5_head import *
# Tanda 5 · comarca de Arnedo (2): Munilla, Muro de Aguas, Préjano, Quel, Santa Eulalia Bajera, Villarroya, Zarzosa

# Munilla
MW='https://aytomunilla.larioja.org/munilla/monumentos'
m=q(M('Munilla'),'Munilla');webr(m,MW)
m.ok('Crucero de Munilla','Q56190443',[U('munilla-crucero')])
m.ok('Iglesia de Santa María','osm-w-98668314',[U('munilla-iglesia-de-santa-maria'),MW])
m.alta('iglesia-san-vicente-munilla','Iglesia de San Vicente (San Vicente de Munilla)','iglesia',42.19720,-2.29815,[17],[],'media',[U('san-vicente-munilla-iglesia-de-san')],
 'Obra de finales del s. XVII en mampostería y sillarejo, hoy en ruinas (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 000405700WM57B, que contiene el punto del blog.'+UNA,[catc('000405700WM57B','DS MUNILLA 59')],ruinas=True,estado='En ruinas')
m.alta('ermita-virgen-arriba-san-vicente-munilla','Ermita de la Virgen de Arriba (San Vicente de Munilla)','ermita',42.197027,-2.297956,[17],[],'media',[U('san-vicente-munilla-ermita-de-la-virgen')],
 'Obra de mampostería y sillarejo del s. XVII, restaurada en 1991 (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/1329198532 (building=church), a 9 m del punto del blog.'+UNA,[osmc('way/1329198532')],osm=['way/1329198532'])
m.alta('iglesia-san-miguel-munilla','Iglesia de San Miguel (Munilla)','iglesia',42.188406,-2.299294,[16,17],[],'alta',[U('munilla-iglesia-de-san-miguel'),MW],
 'Iglesia de estilo Reyes Católicos de comienzos del s. XVI; torre y retablo mayor barrocos del XVII (blog Por La Rioja; la web municipal la da de principios del XVI). Coordenadas: centroide del edificio OSM way/98668352 (building=church), a 17 m del punto del blog, sobre la parcela catastral de uso religioso 7910502WM5771S (calle San Miguel, 2).',[osmc('way/98668352'),catc('7910502WM5771S','CL SAN MIGUEL 2')],osm=['way/98668352'])
m.alta('puente-munilla','Puente de Munilla','puente',42.187939,-2.295122,[15],[],'media',[U('munilla-puente')],
 'Puente de sillería del s. XV, de dos arcos (uno de medio punto y otro apuntado); un tercer arco se demolió hacia 1945-1950 (blog Por La Rioja). Coordenadas: centroide del puente OSM way/677053677 (bridge=yes), a 5 m del punto del blog.'+UNA,[osmc('way/677053677')],osm=['way/677053677'])
m.alta('ermita-dolores-san-vicente-munilla','Ermita de la Virgen de los Dolores (San Vicente de Munilla)','ermita',42.20004,-2.29586,[18],[],'baja',[U('san-vicente-munilla')],
 'El blog Por La Rioja cita obras de restauración en 1736 y una rehabilitación en 1996, sin dar la fecha de construcción. Coordenadas: centroide de la parcela catastral de uso religioso 000400100WM57B, que contiene el punto del blog. Confianza baja por la datación.',[catc('000400100WM57B','DS MUNILLA 3')])
m.alta('iglesia-asuncion-la-santa','Iglesia de la Asunción (La Santa)','iglesia',42.212964,-2.352557,[14,16],[],'media',[U('la-santa-munilla')],
 'Edificada en mampostería y sillarejo en el s. XIV y ampliada en el XVI (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/1329226373 (building=church), a 9 m del punto del blog, sobre la parcela catastral de uso religioso 001400100WM57C.'+UNA,[osmc('way/1329226373'),catc('001400100WM57C','DS MUNILLA 213')],osm=['way/1329226373'])
m.duda('Ermita de San Antonio (Ribamalguillo)','de finales del s. XVII o principios del XVIII según el blog; '+SIN,[U('ribamalguillo-munilla-ermita-de-san')])
m.duda('Iglesia de Santiago (Ribamalguillo)','de origen del s. XIII, reedificada en el XVI según el blog; '+SIN,[U('ribamalguillo-munilla')])
m.duda('Ermita de Santa Ana (La Santa)','de los ss. XIV-XVI según el blog; '+SIN,[U('la-santa-munilla-ermita-de-santa-ana')])
m.duda('Iglesia de Santa María (Peroblasco)','barroca del s. XVIII de la que solo queda la espadaña y algún muro según el blog; el punto cae en una parcela residencial y no hay ruinas en OSM',[U('peroblasco-munilla-iglesia-de-santa')])
m.duda('Puente de Peroblasco','puente del s. XV según el blog; el único elemento OSM cercano es la carretera (way/89992422) y la parcela del punto pertenece al término de Arnedillo según el Catastro',[U('peroblasco-munilla')])
m.duda('Ermita de la Soledad','barroca según el blog, sin fecha concreta; el punto cae en una parcela de uso deportivo y la iglesia más cercana en OSM está a 50 m',[U('munilla-ermita-de-la-soledad'),MW])
m.duda('Iglesia de Santa Lucía (Antoñanzas)','«podría ser» del s. XVII según el blog; el Catastro no devuelve parcela en el punto y no hay edificio en OSM',[U('antonanzasmunilla')])
m.duda('Iglesia de la Magdalena (La Monjía)','de los ss. XVI-XVIII según el blog; '+SIN,[U('la-monjia-munilla')])
m.desc('Fuente','fuente de 1894: fuera de alcance',[U('munilla-fuente')])
m.desc('Nevero','nevero: tipo fuera de alcance',[U('munilla-nevero')])
m.desc('Ermita de Santo Tomás','dejó de ser ermita hacia 1800 y hoy es una residencia transformada: no se conserva como edificio religioso',[U('munilla-ermita-de-santo-tomas')])
m.desc('Ermita de Peñalavieja','hornacina excavada en la roca: no es un edificio',[U('munilla-ermita-de-penalavieja')])
rest(m);m.save()

# Muro de Aguas
MA='https://aytomurodeaguas.larioja.org/muro-de-aguas/arte'
m=q(M('Muro de Aguas'),'Muro de Aguas');webr(m,MA)
m.ok('Antigua iglesia (castillo)','osm-w-82648417',[U('muro-de-aguas-iglesia-de-santa-maria')])
m.ok('Ermita de San Millán','osm-w-40854389',[U('muro-de-aguas-ermita-de-san-millan'),MA])
m.ok('Ermita del Santo Cristo de Ambas Aguas','osm-w-82413376',[U('ambas-aguas-muro-de-aguas-ermita-del')])
m.ok('Fortaleza','osm-w-82648420',[U('muro-de-aguas-torre-fuerte')])
m.ok('Iglesia de Ambas Aguas','osm-w-82414020',[U('ambas-aguas-muro-de-aguas-iglesia-de')])
m.ok('Iglesia de Nuestra Señora de la Asunción','osm-w-82650451',[U('muro-de-aguas-iglesia-de-santa-maria-de'),MA])
m.ok('Rollo de Muro de Aguas','Q56190465',[U('muro-de-aguas-rollo')])
m.corr('Q56190455','Crucero de Muro de Aguas','el blog fecha el templete que lo cubre en 1751-1752; la ficha solo tenía el s. XVI de la inscripción de la cruz',[U('muro-de-aguas-crucero')],
 datacion=D([16,18],'media',[U('muro-de-aguas-crucero')],'Cruz con la inscripción «P. Sáenz de Muro me hizo. Año 1572»; el templete de planta rectangular que la cubre se construyó en 1751-1752 (blog Por La Rioja)'))
m.alta('puente-ambas-aguas','Puente de Ambas Aguas (Muro de Aguas)','puente',42.120625,-2.164972,[14,15],[],'media',[U('ambas-aguas-muro-de-aguas-puente')],
 'Puente de un arco de medio punto de 14 m de luz, en sillería y mampostería, de los ss. XIV-XV; unía Ambas Aguas con Perillo (blog Por La Rioja). Coordenadas: centroide del puente OSM way/37379153 (bridge=yes), a 6 m del punto del blog.'+UNA,[osmc('way/37379153')],osm=['way/37379153'])
m.desc('Fuente','fuente reconstruida en 1902: tipo fuera de alcance',[U('muro-de-aguas-fuente')])
rest(m);m.save()

# Préjano
m=q(M('Préjano'),'Préjano');web(m,'https://www.prejano.org/visitar-prejano/',True)
m.ok('Castillo de Préjano','Q44387580',[U('castillo-calle-solana-n-14-42')])
m.ok('Crucero de Préjano','Q56190510',[U('prejano-crucero')])
m.ok('Ermita de Santa Marina','osm-w-759654522',[U('prejano-ermita-de-santa-marina')])
m.ok('Iglesia de San Esteban','osm-w-50211888',[U('prejano-iglesia-de-san-esteban')])
m.ok('Iglesia de San Miguel','osm-w-50211449',[U('prejano-iglesia-de-san-miguel')])
m.duda('Palacio de los Samaniego','casa del s. XVIII según el blog, que da la calle (Preciados) pero no el número; el punto cae en la parcela de la calle Preciados, 10 (7809606WM6770N) sin forma de confirmar que sea esa casa',[U('prejano-palacio-de-los-samaniego')])
m.duda('Ermita de Santiago y hospital de Santo Tomás','del s. XVI según el blog, que no da coordenadas',[U('prejano-ermita-de-santiago-y-hospital')])
m.desc('Trujal','trujal de 1752: instalación industrial, tipo fuera de alcance',[U('prejano')])
rest(m);m.save()

# Quel
m=q(M('Quel'),'Quel');web(m,'https://quel.org/turismo-y-festejos/',True)
m.ok('Castillo de Quel','Q10861801',[U('quel-castillo')])
m.ok('Iglesia el Salvador','osm-w-645707007',[U('quel-iglesia-de-el-salvador')])
m.alta('ermita-cristo-quel','Ermita del Santo Cristo de la Transfiguración (Quel)','ermita',42.22194,-2.05218,[18],['barroco'],'alta',[U('quel-ermita-del-cristo-de-la'),'https://quel.org/turismo-y-festejos/'],
 'Ermita barroca de ladrillo del s. XVIII, de una nave de cinco tramos y cabecera ochavada (blog Por La Rioja); la web municipal la cita como escenario de la fiesta del Pan y Queso. Coordenadas: centroide de la parcela catastral de uso religioso 002400900WM77F («Ermita»), que contiene el punto del blog.',[catc('002400900WM77F','Polígono 10 ERMITA')])
m.desc('Monumento a la fiesta del Pan y el Queso','monumento actual: fuera de alcance',[U('quel-monumento-la-fiesta-del-pan-y-el')])
m.desc('Monumento a Bretón de los Herreros','monumento actual: fuera de alcance',[U('quel-monumento-breton-de-los-herreros')])
rest(m);m.save()

# Santa Eulalia Bajera
SE='https://aytosantaeulaliabajera.larioja.org/santa-eulalia-bajera/arte-y-monumentos'
m=q(M('Santa Eulalia Bajera'),'Santa Eulalia Bajera');webr(m,SE)
m.desc('Iglesia de la Virgen Blanca','de principios del s. XIX, sobre otra anterior (blog Por La Rioja y web municipal): fuera de alcance',[U('santa-eulalia-bajera'),SE])
m.save()

# Villarroya
m=q(M('Villarroya'),'Villarroya');webr(m,'https://www.villarroya.es/arte/')
m.ok('iglesia de San Juan Bautista','Q131430102',[U('villarroya'),'https://www.villarroya.es/arte/'])
rest(m);m.save()

# Zarzosa
ZW='https://aytozarzosa.larioja.org/zarzosa/patrimonio'
m=q(M('Zarzosa'),'Zarzosa');webr(m,ZW)
m.corr('osm-w-1329243611','Ermita de Canalejas','el blog la da realizada en el s. XVII y rehecha en el XVIII, con retablo mayor de 1782; la ficha solo tenía el XVIII',[U('zarzosa-ermita-de-canalejas-nueva'),U('zarzosa-ermita-de-canalejas')],
 datacion=D([17,18],'media',[U('zarzosa-ermita-de-canalejas-nueva')],'Nave de cinco tramos de mampostería y sillarejo, realizada en el s. XVII y rehecha en el XVIII; retablo mayor de 1782 (blog Por La Rioja)',['barroco']))
m.alta('iglesia-santa-maria-villar-zarzosa','Iglesia de Santa María del Villar (Zarzosa)','iglesia',42.182203,-2.342508,[16],[],'alta',[U('zarzosa-iglesia-de-santa-maria-del'),ZW],
 'Iglesia del s. XVI (web municipal y blog Por La Rioja). Coordenadas: centroide del edificio OSM way/102218211 («Iglesia Santa Maria del Villar»), a 9 m del punto del blog, sobre la parcela catastral 4304701WM5740S.',[osmc('way/102218211'),catc('4304701WM5740S','Zarzosa')],osm=['way/102218211'])
m.desc('Oratorio de Nuestra Señora de las Angustias','«parece obra actual» según el blog: fuera de alcance',[U('zarzosa-oratorio-de-nuestra-senora-de')])
rest(m);m.save()
