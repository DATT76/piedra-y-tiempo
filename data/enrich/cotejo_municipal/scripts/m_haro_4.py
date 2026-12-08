import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/'
def nowe(m): m.d['fuentes'].append({'url':'(sin web municipal en el Excel)','tipo':'web municipal','leida':False})
# San Millán de Yécora
m=M('San Millán de Yécora');nowe(m);m.src(B+'2021/03/san-millan-de-yecora.html','blog Por La Rioja')
m.ok('Iglesia de San Millán','osm-w-557620903',[B+'2021/03/san-millan-de-yecora.html'],'s. XVI, ampliada y con torre del XVII: coincide');m.save()
# San Torcuato
m=M('San Torcuato');nowe(m);WP='https://es.wikipedia.org/wiki/San_Torcuato';m.src(WP,'Wikipedia');m.src(B+'search?q=San+Torcuato','blog Por La Rioja')
m.alta('iglesia-san-pablo-san-torcuato','Iglesia de San Pablo','iglesia',42.48302,-2.891837,[15,16,17],['renacentista'],'alta',[WP,B+'2021/04/sann-torcuato.html'],
  'Iglesia renacentista de los ss. XV y XVI, de sillería, con nave de tres tramos (dos, según Wikipedia), crucero y cabecera rectangular; la torre la hizo Pedro Ezquerra de Rozas en el s. XVII. Coordenadas: centroide del edificio OSM way/1053768781 junto a la calle de la Iglesia, 42.48302,-2.891837; el blog da 42.482838,-2.891930 (a 21 m).',
  [osmc('way/1053768781'),blogc(B+'2021/04/sann-torcuato.html','42.482838,-2.891930')],osm=['way/1053768781'])
m.duda('Ermita de Santa Gertrudis','el blog dice «pudiera ser del XVII o XVIII»; punto en parcela agraria',[B+'2025/10/ermita-de-santa-gertrudis-coordenadas-42.html'])
m.duda('Iglesia de Santo Tomás (ruinas)','solo OSM way/319282531, sin fecha en ninguna fuente',['https://www.openstreetmap.org/way/319282531'])
m.save()
# Tirgo
m=M('Tirgo');W='https://ayuntamientodetirgo.es/index.php/historia/';m.src(W,'web municipal: historia');m.src(B+'search?q=Tirgo','blog Por La Rioja')
m.ok('Iglesia Parroquial del Salvador','Q43110929',[W,B+'2025/08/tirgo-iglesia-de-el-salvador.html'])
m.alta('puente-tirgo','Puente de Tirgo','puente',42.546899,-2.950623,[18],[],'media',[B+'2021/04/tirgo.html'],
  'Puente construido en 1741 por el cantero Gabriel de la Riva, que cobró 6.000 reales (blog Por La Rioja). Coordenadas: centroide del puente OSM way/78510406, 42.546899,-2.950623; el blog da 42.546868,-2.950538 (a 7 m). Una sola fuente.',
  [osmc('way/78510406'),blogc(B+'2021/04/tirgo.html','42.546868,-2.950538')],osm=['way/78510406'])
m.alta('palacio-calle-la-paz-tirgo','Palacio de la Calle la Paz','palacio',42.54538,-2.951032,[17],[],'media',[B+'2025/10/tirgo-palacio-calle-la-paz.html'],
  'Palacio de dos plantas y ático en sillería, del s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 4005614WN0140N (calle La Paz, 12), 42.54538,-2.951032, donde cae el punto del blog. Una sola fuente.',
  [catc('4005614WN0140N','CL LA PAZ 12'),blogc(B+'2025/10/tirgo-palacio-calle-la-paz.html','42.545343,-2.951035')])
m.duda('Torre fuerte de San Martín (ss. XIII-XV)','el punto del blog cae en una parcela catastral de uso industrial (plaza de España, 8); no hay torre en OSM',[B+'2025/10/tirgo-torre-fuerte-de-san-martin.html'])
m.desc('Casona Calle de la Iglesia, 7','construida en 1881',[B+'2025/10/tirgo-casona-calle-de-la-iglesia-n-7.html'])
m.save()
# Treviana
m=M('Treviana');W='https://aytotreviana.larioja.org/treviana/arte/iglesia-de-santa-maria-la-mayor-s-xvi-y-xvii';J='https://aytotreviana.larioja.org/treviana/arte/ermita-de-nuestra-senora-de-la-junquera'
m.src(W,'web municipal: iglesia');m.src(J,'web municipal: Junquera');m.src('https://aytotreviana.larioja.org/treviana/arte/capilla-de-la-concepcion-o-de-san-pedro','web municipal: capilla');m.src('https://aytotreviana.larioja.org/treviana/rutas','web municipal: rutas');m.src(B+'search?q=Treviana','blog Por La Rioja')
m.corr('Q43115826','Iglesia de Santa María la Mayor','coordenadas de Wikidata a 154 m del templo: se ponen las del edificio OSM way/101092300; se añade el s. XVIII (baptisterio, pórtico y retablo, según la web municipal)',[W,'https://www.openstreetmap.org/way/101092300',B+'2025/08/treviana-iglesia-de-santa-maria-la-mayor.html'],
  set={'lat':42.558424,'lon':-3.050964},
  datacion={'siglos':[13,16,17,18],'estilos':['gótico','románico'],'conf':'alta','src':[W,B+'2025/08/treviana-iglesia-de-santa-maria-la-mayor.html'],'nota':'Templo de una nave de gótico tardío acabado hacia 1500, convertido en los ss. XVI y XVII en iglesia de tres naves (Luis de Aza); baptisterio, pórtico y retablo mayor del s. XVIII (web municipal). Conserva restos del templo románico del s. XIII.'})
