import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
# Bañares
m=M('Bañares');T='https://aytobanares.larioja.org/turismo/'
m.src(T+'iglesia-parroquial-la-santa-cruz','web municipal: iglesia');m.src(T+'ermita','web municipal: ermita');m.src(T+'castillo','web municipal: castillo');m.src(B+'search?q=Bañares','blog Por La Rioja')
m.ok('Iglesia de Santa Cruz','Q43094155',[T+'iglesia-parroquial-la-santa-cruz'],'gótica, comenzada hacia 1490: coincide')
m.ok('Ermita de Santa María la Antigua','Q22829854',[T+'ermita'],'románico del s. XII, trasladada en 1975: coincide')
m.ok('Castillo de Bañares','Q107157331',[T+'castillo'],'ss. XIV-XV, en ruinas: coincide')
m.save()
# Baños de Rioja
m=M('Baños de Rioja');A='https://aytobanosderioja.larioja.org/banos-de-rioja/arte/'
m.src(A+'iglesia-parroquial-de-la-magdalena','web municipal: iglesia');m.src(A+'torre-fuerte','web municipal: torre fuerte');m.src(B+'search?q=Baños+de+Rioja','blog Por La Rioja')
m.alta('iglesia-magdalena-banos-de-rioja','Iglesia de la Magdalena','iglesia',42.512188,-2.945292,[13,15,16,17],[],'alta',[A+'iglesia-parroquial-de-la-magdalena',B+'2025/07/banos-de-rioja-iglesia-de-la-magdalena.html'],
  'Iglesia parroquial de sillería que aprovecha elementos de un templo románico del s. XIII (pila bautismal románica del XIII), con ampliaciones y reformas en los ss. XV, XVI y XVII; retablo mayor del XVII (web municipal y blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 4668201WN0046N (calle Mayor, 7 D), 42.512188,-2.945292, donde cae el punto del blog.',
  [catc('4668201WN0046N','CL MAYOR 7(D), uso religioso'),blogc(B+'2025/07/banos-de-rioja-iglesia-de-la-magdalena.html','42.512102,-2.945287')])
m.corr('Q56189995','Torreón de Baños de Rioja','la ficha anotaba una inconsistencia (finales del s. XIII / hacia 1200); la web municipal la fecha en el s. XIII y la describe como prototipo de torre gótica de la región',[A+'torre-fuerte',B+'2025/03/banos-de-rioja.html'],
  datacion={'siglos':[13],'estilos':['gótico'],'conf':'alta','src':[A+'torre-fuerte',B+'2025/03/banos-de-rioja.html'],'nota':'Torre medieval del s. XIII, prototipo de torre gótica en la región (web municipal); 19 m de altura y muros de 1,60 m; restaurada en 2004 como alojamiento turístico (blog Por La Rioja).'})
m.ok('Ermita del Pilar','osm-w-1052828192',[B+'2025/07/banos-de-rioja-ermita-del-pilar.html'],'sin fecha en las fuentes')
m.save()
# Castañares de Rioja
m=M('Castañares de Rioja');H='https://aytocastanaresderioja.larioja.org/turismo/historiadecatanares/historia';P='https://aytocastanaresderioja.larioja.org/turismo/arte/parroquia-de-la-virgen-de-la-natividad'
m.src(H,'web municipal: historia');m.src(P,'web municipal: parroquia');m.src(B+'search?q=Castañares+de+Rioja','blog Por La Rioja')
m.corr('osm-w-688971618','Iglesia de Nuestra Señora de la Natividad','se añade el s. XVII (torre y portada desde 1606) y el gótico de la cabecera de época de los Reyes Católicos; la fecha de la cabecera difiere',[H,P,B+'2025/04/castanares-de-rioja.html'],
  set={'segun':SG('Según algunas fuentes, la cabecera se terminó en 1519; según otras, en 1529.','According to some sources, the chancel was finished in 1519; according to others, in 1529.','Selon certaines sources, le chevet fut achevé en 1519 ; selon d’autres, en 1529.')},
  datacion={'siglos':[16,17],'estilos':['gótico','clasicista'],'conf':'alta','src':[H,B+'2025/04/castanares-de-rioja.html'],'nota':'Cabecera de época de los Reyes Católicos, obra de Juan de Lesaca; el resto, clasicista, desde 1578 por Juan de Arteaga; torre y portada comenzadas en 1606 por Pedro de la Maza y Juan de Sisniega (web municipal y blog Por La Rioja).'})
