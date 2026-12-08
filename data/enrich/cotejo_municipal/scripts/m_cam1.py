from t4_head import *
# Camero Nuevo (1): Almarza, El Rasillo, Gallinero, Lumbreras, Nestares, Nieva, Ortigosa, Pinillos, Pradillo

# Almarza de Cameros
m=q(M('Almarza de Cameros'),'Almarza de Cameros');web(m,'https://aytoalmarzadecameros.larioja.org/',True,NOWEB);webr(m,'https://aytoalmarzadecameros.larioja.org/turism02/arte')
m.alta('ermita-santiago-almarza','Ermita de Santiago (Almarza de Cameros)','ermita',42.222081,-2.589371,[16,17],[],'media',[U('almarza-de-cameros-ermita-de-santiago')],
 'Ermita de los ss. XVI y XVII (blog Por La Rioja). Coordenadas: elemento OSM node/12695333762 («Ermita de Santiago», historic=wayside_shrine), a 2 m del punto del blog.'+UNA,[osmc('node/12695333762')],osm=['node/12695333762'])
m.alta('iglesia-campillo-almarza','Iglesia de Nuestra Señora del Campillo (Almarza de Cameros)','iglesia',42.21588,-2.59789,[16],[],'media',[U('almarza-de-cameros')],
 'Templo del s. XVI (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 3340002WM3734S (calle Barrus, 1), que contiene el punto del blog, dentro del edificio OSM way/523812156.'+UNA,[catc('3340002WM3734S','CL BARRUS 1'),osmc('way/523812156')],osm=['way/523812156'])
m.duda('Ermita de Nuestra Señora del Valle','barroca del s. XVIII según el blog, con imagen del XV; el punto cae en una parcela rústica (26012A00300575) sin edificio en OSM ni uso catastral que confirme la ermita (la web municipal también la da del s. XVIII, sin ubicación precisa)',[U('almarza-de-cameros-ermita-de-nuestra')])
m.desc('Fuente','fuente fechada en el s. XIX (1860): fuera de alcance',[U('almarza-de-cameros-fuente')])
m.save()

# El Rasillo de Cameros (sin web municipal)
m=q(M('El Rasillo de Cameros'),'El Rasillo de Cameros');m.src('https://es.wikipedia.org/wiki/El_Rasillo_de_Cameros','Wikipedia')
m.ok('Iglesia de Nuestra Señora de las Eras','osm-w-100218750',[U('el-rasillo-de-cameros')])
m.alta('ermita-san-mames-el-rasillo','Ermita de San Mamés (El Rasillo de Cameros)','ermita',42.192233,-2.704282,[12],['románico'],'baja',[U('el-rasillo-de-cameros-ermita-de-san'),'https://es.wikipedia.org/wiki/El_Rasillo_de_Cameros'],
 'Ermita románica cuyo templo inicial es del s. XII; se reconstruyó en el s. XIX (1815) conservando la planta y algunos elementos del alzado (blog Por La Rioja y Wikipedia). Coordenadas: elemento OSM node/11919628548 («Ermita de San Mamés»), a 10 m del punto del blog, que cae en la parcela catastral de uso religioso 26122A00200034. Confianza baja por la reconstrucción.',[osmc('node/11919628548'),catc('26122A00200034','Polígono 2 Parcela 34')],osm=['node/11919628548'])
m.desc('Horno doméstico','horno de arquitectura popular sin fecha: fuera de alcance',[U('el-rasillo-de-cameros-horno-domestico')])
m.desc('Fuente de la Plaza','fuente fechada en 1882: fuera de alcance',[U('el-rasillo-de-cameros-fuente-de-la-plaza')])
m.save()

# Gallinero de Cameros
m=q(M('Gallinero de Cameros'),'Gallinero de Cameros');web(m,'https://www.gallinerodecameros.es/',True,NOWEB);webr(m,'https://www.gallinerodecameros.es/monumentos/');webr(m,'https://www.gallinerodecameros.es/casa-nobiliar/')
m.alta('iglesia-asuncion-gallinero','Iglesia de la Asunción (Gallinero de Cameros)','iglesia',42.17207,-2.61791,[16],[],'media',[U('gallinero-de-cameros-iglesia-de-la')],
 'Iglesia del s. XVI (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 1691402WM3619S (calle Real, 2), que contiene el punto del blog.'+UNA,[catc('1691402WM3619S','CL REAL 2')])
