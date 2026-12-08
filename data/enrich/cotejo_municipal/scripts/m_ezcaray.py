import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
m=M('Ezcaray')
PL='https://www.ezcaray.org/plano-turistico/';WP='https://es.wikipedia.org/wiki/Ezcaray';B='https://porlarioja.blogspot.com/'
m.src(PL,'web municipal: plano turístico y puntos de interés con fecha')
m.src(WP,'Wikipedia (segunda fuente)')
m.src(B+'search?q=Ezcaray','blog Por La Rioja (coordenadas; incluye aldeas)')
m.corr('Q43110703','Iglesia Parroquial de Santa María la Mayor','la web municipal la data en el s. XV (sobre fábrica románica de los ss. XII-XIV) y Wikipedia en el s. XVI: se anota la discrepancia',[PL,WP],
  set={'segun':SG('Según algunas fuentes, s. XVI (gótico aragonés); según otras, s. XV, sobre una fábrica románica de los ss. XII-XIV.','According to some sources, 16th century (Aragonese Gothic); according to others, 15th century, over a Romanesque building of the 12th–14th centuries.','Selon certaines sources, XVIe siècle (gothique aragonais) ; selon d’autres, XVe siècle, sur un édifice roman des XIIe-XIVe siècles.')})
m.corr('osm-w-317801421','Ermita de Nuestra Señora de Allende','la datación procedía de un resumen de búsqueda; se documenta con Wikipedia y la web municipal y se añade el estilo barroco',[WP,PL],
  datacion={'siglos':[17,18],'estilos':['barroco'],'conf':'alta','src':[WP,PL],'nota':'Ermita de trazas barrocas reedificada sobre otra anterior y acabada en 1670; en 1710 se adosó la casa de los ermitaños y el camarín tiene pinturas murales de 1706 (Wikipedia). La web municipal la sitúa en el s. XVII.'})
for n,i in [('Palacio del Arzobispo Barroeta (1766)','osm-w-1562234487'),('Palacio de Salvio Ángel (1753)','osm-w-1082764973'),('Casa de Don Ramón Martínez (s. XVIII en el plano; la ficha dice s. XVII)','osm-w-1562234415'),('Crucero de San Lázaro (s. XVI)','Q56190238'),('Ermita de Santa Bárbara (ya con «según»)','Q123165374'),('Iglesia de San Antón (aldea de San Antón)','osm-w-1054251066'),('Iglesia de Santa Elena (Turza)','lr-iglesia-de-santa-elena-de-turza'),('Ermita de San Juan (Cilbarrena)','osm-w-97129310')]:
    m.ok(n,i,[PL])
m.corr('osm-w-1562234415','Casa de Don Ramón Martínez','la ficha la daba del s. XVII sin fuente; el plano municipal la data en el s. XVIII',[PL],
  datacion={'siglos':[18],'estilos':[],'conf':'media','src':[PL],'nota':'El plano turístico del Ayuntamiento la sitúa en el s. XVIII.'})
m.d['lugares']=[x for x in m.d['lugares'] if not (x['accion']=='existe' and x['id']=='osm-w-1562234415')]
m.alta('puente-canto-ezcaray','Puente Canto','puente',42.32053,-3.013303,[16,18],[],'alta',[PL,B+'2025/08/ezcaray-puente-del-canto.html'],
  'Puente de cuatro ojos de medio punto sobre el Oja. El plano municipal lo data en el s. XVI; el blog Por La Rioja añade que se modificó en el s. XVIII. Coordenadas: centroide del puente OSM way/89693104 («Puente Canto»), 42.32053,-3.013303; el blog da 42.320532,-3.013335 (a 3 m).',
  [osmc('way/89693104'),blogc(B+'2025/08/ezcaray-puente-del-canto.html','42.320532,-3.013335')],osm=['way/89693104'])
m.alta('puente-arandia-ezcaray','Puente Arandia','puente',42.324568,-3.011476,[16,18],[],'media',[PL,B+'2025/08/ezcaray-puente-de-alandia.html'],
  'Puente sobre el Oja también llamado de Alandia, Roto o de la India. Una riada de 1920 se llevó dos de sus cinco ojos. El plano municipal lo data en el s. XVI; el blog Por La Rioja dice que el actual es del s. XVIII, reedificado sobre otro del XVI. Coordenadas: centroide del puente OSM way/248368419 («Puente de la India»), 42.324568,-3.011476; el blog da 42.324581,-3.011475 (a 1 m).',
  [osmc('way/248368419'),blogc(B+'2025/08/ezcaray-puente-de-alandia.html','42.324581,-3.011475')],osm=['way/248368419'],
  segun=SG('Según algunas fuentes, del s. XVI; según otras, el puente actual es del s. XVIII, reedificado sobre otro del XVI.','According to some sources, 16th century; according to others, the present bridge is 18th century, rebuilt over a 16th-century one.','Selon certaines sources, XVIe siècle ; selon d’autres, le pont actuel date du XVIIIe siècle et fut reconstruit sur un pont du XVIe.'))
