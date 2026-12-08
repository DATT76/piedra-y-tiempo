import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
def D(s,conf,src,nota,est=()): return {'siglos':s,'estilos':list(est),'conf':conf,'src':src,'nota':nota}
NOWEB='la web no responde desde esta máquina (error TLS); leída con el buscador y el lector web'
# Anguiano (repaso ligero)
m=M('Anguiano');m.src('https://aytoanguiano.larioja.org/','web municipal',nota='portada y sección «Arte» sin textos de patrimonio; '+NOWEB);m.src(B+'search?q=Anguiano','blog Por La Rioja')
for n,i in [('Casona de la Calle Real, 25','casona-calle-real-25-anguiano'),('Ermita de la Magdalena','osm-w-1493851476'),('Iglesia de San Pedro de Cuevas','iglesia-san-pedro-de-cuevas'),('Monasterio de Valvanera','Q11693418'),('Puente de Madre de Dios','puente-madre-de-dios-anguiano'),('Iglesia de San Andrés','Q5909828'),('Crucero','osm-n-1882390653')]: m.ok(n,i,[],'coincide con la ficha (repaso ligero)')
m.ok('Ermita del Cristo (Valvanera)','osm-w-694040896',[B+'2025/07/anguiano-ermita-del-cristo.html'],'coincide (s. XVIII); OSM la llama «Ermita de la Fuente», ya anotado en la ficha')
m.alta('casa-real-20-anguiano','Casa solariega de la calle Real, 20 (Anguiano)','casa_senorial',42.261856,-2.764724,[18],[],'media',[B+'2025/07/anguiano-casa-solariega-en-calle-real-n.html'],
 'Casa con escudo de los Sáenz y Delgado Lezama fechado en 1771; la parte baja «podría ser del s. XVI» (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9590306WM1799S (calle Real, 20), 42.261856,-2.764724. Una sola fuente.',
 [catc('9590306WM1799S','CL REAL 20')],segun=SG('Según algunas fuentes, la parte baja de la casa podría ser del s. XVI; el escudo está fechado en 1771.','According to some sources, the lower part of the house may date from the 16th century; the coat of arms is dated 1771.','Selon certaines sources, la partie basse de la maison pourrait dater du XVIe siècle ; le blason est daté de 1771.'))
m.alta('casa-real-23-anguiano','Casa solariega de la calle Real, 23 (Anguiano)','casa_senorial',42.26191,-2.76507,[17],[],'baja',[B+'2025/07/anguiano-casa-solariega-en-calle-real-n_15.html'],
 'Edificio con escudo nobiliario «posiblemente del s. XVII» (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9490502WM1799S (calle Real, 23), 42.26191,-2.76507. Una sola fuente y datación aproximada.',[catc('9490502WM1799S','CL REAL 23')])
m.alta('casa-hermanos-sanchez-torres-12-anguiano','Casa solariega de la calle Hermanos Sánchez Torres, 12','casa_senorial',42.260396,-2.765578,[17,18],[],'media',[B+'2025/07/anguiano-casa-en-la-calle-hermanos.html'],
 'Casa solariega con dos escudos: el de la fachada, del s. XVII, y el de la esquina, del XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9488306WM1798N (calle Hermanos Sánchez Torres, 12), 42.260396,-2.765578; el blog da un punto a unos 10 m. Una sola fuente.',[catc('9488306WM1798N','CL HERMANOS SANCHEZ TORRES 12')])
m.corr('osm-n-2335194160','Hospital de Anguiano','estaba asignado a Brieva de Cameros, pero el punto cae en el término de Anguiano (Catastro: polígono 6, parcela 187, La Balacha, Anguiano)',['https://www1.sedecatastro.gob.es/Cartografia/mapa.aspx?refcat=26014A00600187'],set={'municipio':'Anguiano'})
m.desc('Fuente intermitente de Santa María Magdalena','fuente (fuera de tipología)',[B+'2025/07/anguiano-fuente-intermitente-de-santa.html'])
m.save(nota='Repaso ligero (municipio revisado en tareas anteriores).')
# Baños de Río Tobía
m=M('Baños de Río Tobía');m.src('https://www.ayunbrt.es/','web municipal',nota='sin datos de patrimonio con fecha');m.src(B+'search?q=Baños+de+Río+Tobía','blog Por La Rioja')
m.alta('iglesia-san-pelayo-banos-rio-tobia','Iglesia de San Pelayo','iglesia',42.33374,-2.75858,[16],[],'media',[B+'2025/07/banos-de-rio-tobia-iglesia-de-san-pelayo.html'],
 'Templo de sillería y sillarejo de finales del s. XVI, con torre levantada en 1570 por Juan de Elorriga y Juan de Baquelúa; reconstruido recientemente (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 9970603WM1897S (plaza Juan Pablo II, 10), que contiene el punto del blog. Una sola fuente.',[catc('9970603WM1897S','PZ JUAN PABLO II 10, uso religioso')])
m.alta('ermita-rosario-banos-rio-tobia','Ermita de la Virgen del Rosario (Baños de Río Tobía)','ermita',42.334217,-2.76122,[17],['barroco'],'media',[B+'2025/07/banos-de-rio-tobia-ermita-de-la-virgen_19.html'],
 'Ermita barroca de sillería del s. XVII, de una nave de cuatro tramos, costeada por fray Benito de Salazar (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 9871117WM1897S (calle Barranco, 2), la dirección que da el blog. Una sola fuente.',[catc('9871117WM1897S','CL BARRANCO 2, uso religioso')])
