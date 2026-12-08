#!/usr/bin/env python3
"""Herramientas del cotejo municipal (reproducibles).
  ct.py crawl <url> [max]        rastrea la web municipal (páginas de turismo/patrimonio) y vuelca texto
  ct.py page <url>               texto de una página
  ct.py grep <url> [max]         como crawl, pero solo líneas con términos patrimoniales
  ct.py osm <lat> <lon> [r]      elementos patrimoniales OSM en un radio (grados) con centroide
  ct.py wd <municipio>           ítems de Wikidata situados en el municipio (P131)
  ct.py cat <lat> <lon>          parcela catastral en un punto
  ct.py have <municipio>         fichas actuales de Piedra y Tiempo
Caché en /workspace/piedra-y-tiempo-cotejo/cache (fuera del repo)."""
import sys,os,re,json,hashlib,time,urllib.parse,requests
from bs4 import BeautifulSoup
CACHE='/workspace/piedra-y-tiempo-cotejo/cache'
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) piedra-y-tiempo-cotejo/1.0 (+https://datt76.github.io/piedra-y-tiempo/)'}
REPO=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../../..'))
def get(url,ttl=7*86400,binary=False,**kw):
    h=hashlib.sha1((url+json.dumps(kw,sort_keys=True)).encode()).hexdigest()
    f=os.path.join(CACHE,h)
    if os.path.exists(f) and time.time()-os.path.getmtime(f)<ttl:
        d=open(f,'rb').read(); return d if binary else d.decode('utf-8','replace')
    try:
        r=requests.get(url,headers=UA,timeout=40,**kw)
        if r.status_code!=200: return None
        d=r.content
    except Exception as e:
        sys.stderr.write(f'ERR {url}: {e}\n'); return None
    open(f,'wb').write(d)
    return d if binary else d.decode(r.encoding or 'utf-8','replace') if r.encoding else d.decode('utf-8','replace')
def text(html):
    s=BeautifulSoup(html,'lxml')
    for t in s(['script','style','noscript','svg']): t.decompose()
    t=s.get_text('\n'); t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    return t.strip()
KEY=re.compile(r'turis|patrimon|historia|monument|ermita|iglesia|igles|castill|torre|palacio|casa|puente|monaster|convento|visit|que-ver|qu%C3%A9|lugares|interes|inter%C3%A9s|cultura|conoce|municipio|pueblo|rincon|ruta|arte|santuario|basilica|abadia|blasones|escudo',re.I)
SKIP=re.compile(r'\.(pdf|jpg|jpeg|png|gif|zip|docx?|xlsx?|mp4|mp3)$|/wp-content/|/feed|/tag/|/author/|/page/\d|replytocom|share=|/eventos?/|/noticias?/|/news/|/category/|/categoria/|sede|perfil-del-contratante|/bandos?/|/agenda/|/comment|\?p=|calendar|ical|login|wp-json|xmlrpc',re.I)
STRONG=re.compile(r'turis|patrimon|monument|ermita|iglesia|castill|torre|palacio|casona|puente|monaster|convento|que-ver|qu%C3%A9-ver|lugares|interes|inter%C3%A9s|visita|rincon|santuario|basilica|abadia|historia|conoce|descubre|nuestro-pueblo|el-pueblo|municipio/?$|cultura|arte|blason|escudo|ruta',re.I)
SKIP2=re.compile(r'/20\d\d/|acta|pleno|ordenanz|junta|corporaci|alcald|directorio|privacidad|cookies|aviso-legal|buzon|autobus|contrat|empleo|subvenci|licitac|tasas|impuesto|transparen|sede|tramite|instancia|deporte|piscina|colegio|guarderia|consultorio|farmacia|basura|agua|bando',re.I)
def crawl(url,mx=40):
    base=urllib.parse.urlparse(url).netloc.replace('www.','')
    seen=set();q=[(0,url)];out=[];qs=set([url])
    while q and len(out)<mx:
        q.sort(key=lambda x:-x[0]); _,u=q.pop(0); u=u.split('#')[0]
        if u in seen: continue
        seen.add(u)
        h=get(u)
        if not h: continue
        out.append((u,text(h)))
        s=BeautifulSoup(h,'lxml')
        for a in s.find_all('a',href=True):
            v=urllib.parse.urljoin(u,a['href']).split('#')[0]
            if urllib.parse.urlparse(v).netloc.replace('www.','')!=base: continue
            if SKIP.search(v) or SKIP2.search(v) or v in seen or v in qs: continue
            lab=(a.get_text(' ')+' '+urllib.parse.unquote(v))
            sc=len(STRONG.findall(lab))
            if sc: q.append((sc,v)); qs.add(v)
    return out
TERM=re.compile(r'ermita|iglesia|parroqu|castill|torre|torreón|palacio|casona|casa |casa-|solar|puente|monaster|convento|santuario|basílica|abad|muralla|puerta|arco|rollo|picota|humilladero|cruz|crucero|fuente|blas|escudo|románic|gótic|renacent|barroc|neoclás|mudéjar|siglo|s\. ?[XVI]+|\bXV|\bXVI|\bXVII|\bXVIII|\bXII|\bXIII|\bXIV|ruina|despoblado|necr[óo]polis|eremitorio|cueva',re.I)
def osm(lat,lon,r=0.012):
    lat,lon,r=float(lat),float(lon),float(r)
    url=f'https://api.openstreetmap.org/api/0.6/map.json?bbox={lon-r},{lat-r},{lon+r},{lat+r}'
    d=get(url)
    if not d: print('sin datos OSM'); return []
    E=json.loads(d)['elements']
    N={e['id']:(e['lat'],e['lon']) for e in E if e['type']=='node'}
    W={e['id']:e for e in E if e['type']=='way'}
    res=[]
    def interesting(t):
        if not t: return False
        if t.get('amenity')=='place_of_worship': return True
        if t.get('historic') and t['historic'] not in ('memorial','boundary_stone','milestone','wayside_shrine_no'): return True
        if t.get('building') in ('church','chapel','cathedral','monastery','castle','tower','palace','convent','shrine','religious'): return True
        if t.get('heritage') or t.get('ref:bic') or t.get('heritage:ref'): return True
        if t.get('man_made')=='tower' and t.get('tower:type') in ('defensive','bell_tower'): return True
        if t.get('bridge') and (t.get('historic') or t.get('bridge:structure')=='arch' or 'romano' in (t.get('name') or '').lower() or 'medieval' in (t.get('name') or '').lower()): return True
        if t.get('ruins')=='yes' or t.get('abandoned:amenity')=='place_of_worship': return True
        return False
    for e in E:
        t=e.get('tags')
        if not interesting(t): continue
        if e['type']=='node': c=(e['lat'],e['lon'])
        elif e['type']=='way':
            pts=[N[n] for n in e['nodes'] if n in N]
            if not pts: continue
            if len(pts)>2 and e['nodes'][0]==e['nodes'][-1]:
                pts=pts[:-1]
                # centroide de polígono
                A=cx=cy=0
                for i in range(len(pts)):
                    y1,x1=pts[i];y2,x2=pts[(i+1)%len(pts)]
                    f=x1*y2-x2*y1;A+=f;cx+=(x1+x2)*f;cy+=(y1+y2)*f
                c=(cy/(3*A),cx/(3*A)) if abs(A)>1e-14 else (sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts))
            else: c=(sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts))
        else:
            c=None
        keys={k:v for k,v in t.items() if k in('name','alt_name','old_name','amenity','historic','building','ruins','heritage','ref:bic','wikidata','religion','start_date','architect','castle_type','denomination','man_made','bridge','tourism','ruins:building','abandoned:amenity')}
        res.append({'osm':f"{e['type']}/{e['id']}",'lat':round(c[0],6) if c else None,'lon':round(c[1],6) if c else None,**keys})
    return res
