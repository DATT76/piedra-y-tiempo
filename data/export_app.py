"""Exporta data/pieces.json a un JSON compacto para la app (src/data/pieces.json).
Uso: python3 data/export_app.py   (tras enrich/apply.py y stats.py)"""
import json,os,re,datetime
D=os.path.dirname(os.path.abspath(__file__))
P=json.load(open(os.path.join(D,'pieces.json')))
EST={'Abandonado y en ruinas':('Abandoned and in ruins','Abandonné et en ruines'),'Parcialmente en ruinas':('Partly in ruins','Partiellement en ruines'),'Necesita intervención urgente':('Urgent intervention needed','Intervention urgente nécessaire'),'Ruinas consolidadas':('Consolidated ruins','Ruines consolidées'),'Ruinas consolidadas en 2026':('Ruins consolidated in 2026','Ruines consolidées en 2026'),'Ruina avanzada':('Advanced ruin','Ruine avancée'),'Ruina total':('Total ruin','Ruine totale'),'Ruina parcial':('Partial ruin','Ruine partielle'),'Destejada y semiarruinada':('Roofless and semi-ruined','Sans toiture et à demi ruiné'),'Muy mal estado':('Very poor condition','Très mauvais état'),'Ruinas sin datos':('Ruins, no further data','Ruines, sans autres données'),'Riesgo de hundimiento':('Risk of collapse','Risque d’effondrement'),'En ruinas; solo la cabecera':('In ruins; only the apse remains','En ruines ; seule subsiste l’abside'),'Restos en abandono':('Abandoned remains','Vestiges à l’abandon'),'Arruinado':('Ruined','En ruine'),'Fábrica actual reconstruida en 1861-1864':('Present structure rebuilt in 1861–1864','Ouvrage actuel reconstruit en 1861-1864')}
ESRC={'Lista Roja Hispania Nostra':('Hispania Nostra Red List','Liste rouge Hispania Nostra'),'Lista Verde Hispania Nostra':('Hispania Nostra Green List','Liste verte Hispania Nostra'),'blog Por La Rioja':('Por La Rioja blog','blog Por La Rioja'),'Martínez Ocio, Berceo':('Martínez Ocio, Berceo','Martínez Ocio, Berceo')}
def est(t):
    if not t: return None
    m=re.match(r'^(.*?) \((.*)\)$',t)
    b,s=(m.group(1),m.group(2)) if m else (t,None)
    if b not in EST: return {'es':t,'en':t,'fr':t}
    es_,en_,fr_=(b,)+EST[b]
    if s and s in ESRC: return {'es':f'{es_} ({s})','en':f'{en_} ({ESRC[s][0]})','fr':f'{fr_} ({ESRC[s][1]})'}
    return {'es':es_,'en':en_,'fr':fr_}
def clean(u): return re.sub(r'\?utm_.*$','',u) if u else u
# Fotos adicionales (Wikimedia Commons, solo licencias libres) que no vienen de Wikidata P18: data/enrich/fotos_extra.json {id: foto}
_fx=os.path.join(D,'enrich','fotos_extra.json')
FX=json.load(open(_fx)) if os.path.exists(_fx) else {}
out=[]
for p in P:
    f=p.get('foto')
    if not (f and f.get('url_imagen')) and p['id'] in FX: f=FX[p['id']]
    ph=None
    if f and f.get('url_imagen'):
        ph={'th':clean(f.get('url_miniatura_1000') or f['url_imagen']),'page':f.get('url_ficha'),'a':f.get('autor') or '','lic':f.get('licencia') or '','licu':f.get('url_licencia') or '','file':f.get('commons_archivo')}
        if f.get('local'): ph['loc']=True  # foto propia guardada en public/ (ruta relativa a la base de la app)
    dz=p.get('datacion') or {}
    src=[];seen=set()
    for s in p['fuentes']:
        if s['url'] in seen: continue
        seen.add(s['url']);src.append({'l':s['fuente'],'u':s['url'],'lic':s.get('licencia') or ''})
    out.append({'id':p['id'],'n':p['nombre'],'t':p['tipo'],
      'e':p['estilos'] if p['estilo_estado']=='confirmado' else [],'s':p['siglos'] if p['siglo_estado']=='confirmado' else [],
      'sc':p['siglo_estado']=='confirmado','ec':p['estilo_estado']=='confirmado',
      'm':p['municipio'],'c':p.get('comarca'),'la':round(p['lat'],6),'lo':round(p['lon'],6),
      'bic':p['proteccion']=='BIC','code':p.get('codigo_bic') or [],'ru':bool(p.get('ruinas')),
      'wd':p.get('wikidata'),'wp':p.get('wikipedia_es'),'src':src,'ph':ph,
      **({'gal':[{'th':g.get('url_miniatura_1000') or g['url_imagen'],'page':g.get('url_ficha'),'a':g.get('autor') or '','lic':g.get('licencia') or '','licu':g.get('url_licencia') or '','file':g.get('commons_archivo'),**({'loc':True} if g.get('local') else {})} for g in FX[p['id']].get('galeria', [])]} if p['id'] in FX and FX[p['id']].get('galeria') else {}),
      'sg':p.get('segun'),'est':est(p.get('estado')),'conf':dz.get('confianza'),'nota':dz.get('nota') if (p['siglo_estado']=='confirmado' or p['estilo_estado']=='confirmado') and not p.get('duda') else None})
meta={'generado':datetime.date.today().isoformat(),'total':len(out)}
json.dump({'meta':meta,'pieces':out},open(os.path.join(D,'..','src','data','pieces.json'),'w'),ensure_ascii=False,separators=(',',':'))
print(meta, sum(1 for x in out if x['ph']), sum(1 for x in out if x['sc']), sum(1 for x in out if x['ec']))
