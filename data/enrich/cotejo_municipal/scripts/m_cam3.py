from t4_head import *
# Camero Viejo: Ajamil, Cabezón, Hornillos, Jalón, Laguna, Leza, Muro, Rabanera, San Román, Soto, Terroba, Torre

# Ajamil de Cameros
m=q(M('Ajamil de Cameros'),'Ajamil de Cameros');web(m,'https://aytoajamildecameros.larioja.org/',True,NOWEB);webr(m,'https://aytoajamildecameros.larioja.org/turismo/lugares-de-interes')
m.ok('iglesia de la Asunción (Ajamil)','Q5912272',[U('ajamil-de-cameros')],'principios del s. XVI, torre desde 1623: coincide')
m.ok('Iglesia del Dulce Nombre de María o de Santa María la Blanca (Torremuña)','Q52864018',[U('torremuna-ajamil-de-cameros')])
m.ok('Ermita de San Miguel','osm-w-673731532',[],'se mantiene la ficha; ver la duda sobre su nombre')
m.duda('Ermita de San Martín / Ermita de San Miguel','la ficha OSM «Ermita de San Miguel» está a 7 m del punto que el blog da para la ermita de San Martín (s. XVII); el blog sitúa San Miguel (s. XVII, hoy vivienda) en el pueblo, en la parcela del barrio de La Torre, 6. La web municipal dice que la antigua ermita de San Miguel (barroca del XVII) se vendió y es hoy vivienda particular, y sitúa la de San Martín (barroca del XVII, reconstruida hacia 2001) fuera del pueblo, junto al río Vargas: apunta a que la ficha OSM es en realidad San Martín, pero el nombre en OSM no coincide y no se cambia sin confirmarlo',[U('ajamil-de-cameros-ermita-de-san-martin'),U('ajamil-de-cameros-ermita-de-san-miguel'),'https://aytoajamildecameros.larioja.org/turismo/lugares-de-interes'])
m.duda('Ermita de San Miguel (Torremuña)','románica de los ss. XIII-XIV según el blog; '+SIN,[U('torremuna-ajamil-de-cameros-ermita-de')])
m.desc('Fuente medieval','fuente muy restaurada en el s. XX: fuera de alcance (las fuentes no entran)',[U('ajamil-de-cameros-fuente-medieval')])
m.desc('Acueducto','obra hidráulica de la segunda mitad del s. XVI: fuera de alcance',[U('ajamil-de-cameros-acueducto')])
m.save()

# Cabezón de Cameros (sin web municipal)
m=q(M('Cabezón de Cameros'),'Cabezón de Cameros')
m.alta('iglesia-asuncion-cabezon','Iglesia de la Asunción (Cabezón de Cameros)','iglesia',42.19644,-2.51971,[16],[],'media',[U('cabezon-de-cameros-iglesia-de-la')],
 'Obra de mampostería con esquinas de sillería de principios del s. XVI (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 9718404WM3791N (calle Iglesia, 1), a 3 m del punto del blog.'+UNA,[catc('9718404WM3791N','CL IGLESIA 1')])
m.desc('Casa de Indiano','casa de finales del s. XIX: fuera de alcance',[U('cabezon-de-cameros-casa-de-indiano')])
m.desc('Ermita de Jesús, María y José','ermita del s. XIX, hoy de uso particular: fuera de alcance',[U('cabezon-de-cameros-ermita-de-jesus')])
m.desc('Yacimiento de Valdemayor','yacimiento de icnitas: fuera de alcance',[U('cabezon-de-cameros')])
m.save()

# Hornillos de Cameros
m=q(M('Hornillos de Cameros'),'Hornillos de Cameros');web(m,'https://aytohornillosdecameros.larioja.org/',True,NOWEB);webr(m,'https://aytohornillosdecameros.larioja.org/hornillos-de-cameros/arte')
m.alta('ermita-remedios-hornillos','Ermita de los Remedios (Hornillos de Cameros)','ermita',42.21079,-2.41726,[17],[],'media',[U('hornillos-de-cameros-ermita-de-los')],
 'Ermita del s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 001401300WM47D, que contiene el punto del blog.'+UNA,[catc('001401300WM47D','Hornillos de Cameros')])