m.alta('osm-w-1562234551','Casa de los Orduña o de los Cuezva','casa_senorial',42.323938,-3.015891,[17,18],[],'media',[PL,B+'2025/08/ezcaray-casa-de-los-cuezva.html'],
  'El plano municipal la llama «Casa de los Orduña / Cuezva» y la data en el s. XVII; el blog Por La Rioja (Casa de los Cuezva) la da del s. XVIII. Coordenadas: centroide del edificio OSM way/1562234551 («Casa de los Orduña»), 42.323938,-3.015891; el punto del blog queda a 18 m.',
  [osmc('way/1562234551'),blogc(B+'2025/08/ezcaray-casa-de-los-cuezva.html','42.323935,-3.015661')],osm=['way/1562234551'],
  segun=SG('Según algunas fuentes, s. XVII; según otras, s. XVIII.','According to some sources, 17th century; according to others, 18th century.','Selon certaines sources, XVIIe siècle ; selon d’autres, XVIIIe siècle.'))
m.alta('casa-masip-ezcaray','Casa de los Masip','casa_senorial',42.324988,-3.015381,[18],[],'alta',[PL,B+'2025/08/ezcaray-casa-de-los-masip.html'],
  'Casa del s. XVIII según el plano municipal y el blog Por La Rioja. Coordenadas: centroide de la parcela catastral 8861001VM9886S (calle Armando Buscarini, 1), 42.324988,-3.015381; el blog da 42.324919,-3.015200 (a 5 m del borde de la parcela).',
  [catc('8861001VM9886S','CL ARMANDO BUSCARINI 1'),blogc(B+'2025/08/ezcaray-casa-de-los-masip.html','42.324919,-3.015200')])
m.alta('osm-w-447285606','Casa de los Gil de la Cuesta','casa_senorial',42.326243,-3.014087,[18],[],'alta',[PL,B+'2025/08/ezcaray-casa-de-los-gil-de-la-cuesta.html'],
  'Casa del s. XVIII según el plano municipal y el blog Por La Rioja, junto a la iglesia de Santa María la Mayor. Coordenadas: centroide del edificio OSM way/447285606 («Casa de los Gil de la Cuesta»), 42.326243,-3.014087; el blog da 42.326214,-3.014259 (a 14 m).',
  [osmc('way/447285606'),blogc(B+'2025/08/ezcaray-casa-de-los-gil-de-la-cuesta.html','42.326214,-3.014259')],osm=['way/447285606'])
m.alta('osm-w-447285607','Casa parroquial de Ezcaray','casa_senorial',42.326464,-3.014373,[18],[],'alta',[PL,B+'2025/08/ezcaray-casa-parroquial.html'],
  'Casa parroquial de 1772 según el plano municipal y el blog Por La Rioja. Coordenadas: centroide del edificio OSM way/447285607 («Casa Parroquial»), 42.326464,-3.014373; el blog da 42.326405,-3.014212 (a 14 m).',
  [osmc('way/447285607'),blogc(B+'2025/08/ezcaray-casa-parroquial.html','42.326405,-3.014212')],osm=['way/447285607'])
m.alta('palacio-azcarate-ezcaray','Palacio Azcárate','palacio',42.325869,-3.014149,[18],[],'media',[PL,B+'2025/08/ezcaray-palacio-de-blanca-de-azcarate.html'],
  'Palacio de Blanca de Azcárate. El plano municipal lo señala sin fecha; el blog Por La Rioja dice que se edificó en 1750 y se remozó en 1800. Hoy es hotel. Coordenadas: centroide de la parcela catastral 8961901VM9886S (calle Padre José García, 17), 42.325869,-3.014149, que contiene el nodo OSM node/3241054151 («Palacio Azcárate»).',
  [catc('8961901VM9886S','CL PADRE JOSE GARCIA 17'),osmc('node/3241054151')],osm=['node/3241054151'])
