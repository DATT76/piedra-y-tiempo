import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
# Cuzcurrita
m=M('Cuzcurrita de Río Tirón');W='https://cuzcurrita.es/monumentos/';m.src(W,'web municipal: monumentos');m.src(B+'search?q=Cuzcurrita','blog Por La Rioja')
m.ok('Iglesia de San Miguel','Q29452048',[W],'1753-1766, barroco: coincide');m.ok('Ermita de Nuestra Señora de Sorejana','Q43115542',[W],'románico tardío con tramos góticos del s. XIV: coincide');m.ok('Castillo de los Velasco','Q56190089',[W])
m.alta('puente-cuzcurrita','Puente de Cuzcurrita','puente',42.540723,-2.964469,[15,18],[],'media',[B+'2025/08/cuzcurrita-de-rio-tiron-puente.html'],
  'Puente sobre el Tirón junto al castillo, de finales del s. XV, restaurado en el s. XVIII tras una riada (blog Por La Rioja). Coordenadas: centroide del puente OSM way/78510411, 42.540723,-2.964469; el blog da 42.540787,-2.964540 (a 9 m). Una sola fuente de datación.',
  [osmc('way/78510411'),blogc(B+'2025/08/cuzcurrita-de-rio-tiron-puente.html','42.540787,-2.964540')],osm=['way/78510411'])
m.alta('ermita-tironcillo-cuzcurrita','Ermita de Nuestra Señora de Tironcillo','ermita',42.559026,-2.936537,[18],['barroco'],'alta',[W,B+'2025/08/cuzcurrita-de-rio-tiron-ermita-de_3.html'],
  'Ermita a unos 3 km del pueblo, de una nave de tres tramos con crucero cubierto por cúpula con yeserías: obra barroca de mediados del s. XVIII (web municipal). El blog Por La Rioja lee en una inscripción la fecha de 1744. Coordenadas: centroide de la parcela catastral 26056A50205035 (diseminado de Cuzcurrita, 58; paraje Tironcillo), 42.559026,-2.936537, donde cae el punto del blog.',
  [catc('26056A50205035','DS CUZCURRITA 58, Tironcillo'),blogc(B+'2025/08/cuzcurrita-de-rio-tiron-ermita-de_3.html','42.559039,-2.936351')])
m.alta('casona-calle-nueva-7-cuzcurrita','Casona de la Calle Nueva, 7','casa_senorial',42.542379,-2.963618,[18],[],'media',[B+'2025/08/cuzcurrita-de-rio-tiron-casona-calle_15.html',W],
  'Casona de sillería del s. XVIII (blog Por La Rioja); la web municipal menciona las casonas barrocas que rodean la iglesia. Coordenadas: centroide de la parcela catastral 3002704WN0130S (calle Nueva, 7), 42.542379,-2.963618.',[catc('3002704WN0130S','CL NUEVA 7')])
m.alta('casona-calle-mayor-2-cuzcurrita','Casona de la Calle Mayor, 2','casa_senorial',42.541305,-2.964723,[17],[],'media',[B+'2025/08/cuzcurrita-de-rio-tiron-casona-calle_3.html'],
  'Casa del s. XVII de tres plantas en sillería (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 3001010WN0130S (calle Mayor, 2), 42.541305,-2.964723.',[catc('3001010WN0130S','CL MAYOR 2')])