m.duda('Iglesia de la Asunción','s. XVI según el blog; el punto cae en la parcela de la plaza, 1, de uso industrial, sin edificio religioso en OSM. Además, la web municipal la da construida en el s. XVII (obras de 1651 y retablo de 1679-1684), frente al XVI del blog',[U('hornillos-de-cameros-iglesia-de-la'),'https://aytohornillosdecameros.larioja.org/hornillos-de-cameros/arte'])
m.duda('Ermita de San Adrián','s. XVII según el blog; '+NOV,[U('hornillos-de-cameros-ermita-de-san')])
m.desc('Nevera del Tinte','nevera: fuera de alcance',[U('hornillos-de-cameros')])
m.save()

# Jalón de Cameros
m=q(M('Jalón de Cameros'),'Jalón de Cameros');web(m,'https://jalondecameros.org/',True,NOWEB);webr(m,'https://jalondecameros.org/quevisitar.html')
m.alta('iglesia-san-miguel-jalon','Iglesia de San Miguel (Jalón de Cameros)','iglesia',42.218139,-2.489512,[16,17],[],'media',[U('jalon-de-cameros')],
 'Iglesia de los ss. XVI-XVII; torre, sacristía y coro del XVII (coro alto de 1649) (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/98050319 (building=church), a 9 m del punto del blog, que cae en la parcela catastral de uso religioso 2243701WM4724S (calle Iglesia, 15).'+UNA,[osmc('way/98050319'),catc('2243701WM4724S','CL IGLESIA 15')],osm=['way/98050319'])
m.duda('Ermita del Santo Cristo del Humilladero','terminada en 1655 según el blog; el punto cae en una parcela rústica y la iglesia OSM más cercana está a 53 m. La web municipal la da levantada a finales del s. XVII, con un escudo fechado en 1699',[U('jalon-de-cameros-ermita-del-santo'),'https://jalondecameros.org/quevisitar.html'])
m.save()

# Laguna de Cameros (sin web municipal)
m=q(M('Laguna de Cameros'),'Laguna de Cameros')
m.alta('iglesia-asuncion-laguna','Iglesia de la Asunción (Laguna de Cameros)','iglesia',42.17597,-2.54209,[16,17,18],[],'media',[U('laguna-de-cameros')],
 'Iglesia de la primera mitad del s. XVI, remodelada en el XVIII; la torre es de finales del XVI o comienzos del XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 7996105WM3679N (plaza José Camarero Moreno, 5), a 3 m del punto del blog.'+UNA,[catc('7996105WM3679N','PZ JOSE CAMERA MOR 5')])
m.alta('ermita-santa-apolonia-laguna','Ermita de Santa Apolonia (Laguna de Cameros)','ermita',42.163882,-2.549677,[17],[],'media',[U('laguna-de-cameros-ermita-de-santa')],
 'Ermita de mampostería del s. XVII (blog Por La Rioja). Coordenadas: elemento OSM node/12516357872 («Santa Apolonia»), a 2 m del punto del blog; también está el elemento way/1353055110 con el mismo nombre.'+UNA,[osmc('node/12516357872')],osm=['node/12516357872','way/1353055110'])
m.duda('Ermita de Santo Domingo de Silos','s. XVIII según el blog; '+SIN,[U('laguna-de-cameros-ermita-de-santo_21')])
m.duda('Ermita de Santo Domingo de Silos de la Cueva','del s. XVIII pero reedificada en 1881 según el blog; la ubicación sí está confirmada (OSM way/620409140, «Santo Domingo de Silos», a 5 m), pero no se sabe cuánto queda de la obra del XVIII',[U('laguna-de-cameros-ermita-de-santo')])
m.duda('Ermita de San Antón','ruinas del s. XVIII sin coordenadas en el blog',[U('laguna-de-cameros-ermita-de-san-anton')])
m.duda('Ermita de San Juan','ermita desacralizada, hoy vivienda, sin fecha ni coordenadas en el blog',[U('laguna-de-cameros-ermita-de-san-juan')])
m.save()