def wd(mun):
    q='''SELECT ?i ?iLabel ?tLabel ?c ?h ?hLabel ?inc WHERE { ?m wdt:P131 wd:Q5727; rdfs:label "%s"@es.
      { ?i wdt:P131 ?m } UNION { ?i wdt:P131 ?x. ?x wdt:P131 ?m }
      OPTIONAL{?i wdt:P31 ?t} OPTIONAL{?i wdt:P625 ?c} OPTIONAL{?i wdt:P1435 ?h} OPTIONAL{?i wdt:P571 ?inc}
      SERVICE wikibase:label { bd:serviceParam wikibase:language "es,en". } }'''%mun
    d=get('https://query.wikidata.org/sparql',params={'format':'json','query':q})
    if not d: print('sin datos WD'); return []
    R={}
    for b in json.loads(d)['results']['bindings']:
        i=b['i']['value'].rsplit('/',1)[1]
        r=R.setdefault(i,{'q':i,'label':b['iLabel']['value'],'tipos':set(),'coord':None,'prot':set(),'inc':None})
        if 'tLabel' in b: r['tipos'].add(b['tLabel']['value'])
        if 'c' in b: r['coord']=b['c']['value']
        if 'hLabel' in b: r['prot'].add(b['hLabel']['value'])
        if 'inc' in b: r['inc']=b['inc']['value'][:10]
    out=[]
    for r in R.values():
        r['tipos']=sorted(r['tipos']);r['prot']=sorted(r['prot']);out.append(r)
    return out
