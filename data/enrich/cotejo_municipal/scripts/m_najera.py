import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');from w import *
B='https://porlarioja.blogspot.com/';N='https://najera.es/'
m=M('Nájera');m.src(N+'que-visitar','web municipal: qué visitar');m.src(N+'najera/historia/najera-en-la-historia/','web municipal: historia');m.src(N+'convento-de-santa-elena/','web municipal: Santa Elena');m.src(B+'search?q=Nájera','blog Por La Rioja')
m.ok('Capilla de la Madre de Dios','Q106596201',[B+'2025/09/najera-iglesia-de-madre-de-dios.html'],'mediados del s. XVI: coincide (el blog atribuye el encargo a Rodrigo Jiménez de Cabredo)')
m.ok('Convento de Santa Elena','Q106603495',[N+'convento-de-santa-elena/']);m.ok('Iglesia de la Santa Cruz','Q43118160',[N+'que-visitar',B+'2025/07/najera-iglesia-de-la-santa-cruz.html'])
m.ok('Castillo de la Mota','Q56190471',[N+'que-visitar',B+'2025/06/najera-castillo-de-la-mota.html']);m.ok('Iglesia de San Miguel Arcángel','Q126960138',[],'sin fecha en las fuentes (hoy casa de la cultura)')
m.corr('Q3320252','Monasterio de Santa María la Real de Nájera','la fecha de inicio del templo gótico difiere entre fuentes',[B+'2021/03/najera.html'],
  set={'segun':SG('Según algunas fuentes, el templo actual se empezó en 1422; según otras, en 1432 (terminado en 1516).','According to some sources, the present church was begun in 1422; according to others, in 1432 (finished in 1516).','Selon certaines sources, l’église actuelle fut commencée en 1422 ; selon d’autres, en 1432 (achevée en 1516).')})
m.alta('palacio-abacial-najera','Antiguo Palacio Abacial (Museo Najerillense)','palacio',42.416112,-2.735177,[18],[],'alta',[N+'que-visitar',B+'2025/09/najera-antiguo-palacio-abacial.html'],
  'Edificio del s. XVIII construido como residencia del abad de Santa María la Real, unido al monasterio por una pasarela sobre la calle; en su planta baja estuvo desde 1785 la botica, vendida en 1921 a un museo de farmacia de Masnou; hoy alberga el Museo Najerillense (web municipal y blog Por La Rioja). Coordenadas: centroide de la parcela catastral de uso cultural 1962820WM2916B (plaza de Navarra, 1), 42.416112,-2.735177, donde cae el punto del blog. El museo (Q5947696) estaba excluido como «museo»; aquí se da de alta el edificio.',
  [catc('1962820WM2916B','PZ NAVARRA 1, uso cultural'),blogc(B+'2025/09/najera-antiguo-palacio-abacial.html','42.416038,-2.735219')])
m.alta('palacio-de-rodezno-najera','Palacio de Rodezno','palacio',42.416513,-2.7344,[17],[],'media',[B+'2025/09/najera-palacio-de-rodezno.html'],
  'Palacio de sillería de tres alturas terminado en 1675, con un coste de 14.000 ducados pagados por Francisco Marín de Rodezno; rehabilitado como centro de día de ASPRODEMA (blog Por La Rioja). Coordenadas: centroide de la parcela catastral 1962809WM2916D (calle Mayor, 9; uso sanidad y beneficencia), 42.416513,-2.7344. Una sola fuente.',
  [catc('1962809WM2916D','CL MAYOR 9')])
m.duda('Ruinas del Alcázar','«se cree» del s. X, abandonado en el XVI; asaltado en 1520 (web municipal); restos en OSM (node/2964261566) ya excluidos por tipo desconocido: datación muy dudosa',[B+'2025/09/najera-ruinas-del-alcazar.html',N+'najera/historia/najera-en-la-historia/'])
m.duda('Exconvento de San Francisco (ampliado según planos de 1639)','el punto cae en un solar sin edificar y no hay edificio en OSM',[B+'2025/08/najera-exconvento-de-san-francisco.html'])
m.duda('Cuevas (ss. III-X)','cuevas excavadas: falta decidir si entran como eremitorio o son arqueología',[B+'2025/09/najera-cuevas.html'])
m.desc('Ruinas de la Casa de la Falange','solo quedan sillares tras los derribos de 1994 y 2001',[B+'2025/09/najera-ruinas-de-la-casa-de-la-falange.html'])
m.desc('Puente San Juan de Ortega','1865-1866 (ya excluido)',[B+'2025/09/najera-puente-san-juan-de-ortega.html']);m.desc('Plaza de toros «La Farola»','2009',[B+'2025/09/najera-plaza-de-toros-la-farola.html'])
m.save()