# Leza de Río Leza
m=q(M('Leza de Río Leza'),'Leza de Río Leza');web(m,'https://aytolezaderioleza.larioja.org/',True,NOINF)
m.ok('Ermita de San Martín de Leza','Q52857587',[U('leza-de-rio-leza-ermita-de-san-martin')])
m.ok('Ermita de la Virgen del Plano','osm-w-697192534',[U('leza-de-rio-leza-ermita-de-la-virgen')])
m.ok('Puente Laidiez','puente-laidiez-ribafrecha',[U('leza-de-rio-leza')],'puente entre los términos de Leza y Ribafrecha, ya dado de alta en Ribafrecha (tanda 3)')
m.alta('iglesia-santa-maria-blanca-leza','Iglesia de Santa María la Blanca (Leza de Río Leza)','iglesia',42.32943,-2.40580,[15,16],['gótico'],'media',[U('leza-de-rio-leza-iglesia-de-santa-maria')],
 'Iglesia de sillería de una nave con crucería de terceletes; los tramos de la nave parecen de la segunda mitad del s. XV, el coro alto y las capillas del segundo tramo de comienzos del XVI y las del primer tramo de hacia 1570, obra de Juan de Alzaga (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 9067903WM4896N (travesía de la Cuesta, 3, la dirección del blog), dentro del edificio OSM way/98655184 (building=church).'+UNA,[catc('9067903WM4896N','TR CUESTA 3'),osmc('way/98655184')],osm=['way/98655184'])
m.alta('puente-molino-leza','Puente del Molino (Leza de Río Leza)','puente',42.330249,-2.407867,[16],[],'media',[U('leza-de-rio-leza-puente-del-molino')],
 'Puente de piedra caliza del s. XVI (blog Por La Rioja). Coordenadas: centroide del tramo de puente OSM way/672990556 (bridge=yes), a 13 m del punto del blog.'+UNA,[osmc('way/672990556')],osm=['way/672990556'])
m.duda('Ayuntamiento','podría ser una torre fuerte medieval reformada en el s. XVIII según el blog; el punto cae en suelo sin edificar y no hay edificio en OSM que lo confirme',[U('leza-de-rio-leza-ayuntamiento')])
m.duda('Ermita del Cristo','obra popular del s. XVIII según el blog; '+SIN,[U('leza-de-rio-leza-ermita-del-cristo')])
m.desc('Palacio del conde de Torrejón','derruido totalmente según el blog',[U('leza-de-rio-leza-palacio-del-conde-de')])
m.desc('Nevera','nevera: fuera de alcance',[U('leza-de-rio-leza-nevera')])
m.save()

# Muro en Cameros
m=q(M('Muro en Cameros'),'Muro en Cameros');web(m,'https://aytomuroencameros.larioja.org/',True,NOWEB);webr(m,'https://aytomuroencameros.larioja.org/muro-en-cameros/arte/edificios-religiosos')
m.ok('Ermita de San Esteban','osm-w-1082463811',[U('muro-en-cameros')])
m.ok('Ermita de la Cruz del Monte','osm-n-9896238739',[U('muro-en-cameros-ermita-de-la-cruz-del')])
m.ok('Ermita del Cerro','osm-w-593116255',[U('muro-en-cameros-ermita-de-la-virgen-del')])
m.alta('iglesia-santa-margarita-muro','Iglesia de Santa Margarita (Muro en Cameros)','iglesia',42.225091,-2.529624,[16,18],[],'media',[U('muro-en-cameros-iglesia-de-santa')],
 'Iglesia de la segunda mitad del s. XVI que aprovecha muros de otra anterior en la sacristía y la parte baja de la torre; el cuerpo superior de la torre es de 1700 (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/99083727 (building=church), a 17 m del punto del blog.'+UNA,[osmc('way/99083727')],osm=['way/99083727'])
m.alta('caseron-manuel-gil-perez-8-muro','Caserón de la calle Manuel Gil Pérez, 8 (Muro en Cameros)','casa_senorial',42.22489,-2.52911,[18],[],'media',[U('muro-en-cameros-caseron')],
 'Casa de tres plantas que mandó construir Marcos Martínez Sáez de Tejada en 1727 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 8950405WM3785S (calle Manuel Gil Pérez, 8, la dirección del blog), a unos 7 m del punto del blog, que cae en el n.º 7.'+UNA,[catc('8950405WM3785S','CL MANUEL GIL PERE 8')])
