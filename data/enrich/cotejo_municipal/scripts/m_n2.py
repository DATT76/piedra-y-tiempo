import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
def nowe(m): m.d['fuentes'].append({'url':'(sin web municipal en el Excel)','tipo':'web municipal','leida':False})
# Camprovín
m=M('Camprovín');C='https://camprovin.com/';m.src(C+'historia-de-camprovin/','web municipal: historia');m.src(C+'?avada_portfolio=iglesia-san-martin','web municipal: iglesia');m.src(C+'?avada_portfolio=ermita','web municipal: ermita');m.src(B+'search?q=Camprovín','blog Por La Rioja')
m.alta('iglesia-san-martin-camprovin','Iglesia de San Martín (Camprovín)','iglesia',42.35413,-2.72281,[16],[],'alta',[C+'historia-de-camprovin/',C+'?avada_portfolio=iglesia-san-martin',B+'2025/04/camprovin.html'],
  'Templo de tres naves y cabecera de sillería, comenzado hacia 1545 y terminado hacia 1580 por Martín Pérez de Solarte; perteneció al monasterio de San Millán de 1076 a 1835; la torre se hundió en 1835 y se rehízo en 1965 en estilo racionalista (web municipal); retablo clasicista (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 2993807WM2829S (plaza de la Iglesia, 2), 42.35413,-2.72281.',
  [catc('2993807WM2829S','PZ IGLESIA 2, uso religioso')])
m.ok('Virgen del Tajo','osm-w-1028347304',[C+'?avada_portfolio=ermita'],'planta del s. XII, rehecha en el XVII, restaurada en 1947: coincide')
m.duda('Iglesia de San Román (Mahave)','ficha sin fecha y sin datos en la web ni en el blog',[C+'historia-de-camprovin/'])
m.save()
# Cañas
m=M('Cañas');A='https://aytocanias.larioja.org/canas/arte/';m.src(A+'monasterio-e-iglesia-de-santa-maria-del-salvador-de-canas','web municipal: monasterio');m.src(A+'ermita-de-santa-maria','web municipal: ermita');m.src(A+'iglesia-parroquial-de-la-asuncion','web municipal: iglesia');m.src(B+'search?q=Cañas','blog Por La Rioja')
m.ok('Monasterio de Cañas','Q2718385',[A+'monasterio-e-iglesia-de-santa-maria-del-salvador-de-canas'],'ss. XII-XVIII: coincide')
m.alta('iglesia-asuncion-canas','Iglesia de la Asunción (Cañas)','iglesia',42.392066,-2.849267,[12,16,18],['románico'],'alta',[A+'iglesia-parroquial-de-la-asuncion',B+'2025/04/canas.html'],
  'Iglesia de sillería de una nave de tres tramos: muros de la nave del s. XII, cabecera, sacristía y torre del XVI y cubierta barroca del XVIII; retablo mayor con un primer cuerpo de 1540 (web municipal y blog Por La Rioja). Coordenadas: centroide del templo OSM way/248390515, 42.392066,-2.849267; el blog da 42.392051,-2.848963 (a 25 m).',
  [osmc('way/248390515'),blogc(B+'2025/04/canas.html','42.392051,-2.848963')],osm=['way/248390515'])
m.alta('ermita-santa-maria-canas','Ermita de Santa María (Cañas)','ermita',42.38774,-2.85949,[16,17],[],'alta',[A+'ermita-de-santa-maria',B+'2025/07/canas-ermita-de-santa-maria.html'],
  'Ermita de mampostería del s. XVI, rehecha y abovedada hacia 1627 por Pedro de la Cuesta, de una nave de tres tramos y cabecera rectangular; retablo del XVII (web municipal y blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 001700200WM19C (diseminado de Cañas, 33), 42.38774,-2.85949, donde cae el punto del blog.',
  [catc('001700200WM19C','DS CAÑAS 33, uso religioso')])
m.desc('Busto de Fray Domingo de Silos','escultura moderna',[B+'2025/07/canas-busto-de-fray-domingo-de-silos.html'])
m.save()
# Canillas de Río Tuerto
m=M('Canillas de Río Tuerto');W='https://aytocanillasderiotuerto.larioja.org/canillas-de-rio-tuerto/monumentos';m.src(W,'web municipal: monumentos');m.src('https://es.wikipedia.org/wiki/Canillas_de_Río_Tuerto','Wikipedia');m.src(B+'search?q=Canillas+de+Río+Tuerto','blog Por La Rioja')
m.alta('iglesia-san-martin-canillas','Iglesia de San Martín (Canillas de Río Tuerto)','iglesia',42.39957,-2.84155,[13,16,17,18],[],'alta',[W,B+'2025/07/canillas-de-rio-tuerto-iglesia-de-san.html'],
  'Iglesia de los ss. XIII-XVIII, convertida en mausoleo de los Manso de Zúñiga (web municipal); nave de tres tramos de sillería y mampostería; retablo mayor de Santiago del Amo, de 1713 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 3143901WM1934S (plaza Mayor, 10), 42.39957,-2.84155, donde cae el punto del blog.',
  [catc('3143901WM1934S','PZ MAYOR 10, uso religioso'),blogc(B+'2025/07/canillas-de-rio-tuerto-iglesia-de-san.html','42.399626,-2.841343')])
