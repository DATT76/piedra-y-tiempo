from t5_head import *
# Tanda 5 · comarcas de Calahorra y Alfaro: Autol, Calahorra, El Villar de Arnedo, Pradejón, Tudelilla, Aldeanueva de Ebro, Alfaro, Rincón de Soto

# Autol
AU='https://aytoautol.larioja.org/turismo/otros-monumentos'
m=q(M('Autol'),'Autol');webr(m,'https://aytoautol.larioja.org/turismo/la-iglesia-de-san-adrian-y-santa-natalia');webr(m,AU);webr(m,'https://aytoautol.larioja.org/turismo/el-monasterio-de-yerga')
m.ok('Castillo de Autol','Q126617920',[U('autol-castillo'),AU])
m.ok('Ermita de Santa María de Yerga','Q52858421',[U('autol-ermita-de-santa-maria-de-yerga'),U('autol-nevera-del-monte-yerga'),'https://aytoautol.larioja.org/turismo/el-monasterio-de-yerga'],'coincide con la ficha (la entrada del blog titulada «Nevera del monte Yerga» describe en realidad esta ermita)')
m.ok('Ermita de la Virgen de la Cueva de Autol','osm-n-6900941702',[U('autol-ermita-de-la-virgen-de-la-cueva'),AU])
m.ok('Ermita de la Vírgen de Nieva','osm-w-95674691',[U('autol-ermita-de-nuestra-senora-de-nieva'),AU])
m.ok('Ermita del Ángel','osm-w-645708538',[U('autol-ermita-del-angel'),AU])
m.ok('iglesia de San Adrián y Santa Natalia','Q110255032',[U('autol-iglesia-de-san-adrian-y-santa'),'https://aytoautol.larioja.org/turismo/la-iglesia-de-san-adrian-y-santa-natalia'])
m.alta('puente-romano-autol','Puente Romano (Autol)','puente',42.214378,-2.010522,[16],[],'baja',[U('autol'),AU],
 'Puente llamado «romano»; según unas fuentes es de origen romano y según otras del s. XVI; restaurado en 1836 (blog Por La Rioja; la web municipal lo cita como «Puente Romano»). Coordenadas: centroide del puente OSM way/645700243 («Puente Romano», bridge=yes), a 7 m del punto del blog. Confianza baja por la datación dudosa.',[osmc('way/645700243')],osm=['way/645700243'],
 segun=SG('Según algunas fuentes, es de origen romano; según otras, del s. XVI. Fue restaurado en 1836.','According to some sources, it is of Roman origin; according to others, it dates from the 16th century. It was restored in 1836.','Selon certaines sources, il est d’origine romaine ; selon d’autres, il date du XVIe siècle. Il fut restauré en 1836.'))
m.duda('Casa de Cultura','edificio del s. XVII muy reformado según el blog (calle Carasol, 10); esa parcela figura en el Catastro como suelo sin edificar y el punto del blog cae en la de enfrente (Carasol, 9), así que no se puede fijar el edificio',[U('autol-casa-de-cultura')])
m.desc('Ermita del Carmen','de finales del s. XIX: fuera de alcance',[U('autol-ermita-del-carmen')])
m.desc('El Picuezo y la Picueza','formaciones geológicas: fuera de alcance',[U('autol-el-picuezo-y-la-picueza')])
m.desc('Capilla del Indiano','obra moderna según la web municipal: fuera de alcance',[AU])
rest(m);m.save()

# Calahorra
CS='https://calahorra.es/lugar/iglesia-de-santiago/';CT='https://calahorra.es/lugar/templos-de-la-ciudad/';CP='https://calahorra.es/wp-content/uploads/0_12404_1.pdf'
m=q(M('Calahorra'),'Calahorra');webr(m,CS);webr(m,CT);webr(m,CP,NOWEB+' (catálogo del Plan General Municipal)')
m.corr('Q2942608','Catedral de Santa María de Calahorra','el blog da la fachada principal de 1680-1704 (obra de los Raón); la ficha solo tenía el s. XV del comienzo de las obras',[U('calahorra-catedral-de-santa-maria')],
 datacion=D([15,17,18],'media',[U('calahorra-catedral-de-santa-maria')],'Templo de sillería comenzado en 1484; fachada principal de 1680-1704, obra de los Raón; torre de origen medieval (blog Por La Rioja)',['gótico']))