m.alta('ayuntamiento-banos-rio-tobia','Casa consistorial (antigua alhóndiga) de Baños de Río Tobía','palacio',42.33481,-2.76146,[16],[],'media',[B+'2025/07/banos-de-rio-tobia-ayuntamiento.html'],
 'Palacio de sillería del s. XVI construido como alhóndiga por el obispo de Barcelona fray Benito de Salazar, cuyos escudos luce; reformado en 1929 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9771408WM1897S (plaza del Ayuntamiento, 1). Una sola fuente.',[catc('9771408WM1897S','PZ DEL AYUNTAMIENTO 1')])
m.alta('casa-plaza-ayuntamiento-3-banos-rio-tobia','Casa solariega de la plaza del Ayuntamiento, 3 (Baños de Río Tobía)','casa_senorial',42.33499,-2.76135,[17],[],'media',[B+'2025/11/banos-de-rio-tobia-casa-plaza.html'],
 'Casa solariega del s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9872908WM1897S (plaza del Ayuntamiento, 3). Una sola fuente.',[catc('9872908WM1897S','PZ DEL AYUNTAMIENTO 3')])
m.alta('palacio-salazar-banos-rio-tobia','Palacio de los Salazar','palacio',42.334055,-2.761576,[17],[],'media',[B+'2025/03/banos-de-rio-tobia.html'],
 'Palacio del s. XVII de la familia Salazar, de tres alturas con galería de arcos de medio punto en la última (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 9771810WM1897S (calle Presidente Calvo Sotelo, 24, la dirección del blog); el blog copia por error unas coordenadas de Baños de Rioja. Una sola fuente.',[catc('9771810WM1897S','CL PRESIDENTE CALVO SOTELO 24')])
m.desc('Ermita de la Virgen de los Parrales','edificio de 1975',[B+'2025/07/banos-de-rio-tobia-ermita-de-la-virgen.html'])
m.save()
# Berceo
m=M('Berceo');m.src('http://aytodeberceo.larioja.org/turismoberceo/edificios-de-interes','web municipal: edificios de interés',nota=NOWEB);m.src('https://aytodeberceo.larioja.org/historiaytradiciones/historia','web municipal: historia');m.src(B+'search?q=Berceo','blog Por La Rioja')
m.desc('Iglesia de Santa Eulalia de Mérida','consagrada en 1886 (web municipal); ya excluida',['http://aytodeberceo.larioja.org/turismoberceo/edificios-de-interes',B+'2025/03/berceo.html'])
m.desc('Ayuntamiento y antiguas escuelas','finales del s. XIX (web municipal y blog)',[B+'2025/07/berceo-ayuntamiento.html'])
m.duda('Casa Grande (calle Gonzalo de Berceo, 2)','el blog la fecha a finales del s. XVIII, pero la web municipal parece llamar «Casa Grande» al edificio del Ayuntamiento, del XIX; el punto del blog cae en el n.º 32',[B+'2025/07/berceo-casa-grande.html','http://aytodeberceo.larioja.org/turismoberceo/edificios-de-interes'])
m.save()
# Brieva de Cameros
W='https://aytobrievadecameros.larioja.org/brieva-de-cameros/arte/'
m=M('Brieva de Cameros');m.src(W+'iglesia-parroquial-de-san-miguel','web municipal: San Miguel',nota=NOWEB);m.src(W+'iglesia-de-santa-maria-de-barruso','web municipal: Barruso, Soledad, crucero');m.src(B+'search?q=Brieva+de+Cameros','blog Por La Rioja')
m.ok('Iglesia de Santa María de Barruso','osm-w-793422983',[W+'iglesia-de-santa-maria-de-barruso',B+'2025/07/brieva-de-cameros-iglesia-de-santa.html'])
m.ok('Crucero de Brieva','Q56190007',[W+'iglesia-de-santa-maria-de-barruso'])
m.corr('osm-n-7780758955','Ermita de la Soledad (Brieva de Cameros)','la web y el blog le dan origen en el s. XVI con reconstrucciones o añadidos del XVIII; nombre con minúscula',[W+'iglesia-de-santa-maria-de-barruso',B+'2025/07/brieva-de-cameros-ermita-de-la-soledad.html'],
 set={'nombre':'Ermita de la Soledad'},datacion=D([16,18],'media',[W+'iglesia-de-santa-maria-de-barruso',B+'2025/07/brieva-de-cameros-ermita-de-la-soledad.html'],'Parece remontarse al s. XVI, con reconstrucciones del XVIII (web municipal y blog Por La Rioja).'))
m.alta('iglesia-san-miguel-brieva','Iglesia de San Miguel (Brieva de Cameros)','iglesia',42.16499,-2.79478,[15,16,17],['gótico'],'alta',[W+'iglesia-parroquial-de-san-miguel',B+'2025/07/brieva-de-cameros-iglesia-de-san-miguel.html'],
 'Parroquia de finales del s. XV y comienzos del XVI, de sillarejo y sillería, con dos naves y crucerías estrelladas; pórtico del XVII y retablo mayor neoclásico de 1805-1808 (web municipal y blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 7183001WM1678S (plaza Pedro Duro, 1), junto a la iglesia de OSM way/95830762.',
 [catc('7183001WM1678S','PZ D PEDRO DURO 1, uso religioso'),osmc('way/95830762')],osm=['way/95830762'])
