from t5_head import *
# Tanda 5 · comarca de Arnedo (1): Arnedillo, Arnedo, Bergasa, Bergasillas Bajera, Enciso, Grávalos, Herce

# Arnedillo
m=q(M('Arnedillo'),'Arnedillo');web(m,'https://www.arnedillo.org/',True)
m.ok('Castillo de Arnedillo','Q56189977',[U('arnedillo-castillo-de-los-lombera')],'coincide con la ficha (el blog lo llama «Castillo de los Lombera»; su punto está a 18 m)')
m.ok('Ermita de Peñalva','osm-w-66526213',[U('arnedillo-ermita-de-nuestra-senora-de')])
m.ok('Ermita de San Andrés','osm-w-95679744',[U('arnedillo-ermita-de-san-andres-y-san')])
m.ok('Ermita de San Miguel','osm-w-66526786',[U('arnedillo-ermita-de-san-miguel')])
m.ok('Ermita de San Tirso','osm-w-1126964088',[U('arnedillo-ermita-de-san-tirso')])
m.ok('Iglesia Parroquial de San Servando y San Germán','Q43118768',[U('arnedillo-iglesia-de-san-servando-y-san')])
m.alta('puente-santiago-arnedillo','Puente de Santiago (Arnedillo)','puente',42.217465,-2.228581,[16],[],'media',[U('arnedillo-puente-de-santiago')],
 'Puente del s. XVI (blog Por La Rioja). Coordenadas: centroide del puente OSM way/675810057 (bridge=yes), a 8 m del punto del blog.'+UNA,[osmc('way/675810057')],osm=['way/675810057'])
m.alta('puente-san-andres-arnedillo','Puente de San Andrés (Arnedillo)','puente',42.213421,-2.234192,[17,18],[],'media',[U('arnedillo-puente-de-san-andres')],
 'Puente de los ss. XVII-XVIII (blog Por La Rioja). Coordenadas: centroide del puente OSM way/169827480 (bridge=yes), a 6 m del punto del blog.'+UNA,[osmc('way/169827480')],osm=['way/169827480'])
m.alta('iglesia-santa-eulalia-somera','Iglesia de Santa Eulalia Mártir (Santa Eulalia Somera)','iglesia',42.210978,-2.195952,[18],[],'media',[U('santa-eulalia-somera-arnedillo','42.210872')],
 'Obra del s. XVIII en mampostería y sillería (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/1329206052 (building=church), a 11 m del punto del blog, que cae en la parcela catastral de uso religioso 6437903WM6763N.'+UNA,[osmc('way/1329206052'),catc('6437903WM6763N','Santa Eulalia Somera')],osm=['way/1329206052'])
m.alta('casa-felix-merino-16-arnedillo','Casa de la plaza Félix Merino, 16 (Arnedillo)','casa_senorial',42.212024,-2.235325,[18],[],'media',[U('arnedillo-casa-plaza-felix-merino-n-16')],
 'Casa de 1760 (blog Por La Rioja); el Catastro da el mismo año de construcción. Coordenadas: centroide de la parcela catastral 3238703WM6733N (plaza Félix Merino, 16), la dirección que da el blog.'+UNA,[catc('3238703WM6733N','PZ FELIX MERINO 16')])
m.duda('Eremitorio del Ajedrezado','eremitorio rupestre altomedieval según el blog, sin fecha precisa; las cuevas no son un edificio que se pueda situar con precisión',[U('santa-eulalia-somera-arnedillo','42.211739')])
m.desc('Trujal','trujal (instalación de aceite): tipo fuera de alcance',[U('arnedillo-trujal')])
m.desc('Nevera','nevera: tipo fuera de alcance',[U('arnedillo-nevera')])
m.desc('Ermita del Sagrado Corazón','obra de 1939: fuera de alcance',[U('arnedillo-ermita-del-sagrado-corazon')])
m.desc('Ermita de Santiago','ermita de construcción reciente: fuera de alcance',[U('arnedillo-ermita-de-santiago')])
m.desc('Ermita de la Virgen de la Torre','reconstruida en los años 70 del s. XX: fuera de alcance',[U('arnedillo-ermita-de-la-virgen-de-la')])
m.desc('Balneario','balneario del s. XIX-XX: fuera de alcance',[U('arnedillo-balneario')])
m.desc('Túnel del ferrocarril','obra ferroviaria del s. XX: fuera de alcance',[U('arnedillo')])
rest(m);m.save()