m.duda('Casona de la Calle del Cierzo, 5 (s. XVIII)','el punto del blog cae en calle del Cierzo, 10',[B+'2025/08/cuzcurrita-de-rio-tiron-casona-calle.html'])
m.duda('Casona de la Plaza Mayor, 5','sin fecha en el blog',[B+'2025/08/cuzcurrita-de-rio-tiron-casona-plaza.html'])
m.duda('Rollo','«de origen medieval», reconstruido en 1865: datación muy dudosa',[B+'2025/08/cuzcurrita-de-rio-tiron-rollo.html'])
m.desc('Lavadero','1862',[B+'2025/08/cuzcurrita-de-rio-tiron-lavadero.html'])
m.save()
# Foncea
m=M('Foncea');m.src(B+'search?q=Foncea','blog Por La Rioja');m.d['fuentes'].append({'url':'(sin web municipal en el Excel)','tipo':'web municipal','leida':False})
m.ok('Iglesia de San Miguel','osm-w-1246260925',[B+'search?q=Foncea']);m.ok('Torre Mocha','Q56190256',[])
m.duda('Muralla (s. XVI)','el punto del blog cae en una vivienda; no hay tramo de muralla en OSM',[B+'2025/08/foncea-muralla.html'])
m.duda('Hospital (1536, reedificado en 1617)','sin coordenadas',[B+'2025/08/foncea-hospital.html'])
m.desc('Ermita del Cristo de la Antigua','construida en el s. XX con material de una iglesia románica',[B+'2025/08/foncea-ermita-del-cristo-de-la-antigua.html'])
m.save()
# Fonzaleche
m=M('Fonzaleche');W='https://fonzaleche.es/lugares-de-interes-villaseca/';m.src('https://fonzaleche.es/lugrares-de-interes-fonzaleche/','web municipal: lugares de interés de Fonzaleche');m.src(W,'web municipal: lugares de interés de Villaseca');m.src(B+'search?q=Fonzaleche','blog Por La Rioja (incluye Villaseca)')
m.ok('Iglesia de San Martín','osm-w-97123747',['https://fonzaleche.es/lugrares-de-interes-fonzaleche/']);m.ok('Rollo de Villaseca (1743)','Q56190274',[B+'2021/05/villaseca-fonzaleche.html'])
m.alta('iglesia-san-roman-villaseca','Iglesia de San Román (Villaseca)','iglesia',42.598554,-2.977829,[12,13,15,16,18],['románico'],'alta',[W,B+'2025/09/villaseca-fonzaleche-iglesia-de-san.html'],
  'Iglesia rural del románico tardío de la aldea de Villaseca. El blog Por La Rioja la da de finales del s. XII, con obras que siguieron hasta el s. XV, capillas laterales del XVI y remate de la torre del XVIII; la web municipal, de comienzos del s. XIII. Coordenadas: centroide de la parcela catastral de uso religioso 1964210WN0116S (calle Iglesia, 4, Villaseca), 42.598554,-2.977829, donde cae el punto del blog.',
  [catc('1964210WN0116S','CL IGLESIA-VILLASECA 4, uso religioso'),blogc(B+'2025/09/villaseca-fonzaleche-iglesia-de-san.html','42.598682,-2.977851')],
  segun=SG('Según algunas fuentes, de finales del s. XII; según otras, de comienzos del s. XIII.','According to some sources, late 12th century; according to others, early 13th century.','Selon certaines sources, fin du XIIe siècle ; selon d’autres, début du XIIIe siècle.'))
m.duda('Ermita de la Virgen de la Cuesta (ss. XVI-XVII)','el punto del blog cae en una parcela agraria pequeña, sin edificio en OSM',[B+'2025/09/villaseca-fonzaleche-ermita-de-la.html'])
m.duda('Arco de la muralla de Villaseca (s. XV)','solo el punto del blog, sin elemento en OSM',[B+'2025/09/villaseca-fonzaleche-arco-de-la-muralla.html'])
m.duda('Palacio de la condesa de Berberana / Casa del Mayorazgo','s. XVII (blog) o finales del XV y comienzos del XVI (web): sin coordenadas',[B+'2025/05/fonzaleche.html','https://fonzaleche.es/lugrares-de-interes-fonzaleche/'])
m.desc('Ermita de San Andrés','ruinas de una ermita del s. XIX',[B+'2025/06/fonzaleche-ermita-de-san-andres.html'])
m.save()
# Galbárruli
m=M('Galbárruli');W='https://galbarruli.es/galbarruli/iglesia-de-santa-maria';m.src(W,'web municipal: iglesia de Santa María');m.src('https://galbarruli.es/castilseco/iglesia-de-san-julian','web municipal: Castilseco');m.src('https://es.wikipedia.org/wiki/Galbárruli','Wikipedia');m.src(B+'search?q=Galbárruli','blog Por La Rioja')
m.corr('osm-w-97899972','Iglesia de Santa María (San Esteban)','la web municipal documenta la advocación de Santa María (Virgen de la Antigua), con citas de 1386, 1847 y 1916; Wikipedia y OSM la llaman de San Esteban. Se pone el nombre municipal y se deja el otro entre paréntesis',[W,'https://es.wikipedia.org/wiki/Galbárruli'],set={'nombre':'Iglesia de Santa María (San Esteban)'})
m.ok('Iglesia de San Julián (Castilseco)','Q16577732',['https://galbarruli.es/castilseco/iglesia-de-san-julian'],'cabecera de finales del s. XII y nave del XIII: coincide')
m.duda('Ermita rupestre de San Martín (Castilseco)','cueva excavada en la roca, documentada en el s. XII (blog); el punto cae en parcela agraria, sin elemento en OSM',[B+'2025/07/castilseco-galbarruli-ermita-de-san.html'])
m.save()
