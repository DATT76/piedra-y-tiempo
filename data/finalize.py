import json,re,urllib.request,urllib.parse,csv,time,html,collections as C
P=json.load(open('pieces_pre.json'))
UA={'User-Agent':'rioja-patrimonio-research/0.1 (DATT76)'}
def api(base,params):
    u=base+'?'+urllib.parse.urlencode(params)
    for t in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60))
        except Exception as e: print('err',e);time.sleep(4)
    return {}
# ---- Wikipedia intro hints (only derive century numbers/style words; no text stored)
ROM={'I':1,'V':5,'X':10,'L':50}
def rom(s):
    t=0;prev=0
    for ch in reversed(s):
        v=ROM[ch]
        t+= -v if v<prev else v; prev=max(prev,v)
    return t
titles={p['wikipedia_es'].rsplit('/',1)[1].replace('_',' '):p for p in P if p['wikipedia_es']}
import urllib.parse as up
titles={up.unquote(k):v for k,v in titles.items()}
hints={}
tl=list(titles)
for i in range(0,len(tl),20):
    d=api('https://es.wikipedia.org/w/api.php',{'action':'query','prop':'extracts','exintro':1,'explaintext':1,'exlimit':20,'titles':'|'.join(tl[i:i+20]),'format':'json','redirects':1})
    redir={r['from']:r['to'] for r in d.get('query',{}).get('redirects',[])}
    pages={pg['title']:pg.get('extract','') for pg in d.get('query',{}).get('pages',{}).values()}
    for t in tl[i:i+20]:
        hints[t]=pages.get(redir.get(t,t),'')
STY={'prerrománic':'prerrománico','románic':'románico','gótic':'gótico','renacentist':'renacentista','barroc':'barroco','mudéjar':'mudéjar','neoclásic':'neoclásico','neogótic':'neogótico','plateresc':'renacentista'}
nhint=0
for t,p in titles.items():
    tx=hints.get(t,'')
    if not tx: continue
    cs=set()
    for m in re.finditer(r'siglos?\s+([IVXL]+)(?:\s*(?:,|y|al|a|-|–)\s*(?:el\s+)?(?:siglo\s+)?([IVXL]+))?',tx):
        for g in m.groups():
            if g:
                try: cs.add(rom(g))
                except: pass
    sty=[v for k,v in STY.items() if re.search(k,tx.lower())]
    p['_wp_hint']={'siglos':sorted(cs),'estilos':sty}
    if p['siglos']==[] or p['fecha_fuente']=='inferido por estilo':
        c=[x for x in cs if 5<=x<=18]
        if c and p['fecha_fuente']!='fecha documental':
            if not p['siglos']:
                p['siglos']=c;p['fecha_fuente']='texto Wikipedia (extracción automática, verificar)';nhint+=1
                p['por_revisar']=True
                p['motivo']='siglo sugerido por Wikipedia, verificar'
        elif cs and not c and max(cs)>=19:
            p['motivo']=(p['motivo']+'; ' if p['motivo'] else '')+'Wikipedia menciona solo siglos XIX+: posible fuera de alcance'
    if sty:
        for s in sty:
            if s not in p['estilos'] and s not in ('neogótico',): p['estilos'].append(s)
print('pistas Wikipedia aplicadas',nhint)
# ---- Commons photo metadata
files={p['foto']['commons_archivo']:p for p in P if p['foto']}
fl=list(files);print('fotos',len(fl))
for i in range(0,len(fl),40):
    d=api('https://commons.wikimedia.org/w/api.php',{'action':'query','titles':'|'.join('File:'+f for f in fl[i:i+40]),'prop':'imageinfo','iiprop':'url|extmetadata','iiurlwidth':1000,'format':'json'})
    norm_={n['to'].replace('File:',''):n['from'].replace('File:','') for n in d.get('query',{}).get('normalized',[])}
    for pg in d.get('query',{}).get('pages',{}).values():
        t=pg['title'].replace('File:','')
        f=norm_.get(t,t)
        if f not in files:
            cand=[x for x in files if x.replace('_',' ')==t]
            if not cand: continue
            f=cand[0]
        ii=pg.get('imageinfo',[{}])[0];em=ii.get('extmetadata',{})
        strip=lambda s: html.unescape(re.sub(r'<[^>]+>','',s or '')).strip()
        files[f]['foto'].update({'commons_archivo':t,'url_ficha':'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(t.replace(' ','_')),'url_imagen':ii.get('url'),'url_miniatura_1000':ii.get('thumburl'),'autor':strip(em.get('Artist',{}).get('value')),'licencia':em.get('LicenseShortName',{}).get('value'),'url_licencia':em.get('LicenseUrl',{}).get('value'),'atribucion_requerida':em.get('AttributionRequired',{}).get('value')})
    time.sleep(1)
# ---- final sort/tidy
for p in P:
    p.pop('_wp_hint',None)
    if p['proteccion']=='ninguna' and p['tipo'] in ('castillo','cruz_rollo'):
        p['proteccion_extra']=list(dict.fromkeys(p['proteccion_extra']+['protección genérica por ley (Disp. Adic. 2ª Ley 16/1985: castillos, cruces de término); verificar'])) 
    p['siglos']=sorted(set(p['siglos']))
    if p['foto'] and 'licencia' not in p['foto']: p['foto']['licencia']=None
P.sort(key=lambda p:(p['municipio'] or '',p['nombre']))
json.dump(P,open('pieces.json','w'),ensure_ascii=False,indent=1)
feats=[{'type':'Feature','geometry':{'type':'Point','coordinates':[p['lon'],p['lat']]},'properties':{k:v for k,v in p.items() if k not in('lat','lon')}} for p in P]
json.dump({'type':'FeatureCollection','name':'piedra_y_tiempo_la_rioja','features':feats},open('pieces.geojson','w'),ensure_ascii=False)
with open('pieces_revision.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['id','nombre','nombre_en','nombre_fr','tipo','estilos','siglos','fecha_fuente','municipio','comarca','lat','lon','proteccion','codigo_bic','wikidata','wikipedia_es','fuentes','foto_archivo','foto_autor','foto_licencia','por_revisar','motivo','notas_revisor'])
    for p in P:
        ft=p['foto'] or {}
        w.writerow([p['id'],p['nombre'],p['nombre_en'] or '',p['nombre_fr'] or '',p['tipo'],'|'.join(p['estilos']),'|'.join(map(str,p['siglos'])),p['fecha_fuente'] or '',p['municipio'],p['comarca'] or '',p['lat'],p['lon'],p['proteccion'],'|'.join(p['codigo_bic']),p['wikidata'] or '',p['wikipedia_es'] or '','|'.join(x['fuente'] for x in p['fuentes']),ft.get('commons_archivo',''),ft.get('autor',''),ft.get('licencia',''),'sí' if p['por_revisar'] else 'no',p['motivo'] or '',''])
X=json.load(open('raw/excluded.json'))
with open('excluidos.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['id','nombre','motivo','fuente','lat','lon'])
    for x in X: w.writerow([x['id'],x['nombre'],x['motivo'],x['fuente'],x['lat'],x['lon']])
print(len(P))