m.corr('osm-n-1641633283','Parroquia de San Andrés','el catálogo municipal y el blog la datan entre los ss. XV y XVIII (planta gótica del XVI, torre desde 1583, retablo rococó); la ficha solo tenía el XVI',[U('calahorra-iglesia-de-san-andres'),CP],
 datacion=D([15,16,17,18],'alta',[U('calahorra-iglesia-de-san-andres'),CP],'Iglesia de los ss. XV-XVIII (catálogo del Plan General Municipal); planta gótica del s. XVI, torre comenzada en 1583 y retablo mayor rococó de Manuel Adán (blog Por La Rioja)',['gótico','rococó']))
m.ok('Ermita de la Concepción','osm-w-1565325335',[U('calahorra-ermita-de-la-concepcion'),CT])
m.ok('Monasterio de San José','osm-r-21503752',[U('calahorra-convento-de-san-jose'),CT])
m.ok('Rollo de Calahorra','Q26941663',[U('calahorra-royo-jurisdiccional-la-moza')],'coincide con la ficha (el blog lo llama «Royo jurisdiccional La Moza»)')
m.ok('Santuario del Carmen','osm-w-1298891859',[U('calaorra-santuario-del-carmen'),CT])
m.ok('iglesia de San Francisco','Q51155377',[U('calahorra-iglesia-de-san-francisco'),CP])
m.ok('iglesia de Santiago','Q77745179',[U('calahorra-iglesia-de-santiago'),CS])
m.alta('palacio-episcopal-calahorra','Palacio Episcopal (Calahorra)','palacio',42.29933,-1.95831,[18],[],'alta',[U('calahorra-palacio-episcopal')],
 'Edificio del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 5937909WM8853N (plaza Cardenal Cascajares, 1), la dirección que da el blog.'+UNA,[catc('5937909WM8853N','PZ CARDENAL CASCAJARES 1')])
m.alta('casa-curas-calahorra','Casa de los Curas (Calahorra)','casa_senorial',42.300836,-1.959709,[18],[],'media',[U('calahorra-casa-de-los-curas')],
 'Edificio de ladrillo del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5839711WM8853N (calle Mayor, 26), la dirección que da el blog, a 9 m de su punto.'+UNA,[catc('5839711WM8853N','CL MAYOR 26')])
m.alta('casa-baronesa-benasque-calahorra','Casa de la baronesa de Benasque (Calahorra)','casa_senorial',42.301717,-1.961923,[17],[],'media',[U('calahorra-casa-de-la-baronesa-de')],
 'Casa del s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5640606WM8854S (calle Grande, 3), la dirección que da el blog, a 29 m de su punto.'+UNA,[catc('5640606WM8854S','CL GRANDE 3')])
m.alta('casa-carraminana-calahorra','Casa de Carramiñana (Calahorra)','casa_senorial',42.30162,-1.95778,[15,16],[],'media',[U('calahorra-casa-de-carraminana')],
 'Casa construida entre los ss. XV y XVI (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5939317WM8853N (calle San Andrés, 37), la dirección que da el blog, que contiene su punto.'+UNA,[catc('5939317WM8853N','CL SAN ANDRES 37')])
m.duda('Seminario Viejo','de 1776-1781 según el blog, que solo da «Paseo de las Bolas» sin número; el punto cae entre dos parcelas de la calle Arrabal (una sin edificar) y no hay edificio en OSM',[U('calahorra-seminario-viejo'),CP])
m.duda('Humilladero','de 1547 según el blog; el punto cae en una parcela rústica sin edificio en OSM',[U('calahorra-humilladero')])
m.duda('Casa de los Deanes','palacio de ladrillo de los ss. XVI-XVII según el blog, en la calle Mediavilla, 63; el Catastro no tiene ese número y el punto cae en la parcela de la calle Palacio, 12',[U('calahorra-casa-de-los-deanes')])
m.duda('Iglesia de Santa María (Murillo de Calahorra)','del s. XVI reconstruida en el XVIII según el blog; el punto cae en una parcela rústica sin edificio en OSM',[U('murillo-de-calhorra-calahorra'),CP])
for s,n,why in [('calahorra-yacimiento-de-la-clinica','Yacimiento de la Clínica','yacimiento romano'),('calahorra-torreon-romano','Torreón romano','resto romano'),('calahorra-circo-romano','Circo romano','resto romano'),('calahorra-arco-romano-de-san-andres','Arco romano de San Andrés','resto romano'),('calahorra-acueducto-romano','Acueducto romano','acueducto romano')]:
    m.desc(n,why+': fuera de alcance',[U(s)])