m.alta('puente-barruso-brieva','Puente de Barruso','puente',42.164902,-2.798288,[15,16],[],'media',[B+'2025/07/brieva-de-cameros-puente-de-barruso.html'],
 'Puente de los ss. XV y XVI, con alguna modificación posterior (blog Por La Rioja). Coordenadas: centroide del puente OSM way/282348557, a 4 m del punto del blog. Una sola fuente.',[osmc('way/282348557')],osm=['way/282348557'])
m.alta('puente-del-fronton-brieva','Puente del Frontón','puente',42.164208,-2.794889,[16,17],[],'media',[B+'2025/03/brieva-de-cameros.html'],
 'Puente de sillería del s. XVI, reformado con mampostería en el XVII y reforzado con hormigón en el XX (blog Por La Rioja). Coordenadas: centroide del puente OSM way/511109066 (calle Brieva), a 2 m del punto del blog. Una sola fuente.',[osmc('way/511109066')],osm=['way/511109066'])
m.alta('casa-angel-sanchez-8-brieva','Casa de la calle Ángel Sánchez, 8 (Brieva de Cameros)','casa_senorial',42.16493,-2.79557,[18],[],'media',[B+'2025/07/brieva-de-cameros-casa-en-calle-angel.html'],
 'Casa con escudo del s. XVIII en la fachada (blog Por La Rioja). Coordenadas: parcela catastral 6983635WM1668S (calle Ángel Sánchez Esteban, 8), dentro del edificio OSM way/95830687. Una sola fuente.',[catc('6983635WM1668S','CL ANGEL SCHEZ EST 8'),osmc('way/95830687')],osm=['way/95830687'])
m.duda('Humilladero (s. XVI)','el blog le da el mismo punto que a un crucero, a 250 m del crucero de la ficha; la web lo sitúa junto a la columna del crucero, en el camino de Anguiano',[B+'2025/07/brieva-de-cameros-humilladero.html',W+'iglesia-de-santa-maria-de-barruso'])
m.duda('Casa de la plaza Marquesa de la Felguera, 2 (escudo rococó, s. XVIII)','Catastro no encuentra la dirección y el punto cae en la calle Real, 2',[B+'2025/07/brieva-de-cameros-casa-en-plaza.html'])
m.save()
# Canales de la Sierra
m=M('Canales de la Sierra');m.src('https://canalesdelasierra.sedelectronica.es/info.0','sede electrónica (sin patrimonio)',leida=False,nota='el Excel no da web municipal');m.src(B+'search?q=Canales+de+la+Sierra','blog Por La Rioja')
m.ok('Iglesia de Santa María','osm-w-791949790',[B+'2025/08/canales-de-la-sierra-iglesia-de-santa.html'])
m.ok('Ermita de San Antón','osm-w-95830971',[B+'2025/08/canales-de-la-sierra-ermita-de-san.html'],'1634: coincide')
m.corr('osm-w-100475012','Ermita de la Soledad (Canales de la Sierra)','nombre con mayúsculas indebidas («De La»)',[B+'2025/08/canales-de-la-sierra-ermita-de-la.html'],set={'nombre':'Ermita de la Soledad'})
m.corr('Q43114938','Ermita de San Cristóbal (Canales de la Sierra)','el blog la remonta al s. XII y la da por rematada en el XVII; es la única ermita porticada de La Rioja',[B+'2025/08/canales-de-la-sierra-iglesia-de-san.html'],
 set={'nombre':'Ermita de San Cristóbal'},datacion=D([12,17],'media',[B+'2025/08/canales-de-la-sierra-iglesia-de-san.html'],'Construcción iniciada en el s. XII y rematada en el XVII; una nave de cinco tramos con dos pórticos (blog Por La Rioja).',['románico']))
m.corr('Q56190040','Crucero de Canales','estaba asignado a Villavelayo; el punto cae en Canales de la Sierra (Catastro: calle Félix Iturriaga, 2)',[B+'2025/08/canales-de-la-sierra-crucero.html'],set={'municipio':'Canales de la Sierra'})
m.corr('osm-w-231618784','Ermita de San Juan de Mata','estaba asignada a Villavelayo; el punto cae en Canales de la Sierra (Catastro: polígono 4, parcela 919, San Juan); nombre completo según el blog (levantada en 1767)',[B+'2025/08/canales-de-la-sierra-ermita-de-san-juan.html'],set={'municipio':'Canales de la Sierra','nombre':'Ermita de San Juan de Mata'})
m.alta('iglesia-san-andres-teatro-canales','Antigua iglesia de San Andrés (Teatro de Canales)','iglesia',42.14127,-3.02395,[13,18],[],'media',[B+'2025/08/canales-de-la-sierra-teatro.html'],
 'Antigua iglesia de San Andrés del s. XIII, después ermita, convertida en teatro en 1771 (el más antiguo de La Rioja); cerrado en 1988 por su deterioro (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 8157003VM9685N (calle San Andrés, 1, la dirección del blog). Una sola fuente.',[catc('8157003VM9685N','CL S ANDRES 1')])
m.alta('palacio-fernan-gonzalez-canales','Palacio de Fernán González (Canales de la Sierra)','palacio',42.144172,-3.024821,[17],[],'media',[B+'2025/08/canales-de-la-sierra-palacio-de-fernan.html'],
 'Edificio de dos plantas de mampostería con esquinas de sillería, del s. XVII (blog Por La Rioja). Coordenadas: centroide de las ruinas OSM way/95831014 («Ruinas del Palacio de Fernán González»), a 10 m del punto del blog. Una sola fuente.',[osmc('way/95831014')],osm=['way/95831014'],ruinas=True,estado='En ruinas')
