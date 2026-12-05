"""t60: última revisión en repositorios académicos (Dialnet/Enciclopedia del Románico, Berceo, Brocar, Pyrenae). Se ejecuta una sola vez."""
import json,sys
sys.path.insert(0,'.')
from dec import add
DN='https://dialnet.unirioja.es/descarga/articulo/'
ER=lambda c,m:f"{DN}{c}.pdf"  # Enciclopedia del Románico en La Rioja (Fundación Santa María la Real), capítulo {m} en Dialnet
def S(i,**k): return {'id':i,'solo_set':True,'set':k}
def seg(es,en,fr): return {'es':es,'en':en,'fr':fr}
L=[
 ('Q56190256',[14],[],'alta',[ER(8373800,'Foncea')],'Enciclopedia del Románico (Foncea): «torre fuerte del siglo XIV»; los Mendoza, señores desde 1366, construyeron la torre'),
 S('Q56190256',segun=None),
 ('osm-w-97899972',[13,14,16,17,18],['románico'],'alta',[ER(8373798,'Galbárruli')],'Enciclopedia del Románico (Galbárruli): originalmente tardorrománico de la 2.ª mitad del s. XIII y comienzos del XIV; modificaciones de los ss. XVI-XVIII'),
 S('osm-w-97899972',segun=None),
 ('Q43115597',[10,11,18],['mozárabe'],'alta',[ER(8373652,'Torrecilla en Cameros')],'Enciclopedia del Románico (Torrecilla): ábside datable desde h. 950 (Moya Valgañón) o entre mediados del X y el XI temprano (Arbeiter/Noack-Haley); nave del s. XVIII'),
 S('Q43115597',segun=None),
 ('Q43116127',[10,11,16],['mozárabe'],'alta',[ER(8373652,'Torrecilla en Cameros')],'Enciclopedia del Románico (Torrecilla): cabecera de carácter mozárabe, cronología desde h. 950 / finales del X; nave no anterior al s. XVI (pintura con fecha 1565)'),
 S('Q43116127',segun=None),
 ('Q16489562',[5,10],['paleocristiano'],'alta',[ER(8373649,'Tricio')],'Enciclopedia del Románico (Tricio): basílica paleocristiana de los ss. IV-V (De las Heras); cúpula datada en los ss. VI-VII o en el X (hipótesis más aceptada); L. Caballero la sitúa en los ss. IX-X'),
 S('Q16489562',segun=seg('Según algunas fuentes, basílica paleocristiana de los ss. IV-V reformada en el s. X; según otras, obra de los ss. IX-X.','According to some sources, an Early Christian basilica of the 4th–5th centuries remodelled in the 10th century; according to others, a 9th–10th-century building.','Selon certaines sources, basilique paléochrétienne des IVe-Ve siècles remaniée au Xe siècle ; selon d’autres, édifice des IXe-Xe siècles.')),
 ('lr-iglesia-de-santa-maria-de-robres',[13,14,16],['románico'],'alta',[ER(8373667,'Robres del Castillo')],'Enciclopedia del Románico (Robres): documentada en el s. XIV; conserva restos de los ss. XIII, XIV y XVI; nave tardorrománica del s. XIII y cabecera añadida en el s. XVI'),
 S('lr-iglesia-de-santa-maria-de-robres',segun=None),
 ('lr-iglesia-de-santa-elena-de-turza',[15,16],[],'alta',[ER(8373682,'Nájera'),'https://listaroja.hispanianostra.org/ficha/iglesia-santa-elena/'],'Enciclopedia del Románico (Nájera, pila de Turza): «iglesia de los siglos XV y XVI»'),
 S('lr-iglesia-de-santa-elena-de-turza',segun=seg('Según algunas fuentes, ss. XV-XVI; según otras, ss. XVI-XVII.','According to some sources, 15th–16th centuries; according to others, 16th–17th centuries.','Selon certaines sources, XVe-XVIe siècles ; selon d’autres, XVIe-XVIIe siècles.')),
 ('Q137885140',[12],['románico'],'alta',[ER(8373688,'Mansilla de la Sierra')],'Enciclopedia del Románico (Mansilla): según M. Sáenz Rodríguez, su estilo delata un s. XII avanzado'),
 S('Q137885140',segun=None),
 ('Q52864018',[16,17,18],[],'alta',[ER(8373651,'Torremuña'),'https://porlarioja.blogspot.com/'],'Enciclopedia del Románico (Torremuña): «ruinas de su antigua iglesia del siglo XVI»; el blog añade sacristía del XVII y pórtico del XVIII. La «Época: s. XII» de la Lista Roja corresponde a la documentación del lugar'),
 S('Q52864018',duda=None),
 ('Q141257559',[10,11,12],[],'alta',[ER(8373791,'Lagunilla del Jubera / Jubera'),'https://listaroja.hispanianostra.org/ficha/castillo-de-jubera/'],'Enciclopedia del Románico: castillo «con restos de los siglos X-XII»'),
 ('osm-w-672972111',[14,16,17],['románico','gótico'],'alta',[ER(8373819,'Bucesta'),'https://porlarioja.blogspot.com/2025/03/altitud-1.html'],'Enciclopedia del Románico (Iglesia Vieja de Bucesta): construcción tardía del s. XIV con formas románicas y esquemas góticos; capillas desde el s. XVI y reformas en 1570'),
 ('osm-r-15449430',[13,14,15],[],'alta',[DN+'1387394.pdf','https://www.museodelarioja.es/museodeltorreon/'],'R. Foncea López, Berceo 148 (2005): probablemente construida tras el fuero de 1187; primera referencia documental en 1288 (reconstrucción), obras en el s. XIV y documentadas en el XV; el Museo del Torreón la sitúa desde el s. XIII'),
 S('osm-r-15449430',duda=None),
 ('Q6058468',[18],[],'alta',[DN+'258143.pdf'],'R. Foncea López, Berceo 142 (2002): construida en la primera década del s. XVIII sobre una casa anterior comprada en 1702'),
 S('Q6058468',segun=None),
 ('Q5050375',[10,11],[],'media',['https://publicaciones.unirioja.es/ojs/index.php/brocar/article/view/1802','https://dialnet.unirioja.es/servlet/articulo?codigo=3323993','https://www.clavijo.es/el-castillo/'],'Ruiz-Navarro (Brocar): fortaleza de origen musulmán, no posterior a 923; Moya Valgañón (Inventario): conjunto cristiano de la 2.ª mitad del X o del XI; Gil Zubillaga (Estrato 2001): anterior a las menciones de h. 1000'),
 S('Q5050375',segun=seg('Según algunas fuentes, fortaleza musulmana anterior al año 923; según otras, conjunto cristiano de la 2.ª mitad del s. X o del s. XI.','According to some sources, a Muslim fortress built before 923; according to others, a Christian complex from the second half of the 10th century or the 11th century.','Selon certaines sources, forteresse musulmane antérieure à 923 ; selon d’autres, ensemble chrétien de la seconde moitié du Xe siècle ou du XIe siècle.')),
 ('Q56190479',[13,14,15,16],[],'media',[DN+'124667.pdf','https://www.xn--castillosdeespaa-lub.es/es/content/nieva-de-cameros-castillo-de'],'M. Á. Castellano Huerta, Brocar 16 (1990): «podría fecharse en el siglo XIII y XIV», con reformas tardías; la AEAC atribuye los restos a finales del XV y principios del XVI'),
 S('Q56190479',segun=seg('Según algunas fuentes, ss. XIII-XIV con reformas posteriores; según otras, restos de finales del s. XV y principios del XVI.','According to some sources, 13th–14th centuries with later alterations; according to others, remains from the late 15th and early 16th centuries.','Selon certaines sources, XIIIe-XIVe siècles avec des remaniements postérieurs ; selon d’autres, vestiges de la fin du XVe et du début du XVIe siècle.')),
 ('Q52850976',[12,14],[],'media',['https://listaroja.hispanianostra.org/ficha/castillo-de-castanares-de-las-cuevas/',DN+'124667.pdf'],'Lista Roja: «Época: siglo XII»; Castellano Huerta (Brocar 16, 1990): no aparece en la documentación de los ss. XI-XII y su construcción hay que fijarla posiblemente en el s. XIV'),
 S('Q52850976',segun=seg('Según algunas fuentes, s. XII; según otras, posiblemente s. XIV.','According to some sources, 12th century; according to others, possibly 14th century.','Selon certaines sources, XIIe siècle ; selon d’autres, peut-être XIVe siècle.')),
 ('Q106576711',[11],[],'alta',[DN+'554293.pdf',DN+'4477281.pdf'],'Martínez Ocio (Berceo): puente fundado por Santo Domingo (s. XI); tras la riada de 1775 el paso fue de madera hasta la reconstrucción de 1861-1864, a la que corresponde la fábrica actual'),
 S('Q106576711',duda=None,estado='Fábrica actual reconstruida en 1861-1864 (Martínez Ocio, Berceo)'),
 ('Q11693418',[15,17,18],['clasicista'],'alta',[ER(8373830,'Anguiano'),DN+'1112889.pdf'],'Enciclopedia del Románico (Anguiano): cuerpo principal de la iglesia terminado en 1464 tras el incendio de 1413; R. Foncea López, Berceo 146 (2004): renovación del s. XVII con lenguaje clasicista y reformas del XVIII. Lo románico es la talla de la Virgen, no el edificio'),
 S('Q11693418',duda=None),
 ('Q57305557',[18],[],'alta',['https://www.museodelarioja.es/el-museo/el-palacio/','https://dialnet.unirioja.es/servlet/articulo?codigo=5979666'],'Construido a mediados del s. XVIII (1752) por Pedro Ruiz de la Porta (Museo de La Rioja; «El montaje del Museo de la Rioja», Dialnet)'),
 S('Q57305557',duda=None),
 ('lr-santa-maria-de-rute',[6,7,10,12],['visigodo'],'alta',['https://doi.org/10.1344/Pyrenae2024.vol55num2.8','https://listaroja.hispanianostra.org/ficha/santa-maria-de-rute/'],'Alonso-Fernández y Jiménez-Echevarría, Pyrenae 55(2) 2024: Ventas Blancas, fábricas de finales del s. VI o 1.ª mitad del VII, con bóvedas de toba añadidas en el s. X (lecturas murarias y 14C); monasterio en el s. XII (Lista Roja)'),
 ('Q41262642',[6,7,10,16],['visigodo'],'alta',['https://doi.org/10.1344/Pyrenae2024.vol55num2.8',ER(8373649,'Tricio'),'https://porlarioja.blogspot.com/2021/04/santa-coloma.html'],'Pyrenae 55(2) 2024: el martyrium anejo a la parroquia se construyó a finales del s. VI o 1.ª mitad del VII, con bóvedas de toba del s. X; la iglesia, terminada antes de 1546'),
]
add(L)
print(len(L))
