"""Inclusión de los lugares en duda que el usuario decidió incluir (8-12-2026):
Monasterio de La Estrella (San Asensio), Real Fábrica de Paños de Ezcaray, Real Fábrica de Telas de
Villoslada de Cameros, Espacio Lagares (Logroño) y Bodega de la Real Divisa (Ábalos).
El crucero de San Román de Cameros sigue en dudas (el blog no da coordenadas y lo data a finales del s. XX).
Edita las fichas municipales existentes sin regenerarlas."""
import json,os
D=os.path.dirname(os.path.abspath(__file__))+'/..'
B='https://porlarioja.blogspot.com/'
LIC='fuente consultada (solo dato factual)'
def F(fuente,url,id=None,lic=LIC): return {'fuente':fuente,'id':id,'url':url,'licencia':lic}
def OSM(o): return F('OpenStreetMap',f'https://www.openstreetmap.org/{o}',o,'ODbL')
def CAT(rc,d): return F(f'Catastro ({d})',f'https://www1.sedecatastro.gob.es/Cartografia/mapa.aspx?refcat={rc}',rc,'fuente consultada (solo dato factual, coordenadas)')
def SG(es,en,fr): return {'es':es,'en':en,'fr':fr}

ALTAS={
'san-asensio':{
 'duda':'Monasterio de La Estrella',
 'alta':{'id':'Q6121558','nombre':'Monasterio de La Estrella (San Asensio)','tipo':'monasterio',
  'lat':42.517293,'lon':-2.750078,'siglos':[15],'estilos':[],'conf':'alta',
  'src':[B+'2025/10/san-asensio-monasterio-de-la-estrella.html','https://es.wikipedia.org/wiki/Santuario_de_Santa_Mar%C3%ADa_de_la_Estrella','https://www.larioja.com/culturas/201504/19/santuario-20150419005202-v.html'],
  'nota':'Monasterio jerónimo del s. XV: las obras de la iglesia, costeadas por el arcediano Diego Fernández de Entrena, se iniciaron en 1423 y se prolongaron hasta 1430 (Wikipedia; el blog Por La Rioja da las obras por concluidas hacia 1430). Desamortizado en 1835 y abandonado durante décadas; hacia 1944 la iglesia y parte del monasterio estaban derribados. Los Hermanos de La Salle lo compraron en 1951 y lo reconstruyeron entre 1954 y 1958, en estilo neogótico y bajo la dirección del arquitecto Pedro Ispizua; del monasterio medieval solo quedan en pie el claustro y la bodega (Wikipedia; La Rioja, 2015). Se había excluido como edificio neo. Coordenadas: centroide del edificio principal con claustro de la parcela catastral de uso religioso 0773901WN2005C (calle Monasterio Estrella, 1), 42.517293,-2.750078; el blog da 42.517588,-2.750287 (a 12 m del edificio) y el punto está dentro de la parcela.',
  'segun':SG('Monasterio del s. XV, reconstruido casi por completo en estilo neogótico entre 1954 y 1958 por los Hermanos de La Salle, que conservaron el claustro y la bodega medievales. Ha tenido intervenciones en siglos posteriores.',
             'A 15th-century monastery, almost completely rebuilt in neo-Gothic style between 1954 and 1958 by the De La Salle Brothers, who kept the medieval cloister and wine cellar. It underwent interventions in later centuries.',
             'Monastère du XVe siècle, presque entièrement reconstruit en style néogothique entre 1954 et 1958 par les Frères de La Salle, qui conservèrent le cloître et la cave médiévaux. Il a connu des interventions aux siècles suivants.'),
  'wikidata':'Q6121558','osm':[]}},
'ezcaray':{
 'duda':'Real Fábrica de Paños',
 'alta':{'id':'Q18924117','nombre':'Real Fábrica de Paños de Ezcaray','tipo':'edificio_civil',
  'lat':42.327724,'lon':-3.013723,'siglos':[18],'estilos':[],'conf':'alta',
  'src':['https://www.ezcaray.org/plano-turistico/',B+'2025/08/ezcaray-real-fabrica-de-panos-el-fuerte.html','https://www.elturistatranquil.com/real-fabrica-de-panos-de-santa-barbara-ezcaray-la-rioja/'],
  'nota':'Real Fábrica de Paños (también «El Fuerte»): el plano municipal la data en 1752 y dice que se amplió en 1773; declarada BIC el 29-10-1992 (plano municipal y blog Por La Rioja). Cesó la actividad fabril en 1845. Tras la declaración de BIC se rehabilitó y hoy acoge el Ayuntamiento, el Albergue de la Real Fábrica y el Real Teatro de Ezcaray. El plano municipal señala aparte «El Fuerte. Edificio del Tinte. S. XVIII» (construido tras el incendio de 1785) y la «Puerta sur de La Real Fábrica. S. XVIII», sin coordenadas propias. Coordenadas: centroide del edificio catastral de la parcela 9064008VM9896S (plaza de la Constitución; uso hotelero, el albergue), que coincide con el edificio OSM way/755539253 («Antigua Real Fábrica de Telas») y con el punto de Wikidata Q18924117; el blog da 42.327482,-3.013870 (a 21 m del borde del edificio). Se había excluido por tipo (fábrica); se incluye por decisión del usuario como edificio civil.',
  'segun':SG('Real Fábrica de Paños de 1752, ampliada en 1773. Ha tenido intervenciones posteriores: tras su declaración como BIC en 1992 se rehabilitó y hoy acoge el Ayuntamiento, el Albergue de la Real Fábrica y el Real Teatro de Ezcaray.',
             'Royal cloth factory of 1752, extended in 1773. It underwent later interventions: after being listed as a BIC in 1992 it was rehabilitated and now houses the Town Hall, the Albergue de la Real Fábrica and the Real Teatro de Ezcaray.',
             'Manufacture royale de draps de 1752, agrandie en 1773. Elle a connu des interventions postérieures : après son classement BIC en 1992, elle a été réhabilitée et abrite aujourd’hui la mairie, l’Albergue de la Real Fábrica et le Real Teatro de Ezcaray.'),
  'wikidata':'Q18924117','osm':['way/755539253'],'proteccion':'BIC'}},
'villoslada-de-cameros':{
 'duda':'Real Fábrica de Telas',
 'alta':{'id':'real-fabrica-telas-villoslada','nombre':'Real Fábrica de Telas (Villoslada de Cameros)','tipo':'edificio_civil',
  'lat':42.112201,'lon':-2.672011,'siglos':[17],'estilos':[],'conf':'media',
  'src':[B+'2025/08/villoslada-de-cameros-real-fabrica-de.html','https://villosladadecameros.org/historia-arte-villoslada','https://villosladadecameros.org/audioguia/antigua-fabrica-de-panos'],
  'nota':'Monumental fábrica de telas y lavadero de lanas de más de 2.000 m² en tres plantas, construida en el s. XVII, con hasta 32 telares a mediados del XVIII; la actividad textil desapareció a finales del s. XIX y hoy está en ruinas (web municipal, audioguía municipal y blog Por La Rioja). En manos particulares desde 1850. Coordenadas: centroide del edificio catastral de la parcela de uso industrial 7324601WM2672S (calle San Roque, 4), 42.112201,-2.672011; el punto del blog, 42.112042,-2.672127, cae dentro del edificio. Se incluye por decisión del usuario como edificio civil.',
  'ruinas':True}},
'logrono':{
 'duda':'Espacio Lagares',
 'alta':{'id':'espacio-lagares-logrono','nombre':'Espacio Lagares (Logroño)','tipo':'edificio_civil',
  'lat':42.467950,'lon':-2.445541,'siglos':[16,17,18,19],'estilos':[],'conf':'media',
  'src':[B+'2025/07/logrono-espacio-lagares.html','https://logrono.es/-/oficina-de-turismo-de-logrono-la-rioja-duplicar-1'],
  'nota':'Lagares (calle Ruavieja, 18-20) donde se elaboraba el vino de los vecinos. El blog Por La Rioja los data entre los ss. XVI y XVIII; el Ayuntamiento de Logroño, entre los ss. XVI y XIX, y su periódico municipal (n.º 1450, 2019) distingue una zona oriental de los ss. XVI-XVII y otra meridional de los ss. XVIII-XIX. Aparecieron al derribar un edificio en 2005 y en 2011 se creó el museo Espacio Lagares, rehabilitado con una sala de usos múltiples. Coordenadas: centroide del edificio OSM way/491165610 («Espacio Lagares», calle Ruavieja 18-20), que coincide con el edificio catastral de la parcela 5720134WN4052S (calle Mercaderes, 10); el punto del blog, 42.468135,-2.445487, queda a 21 m, en la calle. Se incluye por decisión del usuario como edificio civil (lagares antiguos).',
  'segun':SG('Según algunas fuentes, los lagares son de los ss. XVI-XVIII; según otras, se usaron entre los ss. XVI y XIX. Ha tenido intervenciones posteriores: los lagares aparecieron al derribar un edificio en 2005 y en 2011 se habilitó el museo Espacio Lagares.',
             'According to some sources, the wine presses date from the 16th-18th centuries; according to others, they were used between the 16th and 19th centuries. It underwent later interventions: the presses came to light when a building was demolished in 2005, and in 2011 the Espacio Lagares museum was opened.',
             'Selon certaines sources, les pressoirs datent des XVIe-XVIIIe siècles ; selon d’autres, ils furent utilisés entre les XVIe et XIXe siècles. Il a connu des interventions postérieures : les pressoirs apparurent lors de la démolition d’un bâtiment en 2005, et le musée Espacio Lagares fut aménagé en 2011.'),
  'osm':['way/491165610']}},
'abalos':{
 'duda':'Bodega de la Real Divisa',
 'alta':{'id':'bodega-real-divisa-abalos','nombre':'Bodega de la Real Divisa (Ábalos)','tipo':'edificio_civil',
  'lat':42.573150,'lon':-2.708919,'siglos':[14],'estilos':[],'conf':'media',
  'src':[B+'2025/06/abalos-bodega-de-la-real-divisa.html','http://www.realdivisa.com/01_02historia.html','https://aytoabalos.larioja.org/wp-content/uploads/2024/12/Abalos-GUIA-Bodegas-para-la-WEB.pdf'],
  'nota':'Bodega que data de 1367, de las más antiguas de Europa aún en producción; el edificio, de sillería, es del s. XIV (blog Por La Rioja, web de la bodega y guía municipal de bodegas). Sobre el arco de entrada luce el emblema de la Jarra o Terraza con azucenas. Coordenadas: centroide del edificio catastral de la parcela 3936503WN2133N (calle Real Divisa, 7, la dirección del blog y de la bodega), 42.573150,-2.708919; el punto del blog, 42.573007,-2.709246, queda a 6 m del borde del edificio. Se incluye por decisión del usuario como edificio civil (bodega antigua).'}},
}
COORD={
 'san-asensio':[CAT('0773901WN2005C','CL MONASTERIO ESTRELLA 1')],
 'ezcaray':[CAT('9064008VM9896S','PZ CONSTITUCION'),OSM('way/755539253'),F('Wikidata','https://www.wikidata.org/wiki/Q18924117','Q18924117','CC0')],
 'villoslada-de-cameros':[CAT('7324601WM2672S','CL SAN ROQUE 4')],
 'logrono':[OSM('way/491165610'),CAT('5720134WN4052S','CL MERCADERES 10')],
 'abalos':[CAT('3936503WN2133N','CL REAL DIVISA 7')],
}
for slug,x in ALTAS.items():
    f=f'{D}/{slug}.json'; d=json.load(open(f)); mun=d['municipio']
    a=dict(x['alta']); a['fuentes']=[F(__import__('urllib.parse').parse.urlparse(u).netloc.replace('www.',''),u) for u in a['src']]+COORD[slug]
    for fu in a['fuentes']:
        if 'porlarioja' in fu['url']: fu['fuente']='blog Por La Rioja'
    d['altas']=[y for y in d['altas'] if y['id']!=a['id']]+[a]
    hit=0
    for l in d['lugares']:
        if l['accion']=='duda' and l['nombre'].startswith(x['duda']):
            l['accion']='alta'; l['id']=a['id']; l['nota']=('incluida por decisión del usuario (8-12-2026). '+a['nota'])[:600]; hit+=1
    d['lugares']=[l for i,l in enumerate(d['lugares']) if not (l.get('id')==a['id'] and l['accion']=='alta' and i!=next(j for j,y in enumerate(d['lugares']) if y.get('id')==a['id'] and y['accion']=='alta'))]
    assert hit==1,(slug,hit)
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print('ok',slug,a['id'])
