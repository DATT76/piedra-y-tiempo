import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
import ct
B='https://porlarioja.blogspot.com/'
def D(s,conf,src,nota,est=()): return {'siglos':s,'estilos':list(est),'conf':conf,'src':src,'nota':nota}
NOWEB='la web no responde desde esta máquina (error TLS); leída con el buscador y el lector web'
SIN='el punto del blog cae en una parcela rústica sin edificio en OSM; no se puede verificar la ubicación'
NOV='sin edificio en OSM ni parcela catastral que confirme el punto del blog'
def rest(m,nota='coincide con la ficha'):
    used={l.get('id') for l in m.d['lugares']}
    for x in ct.have(m.d['municipio']):
        if x['id'] not in used: m.ok(x['nombre'],x['id'],[],nota)
def q(m,s): m.src(B+'search?q='+s.replace(' ','+'),'blog Por La Rioja');return m
# Robres del Castillo
m=q(M('Robres del Castillo'),'Robres del Castillo');m.src('https://aytorobresdelcastillo.larioja.org/','web municipal',leida=False,nota=NOWEB)
m.corr('Q126831034','Casa consistorial de Robres del Castillo','estaba clasificada como «castillo» solo por el nombre del pueblo; es la casa consistorial (edificio civil)',['https://www.wikidata.org/wiki/Q126831034'],set={'tipo':'palacio'})
m.alta('osm-w-1329226368','Iglesia de San Miguel (Robres del Castillo)','iglesia',42.273917,-2.291435,[12,13,16,17],['románico'],'media',[B+'2025/10/robres-del-castillo-iglesia-de-san.html'],
 'Portada románica de finales del s. XII, nave de la segunda mitad del XIII, cabecera del XVI y altar mayor romanista del XVII (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/1329226368 (building=church), a 13 m del punto del blog. Una sola fuente.',[osmc('way/1329226368')],osm=['way/1329226368'])
m.alta('puente-barrio-santa-maria-robres','Puente del barrio de Santa María (Robres del Castillo)','puente',42.272823,-2.292336,[16],[],'media',[B+'2025/08/robres-del-castillo-puente-del-barrio.html'],
 'Puente de sillería y sillarejo del s. XVI, de un arco de medio punto de 21 m de luz y pavimento de canto rodado (blog Por La Rioja). Coordenadas: centroide del tramo de puente OSM way/296247077 (bridge=yes), a 4 m del punto del blog. Una sola fuente.',[osmc('way/296247077')],osm=['way/296247077'])
m.alta('iglesia-san-vicente-de-robres','Iglesia de San Vicente (San Vicente de Robres)','iglesia',42.26331,-2.27212,[15,18],['gótico'],'media',[B+'2021/04/san-vicente-de-robres-robres-del.html'],
 'Iglesia gótica de mampostería del s. XV remozada en el XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 000100600WM67G (plaza de la Iglesia, 1, San Vicente), que contiene el punto del blog. Una sola fuente.',[catc('000100600WM67G','PZ DE LA IGLESIA-SAN VICENTE 1')])