def cat(lat,lon):
    u=f'https://ovc.catastro.meh.es/ovcservweb/ovcswlocalizacionrc/ovccoordenadas.asmx/Consulta_RCCOOR_Distancia?SRS=EPSG:4326&Coordenada_X={lon}&Coordenada_Y={lat}'
    d=get(u)
    if not d: return None
    rcs=re.findall(r'<pc1>(\w+)</pc1>\s*<pc2>(\w+)</pc2>',d)
    ld=re.findall(r'<ldt>([^<]+)</ldt>',d); dis=re.findall(r'<dis>([^<]+)</dis>',d)
    return [{'rc':a+b,'dir':l,'dist_m':x} for (a,b),l,x in zip(rcs,ld,dis)]
def catrc(rc):
    """centroide de parcela por referencia catastral (14 car.)"""
    u=f'https://ovc.catastro.meh.es/ovcservweb/ovcswlocalizacionrc/ovccoordenadas.asmx/Consulta_CPMRC?Provincia=&Municipio=&SRS=EPSG:4326&RC={rc[:14]}'
    d=get(u)
    if not d: return None
    x=re.search(r'<xcen>([-\d.]+)</xcen>',d);y=re.search(r'<ycen>([-\d.]+)</ycen>',d);l=re.search(r'<ldt>([^<]+)</ldt>',d)
    return {'rc':rc[:14],'lat':float(y.group(1)) if y else None,'lon':float(x.group(1)) if x else None,'dir':l.group(1) if l else None}
def have(mun):
    P=json.load(open(REPO+'/data/pieces.json'))
    return [{k:p.get(k) for k in('id','nombre','tipo','siglos','estilos','lat','lon','ruinas','duda','segun','osm','wikidata')}|{'nota':(p.get('datacion') or {}).get('nota')} for p in P if p['municipio']==mun]
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: print(__doc__);sys.exit()
    c=a[0]
    if c=='page':
        h=get(a[1]);print(text(h) if h else 'NO')
    elif c in('crawl','grep'):
        for u,t in crawl(a[1],int(a[2]) if len(a)>2 else 40):
            print('\n#####',u)
            if c=='crawl': print(t[:int(os.environ.get('MAXC','6000'))])
            else:
                for l in t.split('\n'):
                    if TERM.search(l) and len(l)<600: print('  ',l.strip())
    elif c=='osm':
        for r in osm(*a[1:]): print(json.dumps(r,ensure_ascii=False))
    elif c=='wd':
        for r in wd(a[1]): print(json.dumps(r,ensure_ascii=False))
    elif c=='cat': print(json.dumps(cat(a[1],a[2]),ensure_ascii=False,indent=0))
    elif c=='catrc': print(json.dumps(catrc(a[1]),ensure_ascii=False))
    elif c=='have':
        for r in have(a[1]): print(json.dumps(r,ensure_ascii=False))