m.alta('casa-felix-iturriaga-12-canales','Casa de la calle Félix Iturriaga, 12 (Canales de la Sierra)','casa_senorial',42.140735,-3.024057,[17],[],'media',[B+'2025/08/canales-de-la-sierra-casa-calle-felix.html'],
 'Casa del s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 8156019VM9685N (calle Félix Iturriaga, 12), a unos 12 m del punto del blog. Una sola fuente.',[catc('8156019VM9685N','CL FELIX ITURRIAGA 12')])
m.duda('Casa de la calle San Cristóbal, 12 («posiblemente del s. XVIII»)','Catastro no encuentra el n.º 12; el punto cae en el n.º 14',[B+'2025/08/canales-de-la-sierra-casa-calle-san.html'])
for n,u in [('Puente de Barbullón (s. XVIII)','2025/08/canales-de-la-sierra-puente-de-barbullon.html'),('Puente de la Iglesia (s. XVI)','2025/08/canales-de-la-sierra-puente-de-la.html'),('Puente del Ayuntamiento (s. XVI)','2025/04/canales-de-la-sierra.html')]: m.duda(n,'el blog no da coordenadas y no hay puente identificable en OSM',[B+u])
m.save()
# Estollo
m=M('Estollo');m.src('https://aytoestollo.larioja.org/','web municipal',leida=False,nota='no responde desde esta máquina (error TLS) y el buscador no tiene páginas indexadas');m.src(B+'search?q=Estollo','blog Por La Rioja')
m.ok('Ermita de San Blas','osm-n-11366716546',[B+'2025/10/san-andres-del-valle-estollo-ermita-de.html'])
m.corr('osm-w-758944439','Ermita de San Isidro (Estollo)','el blog la fecha «quizá del s. XVIII» y su retablo es clasicista del XVII',[B+'2025/06/estollo-ermita-de-san-isidro.html'],datacion=D([18],'baja',[B+'2025/06/estollo-ermita-de-san-isidro.html'],'Edificio de mampostería y ladrillo, «quizá del s. XVIII», con caja de retablo clasicista del XVII (blog Por La Rioja).'))
m.alta('iglesia-san-andres-del-valle','Iglesia de San Andrés (San Andrés del Valle)','iglesia',42.33325,-2.84903,[16,18],[],'media',[B+'2021/03/san-andres-del-valle-estollo.html'],
 'Iglesia levantada entre los ss. XVI (cabecera) y XVIII (nave), de mampostería y sillarejo, con retablo barroco de 1660 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 2569404WM1826N (plaza de la Iglesia-San Andrés, 4). Una sola fuente.',[catc('2569404WM1826N','PZ DE LA IGLESIA-SAN ANDRES 4, uso religioso')])
m.duda('Iglesia de Nuestra Señora de la Expectación (barroca, s. XVIII)','la parcela de la calle de la Iglesia, 1 figura en Catastro como suelo sin edificar y no hay templo en OSM',[B+'2025/05/estollo.html'])
m.save()
# Ledesma de la Cogolla
m=M('Ledesma de la Cogolla');m.src('https://aytoledesmadelacogolla.larioja.org/','web municipal',leida=False,nota='no responde desde esta máquina (error TLS)');m.src(B+'search?q=Ledesma+de+la+Cogolla','blog Por La Rioja')
m.alta('iglesia-santa-maria-ledesma','Iglesia de Santa María (Ledesma de la Cogolla)','iglesia',42.31985,-2.71983,[12,18],['románico'],'media',[B+'2025/08/ledesma-de-la-cogolla-iglesia-de-santa.html'],
 'Iglesia románica del s. XII cuya techumbre de madera se cubrió con bóvedas de arista en el XVIII; el retablo del taller najerense de Francisco de Gurrea (hacia 1760) casi desapareció en la última restauración (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 3255101WM2835N (calle Peña, 27), que contiene el punto del blog y el edificio OSM way/98654632. Una sola fuente.',[catc('3255101WM2835N','CL PEÑA 27, uso religioso'),osmc('way/98654632')],osm=['way/98654632'])