m.save()

# Rabanera (sin web municipal)
m=q(M('Rabanera'),'Rabanera')
m.alta('iglesia-asuncion-rabanera','Iglesia de la Asunción (Rabanera)','iglesia',42.18907,-2.48601,[16,17,18],[],'media',[U('rabanera')],
 'Iglesia del s. XVI; torre, pórtico y ampliación de la sacristía de 1641, portada de 1740 y retablo de 1726 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 2510525WM4721S (calle Mayor, 41), a 1 m del punto del blog.'+UNA,[catc('2510525WM4721S','CL MAYOR 41')])
m.alta('casa-solariega-mayor-50-rabanera','Casa solariega de la calle Mayor, 50-52 (Rabanera)','casa_senorial',42.18870,-2.48613,[18],[],'media',[U('rabanera-casa-solariega')],
 'Casa solariega de la segunda mitad del s. XVIII con escudo de alabastro del solar de Valdeosera (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 2510904WM4721S (calle Mayor, 50; el n.º 52 es la parcela contigua 2510903WM4721S), a unos 9 m del punto del blog.'+UNA,[catc('2510904WM4721S','CL MAYOR 50')])
m.save()

# San Román de Cameros
m=q(M('San Román de Cameros'),'San Román de Cameros');web(m,'https://aytosanromandecameros.larioja.org/',True,NOWEB);webr(m,'https://aytosanromandecameros.larioja.org/turismo/que-visitar')
m.ok('Iglesia de la Asunción (Valdeosera)','osm-w-1329242607',[U('valdeosera-san-roman-de-cameros-iglesia')])
m.ok('iglesia de San Miguel (Montalbo en Cameros)','Q52861809',[U('montalbo-en-cameros-san-roman-de_31')])
m.ok('iglesia de la Asunción o de Santa María (Santa María en Cameros)','Q52859864',[U('santa-maria-en-cameros-san-roman-de','42.2492')])
m.duda('Crucero de San Román de Cameros (ficha Q56190531)','la ficha no tiene fecha y el blog dice que el crucero data de finales del s. XX; si es el mismo, quedaría fuera de alcance. Se deja para que lo decida el usuario',[U('san-roman-de-cameros-crucero')])
m.alta('iglesia-asuncion-san-roman','Iglesia de la Asunción (San Román de Cameros)','iglesia',42.231996,-2.474876,[16,17],[],'media',[U('san-roman-de-cameros-iglesia-de-la')],
 'Templo de principios del s. XVI; sacristía de Francisco de Pamanes (1591) y torre terminada en 1657 (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/99955324 (building=church), a 14 m del punto del blog, que cae en la parcela catastral de uso religioso 4559701WM4745N.'+UNA,[osmc('way/99955324'),catc('4559701WM4745N','CL SIMON AGREDA 3')],osm=['way/99955324'])
m.alta('iglesia-san-juan-vadillos','Iglesia de San Juan Bautista (Vadillos, San Román de Cameros)','iglesia',42.19493,-2.44904,[18],[],'media',[U('vadillos-san-roman-de-cameros')],
 'Templo del s. XVIII de una nave de tres tramos (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 5517508WM4751N (calle Real, 2, en la calle que da el blog), a 2 m del punto del blog.'+UNA,[catc('5517508WM4751N','CL REAL-VADILLOS 2')])
m.alta('iglesia-purisima-velilla','Iglesia de la Purísima Concepción (Velilla, San Román de Cameros)','iglesia',42.23442,-2.46818,[16],['renacentista'],'media',[U('velilla-san-roman-de-cameros-iglesia-de')],
 'Iglesia renacentista del segundo tercio del s. XVI (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 3961601WM4736S (calle Puente, 8), a 3 m del punto del blog.'+UNA,[catc('3961601WM4736S','CL PUENTE-VELILLA 8')])
m.alta('ermita-remedios-santa-maria-en-cameros','Ermita de la Virgen de los Remedios (Santa María en Cameros, San Román de Cameros)','ermita',42.250191,-2.502418,[18],[],'baja',[U('santa-maria-en-cameros-san-roman-de','42.2501')],
 'Ruinas de una ermita del s. XVIII de planta rectangular (blog Por La Rioja). Coordenadas: centroide de las ruinas OSM way/1445977832 (historic=ruins), a 5 m del punto del blog. Las ruinas no tienen nombre en OSM: confianza baja.',[osmc('way/1445977832')],osm=['way/1445977832'],ruinas=True,estado='En ruinas')