# Arnedo
m=q(M('Arnedo'),'Arnedo');web(m,'https://www.arnedo.com/turismo/',True);web(m,'https://historia.arnedo.com/vienes/conoceras/ruta-monumental/palacio_del_arzobispo_argaiz',True,'leída con el buscador')
m.ok('Castillo de Arnedo','Q5394033',[U('arnedo-castillo')])
m.ok('Iglesia de Santo Tomás','osm-w-654602469',[U('arnedo-iglesia-de-santo-tomas')])
m.ok('Iglesia de Santa Eulalia','osm-w-654602473',[U('arnedo-iglesia-de-santa-eulalia')])
m.ok('Iglesia de San Cosme y San Damián','osm-w-95527786',[U('arnedo-iglesia-de-san-cosme-y-san-damian')])
m.ok('Iglesia de Santa María (Turruncún)','Q131002340',[U('turruncun-arnedo-iglesia-de-santa-maria')])
m.ok('Iglesia reformada de Vico','osm-n-6349365275',[U('arnedo-monasterio-de-vico')])
m.ok('Capilla (monasterio de Vico)','osm-n-6349363315',[U('arnedo-monasterio-de-vico')])
m.duda('monasterio de Nuestra Señora de Vico (Q3320318)','la ficha de Wikidata sitúa el monasterio en el casco urbano (42.2263, -2.10293), a unos 2 km del monasterio real de Vico, que ya tiene dos fichas (iglesia y capilla); parece un duplicado con coordenadas erróneas, pero conviene confirmarlo antes de tocarla',[U('arnedo-monasterio-de-vico')])
m.alta('ermita-virgenes-turruncun','Ermita de las Vírgenes (Turruncún)','ermita',42.155504,-2.113932,[17,18],[],'media',[U('turruncun-arnedo-ermita-de-las-virgenes')],
 'Ermita de los ss. XVII-XVIII, hoy en ruinas (blog Por La Rioja). Coordenadas: centroide de las ruinas OSM way/84038094 («Ermita de Turruncún», building=ruins), a 7 m del punto del blog.'+UNA,[osmc('way/84038094')],osm=['way/84038094'],ruinas=True,estado='En ruinas')
m.alta('ermita-san-marcos-vieja-arnedo','Ermita de San Marcos, la vieja (Arnedo)','ermita',42.188833,-2.137005,[17],[],'media',[U('arnedo-ermita-de-san-marcos-vieja')],
 'Ermita del s. XVII, hoy en ruinas (blog Por La Rioja). Coordenadas: centroide de las ruinas OSM way/657702308 («Antigua Ermita de San Marcos», building=ruins), a 15 m del punto del blog.'+UNA,[osmc('way/657702308')],osm=['way/657702308'],ruinas=True,estado='En ruinas')
m.alta('casa-virrey-lizana-arnedo','Casa del virrey de Lizana (Arnedo)','casa_senorial',42.227713,-2.101034,[18],[],'media',[U('arnedo-casa-del-virrey-de-lizana')],
 'Casa del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 4256411WM7745N (calle Palacio, 8), la dirección que da el blog.'+UNA,[catc('4256411WM7745N','CL PALACIO 8')])
m.alta('casa-bobadilla-arnedo','Casa Bobadilla (Arnedo)','casa_senorial',42.227598,-2.101195,[18],[],'media',[U('arnedo-casa-bobadilla')],
 'Casa de finales del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 4256412WM7745N (calle Palacio, 10), la dirección que da el blog.'+UNA,[catc('4256412WM7745N','CL PALACIO 10')])
m.alta('casa-antillones-arnedo','Casa de los Antillones o del conde de Rodezno (Arnedo)','casa_senorial',42.228810,-2.099545,[18],[],'media',[U('arnedo-casa-de-los-antillones-o-conde')],
 'Casa del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 4457120WM7745N (calle Mayor, 12), la dirección que da el blog.'+UNA,[catc('4457120WM7745N','CL MAYOR 12')])