m.save()
# Mansilla de la Sierra
m=M('Mansilla de la Sierra');m.src('https://aytomansilladelasierra.larioja.org/','web municipal',leida=False,nota='no responde desde esta máquina (error TLS)');m.src(B+'search?q=Mansilla+de+la+Sierra','blog Por La Rioja')
m.corr('Q137885140','Ermita de Santa Catalina (Mansilla de la Sierra)','estaba asignada a Villavelayo; el punto cae en Mansilla de la Sierra (Catastro: polígono 8, parcela 90)',[B+'2025/06/mansilla-de-la-sierra-ermita-de-santa.html'],set={'municipio':'Mansilla de la Sierra'})
m.desc('Iglesia de la Concepción','construida en 1960 al trasladar el pueblo',[B+'2025/09/mansilla-de-la-sierra-iglesia-de-la.html'])
m.desc('Antiguo pueblo sumergido','núcleo anegado en los años 60 del s. XX; no es un edificio concreto',[B+'2025/09/mansilla-de-la-sierra-antiguo-pueblo.html'])
m.duda('Puente de Suso (s. XVI, trasladado en 2000)','el punto cae en una parcela de la calle Carretera y no hay puente en OSM',[B+'2021/02/mansilla-de-la-sierra.html'])
m.save()
# Matute
W='https://aytomatute.larioja.org/municipio/edificios-de-interes/'
m=M('Matute');m.src(W+'iglesia-parroquial-de-san-roman','web municipal: San Román',nota=NOWEB);m.src(W+'42-ermita-de-la-concepcion','web municipal: Concepción');m.src(W+'ermita-de-san-quirico','web municipal: San Quirico');m.src(W+'iglesia-de-san-miguel','web municipal: San Miguel');m.src('http://aytomatute.larioja.org/municipio/historia','web municipal: historia');m.src(B+'search?q=Matute','blog Por La Rioja')
m.ok('Iglesia de San Román','osm-w-99079928',[W+'iglesia-parroquial-de-san-roman',B+'2025/08/matute-iglesia-de-san-roman.html'],'fines del XV o comienzos del XVI, torre de 1560: coincide')
m.duda('Ermita de San Quilés y Santa Julita (ficha osm-w-621262077)','la ficha está en Matute, pero el punto cae en el término de Anguiano según Catastro (polígono 1, parcela 1417, «Redonda y Valvanera»); la web de Matute la describe sin fecha. No se cambia el municipio sin otra fuente',[W+'ermita-de-san-quirico'])
m.alta('priorato-granja-villanueva-matute','Priorato de la Granja de Villanueva','monasterio',42.283155,-2.771371,[17,18],[],'media',[B+'2025/08/matute-convento-granja-de-villanueva.html'],
 'Granja conventual edificada en los ss. XVII y XVIII (blog Por La Rioja); OSM la recoge como ruinas de monasterio («Convento de la Granja», fecha de inicio 1715). Coordenadas: centroide de las ruinas OSM way/1279203947, a 36 m del punto del blog.',[osmc('way/1279203947')],osm=['way/1279203947'],ruinas=True,estado='En ruinas',
 segun=SG('Según algunas fuentes, se edificó en los ss. XVII y XVIII; según otras, se empezó en 1715.','According to some sources, it was built in the 17th and 18th centuries; according to others, it was begun in 1715.','Selon certaines sources, elle fut construite aux XVIIe et XVIIIe siècles ; selon d’autres, elle fut commencée en 1715.'))
m.duda('Ermita de la Concepción (barroca, s. XVII)','el punto cae en una parcela agraria y lo único cercano en OSM es un puente de pista; sin edificio identificable',[W+'42-ermita-de-la-concepcion',B+'2025/07/matute-ermita-de-la-concepcion.html'])
m.duda('Iglesia de San Miguel (románica, 1169, en ruina)','web y blog la describen, pero el punto cae en suelo sin edificar y no está en OSM',[W+'iglesia-de-san-miguel',B+'2025/08/matute-ermita-de-san-miguel.html'])
m.duda('Palacio de los Marqueses (1707)','el punto cae dentro de la parcela de la iglesia; sin parcela propia identificable',[B+'2025/08/matute-palacio-de-los-marqueses.html'])
m.duda('Casa Dávalos y casa de la calle Marqueses (s. XVII)','el blog no da coordenadas ni número',[B+'2025/08/matute-casa-de-la-calle-marqueses_31.html',B+'2025/08/matute-casa-de-la-calle-marqueses.html'])
m.desc('Ayuntamiento','escuela fundada en 1820 (s. XIX)',[B+'2025/08/matute-ayuntamiento.html']);m.desc('Monumento a Esteban Manuel Villegas','escultura moderna',[B+'2025/06/matute-monumento-esteban-manuel-villegas.html'])
m.save()
# Pedroso
W='https://aytopedroso.larioja.org/pedroso/arte-y-monumentos'
m=M('Pedroso');m.src(W,'web municipal: arte y monumentos',nota=NOWEB);m.src(B+'search?q=Pedroso','blog Por La Rioja')
m.ok('Iglesia Parroquial de El Salvador','Q43115795',[W,B+'2025/06/pedroso-iglesia-de-el-salvador_18.html'],'1498-1650: coincide')
m.corr('Q67914545','Iglesia de San Juan de Letrán','la web municipal la da en ruinas (clasicista del s. XVII)',[W],set={'ruinas':True,'estado':'En ruinas'})
m.duda('Ermita de Nuestra Señora del Patrocinio (2.ª mitad del XVII, reedificada en el XVIII)','web y blog la describen, pero el punto cae en una parcela agraria sin edificio en OSM',[W,B+'2025/06/pedroso-ermita-de-nuestra-senora-del.html'])
m.duda('Ermita de Santa Marina (s. XVI, rehecha en el XVII)','el punto cae en una parcela agraria sin edificio en OSM',[W,B+'2025/06/pedroso.html'])
m.duda('Ermita de Santa Teodosia (comienzos del XVI, reedificada en 1643)','el blog no da coordenadas',[B+'2025/06/pedroso-ermita-de-santa-teodosia.html'])
m.save()
# San Millán de la Cogolla
S='https://www.sanmillandelacogolla.es/parada/'
m=M('San Millán de la Cogolla');m.src('https://www.sanmillandelacogolla.es/','web municipal',nota=NOWEB);m.src(S+'ermita-de-san-roque/','web municipal: San Roque');m.src(S+'iglesia-del-carmen/','web municipal: Iglesia del Carmen');m.src(S+'ermita-de-santa-potamia/','web municipal: Santa Potamia',leida=False,nota='solo título en el buscador');m.src(B+'search?q=San+Millán+de+la+Cogolla','blog Por La Rioja')
m.ok('Monasterio de San Millán de Suso','Q2572709',[B+'2025/10/san-millan-de-la-cogolla-monasterio-de.html'])
m.ok('Ermita de San Millán (Cueva del Santo)','osm-n-9176651401',[B+'2025/07/lugar-del-rio-san-millan-de-la-cogolla.html'],'sin fecha en las fuentes')
m.corr('Q1775925','Monasterio de San Millán de Yuso','el blog sitúa el comienzo del monasterio en el s. XI; el edificio actual es de los ss. XVI-XVIII',[B+'2025/10/san-millan-de-la-cogolla-monasterio-de_9.html'],
 set={'segun':SG('Según algunas fuentes, el monasterio se empezó a construir en el s. XI; el edificio actual es de los ss. XVI-XVIII (iglesia de 1504-1540).','According to some sources, the monastery was begun in the 11th century; the present building dates from the 16th-18th centuries (church of 1504-1540).','Selon certaines sources, le monastère fut commencé au XIe siècle ; l’édifice actuel date des XVIe-XVIIIe siècles (église de 1504-1540).')})