def wiki_patr(mun):
    """sección de patrimonio/monumentos del artículo de es.wikipedia del municipio"""
    api='https://es.wikipedia.org/w/api.php'
    for title in (mun, mun+' (La Rioja)'):
        d=get(api,params={'action':'parse','page':title,'prop':'sections|wikitext','format':'json','redirects':1})
        if not d: continue
        j=json.loads(d)
        if 'error' in j: continue
        wt=j['parse']['wikitext']['*']
        if 'La Rioja' not in wt[:20000] and title==mun: continue
        parts=re.split(r'\n(==+[^=\n]+==+)\s*\n',wt)
        out=[];keep=False
        for p in parts:
            if re.match(r'==+',p):
                keep=bool(re.search(r'patrimon|monument|lugares|arquitect|edificios|arte|interés|ermita|iglesia',p,re.I)); hdr=p
                if keep: out.append(p)
            elif keep: out.append(p)
        return j['parse']['title'],'\n'.join(out)
    return None,''
def dossier(mun,web=None,r=0.02,mx=25):
    import io,contextlib
    o=io.StringIO()
    with contextlib.redirect_stdout(o):
        print('=== FICHAS ACTUALES');[print(json.dumps(x,ensure_ascii=False)) for x in have(mun)]
        W=wd(mun); print('=== WIKIDATA');[print(json.dumps(x,ensure_ascii=False)) for x in W]
        cen=None
        for x in W:
            if x['coord'] and ('capital de municipio' in x['tipos'] or x['label']==mun):
                m=re.match(r'Point\(([-\d.]+) ([-\d.]+)\)',x['coord']); cen=(float(m.group(2)),float(m.group(1)))
                if 'capital de municipio' in x['tipos']: break
        print('=== OSM centro',cen)
        if cen:
            try:
                for x in osm(cen[0],cen[1],r): print(json.dumps(x,ensure_ascii=False))
            except Exception as e: print('OSM error',e)
        print('=== BLOG POR LA RIOJA')
        try:
            for x in blog(mun): print(json.dumps(x,ensure_ascii=False))
        except Exception as e: print('blog error',e)
        t,w=wiki_patr(mun); print('=== WIKIPEDIA',t); print(w[:12000])
        if web:
            print('=== WEB',web)
            for u,tx in crawl(web,mx):
                print('\n#####',u)
                for l in tx.split('\n'):
                    if TERM.search(l) and len(l)<900: print('  ',l.strip())
    os.makedirs('/workspace/piedra-y-tiempo-cotejo/dossier',exist_ok=True)
    f='/workspace/piedra-y-tiempo-cotejo/dossier/%s.txt'%mun.replace(' ','_')
    open(f,'w').write(o.getvalue()); return f
if __name__=='__main__' and sys.argv[1:2]==['dossier']:
    a=sys.argv[2:]
    print(dossier(a[0],a[1] if len(a)>1 and a[1]!='-' else None,float(a[2]) if len(a)>2 else 0.02))