m.alta('palacio-argaiz-arnedo','Palacio del arzobispo Argaiz (Arnedo)','palacio',42.228333,-2.101240,[17],['renacentista'],'media',[U('arnedo-palacio-del-arzobispo-argaiz'),'https://historia.arnedo.com/vienes/conoceras/ruta-monumental/palacio_del_arzobispo_argaiz'],
 'Casa palacio renacentista de ladrillo mandada construir por el arzobispo de Granada Argaiz, hacia 1658; desde 1989 es la Casa de Cultura (blog Por La Rioja y web municipal, leída con el buscador). Coordenadas: centroide de la parcela catastral 4257503WM7745N (calle Santiago Milla, 15), la dirección que da el blog.',[catc('4257503WM7745N','CL SANTIAGO MILLA 15')])
m.duda('Casa Sopranis','casa de 1770 según el blog, que no da número de calle; no se puede fijar el edificio',[U('arnedo-casa-sopranis')])
m.duda('Puerta del Cinto','puerta de la muralla de los ss. XIII-XIV según el blog; no hay elemento en OSM ni parcela que la sitúe con precisión',[U('arnedo')])
m.duda('Eremitorio de San Fluchos','eremitorio rupestre sin fecha precisa',[U('arnedo-eremitorio-de-san-fluchos')])
m.duda('Eremitorio de la Virgen de Cienta','eremitorio rupestre sin fecha precisa',[U('arnedo-eremitorio-de-la-virgen-de-cienta')])
m.duda('Iglesia cueva de la Yasa de Vico','iglesia rupestre sin fecha precisa',[U('arnedo-iglesia-cueva-de-la-yasa-de-vico')])
for s,n in [('arnedo-mural-homenaje-los-toreros-de','Mural Homenaje a los toreros'),('arnedo-mural-homenaje-jose-luis-cuerda','Mural homenaje a José Luis Cuerda'),('arnedo-mural-callahan','Mural Callahan'),('arnedo-mural-homenaje-las-trabajadoras','Mural homenaje a las trabajadoras del calzado')]:
    m.desc(n,'mural actual: fuera de alcance',[U(s)])
for s,n in [('arnedo-escultura-homenaje-al-zapatero','Escultura Homenaje al Zapatero'),('arnedo-escultura-nino-jugando-al-balon','Escultura Niño jugando al balón'),('arnedo-escultura-mujer-vendiendo-verdura','Escultura Mujer vendiendo verdura'),('arnedo-escultura-nino-jugando-las','Escultura Niño jugando a las canicas')]:
    m.desc(n,'escultura actual: fuera de alcance',[U(s)])
m.desc('Bulevar del Calzado','espacio urbano actual: fuera de alcance',[U('arnedo-bulevar-del-calzado')])
m.desc('Arnedo Arena','edificio actual: fuera de alcance',[U('arnedo-arnedo-arena')])
m.desc('Palacio de la Baronesa','edificio de 1901: fuera de alcance (ya en excluidos)',[U('arnedo-palacio-de-la-baronesa')])
m.desc('Ermita de Santa Cecilia','obra del s. XIX: fuera de alcance',[U('arnedo-ermita-de-santa-cecilia')])
m.desc('Ermita de San Marcos (nueva)','obra de 2002: fuera de alcance',[U('arnedo-ermita-de-san-marcos-nueva')])
m.desc('Ermita de la Virgen de Vico','obra de 2003: fuera de alcance',[U('arnedo-ermita-de-la-virgen-de-vico')])
m.desc('Acueducto de San Marcos','acueducto: tipo fuera de alcance',[U('arnedo-acueducto-de-san-marcos')])
rest(m);m.save()

# Bergasa
m=q(M('Bergasa'),'Bergasa');webr(m,'https://aytobergasa.larioja.org/bergasa/arte/iglesia-parroquial-de-ntra-sra-de-la-asuncion');webr(m,'https://aytobergasa.larioja.org/bergasa/ermita-de-santa-maria-de-los-dolores')
m.alta('iglesia-asuncion-carbonera','Iglesia de la Asunción (Carbonera)','iglesia',42.283222,-2.179436,[17],[],'baja',[U('carbonera-bergasa')],
 'Iglesia del s. XVII (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/95831742, que contiene el punto del blog; el edificio no tiene nombre ni uso en OSM: confianza baja.'+UNA,[osmc('way/95831742')],osm=['way/95831742'])
