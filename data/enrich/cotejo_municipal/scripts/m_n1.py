import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
def nowe(m): m.d['fuentes'].append({'url':'(sin web municipal en el Excel)','tipo':'web municipal','leida':False})
# Alesanco
m=M('Alesanco');A='https://aytoalesanco.larioja.org/alesanco/'
m.src(A+'arte/parroquia-de-nuestra-senora-santa-maria-de-la-asuncion','web municipal: parroquia');m.src(A+'arte/ermita-de-nuestra-senora-del-prado','web municipal: ermita');m.src('https://aytoalesanco.larioja.org/alesanco/cultura-y-ocio/cofradia-de-san-esteban-martir','web municipal: cofradía');m.src(B+'search?q=Alesanco','blog Por La Rioja')
m.corr('Q106595844','Iglesia de Santa María de la Asunción','la web municipal la da de la primera mitad del s. XVI, de tradición gótica, ampliada un siglo después; el blog, terminada a finales del XVII',[A+'arte/parroquia-de-nuestra-senora-santa-maria-de-la-asuncion',B+'2025/02/alesanco.html'],
  datacion={'siglos':[16,17],'estilos':['gótico'],'conf':'alta','src':[A+'arte/parroquia-de-nuestra-senora-santa-maria-de-la-asuncion',B+'2025/02/alesanco.html'],'nota':'Iglesia de la primera mitad del s. XVI, de tradición gótica; un siglo más tarde se amplió la nave y se construyeron nuevas dependencias (web municipal); terminada a finales del XVII; retablo mayor barroco de 1769 (blog Por La Rioja).'})
m.corr('Q106595873','Ermita de la Virgen del Prado','la web municipal (cofradía de San Esteban) la da del s. XV; la ficha no tenía fecha',['https://aytoalesanco.larioja.org/alesanco/cultura-y-ocio/cofradia-de-san-esteban-martir',A+'arte/ermita-de-nuestra-senora-del-prado'],
  datacion={'siglos':[15],'estilos':[],'conf':'media','src':['https://aytoalesanco.larioja.org/alesanco/cultura-y-ocio/cofradia-de-san-esteban-martir'],'nota':'«Tenemos otra [ermita] del siglo XV dedicada a Nuestra Señora la Virgen del Prado» (web municipal); levantada sobre las ruinas de una iglesia románica de San Pelayo y ampliada después.'})
m.alta('casa-consistorial-alesanco','Casa consistorial de Alesanco','palacio',42.414,-2.81731,[18],[],'media',[B+'2025/07/alesanco-ayuntamiento.html'],
  'Edificio de ladrillo del s. XVIII en la plaza de la Constitución, 6 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5059401WM1955N (plaza de la Constitución, 6), 42.414,-2.81731. Una sola fuente.',[catc('5059401WM1955N','PZ CONSTITUCION 6')])
m.duda('Hospedería (calle Mayor, 18; ss. XVI-XVIII, rehecha en 1852)','el punto cae en la parcela de calle Mayor, 20, y fue rehecha en el XIX',[B+'2025/07/alesanco-hospederia.html'])
m.desc('Fuente de la Plaza','sin fecha antigua (restaurada en 2022)',[B+'2025/07/alesanco-fuente-de-la-plaza.html'])
m.save()
# Alesón
m=M('Alesón');m.d['fuentes'].append({'url':'http://www.aleson.es','tipo':'web municipal','leida':False,'nota':'el Excel ya indica que no responde; tampoco responde desde aquí'});m.src(B+'2025/02/aleson.html','blog Por La Rioja')
m.ok('Iglesia de San Martín','Q106610502',[B+'2025/02/aleson.html'],'comienzos del s. XVI, terminada en los siguientes: coincide');m.save()
# Arenzana de Abajo
m=M('Arenzana de Abajo');T='https://aytoarenzanadeabajo.larioja.org/turismo/arte'
m.src(T,'web municipal: arte');m.src(T+'/iglesia-parroquial-de-ntra-sra-de-la-asuncion','web municipal: iglesia');m.src(T+'/cruceross','web municipal: cruceros');m.src(T+'/casas-blasonadas','web municipal: casas blasonadas');m.src(B+'search?q=Arenzana+de+Abajo','blog Por La Rioja')
m.corr('Q43115698','Iglesia Parroquial de Nuestra Señora de la Asunción','el blog añade el cuerpo inferior de la torre del s. XV y el segundo cuerpo de 1651',[T+'/iglesia-parroquial-de-ntra-sra-de-la-asuncion',B+'2025/02/arenzana-de-abajo.html'],
  datacion={'siglos':[15,16,17],'estilos':[],'conf':'alta','src':[T+'/iglesia-parroquial-de-ntra-sra-de-la-asuncion',B+'2025/02/arenzana-de-abajo.html'],'nota':'Templo de sillería de los dos últimos tercios del s. XVI; Juan Pérez de Solarte concluyó las naves (web municipal; el blog sitúa su intervención en 1561); cuerpo inferior de la torre del s. XV y segundo cuerpo de 1651, por Bartolomé de la Carrera (blog Por La Rioja). Monumento Nacional.'})
