"""t58: notas «según algunas fuentes» (ES/EN/FR), resolución de dudas y tres piezas nuevas de la Lista Roja.
Se ejecuta una sola vez; añade líneas a decisions.jsonl y escribe nuevas.json."""
import json,sys
sys.path.insert(0,'.')
from dec import add
P={p['id']:p for p in json.load(open('../pieces.json'))}
B='https://porlarioja.blogspot.com/'
R=lambda n:['','I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII'][n]
def c(n): return (f"s. {R(n)}",f"{n}th century" if n not in(1,2,3) else f"{n}th century",f"{R(n)}e siècle")
def ss(a,b): return (f"ss. {R(a)}-{R(b)}",f"{a}th–{b}th centuries",f"{R(a)}e-{R(b)}e siècles")
def half(n,k):
    return (f"{k}.ª mitad del s. {R(n)}",f"{'first' if k==1 else 'second'} half of the {n}th century",f"{'première' if k==1 else 'seconde'} moitié du {R(n)}e siècle")
def late(n): return (f"finales del s. {R(n)}",f"late {n}th century",f"fin du {R(n)}e siècle")
def mid(n): return (f"mediados del s. {R(n)}",f"mid-{n}th century",f"milieu du {R(n)}e siècle")
def yr(y): return (f"hacia {y}",f"around {y}",f"vers {y}")
def seg(a,b):
    return {'es':f"Según algunas fuentes, {a[0]}; según otras, {b[0]}.",
            'en':f"According to some sources, {a[1]}; according to others, {b[1]}.",
            'fr':f"Selon certaines sources, {a[2]} ; selon d’autres, {b[2]}."}
def alias(n):
    return {'es':f"También llamada «{n}» según algunas fuentes.",'en':f"Also called “{n}” according to some sources.",'fr':f"Aussi appelée « {n} » selon certaines sources."}
def S(i,s): open('decisions.jsonl','a').write(json.dumps({'id':i,'solo_set':True,'set':s},ensure_ascii=False)+'\n')
def keep(i,note,blog=None,siglos=None,estilos=None,conf=None,extra=None):
    p=P[i];d=p.get('datacion') or {}
    src=list(d.get('fuentes') or [])
    if blog: src.append(B+blog)
    add([(i,siglos or p['siglos'],estilos if estilos is not None else p['estilos'],conf or (d.get('confianza') if d.get('confianza') in('alta','media') else 'media'),src,note or d.get('nota') or '')])

# --- fechas distintas
D=[
('osm-w-538933558',seg(c(16),mid(17)),'2025/07/alfaro-ermita-del-pilar.html',None),
('osm-n-11480959521',seg(c(16),c(18)),'2025/07/castroviejo-ermita-de-las-santitas.html',None),
('Q5050375',seg(c(11),("torreón del s. IX y muralla del s. X","9th-century watchtower and 10th-century wall","tour de guet du IXe siècle et muraille du Xe siècle")),'2025/08/clavijo-castillo.html',None),
('Q5757257',seg(c(13),("s. XIV sobre otro castillo del s. XII","14th century, over an earlier 12th-century castle","XIVe siècle, sur un château antérieur du XIIe siècle")),'2025/07/cornago-castillo.html',None),
('Q123165374',seg(c(16),c(18)),'2025/08/ezcaray-ermita-de-santa-barbara.html',None),
('Q56190256',seg(c(14),c(13)),'2025/05/foncea.html',None),
('osm-w-97899972',seg(late(13),c(12)),'2025/05/galbarruli.html',None),
('Q6058468',seg(half(17,2),c(18)),'2025/08/haro-palacio-de-los-salazar.html',None),
('osm-w-672972122',seg(c(17),yr(1723)),'2025/08/lagunilla-del-jubera-ermita-de.html',None),
('osm-r-3215047',seg(c(17),c(18)),'2025/08/lumbreras-ermita-de-la-torre.html',None),
('osm-w-335145265',seg(half(16,1),half(17,1)),'2021/03/navajun.html',None),
('Q120483356',seg(yr(1700),c(18)),'2025/10/san-asensio-ermita-de-davalillo.html',[17,18]),
('Q43115597',seg(c(9),("ábside del s. X y nave posiblemente del s. XVIII","apse from the 10th century and nave possibly from the 18th","abside du Xe siècle et nef peut-être du XVIIIe siècle")),'2025/10/torrecilla-en-cameros-ermita-de-san.html',None),
('Q43116127',seg(c(11),("s. X u XI","10th or 11th century","Xe ou XIe siècle")),'2025/06/torrecilla-en-cameros-ermita-de-san.html',None),
('Q16489562',seg(c(5),ss(9,10)),None,None),
('osm-w-101272898',seg(c(16),c(18)),'2025/10/villalba-de-rioja-ermita-de-la-virgen.html',None),
('Q137885140',seg(c(13),c(12)),'2025/06/mansilla-de-la-sierra-ermita-de-santa.html',None),
('Q56189995',seg(yr(1200),late(13)),'2025/03/banos-de-rioja.html',[12,13]),
]
for i,sg,blog,sig in D:
    old=P[i]['siglos']
    keep(i,None,blog,siglos=sig,conf='media' if i in('Q56189995',) else None)
    S(i,{'duda':None,'segun':sg})