m.alta('casa-telegrafos-ezcaray','Antigua casa de Telégrafos','casa_senorial',42.324777,-3.014996,[17],[],'media',[B+'2025/08/ezcaray-antigua-casa-de-telegrafos.html'],
  'Casa del s. XVII, hoy biblioteca, según el blog Por La Rioja. Catastro da a la parcela 8960017VM9886S (calle Sagastia, 1) uso cultural y año de construcción 1700. Coordenadas: centroide de esa parcela, 42.324777,-3.014996; el blog da 42.324808,-3.015113 (a 10 m). Una sola fuente de datación.',
  [catc('8960017VM9886S','CL SAGASTIA 1'),blogc(B+'2025/08/ezcaray-antigua-casa-de-telegrafos.html','42.324808,-3.015113')])
m.alta('iglesia-san-juan-posadas-ezcaray','Iglesia de San Juan (Posadas)','iglesia',42.244016,-3.038293,[16,18],[],'media',[B+'2025/06/posadas-ezcaray.html'],
  'Iglesia de la aldea de Posadas: nave de tres tramos en piedra toba con espadaña de dos huecos. Los muros serían de 1532 y la bóveda barroca del s. XVIII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 6970403VM9767B (Posadas, 19), 42.244016,-3.038293; el blog da 42.244107,-3.038238 (a 2 m del borde).',
  [catc('6970403VM9767B','AL POSADAS 19, uso religioso'),blogc(B+'2025/06/posadas-ezcaray.html','42.244107,-3.038238')])
m.alta('iglesia-ascension-urdanta-ezcaray','Iglesia de la Ascensión (Urdanta)','iglesia',42.278402,-2.98725,[17],[],'media',[B+'2021/05/urdanta-ezcaray.html'],
  'Iglesia de la aldea de Urdanta, de sillarejo, mampostería y sillería, construida en el s. XVII (blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso religioso 1108403WM0810G (Urdanta, 34), 42.278402,-2.98725; el blog da 42.278436,-2.987347 (a 3 m del borde).',
  [catc('1108403WM0810G','AL URDANTA 34, uso religioso'),blogc(B+'2021/05/urdanta-ezcaray.html','42.278436,-2.987347')])
m.alta('puente-zambullon-zaldierna','Puente del río Zambullón (Zaldierna)','puente',42.281862,-3.026499,[18],[],'media',[B+'2025/06/zaldierna-ezcaray-puente-del-rio.html'],
  'Puente de un arco de medio punto rebajado, de unos 10 m, en sillarejo, mampostería y sillería, en la aldea de Zaldierna; construido en el s. XVIII (blog Por La Rioja). Coordenadas: centroide del puente OSM way/1174960083, 42.281862,-3.026499; el blog da 42.281829,-3.026502 (a 3 m).',
  [osmc('way/1174960083'),blogc(B+'2025/06/zaldierna-ezcaray-puente-del-rio.html','42.281829,-3.026502')],osm=['way/1174960083'])
m.duda('Iglesia de Santiago (Azárrulla)','ss. XVI-XVII (blog); el punto del blog cae en una parcela residencial de 1994 y no hay templo en OSM ni parcela religiosa: sin ubicación precisa',[B+'2025/02/azarrulla-ezcaray.html'])
m.duda('Ermita de Santa María de Ubaga','ss. XII-XIII, abandonada en el s. XIX (blog); solo hay el punto del blog en una parcela rústica, sin edificio en OSM ni Catastro',[B+'2025/08/ezcaray-ermita-de-santa-maria-de-ubaga.html'])
m.duda('Antiguo Ayuntamiento de Ezcaray (1737)','el plano municipal lo cita, pero no se ha podido situar el edificio',[PL])
m.duda('Real Fábrica de Paños (1752, BIC), «El Fuerte», Edificio del Tinte y Puerta de los Antiguos Tintes (s. XVIII)','edificios fabriles; se excluyeron antes por tipo (fábrica). ¿Entran como edificio civil? Pendiente de criterio',[PL,B+'2025/08/ezcaray-real-fabrica-de-panos-el-fuerte.html'])
m.duda('Crucero de Ezcaray (Q56190208)','la nota de la ficha repite la del Crucero de San Lázaro; no hay fuente municipal propia para este crucero',[])
m.desc('Iglesia de San Sebastián (Zaldierna)','hacia 1830: s. XIX',[B+'2025/06/zaldierna-ezcaray-iglesia-de-san.html'])
m.desc('Puente de la Estación, Estación de Ferrocarril, Fuente de la Paz, Residencia Jesús Nazareno','ss. XIX-XX',[PL])
m.desc('Hornos de cal, Argolla del Fuero, El Maduro','no son edificios del alcance',[PL])
m.save()