m.ok('Ermita del Carmen','Q137939983',[T+'/ermita-de-ntra-sra-del-carmen']);m.ok('Crucero de Arenzana de Abajo','Q56189872',[T+'/cruceross'])
m.alta('casona-encanado-10-arenzana-abajo','Casona de la Calle Encañado, 10','casa_senorial',42.38626,-2.71831,[17],['barroco'],'alta',[B+'2025/07/arenzana-de-abajo-casona.html',T+'/casas-blasonadas'],
  'Casa de mampostería con algo de sillería fechada en 1664, con escudo barroco de los Verano Barrenechea (blog Por La Rioja); la web municipal destaca las casas blasonadas de la villa. Coordenadas: centroide de la parcela catastral 3229706WM2932N (calle Encañado, 10; año de construcción 1664 en Catastro), 42.38626,-2.71831.',
  [catc('3229706WM2932N','CL ENCAÑADO 10')])
m.duda('Casona de la Calle Encañado, 12 (1758)','el punto del blog cae en el n.º 10; la parcela del n.º 12 es de 1920',[B+'2025/07/arenzana-de-abajo-casona_15.html'])
m.duda('Casa de la Inquisición (1556)','fecha confirmada por la web municipal, pero sin dirección; el punto del blog cae en una vivienda de 1960',[B+'2025/07/arenzana-de-abajo-casa-de-la-inquisicion.html',T])
m.duda('Crucero Nuevo y Crucero del Camino Viejo (s. XVI)','el blog da el mismo punto para los dos, en una parcela agraria del término de Tricio',[B+'2025/07/arenzana-de-abajo-crucero-nuevo.html',B+'2025/07/arenzana-de-abajo-crucero-del-camino.html'])
m.save()
# Arenzana de Arriba
m=M('Arenzana de Arriba');nowe(m);m.src(B+'search?q=Arenzana+de+Arriba','blog Por La Rioja')
m.alta('iglesia-asuncion-arenzana-arriba','Iglesia de la Asunción (Arenzana de Arriba)','iglesia',42.387757,-2.694837,[16],[],'media',[B+'2025/02/arenzana-de-arriba.html'],
  'Rodrigo de Ezquerra contrató las obras en 1546; después se hizo cargo Martín Ibáñez de Mutio y en 1569 las llevaba Juan de Huequel; torre adosada de dos cuerpos (blog Por La Rioja). El blog no da coordenadas y la sitúa en la plaza del Generalísimo, 12, hoy plaza de Juan Carlos I. Coordenadas: centroide de la única parcela catastral de uso religioso del pueblo, 5230301WM2953S (plaza Juan Carlos I, 12), 42.387757,-2.694837. Una sola fuente.',
  [catc('5230301WM2953S','PZ JUAN CARLOS I 12, uso religioso')])
m.alta('casona-plaza-juan-carlos-arenzana-arriba','Casona de la Plaza Juan Carlos I','casa_senorial',42.387615,-2.694555,[16],[],'media',[B+'2025/07/arenzana-de-arriba-casona.html'],
  'Casa del s. XVI con reformas posteriores y dos escudos en la fachada (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5230405WM2953S (plaza Juan Carlos I, 8 A), 42.387615,-2.694555, donde cae el punto del blog; el blog no da número. Una sola fuente.',
  [catc('5230405WM2953S','PZ JUAN CARLOS I 8(A)')])