m.corr('osm-w-1329226364','Ermita de Sansón','la ficha no tenía siglo; el blog la da construida en el s. XVII (también llamada de Sansol)',[B+'2025/06/robres-del-castillo-ermita-de-sanson.html'],datacion=D([17],'media',[B+'2025/06/robres-del-castillo-ermita-de-sanson.html'],'Construida en el s. XVII'))
m.ok('Iglesia de Santa María','lr-iglesia-de-santa-maria-de-robres',[B+'2025/06/robres-del-castillo-iglesia-de-santa.html'])
m.ok('Castillo de Robres','Q56190520',[B+'2025/10/robres-del-castillo-castillo.html'])
for n,u in [('Iglesia de Santa Ana (Valtrujal)','2025/08/valtrujal-robres-del-castillo-iglesia.html'),('Iglesia de Santa Catalina (Dehesillas)','2025/05/altitud-975-metros.html'),('Iglesia de Santiago (Buzarra)','2025/03/buzarra-robres-del-castillo.html')]: m.duda(n,SIN,[B+u])
m.duda('Puente del Barranco (s. XV)','el blog no da coordenadas',[B+'2021/03/robres-del-castillo.html'])
m.duda('Iglesia de San Sebastián (Oliván)',NOV,[B+'2021/03/olivan-robres-del-castillo.html'])
m.desc('Ermita de Nuestra Señora del Rosario (Oliván)','obra de los ss. XIX-XX y el punto cae en el término de Munilla',[B+'2025/08/olivan-robres-del-castillo-ermita-de.html'])
m.save()
# Santa Engracia del Jubera
J=B+'2025/07/jubera-santa-engracia-del-jubera_16.html'
m=q(M('Santa Engracia del Jubera'),'Santa Engracia del Jubera')
m.corr('osm-w-99202034','Iglesia de San Nicolás (Jubera)','la ficha «Iglesia parroquial» es la iglesia de San Nicolás de Jubera (el blog la sitúa en la plaza de Jubera, 1, a 22 m): muros de la nave y portada románicos del s. XIII y cabecera con crucería estrellada',[J],set={'nombre':'Iglesia de San Nicolás (Jubera)'},datacion=D([13,16],'media',[J],'Muros de la nave y portada románicos del s. XIII; cabecera con crucería estrellada (s. XVI)',['románico']))
m.corr('osm-n-3000432041','Ermita de San Cristóbal','nombre con tilde («San Cristobal» en la ficha)',[B+'2025/08/santa-engracia-deljubera-ermita-de-san.html'],set={'nombre':'Ermita de San Cristóbal'})
m.alta('iglesia-santa-engracia','Iglesia de Santa Engracia (Santa Engracia del Jubera)','iglesia',42.31534,-2.30661,[16,18],[],'media',[B+'2025/08/santa-engracia-del-jubera-iglesia-de.html'],
 'Templo del s. XVI de mampostería y sillería restaurado en el XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 7351303WM5875S (calle La Iglesia, 15), que contiene el punto del blog. Una sola fuente.',[catc('7351303WM5875S','CL LA IGLESIA 15')])
m.alta('ermita-san-juan-bautista-santa-engracia','Ermita de San Juan Bautista (Santa Engracia del Jubera)','ermita',42.31463,-2.30163,[18],['barroco'],'media',[B+'2025/08/santa-engracia-del-jubera-ermita-de-san.html'],
 'Ermita barroca del s. XVIII de mampostería y ladrillo, con retablo barroco de la segunda mitad del XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 26135A02700194 (paraje San Juan), que contiene el punto del blog. Una sola fuente.',[catc('26135A02700194','Polígono 27 Parcela 194 SAN JUAN')])
m.alta('osm-w-99202233','Iglesia de San Bartolomé (San Bartolomé de Jubera)','iglesia',42.312695,-2.303685,[16],['gótico'],'media',[B+'2025/07/san-bartolome-de-jubera-santa-engracia_17.html'],
 'Iglesia de sillarejo de estilo Reyes Católicos de comienzos del s. XVI, restaurada en 2006; su retablo mayor pasó a Ventas Blancas (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/99202233 (building=church), que contiene el punto del blog (parcela catastral de uso religioso 7549901WM5874N). Una sola fuente.',[osmc('way/99202233'),catc('7549901WM5874N','CL REAL-SAN BARTOLOME 9')],osm=['way/99202233'])
m.alta('iglesia-santa-marina-santa-engracia','Iglesia de Santa Marina (Santa Marina)','iglesia',42.24583,-2.35848,[18],[],'baja',[B+'2021/04/santa-marina-santa-engracia-del-jubera.html'],
 'Iglesia de mampostería de una nave de dos tramos, del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 000400500WM57G, que contiene el punto del blog. Una sola fuente y texto breve.',[catc('000400500WM57G','CL STA MARINA REAL-STA MARIN 5')])
m.alta('iglesia-san-juan-bautista-el-collado','Iglesia de San Juan Bautista (El Collado)','iglesia',42.27358,-2.341528,[14,16],[],'media',[B+'2025/06/el-collado-santa-engracia-del-jubera.html'],
 'Templo del s. XIV de sillarejo y mampostería, al que en el XVI se añadieron sacristía, pórtico y dos capillas; sus objetos pasaron al Museo de La Rioja en 1971 (blog Por La Rioja). Coordenadas: centroide del edificio OSM way/99202533, que contiene el punto del blog. Una sola fuente.',[osmc('way/99202533')],osm=['way/99202533'])
m.alta('puente-viejo-jubera','Puente Viejo (Jubera)','puente',42.300716,-2.295913,[15,16],[],'baja',[B+'2025/07/jubera-santa-engracia-del-jubera-puente.html'],
 'Puente antiguo de Jubera fechado por el blog entre los ss. XV y XVI (blog Por La Rioja). Coordenadas: centroide del tramo de puente OSM way/973627558 (bridge=yes), a 10 m del punto del blog. Una sola fuente.',[osmc('way/973627558')],osm=['way/973627558'])