m.alta('palacio-manso-zuniga-canillas','Palacio de los Manso de Zúñiga','palacio',42.399753,-2.84096,[17],[],'media',[B+'2025/04/canillas-de-rio-tuerto.html','https://es.wikipedia.org/wiki/Canillas_de_Río_Tuerto',W],
  'Palacete de los Manso de Zúñiga, condes de Hervías, junto a la iglesia, con planta baja de sillería y alta de ladrillo, del s. XVII (blog Por La Rioja); expediente de BIC incoado el 18 de febrero de 1985 (Wikipedia). Coordenadas: punto del blog, 42.399753,-2.84096, dentro de la parcela catastral 3344002WM1934S (calle Valvanera, 1 A), que coincide con la calle que da el blog.',
  [blogc(B+'2025/04/canillas-de-rio-tuerto.html','42.399753,-2.840960'),catc('3344002WM1934S','CL VALVANERA 1(A)')])
m.save()
# Cárdenas
m=M('Cárdenas');m.d['fuentes'].append({'url':'https://cardenas.sedelectronica.es/info.0','tipo':'web municipal','leida':True,'nota':'sede electrónica sin información de patrimonio'});m.src(B+'search?q=Cárdenas','blog Por La Rioja')
m.alta('iglesia-asuncion-cardenas','Iglesia de la Asunción (Cárdenas)','iglesia',42.37428,-2.76645,[16,17],[],'media',[B+'2025/04/cardenas.html'],
  'Iglesia de sillería y mampostería de los ss. XVI y XVII, con altar mayor de mediados del XVII; la torre actual es de 1988-1989 (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 9315303WM1991N, 42.37428,-2.76645; templo OSM way/95858712 a 9 m del punto del blog. Una sola fuente.',
  [catc('9315303WM1991N','CL LUIS MERINO 1, uso religioso'),osmc('way/95858712')],osm=['way/95858712'])
m.desc('Ermita de la Virgen del Pilar','1993-1995 (ya excluida)',[B+'2025/07/cardenas-ermita-de-la-virgen-del-pilar.html'])
m.save()
# Castroviejo
m=M('Castroviejo');nowe(m);m.src(B+'search?q=Castroviejo','blog Por La Rioja')
m.corr('osm-w-96073934','Iglesia de San Ildefonso','el blog la da de la segunda mitad del s. XVI con torre acabada en el XVIII; la ficha (Wikipedia) decía s. XVII',[B+'2025/07/castroviejo-iglesia-de-san-ildefonso.html'],
  set={'segun':SG('Según algunas fuentes, del s. XVII; según otras, de la segunda mitad del s. XVI, con la torre acabada en el XVIII.','According to some sources, 17th century; according to others, second half of the 16th century, with the tower finished in the 18th.','Selon certaines sources, du XVIIe siècle ; selon d’autres, de la seconde moitié du XVIe siècle, avec la tour achevée au XVIIIe.')},
  datacion={'siglos':[16,17,18],'estilos':[],'conf':'media','src':[B+'2025/07/castroviejo-iglesia-de-san-ildefonso.html','https://es.wikipedia.org/wiki/Castroviejo'],'nota':'Templo de sillería y mampostería de la segunda mitad del s. XVI con torre acabada en el XVIII y retablos barrocos (blog Por La Rioja); Wikipedia lo da del s. XVII.'})
m.corr('osm-n-11480959521','Ermita de las Santitas','el blog la data en el s. XVIII; la ficha (Wikipedia) decía s. XVI',[B+'2025/07/castroviejo-ermita-de-las-santitas.html'],
  set={'nombre':'Ermita de las Santitas','segun':SG('Según algunas fuentes, del s. XVI; según otras, del s. XVIII.','According to some sources, 16th century; according to others, 18th century.','Selon certaines sources, du XVIe siècle ; selon d’autres, du XVIIIe siècle.')})
m.desc('Presa del río Yalde','2004',[B+'2025/04/castroviejo.html'])
m.save()
# Cordovín
m=M('Cordovín');m.src('https://aytocordovin.larioja.org/ermita2','web municipal: ermita');m.src(B+'search?q=Cordovín','blog Por La Rioja')
m.desc('Iglesia de San Miguel','inaugurada en 1832',[B+'2025/04/cordovin.html']);m.desc('Ermita de San Cristóbal','1895 (ya excluida)',['https://aytocordovin.larioja.org/ermita2'])
m.save()
# Hormilla
m=M('Hormilla');m.src('https://aytohormilla.larioja.org/municipio/arte','web municipal: arte');m.src(B+'2021/02/hormilla.html','blog Por La Rioja')
m.corr('osm-w-98049030','Iglesia Parroquial de San Martín','se añaden la torre, capillas, sacristía y último tramo de los ss. XVII y XVIII',[B+'2021/02/hormilla.html','https://aytohormilla.larioja.org/municipio/arte'],
  set={'nombre':'Iglesia Parroquial de San Martín'},
  datacion={'siglos':[16,17,18],'estilos':[],'conf':'alta','src':[B+'2021/02/hormilla.html','https://aytohormilla.larioja.org/municipio/arte'],'nota':'Proyecto de Juan Pérez de Solarte, del s. XVI; torre, capilla de la cabecera, capilla sur, sacristía y último tramo de la nave de los ss. XVII y XVIII (blog Por La Rioja); retablo mayor clasicista de mediados del XVII (web municipal).'})
m.save()
# Hormilleja
m=M('Hormilleja');m.d['fuentes'].append({'url':'https://aytohormilleja.larioja.org/','tipo':'web municipal','leida':False,'nota':'sin páginas de patrimonio legibles en el rastreo'});m.src(B+'search?q=Hormilleja','blog Por La Rioja')
m.ok('Iglesia de Santa Catalina','osm-w-732953427',[B+'2025/06/hormilleja-iglesia-de-santa-catalina.html'])
m.ok('Santa Cruz de Valpierre','osm-n-9758914255',[],'sin fecha en las fuentes')
m.duda('Casa blasonada de la familia Fernández (calle Mayor, 11; s. XVII)','el punto del blog cae en la parcela del n.º 9',[B+'2025/06/hormilleja-casa-blasonada.html'])
m.save()