m.duda('Palacio de los González de Tejada','casa de 1699 según el blog, que no da dirección; el punto cae junto a la parcela de la calle Real, 15 (1791007WM3619S) y no hay forma de confirmar que sea ese edificio. La web municipal la identifica con la «Casa del Capellán», a la entrada del pueblo, edificada por José González de Tejada, obispo de Durango, pero tampoco da dirección',[U('gallinero-de-cameros'),'https://www.gallinerodecameros.es/casa-nobiliar/'])
m.desc('Ermita de la Virgen de la Cuesta','reconstruida en 1848: la obra actual queda fuera de alcance',[U('gallinero-de-cameros-ermita-de-la')])
m.desc('Fuente','fuente de 1885: fuera de alcance',[U('gallinero-de-cameros-fuente')])
m.save()

# Lumbreras de Cameros: el conjunto de datos lo llamaba «Lumbreras» (Camero Viejo); el Excel dice «Lumbreras de Cameros» (Camero Nuevo)
LU={'municipio':'Lumbreras de Cameros','comarca':'Camero Nuevo'}
MOT='municipio y comarca según el Excel: «Lumbreras de Cameros», Camero Nuevo (la ficha decía «Lumbreras», Camero Viejo)'
m=q(M('Lumbreras de Cameros'),'Lumbreras');web(m,'https://aytolumbrerasdecameros.larioja.org/',True,NOWEB);webr(m,'https://aytolumbrerasdecameros.larioja.org/lumbreras/patrimonio-cultural')
m.corr('osm-w-98656247','Iglesia Parroquial de San Bartolomé',MOT,[U('lumbreras-iglesia-de-san-bartolome')],set=LU)
m.corr('osm-n-14245151601','Ermita de la Luz',MOT,[U('lumbreras-ermita-de-la-virgen-de-la-luz')],set=LU)
m.corr('Q56190391','Rollo o crucero',MOT,[U('lumbreras-crucero')],set=LU)
m.corr('Q56190402','Torre fuerte de Lumbreras',MOT+'; la web municipal la da construida posiblemente a comienzos del s. XV (la ficha solo tenía el XIV)',[U('lumbreras'),'https://aytolumbrerasdecameros.larioja.org/lumbreras/patrimonio-cultural'],set=dict(LU,segun=SG('Según algunas fuentes, es del s. XIV; según otras, se construyó posiblemente a comienzos del XV.','According to some sources, it dates from the 14th century; according to others, it was possibly built in the early 15th century.','Selon certaines sources, elle date du XIVe siècle ; selon d’autres, elle fut probablement construite au début du XVe.')),
 datacion=D([14,15],'media',['https://aytolumbrerasdecameros.larioja.org/lumbreras/patrimonio-cultural'],'Torre de planta cuadrangular de sillarejo con contrafuertes circulares en las esquinas, construida posiblemente a comienzos del s. XV según la web municipal; el señorío de Lumbreras se concedió en 1366'))
m.corr('osm-w-238488371','Ermita de San Martín',MOT+'; el blog la da de finales del s. XVI o principios del XVII (la ficha solo tenía el XVII)',[U('lumbreras-ermita-de-san-martin')],set=LU,
 datacion=D([16,17],'media',[U('lumbreras-ermita-de-san-martin')],'Obra de finales del s. XVI o principios del XVII (blog Por La Rioja)'))
m.corr('osm-r-3215047','Ermita de La Virgen de la Torre',MOT+'; la ficha la daba como barroca del s. XVII y el blog del XVIII',[U('lumbreras-ermita-de-la-torre')],
 set=dict(LU,segun=SG('Según algunas fuentes, es obra barroca del s. XVII; según otras, del s. XVIII.','According to some sources, it is a 17th-century Baroque building; according to others, it dates from the 18th century.','Selon certaines sources, c’est un édifice baroque du XVIIe siècle ; selon d’autres, il date du XVIIIe siècle.')),
 datacion=D([17,18],'media',[U('lumbreras-ermita-de-la-torre')],'Barroca del s. XVII según la ficha; del XVIII según el blog Por La Rioja'))
m.alta('casa-meliton-herrero-31-lumbreras','Casa de la calle Melitón Herrero, 31 (Lumbreras de Cameros)','casa_senorial',42.10470,-2.62122,[18],[],'media',[U('calle-meliton-herrero-n-31-calle')],
 'Casa del s. XVIII, hoy museo etnográfico (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 1416304WM3611N (calle Melitón Herrero, 31, la dirección del blog), que contiene el punto del blog, dentro del edificio OSM way/98656285.'+UNA,[catc('1416304WM3611N','CL MELITON HERRERO 31'),osmc('way/98656285')],osm=['way/98656285'])