m.duda('Iglesia de Nuestra Señora de la Asunción (Bergasa)','iglesia del s. XVII con torre de 1668 según la web municipal y el blog, pero el punto del blog cae en una parcela residencial y no hay iglesia en OSM que lo confirme',[U('bergasa'),'https://aytobergasa.larioja.org/bergasa/arte/iglesia-parroquial-de-ntra-sra-de-la-asuncion'])
m.duda('Ermita de Santa María de los Dolores','ermita de planta de cruz griega de los ss. XVII-XVIII según la web municipal; el punto cae en la parcela rústica 26028A50605001 («ermita») sin uso catastral ni edificio en OSM que lo confirme',[U('bergasa-ermita-de-santa-maria-de-los'),'https://aytobergasa.larioja.org/bergasa/ermita-de-santa-maria-de-los-dolores'])
rest(m);m.save()

# Bergasillas Bajera
m=q(M('Bergasillas Bajera'),'Bergasillas');web(m,'https://www.bergasillasbajera.com/arte-y-cultura/',True)
m.ok('Iglesia de la Magdalena','osm-w-95831701',[U('bergasillas-somera-bergasillas-bajera'),'https://www.bergasillasbajera.com/arte-y-cultura/'])
m.alta('iglesia-santiago-bergasillas-bajera','Iglesia de Santiago (Bergasillas Bajera)','iglesia',42.24462,-2.15907,[16,17,18],[],'alta',[U('bergasillas-bajera'),'https://www.bergasillasbajera.com/arte-y-cultura/'],
 'Construcción iniciada en el s. XVI, continuada en el XVII y terminada a comienzos del XVIII (web municipal y blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 9474301WM6797S (carretera de Bergasa, 2), que contiene el punto del blog.',[catc('9474301WM6797S','CR BERGASA 2')])
m.alta('ermita-cementerio-bergasillas-somera','Ermita del Cementerio (Bergasillas Somera)','ermita',42.237307,-2.161481,[12],['románico'],'media',[U('bergasillas-bajera-ermita-del-cementerio')],
 'Ermita románica del s. XII, posiblemente dedicada a Santiago; solo se conserva la cabecera, con ábside semicircular y presbiterio rectangular (blog Por La Rioja; la web municipal cita restos de una iglesia del s. XII junto a la Magdalena). Coordenadas: centroide del edificio OSM way/95831706 (building=chapel), a 20 m del punto del blog.',[osmc('way/95831706')],osm=['way/95831706'],ruinas=True,estado='Solo se conserva la cabecera')
rest(m);m.save()

# Enciso
EW='https://aytoenciso.larioja.org/enciso/arte-y-patrimonio'
m=q(M('Enciso'),'Enciso');webr(m,EW)
for s in ['iglesia-de-san-pedro','iglesia-de-santa-maria-de-la-estrella','ermita-de-la-virgen-del-campo','ermita-de-la-concepcion-siglo-xvi']: webr(m,'https://aytoenciso.larioja.org/enciso/'+s)
m.ok('Castillo de Enciso','Q56190159',[U('enciso-castillo'),EW])
m.ok('Crucero de la Concepción','Q56190165',[U('enciso-crucero')])
m.ok('Ermita de San Esteban','osm-w-452090763',[U('enciso-ermita-de-san-esteban')])
m.ok('Ermita de la Concepción','osm-w-451972462',[U('enciso-ermita-de-la-concepcion'),'https://aytoenciso.larioja.org/enciso/ermita-de-la-concepcion-siglo-xvi'])
m.ok('Ermita de la Virgen del Campo','osm-w-452066901',[U('enciso-ermita-de-la-virgen-del-campo'),'https://aytoenciso.larioja.org/enciso/ermita-de-la-virgen-del-campo'])
m.ok('Horca de Enciso','Q56190182',[U('enciso-picota'),EW],'coincide con la ficha (el blog la llama «Picota»; la web municipal cita el rollo de los ss. XVI-XVII)')
m.ok('Iglesia de San Pedro Apóstol','Q43111738',[U('enciso-iglesia-de-san-pedro'),U('enciso-ermita-de-san-emeterio-y-san'),'https://aytoenciso.larioja.org/enciso/iglesia-de-san-pedro'],'coincide con la ficha; la ermita de San Emeterio y San Celedonio que cita el blog está adosada a esta iglesia (web municipal) y no es un edificio aparte')
m.ok('Iglesia de Santa María de la Estrella','Q43111726',[U('enciso-iglesia-de-santa-maria-de-la'),'https://aytoenciso.larioja.org/enciso/iglesia-de-santa-maria-de-la-estrella'])
m.alta('ermita-dolores-navalsaz','Ermita de la Virgen de los Dolores (Navalsaz)','ermita',42.122019,-2.208206,[16],[],'media',[U('navalsaz-enciso-ermita-de-la-virgen-de')],
 'Ermita de nave rectangular de mampostería, edificada en el s. XVI (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/1329151748 (building=church), a 12 m del punto del blog, sobre la parcela catastral de uso religioso 001109300WM66D.'+UNA,[osmc('way/1329151748'),catc('001109300WM66D','DS ENCISO 661')],osm=['way/1329151748'])
