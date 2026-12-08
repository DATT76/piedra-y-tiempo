import json,re,csv,urllib.parse,collections as C,os
BASE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
P=json.load(open(BASE+'enrich/pieces_v0.json'))
if os.path.exists(BASE+'enrich/nuevas.json'): P=P+json.load(open(BASE+'enrich/nuevas.json'))
MP=json.load(open(BASE+'enrich/muni_pages.json'));MON=json.load(open(BASE+'enrich/mon_pages.json'))
dec={};SETS={}
for l in open(BASE+'enrich/decisions.jsonl'):
    d=json.loads(l)
    if d.get('set'): SETS.setdefault(d['id'],{}).update(d['set'])
    if d.get('solo_set'): continue
    dec[d['id']]=d
def wp(t): return 'https://es.wikipedia.org/wiki/'+urllib.parse.quote(t.replace(' ','_'),safe="()_,.-")
def host(u): return re.sub(r'^www\.','',urllib.parse.urlparse(u).netloc)
LICW='CC BY-SA 4.0 (solo se anota el dato; texto no copiado)'
RETAB=re.compile(r'retablo|imagen|talla|pila|lienzo|pintur|órgano',re.I)
VALID={'visigodo','mozárabe','clasicista','manierista','rococó','herreriano','plateresco','románico','gótico','renacentista','barroco','mudéjar','neoclásico','prerrománico','paleocristiano'}
DUDAS={}  # t60: las tres dudas fijas se resolvieron con estudios (ver decisions.jsonl)
excl_new=[];n_upd=0;stats=C.Counter()
out=[]
for p in P:
    if p['id'] in SETS: p.update(SETS[p['id']])
    d=dec.get(p['id'])
    if not d: out.append(p);continue
    # sources
    urls=d['src'] if isinstance(d['src'],list) else ([wp(MON[p['id']])] if d['src']=='own' and p['id'] in MON else ([wp(MP[p['municipio']])] if d['src']=='muni' and MP.get(p['municipio']) else []))
    if d.get('excluir'):
        excl_new.append({'id':p['id'],'nombre':p['nombre'],'motivo':d['motivo']+' [confianza %s]'%d['conf'],'fuente':'enriquecimiento','lat':p['lat'],'lon':p['lon'],'url':'; '.join(urls)})
        stats['excluidos']+=1;continue
    if d.get('proteccion'): p['proteccion']=d['proteccion'];p['proteccion_nota']=d.get('proteccion_nota')
    s=sorted({c for c in d['siglos'] if 5<=c<=18})
    st=[x for x in d['estilos'] if x in VALID]
    if d['src']=='muni' and RETAB.search(d.get('nota') or '') and not d['siglos']: st=[]
    old_s,old_st=p['siglos'],p['estilos']
    if s: p['siglos']=s
    if st: p['estilos']=st
    conf=d['conf']
    p['datacion']={'siglos':s,'estilos':st,'confianza':conf,'fuentes':urls,'nota':d['nota']}
    for u in urls:
        if not any(f['url']==u for f in p['fuentes']):
            p['fuentes'].append({'fuente':'Wikipedia (es)' if 'wikipedia.org' in u else host(u),'id':None,'url':u,'licencia':LICW if 'wikipedia.org' in u else 'fuente consultada (solo dato factual)','uso':'datación/estilo','confianza':conf})
    p['fecha_fuente']='consulta individual (%s): %s'%(conf,', '.join(host(u) for u in urls[:3])) if urls else 'consulta individual (%s)'%conf
    has_s=bool(p['siglos']) and bool(s or (old_s and p.get('fecha_fuente','').startswith('año'))) 
    have_style=bool(p['estilos'])
    ok=conf in ('alta','media')
    if ok and s and have_style:
        p['por_revisar']=False;p['motivo']=None;p['estilo_pendiente']=False;stats['resuelto_completo']+=1
    elif ok and s:
        p['por_revisar']=True;p['motivo']='siglo documentado (%s); estilo sin fuente'%conf;p['estilo_pendiente']=True;stats['solo_siglo']+=1
    elif ok and st:
        p['por_revisar']=True;p['motivo']='estilo documentado; siglo sin fuente';p['estilo_pendiente']=False;stats['solo_estilo']+=1
    else:
        p['por_revisar']=True;p['motivo']='datación con confianza baja: verificar';p['estilo_pendiente']=not have_style;stats['baja']+=1
    n_upd+=1
    out.append(p)