m.corr('osm-w-501038077','Ermita de Nuestra Señora de la Junquera','se añade la torre gótica del s. XV y la casa del ermitaño del XVIII',[J,B+'2021/05/treviana.html'],
  datacion={'siglos':[13,15,17,18],'estilos':['románico','gótico'],'conf':'alta','src':[J,B+'2021/05/treviana.html'],'nota':'Cabecera del s. XIII, del antiguo poblado de Juncaria; torre gótica del s. XV; resto del edificio del s. XVII y casa del ermitaño del XVIII; restaurada en 1987.'})
m.ok('Capilla de la Concepción','osm-w-674331887',['https://aytotreviana.larioja.org/treviana/arte/capilla-de-la-concepcion-o-de-san-pedro'],'finales del s. XII o comienzos del XIII: coincide')
m.alta('casa-calle-navarra-1-3-treviana','Casa de la Calle Navarra, 1-3','casa_senorial',42.557722,-3.051966,[18],['barroco'],'media',[B+'2025/10/treviana-casa-calle-navarra-n-1-3.html'],
  'Casa barroca de comienzos del s. XVIII, toda en sillería (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 5819801VN9151N (calle Navarra, 3), 42.557722,-3.051966. Una sola fuente.',[catc('5819801VN9151N','CL NAVARRA 3')])
for n,u in [('Casa Calle Ceferino Sáenz Rodríguez, 1 (s. XVIII)','2025/10/treviana-casa-calle-ceferino-saenz_25.html'),('Casa Calle Ceferino Sáenz Rodríguez, 3 (s. XVII)','2025/10/treviana-casa-calle-ceferino-saenz.html'),('Casa Avenida de La Rioja, 61-63 (s. XVIII)','2025/10/treviana-casa-avenida-de-la-rioja-n-61.html')]:
  m.duda(n,'el punto del blog cae en la calle y no en la parcela de la dirección',[B+u])
m.duda('Torre medieval (s. XII) y ruinas de Arcefoncea','citadas en las rutas municipales, sin ubicación',['https://aytotreviana.larioja.org/treviana/rutas'])
m.desc('Ayuntamiento','neoclásico de 1849',[B+'2022/05/treviana-ayuntamiento-coordenadas-42.html'])
m.desc('Crucero','s. XIX',[B+'2025/10/treviana-crucero.html']);m.desc('Fuente de la Plaza','1905',[B+'2022/05/treviana-fuente-de-la-plaza-coordenadas.html'])
m.save()
# Villalba de Rioja
m=M('Villalba de Rioja');nowe(m);m.src('https://es.wikipedia.org/wiki/Villalba_de_Rioja','Wikipedia');m.src(B+'search?q=Villalba+de+Rioja','blog Por La Rioja')
m.ok('San Pelayo','osm-w-221103660',[B+'2025/10/villalba-de-rioja-iglesia-de-san-pelayo.html']);m.ok('Ermita de los Remedios','osm-w-101272898',[B+'2025/10/villalba-de-rioja-ermita-de-la-virgen.html'],'ya tiene «según…» (XVI/XVIII)')
m.ok('Rollo de Villalba','Q56190692',[B+'2025/10/villalba-de-rioja-rollo.html'],'1743: coincide');m.ok('El Calvario','osm-n-2319859305',[],'sin fecha en las fuentes')
m.duda('Torre fuerte (casa palacio de Ruiz del Castillo, s. XIV)','solo el punto del blog, en una parcela residencial grande sin torre en OSM',[B+'2021/05/villalba-de-rioja.html'])
m.save()
# Zarratón
m=M('Zarratón');W='https://zarraton.es/lugares-de-interes/';H='https://zarraton.es/historia/';m.src(W,'web municipal: lugares de interés');m.src(H,'web municipal: historia');m.src(B+'search?q=Zarratón','blog Por La Rioja')
m.corr('Q107157646','Iglesia de la Asunción de Nuestra Señora','el blog la fecha en el s. XII; la ficha y la web municipal la tienen por gótica',[W,B+'2025/08/zarraton-iglesia-de-la-asuncion.html'],
  set={'segun':SG('Según algunas fuentes, del s. XII; según otras, gótica del s. XIII, con pórtico del s. XV.','According to some sources, 12th century; according to others, Gothic from the 13th century, with a 15th-century porch.','Selon certaines sources, du XIIe siècle ; selon d’autres, gothique du XIIIe siècle, avec un porche du XVe siècle.')})
m.alta('palacio-casafuerte-zarraton','Palacio de Casafuerte','palacio',42.51551,-2.88207,[16,17],[],'media',[H,B+'2025/08/zarraton-palacio-de-casafuerte.html'],
  'Antiguo recinto fortificado convertido en palacio de los Condes de Casafuerte, que hacia el s. XVII perteneció a los Marqueses de Morata; hoy es hotel y restaurante (web municipal). El blog Por La Rioja lo fecha en el s. XVI. Coordenadas: centroide de la parcela catastral 9772701WN0097S (calle Miguel Villanueva, 50), 42.51551,-2.88207, donde cae el punto del blog.',
  [catc('9772701WN0097S','CL MIGUEL VILLANUEVA 50'),blogc(B+'2025/08/zarraton-palacio-de-casafuerte.html','42.515587,-2.881873')])
m.save()