m.desc('Teatro Ideal','de 1925, rehecho en 2007: fuera de alcance',[U('calahorra-teatro-ideal')])
m.desc('Plaza de Toros','de 1924: fuera de alcance',[U('calahorra-plaza-de-toros')])
m.desc('Fuente de los Trece Caños','fuente de 1872: fuera de alcance',[U('calahorra-fuente-de-los-trece-canos')])
m.desc('Casa Díaz','de 1916: fuera de alcance',[U('calahorra-casa-diaz')])
m.desc('Casa de Telégrafos','neomudéjar del s. XX, derribada en 2025: fuera de alcance',[U('calahorra-casa-de-telegrafos')])
m.desc('Casa de las Cariátides','modernista de comienzos del s. XX: fuera de alcance',[U('calahorra-casa-de-las-cariatides')])
rest(m);m.save()

# El Villar de Arnedo
EV='https://aytoelvillardearnedo.larioja.org/turismo/edificios-de-interes'
m=q(M('El Villar de Arnedo'),'El Villar de Arnedo');webr(m,EV)
m.ok('Ermita del Santo Cristo de los Buenos Temporales','osm-w-100894598',[U('el-villar-de-arnedo-ermita-del-cristo'),EV])
m.ok('Iglesia de Nuestra Señora de la Anunciación','osm-w-472156899',[U('el-villar-de-arnedo'),EV],'coincide con la ficha (el blog la llama «de la Asunción» y la web municipal «de Santa María»; de principios del s. XVI)')
m.desc('El Chozo del Cura','guardaviñas de finales del s. XIX: fuera de alcance',[U('el-villar-de-arnedo-el-chozo-del-cura')])
rest(m);m.save()

# Pradejón
PW='https://pradejon.es/arte-0'
m=q(M('Pradejón'),'Pradejón');webr(m,PW)
m.alta('torre-antigua-iglesia-santa-maria-pradejon','Torre de la antigua iglesia de Santa María (Pradejón)','iglesia',42.33453,-2.06903,[18],[],'alta',[U('pradejon-iglesia-de-santa-maria'),PW],
 'De la antigua iglesia de Santa María, derribada en 1990 por su mal estado, solo se conserva la torre de ladrillo del s. XVIII, de 1764-1770; la iglesia actual es de 1994 y queda fuera de alcance (web municipal y blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 6875802WM7867N (calle Cantón, 2), que contiene el punto del blog.',[catc('6875802WM7867N','CL CANTON 2')],estado='Solo se conserva la torre')
m.desc('Ermita de Fátima','obra de 2024: fuera de alcance',[PW])
m.save()

# Tudelilla
TW='https://www.tudelilla.com/historia/'
m=q(M('Tudelilla'),'Tudelilla');webr(m,TW)
m.alta('iglesia-santa-maria-tudelilla','Iglesia de Santa María (Tudelilla)','iglesia',42.29988,-2.11741,[16,18],[],'media',[U('tudelilla-iglesia-de-santa-maria'),TW],
 'Iglesia del s. XVI con varias remodelaciones; torre de finales del XVIII y portada modificada en 1950 (blog Por La Rioja; la web municipal la cita). Coordenadas: centroide de la parcela catastral 2836802WM7823N (calle Obispo Marrodán, 33), la dirección que da el blog, que contiene su punto.',[catc('2836802WM7823N','CL OBISPO MARRODAN 33')])
m.duda('Ermita de Santa Bárbara','barroca del s. XVIII según el blog y de los ss. XVII-XVIII según la web municipal; el punto cae en suelo sin edificar y no hay edificio en OSM',[U('tudelilla-ermita-de-santa-barbara'),TW])
m.desc('Escultura Mujer descansando','escultura de 2019: fuera de alcance',[U('tudelilla-escultura-mujer-descansando')])
m.desc('Escultura Dama de Tudelilla','escultura de 2017: fuera de alcance',[U('tudelilla-escultura-dama-de-tudelilla')])
m.save()