m.duda('Iglesia de Santiago (Avellaneda)','quizá del s. XVII según el blog; no hay parcela catastral ni edificio en OSM en el punto',[U('avellaneda-san-roman-de-cameros')])
m.duda('Ermita de Nuestra Señora de los Remedios (Montalbo en Cameros)','románica de los ss. XIII-XIV según el blog, pero sin coordenadas',[U('montalbo-en-cameros-san-roman-de')])
m.duda('Casa Solar (Valdeosera)','antigua torre fuerte de la segunda mitad del s. XV, rebajada en el XVI, con escudo de comienzos del XVIII (blog Por La Rioja); el punto cae en una parcela rústica sin edificio en OSM, a 29 m de la iglesia',[U('valdeosera-san-roman-de-cameros-casa')])
m.duda('Puente (Velilla)','«pudiera ser medieval» según el blog; sin fecha segura y sin tramo de puente en OSM',[U('velilla-san-roman-de-cameros-puente')])
m.desc('Ermita del Carmen','edificada en 1922: fuera de alcance',[U('san-roman-de-cameros-ermita-del-carmen')])
m.desc('Busto de Simón de Ágreda','escultura de 1913: fuera de alcance',[U('san-roman-de-cameros-busto-de-simon-de')])
m.desc('Fuente de los Tres Caños','fuente neoclásica: fuera de alcance',[U('san-roman-de-cameros-fuente-de-los-tres')])
m.desc('Lavadero (Velilla)','lavadero restaurado, sin fecha: fuera de alcance',[U('velilla-san-roman-de-cameros-lavadero')])
m.desc('Tejera (Velilla)','horno de tejas (ss. XII-XVIII): obra industrial, fuera de alcance',[U('velilla-san-roman-de-cameros-tejera')])
m.save()

# Soto en Cameros
m=q(M('Soto en Cameros'),'Soto en Cameros');web(m,'https://aytosotoencameros.larioja.org/',True,NOWEB);webr(m,'https://aytosotoencameros.larioja.org/soto-en-cameros/paseo-por-el-arte')
for n,i,s in [('Ermita de San Blas (Treguajantes)','osm-w-672972102',('treguajantes-soto-en-cameros-ermita-de','42.2552')),('Ermita de Serrias','osm-w-672972107',('treguajantes-soto-en-cameros-ermita-de','42.2590')),
 ('Ermita de la Virgen de Royuela','osm-w-673731541',('luezas-soto-en-cameros-ermita-de-la',)),('Ermita de la Virgen del Monte o del Santo Cristo (Trevijano)','osm-w-503323815',('trevijano-soto-en-cameros-ermita-del','42.3060')),
 ('Ermita del Pópulo o del Cúpulo (Trevijano)','osm-w-503323816',('trevijano-soto-en-cameros-ermita-del','42.3053')),('Iglesia de San Martín (Treguajantes)','osm-w-101817662',('treguajantes-soto-en-cameros-iglesia-de',)),
 ('Iglesia de San Esteban','osm-w-101819122',('soto-en-cameros-iglesia-de-san-esteban',)),('Iglesia de la Asunción (Luezas)','Q52859733',('luezas-soto-en-cameros-iglesia-de-la',))]:
    m.ok(n,i,[U(*s)])
m.alta('iglesia-san-cristobal-trevijano','Iglesia de San Cristóbal (Trevijano, Soto en Cameros)','iglesia',42.300985,-2.427874,[16],[],'media',[U('trevijano-soto-en-cameros-iglesia-de')],
 'Iglesia de una nave de tres tramos del s. XVI, quizá ampliación de otra anterior (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/101818640 (building=church), que contiene el punto del blog, en la parcela catastral de uso religioso 7335618WM4873N.'+UNA,[osmc('way/101818640'),catc('7335618WM4873N','CL MAYOR 16')],osm=['way/101818640'])