m.alta('ermita-san-miguel-castanares','Ermita de San Miguel (Castañares de Rioja)','ermita',42.51527,-2.92341,[18],[],'media',[B+'2025/08/castaneres-de-rioja-ermita-de-san-miguel.html'],
  'Ermita de mampostería con esquinas de sillería, del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 000200400WN00F (diseminado de Castañares, 10), 42.51527,-2.92341, donde cae el punto del blog. Una sola fuente.',
  [catc('000200400WN00F','DS CASTAÑARES RIOJA 10, uso religioso'),blogc(B+'2025/08/castaneres-de-rioja-ermita-de-san-miguel.html','42.515360,-2.923580')])
m.alta('casa-ruiz-de-zelada-castanares','Casa de los Ruiz de Zelada','casa_senorial',42.51306,-2.93082,[18],[],'alta',[H,B+'2025/08/castaners-de-rioja-casa-ruiz-de-zelada.html'],
  'Casona de sillería de los Ruiz de Zelada, en la calle Mayor, 89. La web municipal la remonta a 1724; el blog Por La Rioja la fecha en 1754. Coordenadas: centroide de la parcela catastral 5769603WN0056N (calle Mayor, 89), 42.51306,-2.93082.',
  [catc('5769603WN0056N','CL MAYOR 89')],segun=SG('Según algunas fuentes, de 1724; según otras, de 1754.','According to some sources, from 1724; according to others, from 1754.','Selon certaines sources, de 1724 ; selon d’autres, de 1754.'))
m.duda('Casa blasonada, calle Mayor 83 (s. XVIII)','el punto del blog cae en la parcela de calle Mayor, 81',[B+'2025/08/castanares-de-rioja-casa-blasonada.html'])
m.save()
# Cirueña
m=M('Cirueña');m.src(B+'search?q=Cirueña','blog Por La Rioja (incluye Ciriñuela)')
m.ok('Ermita de los Remedios','Q106595785',[B+'2025/07/ciruena-ermita-de-la-virgen-de-los.html']);m.ok('Iglesia de San Millán (Ciriñuela)','Q106592904',[B+'2025/04/cirinuela-ciruena.html'])
m.desc('Iglesia de San Andrés','construida en 1965 sobre un templo prerrománico (ya excluida)',[B+'2025/04/ciruena.html'])
m.save()
# Corporales
m=M('Corporales');m.src(B+'search?q=Corporales','blog Por La Rioja (incluye Morales)');m.src('https://es.wikipedia.org/wiki/Corporales','Wikipedia')
m.alta('iglesia-san-roman-morales','Iglesia de San Román (Morales)','iglesia',42.42593,-3.01067,[18],[],'media',[B+'2021/02/morales-corporales.html'],
  'Iglesia del s. XVIII de mampostería y sillarejo en la aldea de Morales, notable por sus cuatro espadañas (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 0272603WM0907S (calle Iglesia, Morales, 10), 42.42593,-3.01067; edificio OSM way/974367596 a 8 m. Una sola fuente.',
  [catc('0272603WM0907S','CL IGLESIA. MORALES 10, uso religioso'),osmc('way/974367596')],osm=['way/974367596'])
m.duda('Iglesia de San Martín (Corporales; s. XVI, reformada en el XVIII)','el punto del blog cae en un vial (calle Real, 10) y no hay templo en OSM ni parcela religiosa: falta ubicación precisa',[B+'2025/04/corporales.html'])
m.duda('Torre fuerte de Corporales','vendida en 1357 a la catedral de Santo Domingo (Wikipedia); sin ubicación',['https://es.wikipedia.org/wiki/Corporales'])
m.save()
# Grañón
m=M('Grañón');G='https://granon.es/'
m.src(G+'iglesia-parroquial-san-juan-bautista/','web municipal: iglesia');m.src(G+'ermita-de-nuestra-senora-del-carrasquedo/','web municipal: Carrasquedo');m.src(G+'ermita-de-los-judios/','web municipal: ermita de los Judíos');m.src(B+'search?q=Grañón','blog Por La Rioja')
m.corr('Q99669069','Iglesia de San Juan Bautista','la web municipal añade la sacristía nueva y la torre de los ss. XVII y XVIII',[G+'iglesia-parroquial-san-juan-bautista/'],
  datacion={'siglos':[15,16,17,18],'estilos':[],'conf':'alta','src':[G+'iglesia-parroquial-san-juan-bautista/'],'nota':'Construida entre los ss. XV y XVI; sacristía nueva y torre de los ss. XVII y XVIII; pila bautismal del s. XII del primitivo monasterio de San Juan; retablo mayor hacia 1541 (Juan de Beaugrant) (web municipal).'})