m.alta('iglesia-san-juan-el-horcajo','Iglesia de San Juan Bautista (El Horcajo, Lumbreras de Cameros)','iglesia',42.123616,-2.596957,[17],[],'media',[U('el-horcajo-lumbreras')],
 'Iglesia del s. XVII en la aldea de El Horcajo (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/533251786 (building=church), a 9 m del punto del blog, que cae en la parcela catastral de uso religioso 001401200WM36C.'+UNA,[osmc('way/533251786'),catc('001401200WM36C','El Horcajo')],osm=['way/533251786'])
m.duda('Ermita del Santo Cristo','s. XVII según el blog; el punto cae en la parcela de la calle Vallejuelo, 18, de uso almacén, sin edificio religioso en OSM',[U('lumbreras-ermita-del-santo-cristo')])
m.duda('Iglesia de San Andrés (aldea de San Andrés)','gótica de los ss. XIV-XV según el blog; el punto cae en una parcela de suelo sin edificar y no hay edificio en OSM que lo confirme (la web municipal la da también gótica del XIV o XV, con torre y sacristía del XVII)',[U('san-andres-lumbreras'),'https://aytolumbrerasdecameros.larioja.org/lumbreras/patrimonio-cultural'])
m.save(nota='encaje con el Excel: el municipio figuraba como «Lumbreras» (Camero Viejo, asignación manual en build.py); se corrige a «Lumbreras de Cameros» (Camero Nuevo) en las 6 fichas')

# Nestares
m=q(M('Nestares'),'Nestares');web(m,'https://aytonestares.larioja.org/',True,NOINF)
m.corr('osm-w-99084731','Iglesia de San Martín','el blog añade la torre de 1742 y la sacristía del s. XVIII (la ficha solo tenía el XVI)',[U('nestares')],
 datacion=D([16,18],'media',[U('nestares')],'Templo del s. XVI; torre de 1742 y sacristía del XVIII (blog Por La Rioja)'))
m.alta('ermita-monajar-nestares','Ermita de la Virgen de Monajar (Nestares)','ermita',42.271797,-2.621275,[18],[],'baja',[U('nestares-ermita-de-la-virgen-de-monajar')],
 'Ermita del s. XVIII (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/921817193, que contiene el punto del blog (parcela catastral 26107A00100057). El edificio OSM no tiene nombre: confianza baja.',[osmc('way/921817193')],osm=['way/921817193'])
m.alta('ermita-san-bartolome-nestares','Ermita de San Bartolomé (Nestares)','ermita',42.292687,-2.632279,[13,14],['románico'],'media',[U('nestares-ermita-de-san-bartolome')],
 'Ermita de los ss. XIII-XIV, restaurada en 1984 (blog Por La Rioja). Coordenadas: elemento OSM node/6309359987 («Ermita de San Bartolomé»), a 2 m del punto del blog.'+UNA,[osmc('node/6309359987')],osm=['node/6309359987'])
m.save()

# Nieva de Cameros
NW='https://nievadecameros.com/lugares-de-interes'
m=q(M('Nieva de Cameros'),'Nieva de Cameros');web(m,NW,True);m.src('https://nievadecameros.com/iglesia-de-la-visitacion','web municipal: Iglesia de la Visitación')
m.src('https://www.iglesiaenlarioja.org/montemediano/','Diócesis de Calahorra y La Calzada-Logroño')
m.corr('osm-n-11919609995','Iglesia de Nuestra Señora de la Visitación (Montemediano)','la parroquia de Montemediano está dedicada a la Visitación según el blog, la web municipal y la diócesis; la ficha (OSM) la llamaba «de la Asunción», nombre que también usa otra página de la web municipal',
 [U('iglesia-de-nuestra-senora-de-la'),'https://nievadecameros.com/iglesia-de-la-visitacion','https://www.iglesiaenlarioja.org/montemediano/'],
 set={'nombre':'Iglesia de Nuestra Señora de la Visitación (Montemediano)','segun':SG('Según algunas fuentes, está dedicada a la Visitación de Nuestra Señora; según otras, a la Asunción.','According to some sources, it is dedicated to the Visitation of Our Lady; according to others, to the Assumption.','Selon certaines sources, elle est dédiée à la Visitation de Notre-Dame ; selon d’autres, à l’Assomption.')})