m.alta('ermita-virgen-cortijo-soto','Ermita de la Virgen del Cortijo (Soto en Cameros)','ermita',42.287361,-2.424865,[17,18],[],'media',[U('soto-en-cameros-ermita-de-la-virgen-del_23')],
 'Ermita levantada en los ss. XVII y sobre todo XVIII, quizá sobre un pequeño templo del XII asociado a un recinto defensivo (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/406268479 (amenity=place_of_worship), que contiene el punto del blog.'+UNA,[osmc('way/406268479')],osm=['way/406268479'])
m.alta('ermita-san-anton-soto','Ermita de San Antón (Soto en Cameros)','ermita',42.28489,-2.42527,[17,18],['barroco'],'media',[U('soto-en-cameros-ermita-de-san-anton')],
 'Ermita barroca de hacia 1700, hoy con otro uso (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 26146A00300262, que contiene el punto del blog.'+UNA,[catc('26146A00300262','Polígono 3 Parcela 262 C. CERRO')])
m.alta('ermita-san-martin-soto','Ermita de San Martín (Soto en Cameros)','ermita',42.29035,-2.42683,[18],[],'media',[U('soto-en-cameros-ermita-de-san-martin')],
 'Ermita de mampostería del s. XVIII, remozada en el XIX (blog Por La Rioja). Coordenadas: elemento OSM node/11172383670 («Ermita de San Martín»), a 4 m del punto del blog.'+UNA,[osmc('node/11172383670')],osm=['node/11172383670'])
m.alta('puente-molino-soto','Puente del Molino (Soto en Cameros)','puente',42.286009,-2.426359,[15,17],[],'media',[U('soto-en-cameros-puente-del-molino')],
 'Puente de sillería y mampostería del s. XV, reformado en los ss. XVII y XX (blog Por La Rioja). Coordenadas: centroide del tramo de puente OSM way/406268474 (bridge=yes), a 4 m del punto del blog.'+UNA,[osmc('way/406268474')],osm=['way/406268474'])
m.alta('puente-iglesia-soto','Puente de la Iglesia (Soto en Cameros)','puente',42.285854,-2.424587,[16],[],'baja',[U('soto-en-cameros-puente-de-la-iglesia')],
 'Puente medieval con obras del s. XVI y del XX (blog Por La Rioja). Coordenadas: centroide del tramo de puente OSM way/406271093 (bridge=yes), a 4 m del punto del blog. El blog no precisa el siglo de origen: se data por las obras del XVI.',[osmc('way/406271093')],osm=['way/406271093'])
m.alta('puente-fuente-canos-soto','Puente de la Fuente de los Caños (Soto en Cameros)','puente',42.28477,-2.422978,[16],[],'media',[U('soto-en-cameros-puente-de-la-fuente-los')],
 'Puente de un solo ojo de medio punto del s. XVI (blog Por La Rioja). Coordenadas: centroide del tramo de puente OSM way/406271087 (bridge=yes), a 9 m del punto del blog.'+UNA,[osmc('way/406271087')],osm=['way/406271087'])