m.corr('osm-w-1009299745','Ermita de Santa Potamia','el blog la da construida a finales del s. XVII sobre el templo anterior (parroquia hasta 1540)',[B+'2025/06/san-millan-de-la-cogolla-ermita-de.html'],
 datacion=D([12,17],'media',[B+'2025/06/san-millan-de-la-cogolla-ermita-de.html'],'Antigua iglesia de San Jorge (s. XII), parroquia hasta 1540-1542; el edificio actual se construyó a finales del s. XVII sobre el templo anterior (blog Por La Rioja).'),
 set={'segun':SG('Según algunas fuentes, es la antigua iglesia de San Jorge, del s. XII; según otras, el edificio actual es de finales del s. XVII.','According to some sources, it is the old church of San Jorge, from the 12th century; according to others, the present building dates from the late 17th century.','Selon certaines sources, c’est l’ancienne église San Jorge, du XIIe siècle ; selon d’autres, l’édifice actuel date de la fin du XVIIe siècle.')})
m.alta('ermita-san-roque-san-millan','Ermita de San Roque (San Millán de la Cogolla)','ermita',42.328236,-2.863972,[18],[],'media',[B+'2025/10/san-millan-de-la-cogolla-ermita-de-san.html',S+'ermita-de-san-roque/'],
 'Obra del s. XVIII de ladrillo y sillería, con algunas modificaciones (blog Por La Rioja); en la plaza de San Roque y todavía con culto ordinario (web municipal). Coordenadas: centroide de la parcela catastral 1364103WM1816S (plaza de San Roque, 5, la dirección del blog), a 13 m del punto del blog; Catastro la clasifica como residencial.',[catc('1364103WM1816S','PZ SAN ROQUE 5')])
m.duda('Iglesia del Carmen (Lugar del Río)','localizada (OSM way/1009339560 y parcela religiosa de Lugar del Río, 39), pero ni la web ni el blog dan fecha',[S+'iglesia-del-carmen/',B+'2025/08/lugar-del-rio-san-millan-de-la-cogolla.html'])
m.desc('Ferrería «El Infierno»','documentada desde 1856 (s. XIX)',[B+'2025/06/lugar-del-rio-san-millan-de-la-cogolla.html']);m.desc('Busto de Lorena Ojeda','escultura de 2007',[B+'2025/11/san-millan-de-la-cogolla-busto-de.html'])
m.save()
# Tobía
m=M('Tobía');m.src('https://www.tobia.es/el-pueblo/','web municipal: el pueblo',nota=NOWEB);m.src(B+'2021/04/tobia.html','blog Por La Rioja')
m.alta('osm-n-11875142425','Iglesia de Nuestra Señora de los Ángeles (Tobía)','iglesia',42.298108,-2.815591,[16],[],'media',[B+'2025/08/tobia-iglesia-de-nuestra-senora-de-los.html',B+'2021/04/tobia.html','https://www.tobia.es/el-pueblo/'],
 'Iglesia de una nave de tres tramos en sillarejo y sillería, con torre de dos cuerpos, «en estilo Reyes Católicos» de comienzos del s. XVI (blog Por La Rioja); la web municipal la describe sin fecha. Coordenadas: centroide de la parcela catastral de uso religioso 5330303WM1853S (calle Real de Abajo, 9, la dirección del blog), junto al nodo OSM node/11875142425 (antes excluido por tipo desconocido; nombre mal escrito en OSM).',
 [catc('5330303WM1853S','CL REAL DE ABAJO 9, uso religioso'),osmc('node/11875142425')],osm=['node/11875142425'])
m.desc('Fuente, lavadero y Fuente Manantona','fuentes y lavadero (fuera de tipología)',['https://www.tobia.es/el-pueblo/'])
m.save()
# Ventrosa
V='https://www.ventrosa.net/monumentos/'
m=M('Ventrosa');m.src(V+'iglesia/','web municipal: iglesia',nota=NOWEB);m.src(V+'ermita-de-villarrica/','web municipal: Villarrica');m.src(V+'puente-de-hiedra/','web municipal: puente de Hiedra');m.src(B+'search?q=Ventrosa','blog Por La Rioja')
m.corr('osm-w-847734539','Ermita de Villarrica','nombre incompleto en OSM («Ermita Villarrica»); s. XVIII coincide',[V+'ermita-de-villarrica/',B+'2025/08/ventrosa-de-la-sierra-ermita-de.html'],set={'nombre':'Ermita de Villarrica'})
m.ok('Ermita del Cristo','osm-w-985862470',[B+'2025/08/ventrosa-de-la-sierra-ermita-del-cristo.html'],'sin fecha del edificio (restaurada en 1924; crucifijo del s. XVII)')
m.corr('osm-w-377106186','Iglesia de San Pedro y San Pablo (Ventrosa)','la web da la nave de comienzos del s. XVI y capillas del crucero fechadas en 1752 y 1779; nombre completo',[V+'iglesia/',B+'2025/08/ventrosa-de-la-sierra-iglesia-de-san.html'],
 set={'nombre':'Iglesia de San Pedro y San Pablo'},datacion=D([16,18],'alta',[V+'iglesia/',B+'2025/08/ventrosa-de-la-sierra-iglesia-de-san.html'],'Nave iniciada a comienzos del s. XVI y terminada unas décadas después; capillas del crucero de 1752 y 1779; retablo mayor renacentista (web municipal y blog Por La Rioja).'))