m.alta('puente-concepcion-enciso','Puente de la Concepción (Enciso)','puente',42.15273,-2.264435,[16,18],[],'alta',[U('enciso-puente-de-la-concepcion'),EW],
 'Puente del s. XVI con reformas del XVIII (web municipal y blog Por La Rioja). Coordenadas: centroide del puente OSM way/454862492 (bridge=yes), a 1 m del punto del blog.',[osmc('way/454862492')],osm=['way/454862492'])
m.alta('iglesia-santa-ana-escurquilla','Iglesia de Santa Ana (La Escurquilla)','iglesia',42.158275,-2.286794,[17,18],[],'media',[U('la-escurquilla-enciso-iglesia-de-santa')],
 'Iglesia de los ss. XVII-XVIII, hoy en ruinas (blog Por La Rioja). Coordenadas: centroide de las ruinas OSM way/1329168194 («Iglesia Santa Ana de La Escurquilla», building=ruins), a 6 m del punto del blog.'+UNA,[osmc('way/1329168194')],osm=['way/1329168194'],ruinas=True,estado='En ruinas')
m.alta('puente-santa-barbara-enciso','Puente de Santa Bárbara (Enciso)','puente',42.14763,-2.271412,[17,18],[],'baja',[U('enciso'),EW],
 'Puente de mampostería de los ss. XVII-XVIII según el blog Por La Rioja; la web municipal lo cita sin fecha. Coordenadas: centroide del puente OSM way/452066938 (bridge=yes), a 4 m del punto del blog. Confianza baja: datación de una sola fuente.',[osmc('way/452066938')],osm=['way/452066938'])
m.alta('iglesia-salvador-el-villar-enciso','Iglesia de El Salvador (El Villar de Enciso)','iglesia',42.13622,-2.24183,[15,17],[],'media',[U('el-villar-enciso')],
 'Iglesia de los ss. XV y XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 002308000WM66E, que contiene el punto del blog.'+UNA,[catc('002308000WM66E','El Villar, Enciso')])
m.duda('Iglesia de la Concepción (Poyales)','de finales del s. XVI o principios del XVII según el blog; el punto cae en un solar sin edificar (001401900WM66C) y no hay iglesia en OSM',[U('poyales-enciso-iglesia-de-la-concepcion')])
m.duda('Ermita del Cristo del Valle (Poyales)','de los ss. XVI-XVIII según el blog; '+SIN,[U('poyales-enciso-ermita-del-cristo-del')])
m.duda('Ermita de Santa Bárbara','de los ss. XVIII-XIX según el blog; '+SIN,[U('enciso-ermita-de-santa-barbara')])
m.duda('Ermita de San Sebastián (El Villar)','ruinas del s. XVII según el blog; '+SIN,[U('el-villar-enciso-ermita-de-san-sebastian')])
m.duda('Iglesia de San Pedro (Garranzo)','del s. XVI, abandonada, según el blog; '+SIN,[U('garranzo-enciso-iglesia-de-san-pedro')])
m.duda('Ermita de San Antonio (Garranzo)','del s. XVII según el blog; '+SIN,[U('altitud-1')])
m.duda('Ermita de Santa Ana (Valdevigas)','obra del s. XVIII sobre un origen del XIII según el blog; el punto cae en una parcela sin edificio ni elemento OSM',[U('valdevigas-enciso')])
m.duda('Iglesia de Santiago (Navalsaz)','las únicas ruinas en OSM están a 28 m del punto del blog: demasiado lejos para confirmarlas',[U('navalsaz-enciso')])
m.desc('Portada de la iglesia de la Virgen de los Remedios (Las Ruedas)','solo se conserva la portada del s. XVII, trasladada a Enciso: no es un edificio en su sitio',[U('las-ruedas-de-enciso-enciso')])
m.desc('Nevero','nevero: tipo fuera de alcance',[EW])
rest(m);m.save()