m.ok('Ermita de Carrasquedo','osm-n-2330805599',[G+'ermita-de-nuestra-senora-del-carrasquedo/'],'barroca de finales del s. XVII: coincide')
m.ok('Ermita de los Judíos','osm-w-97899803',[G+'ermita-de-los-judios/'],'crucero plateresco; retablo de 1540: coincide')
m.alta('casa-senorial-calle-cano-13-granon','Casa señorial de la Calle Caño, 13','casa_senorial',42.450085,-3.026563,[18],[],'media',[B+'2025/07/granon-casa-senorial.html'],
  'Edificio de sillería y sillarejo del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 7899857VM9979N (calle del Caño, 13), 42.450085,-3.026563; el Catastro da 2020 como año de construcción, probablemente por rehabilitación. Una sola fuente.',
  [catc('7899857VM9979N','CL DEL CAÑO 13')])
m.ok('Cruz de los Valientes','osm-n-7757619829',[],'sin fecha en las fuentes')
m.save()
# Herramélluri
m=M('Herramélluri');W='https://www.herramelluri.es/'
m.src(W+'iglesia-parroquial-de-san-esteban/','web municipal: San Esteban');m.src(W+'iglesia-parroquial-de-la-natividad/','web municipal: Velasco');m.src(W+'puente-sobre-el-rio-tiron/','web municipal: puente');m.src(B+'search?q=Herramélluri','blog Por La Rioja (incluye Velasco)')
m.alta('iglesia-san-esteban-herramelluri','Iglesia de San Esteban (Herramélluri)','iglesia',42.5024,-3.01935,[16,18],[],'alta',[W+'iglesia-parroquial-de-san-esteban/',B+'2025/06/herramelluri-iglesia-de-san-esteban.html'],
  'Iglesia parroquial de San Esteban protomártir, de sillería, levantada en el s. XVI, de una nave de tres tramos; altar mayor del XVIII (blog Por La Rioja); la web municipal describe sus capillas y altares. Coordenadas: centroide de la parcela catastral de uso religioso 8557201VN9085N (calle del Río, 7), 42.5024,-3.01935; templo OSM way/97504404 a 17 m.',
  [catc('8557201VN9085N','CL RIO 7, uso religioso'),osmc('way/97504404')],osm=['way/97504404'])
m.alta('casa-grande-herramelluri','Casa Grande (Herramélluri)','palacio',42.50213,-3.01928,[18],[],'media',[B+'2025/06/herramelluri-casa-grande.html'],
  'Palacio de sillería del s. XVIII en la calle del Río, 18 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 8556413VN9085N (calle del Río, 18), 42.50213,-3.01928. Una sola fuente.',[catc('8556413VN9085N','CL RIO 18')])
m.ok('Iglesia de la Natividad (Velasco)','osm-w-1074850340',[W+'iglesia-parroquial-de-la-natividad/'])
m.desc('Puente sobre el Tirón','el actual es de 1882, reformado en 1915 (hubo puentes anteriores en 1649 y 1658)',[B+'2021/02/herramelluri.html',W+'puente-sobre-el-rio-tiron/'])
m.desc('Ermita de San Isidro (Atamauri)','de 1910 (ya excluida)',[B+'2025/06/herramelluri-ermita-de-san-isidro.html'])
m.desc('Ayuntamiento','principios del s. XX',[B+'2025/06/herramelluri-ayuntamiento.html'])
m.save()
# Hervías
m=M('Hervías');m.src('https://hervias.es/lugares-de-interes/','web municipal: lugares de interés');m.src(B+'search?q=Hervías','blog Por La Rioja')
m.ok('Iglesia de la Asunción','Q106612182',['https://hervias.es/lugares-de-interes/'],'ss. XVI-XIX: coincide');m.ok('Palacio de los Condes de Hervías','Q106612221',['https://hervias.es/lugares-de-interes/'],'s. XVIII: coincide')
m.save()