# --- nombres distintos
S('osm-w-100218750',{'duda':None,'segun':alias('Iglesia de San Martín')})
S('Q138284560',{'duda':None,'segun':alias('Iglesia de San Salvador de Mahave')})
S('osm-n-11919609995',{'duda':None,'nombre':'Iglesia de Nuestra Señora de la Asunción (Montemediano)','segun':alias('Iglesia de Nuestra Señora de la Visitación')})
# --- dudas resueltas sin conflicto
keep('Q126617920','Origen probablemente musulmán; documentado desde 1036 (tenente Lope Fortuniones) según la Enciclopedia del Románico; el blog Por La Rioja lo data en el s. XI',conf='media'); S('Q126617920',{'duda':None})
keep('ide-337075','Fachada gótica del s. XIV (blog Por La Rioja; Monumento Histórico-Artístico 1983); artehistoria lo relaciona con el obispo Juan del Pino († 1348)',blog='2025/11/santo-domingo-de-la-calzada-casa-de-los_2.html',conf='media'); S('ide-337075',{'duda':None})
add([('Q22829854',[12],['románico'],'media',[B+'2025/07/banares-ermita-de-la-santa-maria-la.html'],'Antigua parroquia de la Santa Cruz: «joya del arte románico del siglo XII» (blog Por La Rioja); capiteles y arcos de la iglesia-monasterio de Santa María de Zaldo')])
S('Q1775919',{'estado':None})
# --- tres piezas nuevas (Lista Roja / Lista Verde de Hispania Nostra)
LR='https://listaroja.hispanianostra.org/ficha/'
def fu(slug,l): return [{'fuente':'Hispania Nostra – '+l,'id':slug,'url':LR+slug+'/','licencia':'fuente consultada (solo dato factual)'}]
def nuevo(id_,nombre,en,tipo,muni,comarca,lat,lon,slug,lista,blog,estado):
    return {'id':id_,'nombre':nombre,'nombre_en':en,'nombre_fr':None,'tipo':tipo,'estilos':[],'siglos':[],'fecha_fuente':None,'municipio':muni,'comarca':comarca,'comarca_metodo':'municipio','lat':lat,'lon':lon,
      'proteccion':'ninguna','proteccion_extra':[],'codigo_bic':[],'wikidata':None,'wikipedia_es':None,'osm':[],
      'fuentes':fu(slug,lista)+[{'fuente':'blog Por La Rioja (coordenadas)','id':None,'url':B+blog,'licencia':'fuente consultada (solo dato factual)'}],
      'foto':None,'por_revisar':True,'motivo':'ficha añadida desde la Lista Roja','ruinas':True,'estado':estado}
N=[nuevo('lr-santa-maria-de-rute','Ermita de Santa María de Rute',None,'ermita','Lagunilla del Jubera','Logroño',42.359,-2.297921,'santa-maria-de-rute','Lista Verde','2025/08/ventas-blancas-lagunilla-del-jubera.html','Ruinas consolidadas en 2026 (Lista Verde Hispania Nostra)'),
   nuevo('lr-iglesia-de-santa-maria-de-robres','Iglesia de Santa María de Robres del Castillo','Church of Santa María, Robres del Castillo','iglesia','Robres del Castillo','Logroño',42.272119,-2.291172,'iglesia-ermita-de-santa-maria-de-robres-del-castillo','Lista Roja','2025/06/robres-del-castillo-iglesia-de-santa.html','Ruina parcial (Lista Roja Hispania Nostra)'),
   nuevo('lr-iglesia-de-santa-elena-de-turza','Iglesia de Santa Elena (Turza)','Church of Santa Elena, Turza','iglesia','Ezcaray','Ezcaray',42.31921,-2.966378,'iglesia-santa-elena','Lista Roja','2025/08/iglesia-de-santa-elena.html','Ruina total (Lista Roja Hispania Nostra)')]
json.dump(N,open('nuevas.json','w'),ensure_ascii=False,indent=1)
add([('lr-santa-maria-de-rute',[6,7,12],['visigodo'],'media',[LR+'santa-maria-de-rute/',B+'2025/08/ventas-blancas-lagunilla-del-jubera.html'],'Lista Verde de Hispania Nostra (retirada de la Lista Roja en julio de 2026): época s. VI-VII, basílica visigoda; en el s. XII (hacia 1162) pasó a monasterio cisterciense y se amplió. Consolidada en 2026. Coordenadas del blog Por La Rioja (única fuente): verificar sobre el terreno'),
     ('lr-iglesia-de-santa-maria-de-robres',[13,16],['románico','gótico'],'alta',[LR+'iglesia-ermita-de-santa-maria-de-robres-del-castillo/',B+'2025/06/robres-del-castillo-iglesia-de-santa.html'],'Nave del s. XIII de tipología tardorrománica con inicios del gótico (Lista Roja); cabecera con crucería de terceletes y espadaña del s. XVI. Bóveda de la nave derrumbada en 2020. Coordenadas del blog Por La Rioja (única fuente)'),
     ('lr-iglesia-de-santa-elena-de-turza',[16],[],'alta',[LR+'iglesia-santa-elena/',B+'2025/08/iglesia-de-santa-elena.html'],'Origen románico, reconstruida y ampliada en el s. XVI (Lista Roja); de lunetos sobre arcos de medio punto. Estilo de la fábrica actual sin fuente. Coordenadas del blog Por La Rioja (coinciden con el núcleo de Turza)')])
S('lr-iglesia-de-santa-maria-de-robres',{'segun':{'es':'Según algunas fuentes, tardorrománica del s. XIII; según otras, gótica del s. XIII.','en':'According to some sources, late Romanesque, 13th century; according to others, Gothic, 13th century.','fr':'Selon certaines sources, romane tardive du XIIIe siècle ; selon d’autres, gothique du XIIIe siècle.'}})
S('lr-iglesia-de-santa-elena-de-turza',{'segun':seg(c(16),ss(16,17))})