# Grávalos
GW='https://aytogravalos.larioja.org/municipio/arte'
m=q(M('Grávalos'),'Grávalos');webr(m,'https://aytogravalos.larioja.org/turismo2/iglesia-parroquial-de-santa-maria-de-la-antigua');webr(m,GW)
m.alta('iglesia-antigua-gravalos','Iglesia de Santa María de la Antigua (Grávalos)','iglesia',42.10863,-2.00129,[16,18],[],'alta',[U('gravalos-iglesia-de-santa-maria-de-la'),'https://aytogravalos.larioja.org/turismo2/iglesia-parroquial-de-santa-maria-de-la-antigua'],
 'Iglesia del s. XVI remodelada en el XVIII (web municipal y blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 2625501WM8622F, que coincide con el edificio OSM way/97239535 (building=church), a 20 m del punto del blog.',[catc('2625501WM8622F','Grávalos'),osmc('way/97239535')],osm=['way/97239535'])
m.alta('ermita-humilladero-gravalos','Ermita del Humilladero (Grávalos)','ermita',42.10781,-1.99709,[18],[],'alta',[U('gravalos-ermita-del-humilladero'),GW],
 'Ermita del s. XVIII (web municipal y blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 3024810WM8632C (calle Elorza Aristorena, 21), que coincide con el edificio OSM way/222910198 (building=church), a 7 m del punto del blog.',[catc('3024810WM8632C','CL ELORZA ARISTORENA 21'),osmc('way/222910198')],osm=['way/222910198'])
m.duda('Ermita de Santa Bárbara','barroca del s. XVIII según el blog y en ruinas según la web municipal; el punto cae en suelo sin edificar y no hay elemento OSM',[U('gravalos-ermita-de-santa-barbara'),GW])
m.duda('Posada','casa del s. XVII según el blog, que no da coordenadas ni dirección',[U('gravalos')])
m.duda('La Cámara','edificio del s. XVII según el blog, que no da coordenadas ni dirección',[U('gravalos-la-camara')])
m.desc('Balneario','balneario de 1839: fuera de alcance',[U('gravalos-balneario')])
rest(m);m.save()

# Herce
m=q(M('Herce'),'Herce');web(m,'https://www.herce.org/historia-y-actualidad.html',True)
m.ok('Castillo de Herce','Q56190292',[U('herce-castillo')])
m.ok('Ermita de San Salvador','osm-w-760424077',[U('herce-ermita-de-el-salvador')])
m.ok('Iglesia de San Esteban','osm-w-1126696400',[U('herce')])
m.desc('Ex convento de las monjas Bernardas','fundado en 1246 (web municipal) y desaparecido en 1837; solo quedan restos sin edificio identificable',[U('herce-ex-convento-de-las-monjas'),'https://www.herce.org/historia-y-actualidad.html'])
m.duda('Ermita de El Juncal','altomedieval sin fecha precisa según el blog; '+SIN,[U('herce-ermita-de-el-juncal')])
m.duda('Casa del Marqués','casa del s. XVII según el blog, que da la calle (Bo de los Buenos) pero no el número; el punto cae en la parcela BO DE LOS BUENOS 1 (8941412WM6784S), sin forma de confirmar que sea esa casa',[U('herce-casa-del-marques')])
rest(m);m.save()