# Aldeanueva de Ebro
AL='http://www.aytoaldeanuevadeebro.larioja.org/aldeanueva-de-ebro/arte'
m=q(M('Aldeanueva de Ebro'),'Aldeanueva de Ebro');webr(m,AL)
m.ok('Ermita Nuestra Señora del Portal','osm-w-95032731',[U('aldeanueva-de-ebro-ermita-de-nuestra_28')])
m.ok('Ermita de Nuestra Señora de los Remedios','osm-w-1570962395',[U('aldeanueva-de-ebro-ermita-de-nuestra'),AL])
m.ok('Parroquia de San Bartolomé','osm-w-95032900',[U('aldeanueva-de-ebro-iglesia-de-san'),AL])
m.desc('Plaza de Toros','iniciada en 1891: fuera de alcance',[U('aldeanueva-de-ebro')])
rest(m);m.save()

# Alfaro
AF='https://alfaro.es/turismo/patrimonio-cultural/';AF2='https://alfaro.es/ciudad/arte.php'
m=q(M('Alfaro'),'Alfaro');webr(m,AF);webr(m,AF2)
m.ok('Colegiata de San Miguel Arcángel','Q28502658',[U('alfaro'),AF])
m.ok('Ermita de San Roque','osm-w-95031439',[U('alfaro-ermita-de-san-roque'),AF])
m.ok('Iglesia Convento Inmaculada Concepción','osm-r-3348011',[U('alfaro-convento-de-la-inmaculada'),AF])
m.ok('Iglesia Convento San Francisco de Asís','osm-w-248675852',[U('alfaro-iglesia-de-san-francisco'),AF])
m.ok('Iglesia de Nuestra Señora del Burgo','Q18325149',[U('alfaro-iglesia-de-nuestra-senora-del'),AF2],'coincide con la ficha (las coordenadas del blog tienen un error de longitud, -2.75 por -1.75)')
m.ok('Palacio Abacial','Q56189852',[U('alfaro-palacio-abacial'),AF])
m.corr('osm-w-538933558','Ermita del Pilar','el blog la da construida por el Ayuntamiento a mediados del s. XVII; la ficha la tenía del XVI',[U('alfaro-ermita-del-pilar'),AF],
 set={'segun':SG('Según algunas fuentes, se construyó en el s. XVI; según otras, a mediados del XVII.','According to some sources, it was built in the 16th century; according to others, in the mid-17th century.','Selon certaines sources, elle fut construite au XVIe siècle ; selon d’autres, au milieu du XVIIe.')},
 datacion=D([16,17],'media',[U('alfaro-ermita-del-pilar')],'Ermita clasicista de ladrillo: del s. XVI según algunas fuentes y de mediados del XVII según el blog Por La Rioja; restaurada en 1971 y 2003',['clasicista']))
m.alta('palacio-orovio-alfaro','Palacio Orovio (Alfaro)','palacio',42.176631,-1.750353,[17],[],'media',[U('alfaro-palacio-orovio')],
 'Inmueble de cuatro plantas construido en ladrillo en el s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 3303705XM0730C (calle Tudela, 8), la dirección que da el blog, a 24 m de su punto.'+UNA,[catc('3303705XM0730C','CL TUDELA 8')])
m.desc('Palacio Sáenz de Heredia','comenzado en 1871 (blog Por La Rioja y La Rioja Turismo): fuera de alcance',[U('alfaro-palacio-saenz-de-heredia')])
m.desc('Palacio Remírez','de 1865: fuera de alcance',[U('alfaro-palacio-remirez')])
m.desc('Antigua Cárcel','de 1867: fuera de alcance',[U('alfaro-antigua-carcel')])
m.desc('Ninfeo romano','resto romano del s. I: fuera de alcance',[U('alfaro-ninfeo-romano')])
m.desc('Puente romano','restos de un puente romano: fuera de alcance',[U('alfaro-puente-romano')])
m.desc('Plaza de toros','de 1925: fuera de alcance',[U('alfaro-plaza-de-toros')])
rest(m);m.save()

# Rincón de Soto
RW='http://aytorincondesoto.larioja.org/rincon-de-soto/situacion-y-descripcion-de-la-localidad'
m=q(M('Rincón de Soto'),'Rincón de Soto');webr(m,RW)
m.ok('Iglesia San Miguel Arcangel','osm-w-99199647',[U('rincon-de-soto'),RW])
rest(m);m.save()