m.ok('Ermita de San Antón','osm-w-533556367',[U('nieva-de-cameros-ermita-de-san-anton'),NW],'s. XVII: coincide')
m.ok('Iglesia Parroquial de San Martín','Q43118785',[U('nieva-de-cameros-iglesia-de-san-martin'),NW])
m.ok('Ermita de San Pelayo','osm-w-533556393',[U('nieva-de-cameros-ermita-de-san-pelayo')])
m.ok('Ermita de San Julián (Montemediano)','osm-n-5186906910',[U('montemediano-nieva-de-cameros-ermita-de','42.207')])
m.ok('Castillo de Nieva de Cameros','Q56190479',[U('nieva-de-cameros-castillo'),NW])
m.duda('Ermita de la Virgen del Collado','barroca de la primera mitad del s. XVIII según el blog (planta de cruz griega, también en la web); el punto cae en una parcela residencial y no hay edificio religioso en OSM',[U('nieva-de-cameros-ermita-de-la-virgen'),NW])
m.desc('Ermita de Santa María (Montemediano)','rehecha en los ss. XIX-XX según el blog: la obra actual queda fuera de alcance',[U('montemediano-nieva-de-cameros-ermita-de','42.196')])
m.desc('Ermita de la Soledad','reconstruida en estilo neogótico en el s. XX: fuera de alcance',[U('nieva-de-cameros-ermita-de-la-soledad')])
m.desc('Fuente','fuente de 1865: fuera de alcance',[U('nieva-de-cameros-fuente')])
m.desc('Cueva de Peña Miel','sitio natural y arqueológico: fuera de alcance',[U('nieva-de-cameros-cueva-de-pena-miel')])
m.save()

# Ortigosa de Cameros
m=q(M('Ortigosa de Cameros'),'Ortigosa de Cameros');web(m,'https://aytoortigosadecameros.larioja.org/',True,NOWEB);webr(m,'https://aytoortigosadecameros.larioja.org/municipio/arte/edificios-religiosos')
m.alta('casa-grande-ortigosa','La Casa Grande (Ortigosa de Cameros)','casa_senorial',42.17676,-2.70450,[16],[],'media',[U('ortigosa-de-cameros-la-casa-grande')],
 'Casa de 1550 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5296202WM2659N (calle Mariano Cañada, 7, la dirección del blog), a unos 15 m del punto del blog, que cae en el n.º 5.'+UNA,[catc('5296202WM2659N','CL MARIANO CAÑADA 7')])
m.alta('iglesia-san-martin-ortigosa','Iglesia de San Martín (Ortigosa de Cameros)','iglesia',42.177434,-2.705435,[16,17,18],[],'alta',[U('ortigosa-de-cameros-iglesia-de-san'),'https://aytoortigosadecameros.larioja.org/municipio/arte/edificios-religiosos'],
 'Iglesia de los ss. XVI y XVII (blog Por La Rioja); la web municipal la da del s. XVI, obra de Juan y Lucas de la Mazueca y Pedro García Cariga, con el último cuerpo de la torre y la sacristía añadidos en el XVIII. Coordenadas: centroide del edificio OSM way/99080655, que contiene el punto del blog, en la parcela catastral de uso religioso 5397801WM2659N (plaza de San Martín, 1).'+UNA,[osmc('way/99080655'),catc('5397801WM2659N','PZ SAN MARTIN 1')],osm=['way/99080655'])
m.corr('osm-w-653995690','Ermita de Santa Lucía','el blog fecha la nave en 1769 (la ficha llegaba al s. XVII)',[U('ortigosa-de-cameros-ermita-de-santa')],
 datacion=D([16,17,18],'media',[U('ortigosa-de-cameros-ermita-de-santa')],'Fábrica de los ss. XVI-XVII; nave de 1769 (blog Por La Rioja)'))
m.corr('osm-w-653995695','Ermita de San Felices','la ficha la daba de los ss. XVI-XVIII y el blog dice que se reconstruyó en el s. XX',[U('ortigosa-de-cameros-ermita-de-san')],
 set={'segun':SG('Según algunas fuentes, es obra de los ss. XVI-XVIII; según otras, fue reconstruida en el s. XX.','According to some sources, it dates from the 16th-18th centuries; according to others, it was rebuilt in the 20th century.','Selon certaines sources, elle date des XVIe-XVIIIe siècles ; selon d’autres, elle a été reconstruite au XXe siècle.')})