def osmname(lat,lon,r,rx):
    lat,lon,r=float(lat),float(lon),float(r)
    d=get(f'https://api.openstreetmap.org/api/0.6/map.json?bbox={lon-r},{lat-r},{lon+r},{lat+r}')
    E=json.loads(d)['elements'];N={e['id']:(e['lat'],e['lon']) for e in E if e['type']=='node'}
    R=re.compile(rx,re.I);out=[]
    for e in E:
        t=e.get('tags') or {}
        s=' | '.join(f'{k}={v}' for k,v in t.items())
        if not R.search(s): continue
        if e['type']=='node': c=(e['lat'],e['lon'])
        elif e['type']=='way':
            pts=[N[n] for n in e['nodes'] if n in N]; c=(sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts)) if pts else (None,None)
        else: c=(None,None)
        out.append({'osm':f"{e['type']}/{e['id']}",'lat':c[0] and round(c[0],6),'lon':c[1] and round(c[1],6),'tags':s[:300]})
    return out
if __name__=='__main__' and sys.argv[1:2]==['osmname']:
    for x in osmname(*sys.argv[2:6]): print(json.dumps(x,ensure_ascii=False))
def blog(mun):
    """entradas del blog Por La Rioja (porlarioja.blogspot.com) de un municipio, con coordenadas, vía feed JSON"""
    import urllib.parse
    out=[];start=1
    key=unicodedata_upper(mun)
    while True:
        u='https://porlarioja.blogspot.com/feeds/posts/default?alt=json&max-results=150&start-index=%d&q=%s'%(start,urllib.parse.quote('"%s"'%mun))
        d=get(u)
        if not d: break
        F=json.loads(d)['feed'];E=F.get('entry',[])
        for e in E:
            ti=e['title']['$t'];body=text(e.get('content',{}).get('$t',''))
            link=[l['href'] for l in e['link'] if l['rel']=='alternate'][0]
            m=re.search(r'(4[23]\.\d{3,})\s*,\s*\|?\s*(-[0-3]\.\d{3,})',body.replace('\n',' '))
            out.append({'t':ti,'url':link,'coord':(m.group(1),m.group(2)) if m else None,'txt':re.sub(r'\s+',' ',body)[:400],'ok':unicodedata_upper(ti).startswith(key)})
        if len(E)<150: break
        start+=150
    return out
def unicodedata_upper(t):
    import unicodedata
    return unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().upper()
if __name__=='__main__' and sys.argv[1:2]==['blog']:
    for x in blog(sys.argv[2]): print(json.dumps(x,ensure_ascii=False))
def pip(pt,poly):
    y,x=pt;ins=False
    for i in range(len(poly)):
        y1,x1=poly[i];y2,x2=poly[i-1]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: ins=not ins
    return ins
def chk(lat,lon,r=0.0015):
    """qué hay en OSM y Catastro en un punto: edificio que lo contiene, puentes y lugares de culto cercanos"""
    import math
    lat,lon=float(lat),float(lon)
    d=get(f'https://api.openstreetmap.org/api/0.6/map.json?bbox={lon-r},{lat-r},{lon+r},{lat+r}')
    E=json.loads(d)['elements'];N={e['id']:(e['lat'],e['lon']) for e in E if e['type']=='node'}
    out={'punto':(lat,lon),'contiene':[],'cerca':[]}
    def cen(pts):
        pts=pts[:-1] if pts[0]==pts[-1] else pts
        A=cx=cy=0
        for i in range(len(pts)):
            y1,x1=pts[i];y2,x2=pts[(i+1)%len(pts)];f=x1*y2-x2*y1;A+=f;cx+=(x1+x2)*f;cy+=(y1+y2)*f
        return (round(cy/(3*A),6),round(cx/(3*A),6)) if abs(A)>1e-14 else (round(sum(p[0] for p in pts)/len(pts),6),round(sum(p[1] for p in pts)/len(pts),6))
    for e in E:
        t=e.get('tags') or {}
        if e['type']=='way':
            pts=[N[n] for n in e['nodes'] if n in N]
            if len(pts)<2: continue
            closed=e['nodes'][0]==e['nodes'][-1]
            if closed and t.get('building') and pip((lat,lon),pts):
                out['contiene'].append({'osm':'way/%d'%e['id'],'c':cen(pts),'tags':{k:v for k,v in t.items() if not k.startswith('addr:') and k not in('source',)}})
            if t.get('bridge') or t.get('historic') or t.get('amenity')=='place_of_worship' or t.get('building') in('church','chapel','ruins','tower','castle'):
                c=cen(pts) if closed else (round(sum(p[0] for p in pts)/len(pts),6),round(sum(p[1] for p in pts)/len(pts),6))
                dd=6371000*math.hypot(math.radians(c[0]-lat),math.radians(c[1]-lon)*math.cos(math.radians(lat)))
                if dd<120: out['cerca'].append({'osm':'way/%d'%e['id'],'c':c,'m':int(dd),'tags':{k:v for k,v in t.items() if k in('name','bridge','highway','waterway','historic','building','amenity','ruins','start_date','layer','bridge:structure')}})
        elif e['type']=='node' and (t.get('historic') or t.get('amenity')=='place_of_worship'):
            dd=6371000*math.hypot(math.radians(e['lat']-lat),math.radians(e['lon']-lon)*math.cos(math.radians(lat)))
            if dd<120: out['cerca'].append({'osm':'node/%d'%e['id'],'c':(e['lat'],e['lon']),'m':int(dd),'tags':t})
    c=cat(lat,lon)
    out['catastro']=c[:2] if c else None
    return out