FF=json.load(open(BASE+'enrich/foto_fix.json'))
for p in out:
    if p['foto'] and p['foto'].get('commons_archivo') in FF and not p['foto'].get('autor'): p['foto']=FF[p['foto']['commons_archivo']]
    p.setdefault('estilo_pendiente',bool(p['siglos']) and not p['estilos'])
    dz=p.get('datacion') or {}
    baja=dz.get('confianza')=='baja'
    if p['id'] in DUDAS:
        p['duda']=DUDAS[p['id']];p['por_revisar']=True;p['motivo']='duda abierta: '+DUDAS[p['id']]
    else:
        p['duda']=SETS.get(p['id'],{}).get('duda') or None
        if p['duda']: p['por_revisar']=True;p['motivo']='duda abierta: '+p['duda']
    mot=p.get('motivo') or ''
    sc=bool(p['siglos']) and not baja and not p['duda'] and 'inferido' not in mot and 'fecha desconocida' not in mot
    ec=bool(p['estilos']) and not baja and not p['duda']
    p['siglo_estado']='confirmado' if sc else 'en_estudio'
    p['estilo_estado']='confirmado' if ec else 'en_estudio'
    p['nombre_en']=None
    p['nombre_fr']=None
P=out
P.sort(key=lambda p:(p['municipio'] or '',p['nombre']))
json.dump(P,open(BASE+'pieces.json','w'),ensure_ascii=False,indent=1)
feats=[{'type':'Feature','geometry':{'type':'Point','coordinates':[p['lon'],p['lat']]},'properties':{k:v for k,v in p.items() if k not in('lat','lon')}} for p in P]
json.dump({'type':'FeatureCollection','name':'piedra_y_tiempo_la_rioja','features':feats},open(BASE+'pieces.geojson','w'),ensure_ascii=False)
with open(BASE+'pieces_revision.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['id','nombre','nombre_en','nombre_fr','tipo','estilos','siglos','confianza_datacion','fecha_fuente','municipio','comarca','lat','lon','proteccion','codigo_bic','wikidata','wikipedia_es','fuentes','foto_archivo','foto_autor','foto_licencia','por_revisar','estilo_pendiente','motivo','nota_datacion','notas_revisor'])
    for p in P:
        ft=p['foto'] or {};dz=p.get('datacion') or {}
        w.writerow([p['id'],p['nombre'],p['nombre_en'] or '',p['nombre_fr'] or '',p['tipo'],'|'.join(p['estilos']),'|'.join(map(str,p['siglos'])),dz.get('confianza',''),p['fecha_fuente'] or '',p['municipio'],p['comarca'] or '',p['lat'],p['lon'],p['proteccion'],'|'.join(p['codigo_bic']),p['wikidata'] or '',p['wikipedia_es'] or '','|'.join(sorted({x['fuente'] for x in p['fuentes']})),ft.get('commons_archivo',''),ft.get('autor',''),ft.get('licencia',''),'sí' if p['por_revisar'] else 'no','sí' if p.get('estilo_pendiente') else 'no',p['motivo'] or '',dz.get('nota',''),''])
X=list(csv.DictReader(open(BASE+'enrich/excluidos_v0.csv',encoding='utf-8-sig')))
with open(BASE+'excluidos.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['id','nombre','motivo','fuente','lat','lon','url'])
    VIV={p['id'] for p in P}  # cotejo municipal: no listar como excluida una pieza recuperada con fuente
    for x in X:
        if x['id'] in VIV: continue
        w.writerow([x['id'],x['nombre'],x['motivo'],x['fuente'],x['lat'],x['lon'],''])
    for x in excl_new: w.writerow([x['id'],x['nombre'],x['motivo'],x['fuente'],x['lat'],x['lon'],x['url']])
print(dict(stats),'actualizadas',n_upd,'total',len(P))