m.save()
# Azofra
m=M('Azofra');m.d['fuentes'].append({'url':'https://aytoazofra.larioja.org/','tipo':'web municipal','leida':False,'nota':'sin páginas de patrimonio legibles en el rastreo'});m.src(B+'search?q=Azofra','blog Por La Rioja')
m.ok('Iglesia de Nuestra Señora de los Ángeles','Q106596016',[B+'2025/07/azofra-iglesia-de-nuestra-senora-de-los.html']);m.ok('Rollo de Azofra','Q24138031',[B+'2025/02/azofra.html'])
m.alta('casa-de-las-amas-azofra','Casa de las Amas','palacio',42.42463,-2.80148,[17],[],'media',[B+'2025/07/azofra-casa-de-las-amas.html'],
  'Palacio del s. XVII, hoy hotel (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 6371501WM1967S (calle Mayor, 5), 42.42463,-2.80148. Una sola fuente.',[catc('6371501WM1967S','CL MAYOR 5')])
m.save()
# Badarán
m=M('Badarán');m.src('https://aytobadaran.larioja.org/badaran/arte','web municipal: arte');m.src(B+'search?q=Badarán','blog Por La Rioja')
m.ok('Iglesia de Nuestra Señora de la Expectación','osm-w-95221930',['https://aytobadaran.larioja.org/badaran/arte'],'s. XVII; retablo de 1701-1705: coincide')
m.alta('casa-palacio-badaran','Casa palacio de los Torrecilla Manso','casa_senorial',42.36674,-2.80851,[17],[],'media',[B+'2025/07/badaran-casa-palacio.html'],
  'Edificio del s. XVII de dos plantas de mampostería con sillería en las esquinas y escudo de los Torrecilla Manso (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5907001WM1950N (calle del Obispo, 1), 42.36674,-2.80851. Una sola fuente.',[catc('5907001WM1950N','CL OBISPO 1')])
m.desc('Casa de la calle Nueva, 1','sin fecha',[B+'2025/07/badaran-casa.html'])
m.save()
# Bezares
m=M('Bezares');nowe(m);m.src(B+'search?q=Bezares','blog Por La Rioja')
m.ok('Iglesia Parroquial de San Martín','Q43114789',[B+'2025/07/bezares-iglesia-de-san-martin.html']);m.ok('Ermita de San Roque','osm-w-1442925015',[B+'2025/07/bezares-ermita-de-san-roque.html'],'rehecha en 1969, sin fecha de origen')
m.desc('Frontón','tipo fuera de alcance; «se piensa» del s. XVI',[B+'2025/03/bezares_27.html'])
m.save()
# Bobadilla
m=M('Bobadilla');W='https://aytobobadilla.larioja.org/bobadilla/arte';m.src(W,'web municipal: arte');m.src('https://aytobobadilla.larioja.org/bobadilla/historia/escudo','web municipal: escudo');m.src(B+'search?q=Bobadilla','blog Por La Rioja')
m.alta('iglesia-san-juan-bautista-bobadilla','Iglesia de San Juan Bautista (Bobadilla)','iglesia',42.31721,-2.75997,[14,15,16],[],'alta',[W,B+'2025/03/bobadilla_67.html'],
  'Construcción iniciada a finales del s. XIV y terminada en el primer tercio del XVI, de sillería y mampostería, con escudo de los Zúñiga en la cabecera; retablo mayor manierista; torre y fachada restauradas en 2006 (web municipal y blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 9852601WM1895S (calle Iglesia, 2), 42.31721,-2.75997; templo OSM way/96075166.',
  [catc('9852601WM1895S','CL IGLESIA 2, uso religioso'),osmc('way/96075166')],osm=['way/96075166'])
m.duda('Arco de Avellanosa (entrada de un palacio del s. XVIII)','la web municipal cita los vestigios de la Casa Palacio del XVIII; solo hay el punto del blog',[B+'2025/07/bobadilla-arco-de-avellanosa.html','https://aytobobadilla.larioja.org/bobadilla/historia/escudo'])
m.duda('Casa solariega (s. XVIII)','el punto del blog cae dentro de la iglesia',[B+'2025/07/bobadilla-casa-solariega.html'])
m.save()