if __name__=='__main__' and sys.argv[1:2]==['chk']:
    for p in sys.argv[2:]:
        la,lo=p.split(',');print(json.dumps(chk(la,lo),ensure_ascii=False))
def catuso(rc):
    u=f'https://ovc.catastro.meh.es/ovcservweb/OVCSWLocalizacionRC/OVCCallejero.asmx/Consulta_DNPRC?Provincia=&Municipio=&RC={rc[:14]}'
    d=get(u)
    if not d: return None
    us=re.findall(r'<luso>([^<]+)</luso>',d);an=re.findall(r'<ant>(\d+)</ant>',d);sf=re.findall(r'<sfc>(\d+)</sfc>',d)
    return {'usos':sorted(set(us)),'año':an[:1],'sup':sf[:1]}
def chk2(lat,lon):
    d=chk(lat,lon)
    if d['catastro']:
        rc=d['catastro'][0]['rc'];d['cat0']=catrc(rc)|(catuso(rc) or {})
    return d
if __name__=='__main__' and sys.argv[1:2]==['chk2']:
    for p in sys.argv[2:]:
        la,lo=p.split(',');d=chk2(la,lo)
        print(d['punto'],'| CONT',[(x['osm'],x['c'],x['tags'].get('name'),x['tags'].get('building')) for x in d['contiene']],'| CERCA',[(x['osm'],x['m'],x['c'],x['tags'].get('name'),x['tags'].get('building') or x['tags'].get('bridge') or x['tags'].get('historic')) for x in sorted(d['cerca'],key=lambda x:x['m'])][:4],'| CAT',d.get('cat0'),(d['catastro'] or [{}])[0].get('dist_m'))
def catnum(mun,tv,via,num,prov='LA RIOJA'):
    u='https://ovc.catastro.meh.es/ovcservweb/OVCSWLocalizacionRC/OVCCallejero.asmx/ConsultaNumero'
    d=get(u,params={'Provincia':prov,'Municipio':mun,'TipoVia':tv,'NomVia':via,'Numero':num})
    if not d: return None
    out=[]
    for m in re.finditer(r'<pc1>(\w+)</pc1>\s*<pc2>(\w+)</pc2>.*?<pnp>(\d+)</pnp>',d,re.S):
        out.append((m.group(1)+m.group(2),m.group(3)))
    return out
if __name__=='__main__' and sys.argv[1:2]==['catnum']:
    for rc,n in (catnum(*sys.argv[2:6]) or [])[:6]: print(n,json.dumps(catrc(rc)|(catuso(rc) or {}),ensure_ascii=False))
