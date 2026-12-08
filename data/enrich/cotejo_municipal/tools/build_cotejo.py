#!/usr/bin/env python3
"""Vuelca las fichas municipales del cotejo (cotejo_municipal/<municipio>.json) en
enrich/nuevas.json y enrich/decisions.jsonl de forma idempotente, y regenera el
resumen (resumen.csv y resumen.xlsx). Después: apply.py -> stats.py -> export_app.py."""
import json,os,glob,csv
D=os.path.dirname(os.path.abspath(__file__))+'/..'
E=D+'/..'
GEN=D+'/_generadas.json'
files=sorted(glob.glob(D+'/*.json'));files=[f for f in files if not os.path.basename(f).startswith('_')]
M=[json.load(open(f)) for f in files]
prev=set(json.load(open(GEN))) if os.path.exists(GEN) else set()
N=[n for n in json.load(open(E+'/nuevas.json')) if n['id'] not in prev]
L=[l for l in open(E+'/decisions.jsonl') if '"cotejo":' not in l]
ids=set();newN=[];newL=[]
TPL={"nombre_en":None,"nombre_fr":None,"fecha_fuente":None,"proteccion":"ninguna","proteccion_extra":[],"codigo_bic":[],"wikidata":None,"wikipedia_es":None,"foto":None,"por_revisar":True,"ruinas":False,"osm":[]}
for m in M:
    mun=m['municipio']
    for a in m.get('altas',[]):
        assert a['id'] not in ids,a['id'];ids.add(a['id'])
        n=dict(TPL);n.update({'comarca':m['comarca'],'comarca_metodo':'excel_directorio','motivo':'ficha añadida en el cotejo municipal (%s)'%mun,'municipio':mun,'estilos':[],'siglos':[]})
        for k in('id','nombre','tipo','lat','lon','ruinas','estado','osm','wikidata','wikipedia_es','fuentes','proteccion','codigo_bic','foto'):
            if k in a: n[k]=a[k]
        newN.append(n)
        newL.append({'id':a['id'],'siglos':a.get('siglos',[]),'estilos':a.get('estilos',[]),'conf':a.get('conf','media'),'src':a['src'],'nota':a['nota'],'cotejo':mun})
        st={k:a[k] for k in('segun','duda') if a.get(k)}
        if st: newL.append({'id':a['id'],'solo_set':True,'set':st,'cotejo':mun})
    for c in m.get('correcciones',[]):
        if c.get('datacion'):
            d=c['datacion'];newL.append({'id':c['id'],'siglos':d['siglos'],'estilos':d['estilos'],'conf':d['conf'],'src':d['src'],'nota':d['nota'],'cotejo':mun})
        if c.get('set'): newL.append({'id':c['id'],'solo_set':True,'set':c['set'],'src':c.get('src'),'motivo':c.get('motivo'),'cotejo':mun})
json.dump(N+newN,open(E+'/nuevas.json','w'),ensure_ascii=False,indent=2)
with open(E+'/decisions.jsonl','w') as f:
    f.writelines(L); [f.write(json.dumps(x,ensure_ascii=False)+'\n') for x in newL]
json.dump(sorted(ids),open(GEN,'w'),ensure_ascii=False,indent=0)
# resumen
rows=[]
for m in M:
    pl=m.get('lugares',[])
    def names(acc): return '; '.join(x['nombre'] for x in pl if x['accion']==acc)
    rows.append({'municipio':m['municipio'],'comarca':m['comarca'],'tanda':m.get('tanda',''),'estado':m.get('estado',''),'fecha':m.get('fecha',''),
      'fuentes_revisadas':' | '.join(s['url'] for s in m.get('fuentes',[]) if s.get('leida')),
      'fuentes_no_legibles':' | '.join(s['url']+(' ('+s['nota']+')' if s.get('nota') else '') for s in m.get('fuentes',[]) if not s.get('leida')),
      'fichas_previas':m.get('fichas_previas',''),'añadidos':names('alta'),'corregidos':names('correccion'),'sin_cambios':names('existe'),
      'descartados':'; '.join(x['nombre']+' ('+x.get('nota','')+')' for x in pl if x['accion']=='descartado'),
      'dudas':'; '.join(x['nombre']+' ('+x.get('nota','')+')' for x in pl if x['accion']=='duda'),
      'n_añadidos':sum(x['accion']=='alta' for x in pl),'n_corregidos':sum(x['accion']=='correccion' for x in pl),'n_dudas':sum(x['accion']=='duda' for x in pl)})
K=list(rows[0].keys()) if rows else []
with open(D+'/resumen.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,K);w.writeheader();w.writerows(rows)
try:
    import openpyxl
    from openpyxl.styles import Font,Alignment
    wb=openpyxl.Workbook();ws=wb.active;ws.title='Resumen'
    ws.append(K)
    for r in rows: ws.append([r[k] for k in K])
    for c in ws[1]: c.font=Font(bold=True)
    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width=min(60,max(10,max(len(str(c.value or ''))for c in col[:50])//2))
        for c in col: c.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='B2'
    ws2=wb.create_sheet('Lugares')
    ws2.append(['municipio','lugar','acción','id','fuentes','nota'])
    for m in M:
        for x in m.get('lugares',[]): ws2.append([m['municipio'],x['nombre'],x['accion'],x.get('id',''),' | '.join(x.get('fuentes',[])),x.get('nota','')])
    wb.save(D+'/resumen.xlsx')
except Exception as e: print('xlsx',e)
print('municipios',len(M),'altas',len(newN),'decisiones',len(newL))
