"""Exporta data/pieces.json a un JSON compacto para la app (src/data/pieces.json).
Uso: python3 data/export_app.py   (tras enrich/apply.py y stats.py)"""
import json,os,re,datetime
D=os.path.dirname(os.path.abspath(__file__))
P=json.load(open(os.path.join(D,'pieces.json')))
def clean(u): return re.sub(r'\?utm_.*$','',u) if u else u
out=[]
for p in P:
    f=p.get('foto')
    ph=None
    if f and f.get('url_imagen'):
        ph={'th':clean(f.get('url_miniatura_1000') or f['url_imagen']),'page':f.get('url_ficha'),'a':f.get('autor') or '','lic':f.get('licencia') or '','licu':f.get('url_licencia') or '','file':f.get('commons_archivo')}
    dz=p.get('datacion') or {}
    src=[];seen=set()
    for s in p['fuentes']:
        if s['url'] in seen: continue
        seen.add(s['url']);src.append({'l':s['fuente'],'u':s['url'],'lic':s.get('licencia') or ''})
    out.append({'id':p['id'],'n':p['nombre'],'en':p.get('nombre_en'),'fr':p.get('nombre_fr'),'t':p['tipo'],
      'e':p['estilos'] if p['estilo_estado']=='confirmado' else [],'s':p['siglos'] if p['siglo_estado']=='confirmado' else [],
      'sc':p['siglo_estado']=='confirmado','ec':p['estilo_estado']=='confirmado',
      'm':p['municipio'],'c':p.get('comarca'),'la':round(p['lat'],6),'lo':round(p['lon'],6),
      'bic':p['proteccion']=='BIC','code':p.get('codigo_bic') or [],'ru':bool(p.get('ruinas')),
      'wd':p.get('wikidata'),'wp':p.get('wikipedia_es'),'src':src,'ph':ph,
      'conf':dz.get('confianza'),'nota':dz.get('nota') if (p['siglo_estado']=='confirmado' or p['estilo_estado']=='confirmado') and not p.get('duda') else None})
meta={'generado':datetime.date.today().isoformat(),'total':len(out)}
json.dump({'meta':meta,'pieces':out},open(os.path.join(D,'..','src','data','pieces.json'),'w'),ensure_ascii=False,separators=(',',':'))
print(meta, sum(1 for x in out if x['ph']), sum(1 for x in out if x['sc']), sum(1 for x in out if x['ec']))