for n,u in [('Ermita de Santa Juliana (s. XVIII, abandonada)','2025/08/santa-engracia-del-jubera-ermita-de.html'),('Ermita de San Miguel Arcángel (Jubera, s. XVIII)','2025/07/jubera-santa-engracia-del-jubera-ermita.html'),('Ermita de San Andrés (San Martín de Jubera)','2025/07/san-martin-santa-engracia-del-jubera.html'),('Ermita de Santa Marina (Santa Cecilia)','2025/11/santa-cecilia-santa-engracia-del-jubera.html'),('Ermita del Santo Cristo (El Collado, sin texto)','2025/07/el-collado-santa-engracia-del-jubera.html'),('Ermita de Santa Elena (El Collado, sin texto)','2025/05/el-collado-santa-engracia-del-jubera.html')]: m.duda(n,SIN,[B+u])
m.duda('Iglesia de San Martín (San Martín de Jubera, ruinas, 1554-1572)','el punto cae en una parcela deportiva de 1990 y no hay templo en OSM',[B+'2025/07/san-martin-de-jubera-santa-engracia-del.html'])
for n,u in [('Puente sobre el río Riajo (Santa Cecilia)','2025/11/santa-cecilia-santa-engracia-del-jubera_2.html'),('Puente de Reinares','2025/10/reinares-santa-engracia-del-jubera.html'),('Iglesia de San Miguel (Reinares)','2021/03/reinares-santa-engracia-del-jubera.html'),('Iglesia de Santa Cecilia','2021/04/santa-cecilia-santa-engracia-del-jubera.html'),('San Martín (ruinas)','2021/03/san-martin-santa-engracia-del-jubera.html')]: m.duda(n,NOV,[B+u])
m.desc('Puente Nuevo','1956',[B+'2025/12/jubera-santa-engracia-del-jubera-puente.html'])
m.desc('Minas, fuente de la Plaza (1934), moral y columbario de San Miguel','fuera de tipología',[B+'2025/07/jubera-santa-engracia-del-jubera-minas.html',B+'2025/07/jubera-santa-engracia-del-jubera-fuente.html',B+'2025/07/jubera-santa-engracia-del-jubera-moral.html',B+'2025/07/jubera-santa-engracia-del-jubera.html'])
m.desc('Iglesia de Santa María (Bucesta) y ermita de la Virgen de la Penilla','obras del s. XIX o sin edificio datado',[B+'2025/07/bucesta-santa-engracia-del-jubera_8.html',B+'2025/07/san-bartolome-de-jubera-santa-engracia.html'])
rest(m);m.save()
# Sojuela
m=q(M('Sojuela'),'Sojuela');m.src('https://sojuela.es/','web municipal',leida=False,nota=NOWEB)
m.ok('Iglesia de Santa María del Pópulo','osm-w-102217687',[B+'2025/08/sojuela-iglesia-de-santa-maria-del.html'])
m.duda('Monasterio de San Julián (muros de la primera mitad del s. XVI)',SIN,[B+'2025/07/sojuela-monasterio-de-san-julian.html'])
m.desc('Neveras','neveras (fuera de tipología)',[B+'2025/06/sojuela-neveras.html'])
m.save()
# Sorzano
m=q(M('Sorzano'),'Sorzano')
m.ok('Iglesia de San Martín','osm-w-102217210',[B+'2025/06/sorzano-iglesia-de-san-martin.html'],'iniciada en 1538: coincide')
m.ok('Ermita de la Virgen del Roble','osm-w-606825661',[B+'2021/04/sorzano.html'])
m.duda('Ermita de la Hermedaña (anterior a 1398)','el punto y el elemento OSM node/11642951684 («Ermita de La Hermedaña») caen en el término de Viguera según Catastro; se deja para la comarca de Viguera',[B+'2025/06/sorzano-hermita-de-la-hermedana.html'])
m.desc('Chopo de la Plaza y estatua de Juan Calvo Estefanía','árbol y estatua contemporánea',[B+'2025/06/sorzano-chopo-de-la-plaza.html',B+'2025/06/sorzano-estatua-de-juan-calvo-estefania.html'])
rest(m);m.save()
# Sotés
m=q(M('Sotés'),'Sotés');m.src('https://aytosotes.larioja.org/el-municipio/arte','web municipal: arte',nota=NOWEB)
m.alta('iglesia-san-martin-sotes','Iglesia de San Martín (Sotés)','iglesia',42.40015,-2.60228,[16,17,18],['gótico','barroco'],'media',[B+'2025/06/sotes-iglesia-de-san-martin.html','https://aytosotes.larioja.org/el-municipio/arte'],
 'Obra tardogótica de 1510 (portada y capilla mayor), torre de la segunda mitad del XVI, pórtico de Pedro de Aguilera de 1644 y nave y capillas barrocas de hacia 1713; el cuerpo alto de la torre se rehízo en 1943 (blog Por La Rioja; la web municipal la describe como renacentista con pórtico gótico-flamígero). Coordenadas: centroide de la parcela catastral de uso religioso 2844301WM3924S (calle Iglesia), a 7 m del punto del blog; el edificio OSM way/101816826 está a 21 m.',[catc('2844301WM3924S','CL IGLESIA'),osmc('way/101816826')],osm=['way/101816826'])