m.ok('Iglesia del Buen Suceso (Peñaloscintos)','osm-w-99080664',[U('penaloscintos-ortigosa-de-cameros')])
m.duda('Iglesia de San Miguel','primera mitad del s. XVI con torre de 1784 según el blog; no hay edificio en OSM y el punto cae en una parcela de uso deportivo (la web municipal confirma las fechas y la sitúa a la entrada de Barruelo, sin dirección)',[U('ortigosa-de-cameros-iglesia-de-san_29'),'https://aytoortigosadecameros.larioja.org/municipio/arte/edificios-religiosos'])
for t,s,n in [('Puente de Hormigón','ortigosa-de-cameros-puente-de-hormigon','obra del s. XX'),('Puente de Hierro','ortigosa-de-cameros-puente-de-hierro','puente de 1910'),('Calvario','ortigosa-de-cameros-calvario','conjunto del s. XX'),('Sagrado Corazón de Jesús','ortigosa-de-cameros-sagrado-corazon-de','escultura de 1929'),('Fuente de la plaza','ortigosa-de-cameros-fuente-de-la-plaza','fuente de 1867'),('Embalse González Lacasa','ortigosa-de-cameros-embalse-gonzalez','embalse del s. XX')]:
    m.desc(t,n+': fuera de alcance',[U(s)])
m.save()

# Pinillos
m=q(M('Pinillos'),'Pinillos');web(m,'https://aytopinillos.larioja.org/',True,NOINF)
m.alta('iglesia-ascension-pinillos','Iglesia de Nuestra Señora de la Ascensión (Pinillos)','iglesia',42.199053,-2.598842,[16],[],'media',[U('pinillos-iglesia-de-nuestra-senora-de')],
 'Iglesia del s. XVI (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/99083224 (amenity=place_of_worship), a 23 m del punto del blog.'+UNA,[osmc('way/99083224')],osm=['way/99083224'])
m.ok('Ermita de San Roque','osm-w-1443331867',[],'la ficha (OSM) está a 447 m del punto del blog; se mantiene la ficha')
m.duda('Ermita de San Roque (entrada del blog)','el blog la sitúa en el casco, a 15 m de su propio punto para el Santo Cristo y a 447 m de la ficha OSM; no se puede saber qué punto es el bueno',[U('pinillos-ermita-de-san-roque')])
m.duda('Ermita del Santo Cristo','el punto del blog cae en el casco, junto al de San Roque, sin edificio religioso en OSM ni parcela catastral que lo confirme',[U('pinillos-ermita-del-santo-cristo')])
m.save()

# Pradillo
m=q(M('Pradillo'),'Pradillo');web(m,'https://aytopradillo.larioja.org/',True,NOWEB);webr(m,'https://aytopradillo.larioja.org/pradillo/arte-y-monumentos')
m.corr('osm-w-513892601','Parroquia de San Martín','el blog la da como obra del s. XVI con reformas del XVIII (la ficha solo tenía el XVIII)',[U('pradillo-iglesia-de-san-martin')],
 datacion=D([16,18],'media',[U('pradillo-iglesia-de-san-martin')],'Obra del s. XVI reformada en el XVIII (blog Por La Rioja)'))
m.ok('Ermita Nuestra Señora del Villar','osm-w-513899967',[U('pradillo-ermita-de-la-virgen-del-villar')])
m.alta('casa-diezmos-pradillo','Casa de diezmos y primicias (Pradillo)','casa_senorial',42.17635,-2.64043,[16],[],'media',[U('pradillo-casa-de-diezmos-y-primicias')],
 'Casa de diezmos y primicias del s. XVI (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9795505WM2699N (calle Salvador Pereda, 9, la dirección del blog), que comparte con la iglesia y contiene el punto del blog.'+UNA,[catc('9795505WM2699N','CL SALVADOR PEREDA 9')])
m.alta('puente-pradillo','Puente (Pradillo)','puente',42.178116,-2.639221,[18],[],'media',[U('pradillo')],
 'Puente de 1771 (blog Por La Rioja). Coordenadas: centroide del tramo de puente OSM way/172796685 (bridge=yes), a 15 m del punto del blog.'+UNA,[osmc('way/172796685')],osm=['way/172796685'])
m.duda('Ermita de San Jorge','s. XVII según el blog; '+NOV,[U('pradillo-ermita-de-san-jorge')])
m.duda('Ermita de San Juan','ruinas sin coordenadas en el blog',[U('pradillo-ermita-de-san-juan')])
m.desc('Ermita de San Miguel','del s. XVIII pero reconstruida en 2009 según el blog: la obra actual queda fuera de alcance',[U('pradillo-ermita-de-san-miguel')])
m.save()