m.duda('Hospital San José','construido en 1773-1775 por orden del obispo de Puerto Rico (blog Por La Rioja); el blog da la calle San Juan, 15, que no existe en Catastro, y el punto cae junto a la calle San José, 15 (7319902WM4871N). Probable errata, pero sin confirmar',[U('soto-en-cameros-hospital-san-jose')])
m.duda('Palacio del marqués de Vallejo','s. XVIII según el blog, que no da dirección; el punto cae en la parcela residencial de la calle León, 10 y no hay forma de confirmar que sea ese edificio. La web municipal lo sitúa detrás de las escuelas (hoy ayuntamiento) y lo da como arquitectura nobiliaria de los ss. XVI y XVII, frente al XVIII del blog',[U('soto-en-cameros-palacio-del-marques-de'),'https://aytosotoencameros.larioja.org/soto-en-cameros/paseo-por-el-arte'])
m.duda('Casa del Indiano','finales del s. XVIII según el blog, que no da dirección; el punto cae en la parcela de la calle Leopoldo Elías, 5 sin uso que lo confirme',[U('soto-en-cameros-casa-del-indiano')])
m.duda('Ermita de la Virgen del Campo','ruinas de los ss. XVIII-XIX según el blog; el punto cae en suelo sin edificar, sin edificio en OSM',[U('soto-en-cameros-ermita-de-la-virgen-del')])
m.duda('Ermita de San Andrés (Trevijano)','ruinas de antigüedad no identificada («pudiera ser del XVIII») según el blog',[U('trevijano-soto-en-cameros')])
m.duda('Ermita del Cementerio (Treguajantes)','ruinas de una construcción barroca del s. XVII de origen románico según el blog; el punto cae en una parcela rústica sin edificio en OSM',[U('treguajantes-soto-en-cameros-ermita-del')])
m.desc('Ermita de San Babiles','rehecha en los años 50 del s. XX y en ruina: fuera de alcance',[U('soto-en-cameros-ermita-de-san-babiles')])
m.desc('Ermita de San Andrés (Luezas)','reconstruida de nueva fábrica desde 2014: fuera de alcance',[U('luezas-soto-en-cameros-ermita-de-san')])
for t,s,n in [('Ayuntamiento','soto-en-cameros-ayuntamiento','escuela del s. XIX'),('Estatua de Juan Esteban de Elías','soto-en-cameros-estatua-de-juan-esteban','escultura del s. XIX colocada en 1920'),('Fuente de la Plaza','soto-en-cameros-fuente-de-la-plaza','fuente de 1857'),('Fuente de los Caños','soto-en-cameros-fuente-de-los-canos','fuente (las fuentes no entran)'),('Molino del Arriuco','soto-en-cameros-molino-del-arriuco','molino (obra industrial)'),('Nevera','soto-en-cameros-nevera','nevera'),('Nevera (Trevijano)','trevijano-soto-en-cameros-nevera','nevera'),('Fuente (Trevijano)','trevijano-soto-en-cameros-fuente','fuente de 1918'),('Dolmen del Collado del Mallo','trevijano-soto-en-cameros-dolmen-del','dolmen prehistórico')]:
    m.desc(t,n+': fuera de alcance',[U(s)])
m.save()

# Terroba (sin web municipal)
m=q(M('Terroba'),'Terroba')
m.ok('Ermita Virgen del Collado','osm-w-672972098',[U('terroba-ermita-de-la-virgen-del-collado')])
m.ok('Ermita Virgen del Villar','osm-w-672972100',[U('terroba-ermita-de-la-virgen-del-villar')])
m.alta('iglesia-santa-eulalia-terroba','Iglesia de Santa Eulalia (Terroba)','iglesia',42.257189,-2.443176,[16],[],'media',[U('terroba-iglesia-de-santa-eulalia')],
 'Templo comenzado hacia 1530; el coro se empezó en 1548 (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/379222572 (building=church), a 14 m del punto del blog, que cae en la parcela catastral de uso religioso 6087012WM4768N (calle Iglesia, 8).'+UNA,[osmc('way/379222572'),catc('6087012WM4768N','CL IGLESIA 8')],osm=['way/379222572'])
m.duda('Ermita de San Cristóbal','solo quedan ruinas, sin fecha en el blog, en una parcela rústica',[U('terroba')])
m.save()

# Torre en Cameros (sin web municipal)
m=q(M('Torre en Cameros'),'Torre en Cameros')
m.ok('Ermita del Buen Suceso','osm-w-673731539',[U('torre-en-cameros-ermita-del-buen-suceso')])
m.corr('Q126831078','casa consistorial de Torre en Cameros','casa consistorial clasificada como torre por el nombre del municipio; pasa a edificio civil (palacio), como en Robres del Castillo',['https://www.wikidata.org/wiki/Q126831078'],set={'tipo':'palacio'})
m.alta('iglesia-san-martin-torre','Iglesia de San Martín (Torre en Cameros)','iglesia',42.241482,-2.518511,[16],[],'media',[U('torre-en-cameros')],
 'Iglesia de mampostería y sillarejo del s. XVI, rehabilitada en 2008 (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/406265911 (building=church), a 18 m del punto del blog, que cae en la parcela catastral de uso religioso 9870703WM3797S.'+UNA,[osmc('way/406265911'),catc('9870703WM3797S','CL CANTON 5')],osm=['way/406265911'])
m.save()