m.alta('palacio-marques-castelflorite-sotes','Palacio del marqués de Castelflorite (Sotés)','palacio',42.3994,-2.60257,[18],[],'media',[B+'2021/04/sotes.html','https://aytosotes.larioja.org/el-municipio/arte'],
 'Casa de dos plantas del s. XVIII, la baja de sillería y la alta de ladrillo; hoy bodega y albergue (blog Por La Rioja, que escribe «Caltelflorite», y web municipal). Coordenadas: centroide de la parcela catastral 2844101WM3924S (calle Conde de Garay, 25, la dirección del blog), que contiene el punto del blog.',[catc('2844101WM3924S','CL CONDE GARAY 25')])
m.alta('palacete-aleson-sotes','Palacete de Alesón (Sotés)','casa_senorial',42.399726,-2.602976,[16,17,18],[],'media',[B+'2025/10/sotes-palacete-de-aleson.html','https://aytosotes.larioja.org/el-municipio/arte'],
 'Palacio de sillería; el blog lo da del s. XVIII con orígenes en el XVI (habitado por los Alesón en 1580) y la web municipal de los ss. XVI-XVII; hoy casa rural. Coordenadas: centroide de la parcela catastral 2744601WM3924S (calle Iglesia, 9, la dirección del blog), a unos 10 m del punto del blog.',[catc('2744601WM3924S','CL IGLESIA 9')],
 segun=SG('Según algunas fuentes, el palacio es de los ss. XVI-XVII; según otras, del s. XVIII, con orígenes en el XVI.','According to some sources, the palace dates from the 16th-17th centuries; according to others, from the 18th century, with 16th-century origins.','Selon certaines sources, le palais date des XVIe-XVIIe siècles ; selon d’autres, du XVIIIe siècle, avec des origines au XVIe.'))
m.save()
# Torremontalbo
m=q(M('Torremontalbo'),'Torremontalbo')
m.ok('Torre de Torremontalbo','Q56190563',[])
m.duda('Iglesia de Santo Domingo de Silos (finales del s. XVIII)','el punto del blog cae dentro de un edificio OSM industrial y de una parcela de la plaza Condal, 3 sin uso religioso; no se identifica el templo',[B+'2025/10/torremontalbo-iglesia-de-santo-domingo.html'])
m.duda('Puente (finales del s. XVIII)','el único puente OSM cercano es el de la carretera N-232; no se identifica el puente antiguo',[B+'2025/10/torremontalbo-puente.html'])
m.desc('Casona','s. XIX',[B+'2025/10/torremontalbo-casona.html'])
m.save()
# Ventosa
m=q(M('Ventosa'),'Ventosa');m.src('https://aytoventosa.larioja.org/','web municipal',leida=False,nota=NOWEB)
m.ok('Iglesia de San Saturnino','Q5911304',[B+'2025/08/ventosa-iglesia-de-san-saturnino.html'])
m.desc('Escultura El Tratante','obra contemporánea',[B+'2025/06/ventosa-escultura-el-tratante.html'])
m.save()
# Villamediana de Iregua
m=q(M('Villamediana de Iregua'),'Villamediana de Iregua')
m.corr('osm-w-101429020','Iglesia de Nuestra Señora de la Asunción','nombre con tilde («Asuncion» en la ficha)',[B+'2025/08/villamediana-de-iregua-iglesia-de-la.html'],set={'nombre':'Iglesia de Nuestra Señora de la Asunción'})
m.duda('Caserón con escudo abacial (s. XVIII)','el blog no da dirección; el punto cae en la avenida de Cameros, 15 sin más datos que lo confirmen',[B+'2025/08/villamediana-de-iregua-caseron.html'])
m.desc('Ermita de Santa Eufemia','réplica de principios del s. XXI',[B+'2025/08/ermita-de-santa-eufemia.html'])
m.save()