m.alta('puente-de-la-hiedra-ventrosa','Puente de la Hiedra','puente',42.18325,-2.860623,[14],[],'media',[B+'2025/08/ventrosa-de-la-sierra-puente-de-la.html',V+'puente-de-hiedra/'],
 'Puente de sillería de 32 m sobre el Najerilla, del s. XIV (blog Por La Rioja); la web municipal lo sitúa entre la ermita de Villarrica y la venta de Goyo, sin fecha. Coordenadas: centroide de OSM way/833496047 («Puente de la Hiedra»), a 13 m del punto del blog.',[osmc('way/833496047')],osm=['way/833496047'])
m.alta('casa-consistorial-ventrosa','Casa consistorial de Ventrosa (casa de los Muñoz)','casa_senorial',42.157152,-2.850819,[18],[],'media',[B+'2025/08/ventrosa-de-la-sierra-ayuntamiento.html'],
 'Casa solariega de la segunda mitad del s. XVIII que perteneció a la familia Muñoz; hoy Ayuntamiento (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 2474802WM1627S (plaza del Ayuntamiento, 1), donde cae el punto del blog. Una sola fuente.',[catc('2474802WM1627S','PZ AYUNTAMIENTO 1')])
m.alta('casa-plaza-ayuntamiento-3-ventrosa','Casa de la plaza del Ayuntamiento, 3 (Ventrosa)','casa_senorial',42.15724,-2.85059,[18],['rococó'],'media',[B+'2025/08/ventrosa-de-la-sierra-casa-de-la-plaza.html'],
 'Caserón rococó de mediados del s. XVIII con escudo de armas de Ruiz Martínez y Sánchez Alesanco (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 2575007WM1627N (plaza del Ayuntamiento, 3). Una sola fuente.',[catc('2575007WM1627N','PZ AYUNTAMIENTO 3')])
m.alta('casa-placita-2-ventrosa','Casa de la calle Placita, 2 (Ventrosa)','casa_senorial',42.1576,-2.84911,[18],[],'media',[B+'2025/08/ventrosa-de-la-sierra-casa-calle.html'],
 'Casa edificada en 1770 (blog Por La Rioja). Coordenadas: parcela catastral 2574413WM1627S (calle Placita, 2), dentro del edificio OSM way/101814053. Una sola fuente.',[catc('2574413WM1627S','CL PLACITA 2'),osmc('way/101814053')],osm=['way/101814053'])
m.duda('Picota («parece del s. XVI»)','el punto cae en una vivienda de 2002 y no hay picota en OSM',[B+'2025/08/ventrosa-de-la-sierra-picota.html'])
m.desc('Torre del Reloj','donada en 1954',[B+'2025/11/ventrosa-de-la-sierra-torre-del-reloj.html']);m.desc('Lavadero','lavadero (fuera de tipología)',[B+'2025/08/ventrosa-de-la-sierra-lavadero.html'])
m.save()
# Villavelayo
W='https://aytovillavelayo.larioja.org/villavelayo/arte/'
m=M('Villavelayo');m.src(W+'iglesia-parroquial-de-santa-maria-de-la-asuncion','web municipal: iglesia',nota=NOWEB);m.src(W+'monumentos-historicos','web municipal: ermita de Santa Áurea');m.src(B+'search?q=Villavelayo','blog Por La Rioja')
m.corr('osm-w-102873801','Iglesia Parroquial de Santa María de la Asunción (Villavelayo)','la web municipal le atribuye un origen de los ss. VI-VII, reconstrucción románica y bóvedas góticas del Renacimiento; el blog, el primer tercio del s. XVI con materiales románicos',[W+'iglesia-parroquial-de-santa-maria-de-la-asuncion',B+'2025/08/villavelayo-iglesia-de-la-asuncion.html'],
 set={'segun':SG('Según algunas fuentes, su origen se remonta a los ss. VI-VII, con reconstrucción románica; según otras, se construyó en el primer tercio del s. XVI con materiales de la iglesia románica.','According to some sources, it dates back to the 6th-7th centuries, with a Romanesque rebuilding; according to others, it was built in the first third of the 16th century with materials from the Romanesque church.','Selon certaines sources, elle remonte aux VIe-VIIe siècles, avec une reconstruction romane ; selon d’autres, elle fut bâtie dans le premier tiers du XVIe siècle avec des matériaux de l’église romane.')})
m.ok('Ermita de Santa Áurea','osm-w-791949791',[W+'monumentos-historicos',B+'2025/08/villavelayo-ermita-de-santa-aurea.html'],'s. XVII (reconstruida en 1967): coincide')
m.alta('palacio-fernan-gonzalez-villavelayo','Palacio de Fernán González (Villavelayo)','palacio',42.130818,-2.985215,[18],[],'media',[B+'2021/05/villavelayo.html'],
 'Palacio de planta cuadrangular, de mampostería con sillares en las esquinas, del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 1345101WM0614N (calle San Roque, 4, la dirección del blog); el punto del blog cae a unos 50 m. Una sola fuente.',[catc('1345101WM0614N','CL SAN ROQUE 4')])
m.duda('Puente (origen medieval, reformado en el s. XVI)','el punto cae en una vivienda y no hay puente en OSM',[B+'2025/08/villavelayo-puente.html'])
m.save()
# Villaverde de Rioja
m=M('Villaverde de Rioja');m.src('https://aytovillaverdederioja.larioja.org/','web municipal',leida=False,nota='no responde desde esta máquina (error TLS)');m.src(B+'search?q=Villaverde+de+Rioja','blog Por La Rioja')
m.alta('iglesia-asuncion-villaverde-rioja','Iglesia de la Asunción (Villaverde de Rioja)','iglesia',42.31992,-2.813927,[16,17],[],'media',[B+'2021/05/villaverde-de-rioja.html'],
 'Iglesia comenzada en el s. XVI y acabada en el XVII (blog Por La Rioja). Coordenadas: centroide de la iglesia OSM way/102872631, a 15 m del punto del blog (parcela de la calle La Iglesia, 2). Una sola fuente.',[osmc('way/102872631')],osm=['way/102872631'])
m.desc('Ermita de San Antón','construida en 1999',[B+'2025/08/villaverde-de-rioja-ermita-de-san-anton.html'])
m.save()
# Viniegra de Abajo
m=M('Viniegra de Abajo');m.src('https://lasviniegras.es/','web municipal',nota='sin textos de patrimonio en la portada; '+NOWEB);m.src(B+'search?q=Viniegra+de+Abajo','blog Por La Rioja')
for n,i in [('Ermita de San Millán','osm-w-365302963'),('Ermita de Santiago','osm-w-861023868'),('Ermita de la Soledad','osm-w-103166526'),('Iglesia de la Asunción','osm-w-861023827')]: m.ok(n,i,[])
m.alta('puente-del-canto-viniegra-abajo','Puente Viejo o del Canto','puente',42.153885,-2.889106,[16,17],[],'media',[B+'2025/08/viniegra-de-abajo-puente-viejo-o-del.html'],
 'Puente de dos arcos de medio punto algo rebajados, de sillería y sillarejo, de finales del s. XVI o comienzos del XVII (blog Por La Rioja). Coordenadas: centroide de OSM way/846219021 («Puente Canto»), a 18 m del punto del blog. Una sola fuente.',[osmc('way/846219021')],osm=['way/846219021'])
m.alta('casa-de-la-iglesia-viniegra-abajo','Casa de la Iglesia (Viniegra de Abajo)','casa_senorial',42.154033,-2.887706,[18],[],'baja',[B+'2025/08/viniegra-de-abajo-casa-de-la-iglesia.html'],
 'Casa «seguramente del s. XVIII», de primeros dueños desconocidos (blog Por La Rioja). Coordenadas: parcela catastral 9471010WM0697S, dentro del edificio OSM way/861023883. Una sola fuente y datación aproximada.',[catc('9471010WM0697S','junto a la iglesia'),osmc('way/861023883')],osm=['way/861023883'])
m.duda('Puente del Lavadero (s. XV)','el blog no da coordenadas',[B+'2025/08/viniegra-de-abajo-puente-del-lavadero.html'])
m.desc('Casas de indianos (Pedro Montero, Miguel Montero, Villa Emilia)','sin fecha; arquitectura de indianos, posterior',[B+'2025/08/viniegra-de-abajo-casa-de-pedro-montero.html'])
m.desc('Escuelas públicas','1907',[B+'2025/08/viniegra-de-abajo-escuelas-publicas.html']);m.desc('Lavadero y Fuente de los 4 Caños','1945 y 1868',[B+'2025/08/viniegra-de-abajo-lavadero.html'])
m.save()
# Viniegra de Arriba
m=M('Viniegra de Arriba');m.src('https://aytoviniegradearriba.larioja.org/','web municipal',leida=False,nota='no responde desde esta máquina (error TLS)');m.src(B+'search?q=Viniegra+de+Arriba','blog Por La Rioja')
m.corr('osm-n-7880522431','Ermita de Santa María Magdalena (Viniegra de Arriba)','errata en el nombre («Magadalena»)',[B+'2025/08/viniegra-de-arriba-ermita-de-la.html'],set={'nombre':'Ermita de Santa María Magdalena'})
m.corr('osm-w-103166723','Iglesia de la Asunción (Viniegra de Arriba)','el blog añade capilla mayor y sacristía del s. XVIII; nombre con mayúscula indebida',[B+'2025/08/viniegra-de-arriba-iglesia-de-la.html'],
 set={'nombre':'Iglesia de la Asunción'},datacion=D([15,18],'media',[B+'2025/08/viniegra-de-arriba-iglesia-de-la.html'],'Obra gótica del s. XV; capilla mayor y sacristía del XVIII (blog Por La Rioja).',['gótico']))
m.duda('Puentes del río Castejón y de San Lorenzo (s. XVIII)','los puntos caen en calles y no hay puentes en OSM',[B+'2025/08/viniegra-de-arriba-puente-del-rio.html',B+'2025/08/viniegra-de-arriba-puente-de-san-lorenzo.html'])
m.save()
