import json,re,unicodedata,math,csv,collections as C,os
from shapely.geometry import shape,Point
from shapely.strtree import STRtree
RAW='raw/'
E=json.load(open(RAW+'entities.json'))
OSM=json.load(open(RAW+'osm.json'))
CS=json.load(open(RAW+'cs_bic.json'))['features']
def norm(s): return re.sub(r'\s+',' ',re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFD',(s or '').lower()).encode('ascii','ignore').decode())).strip()
def lab(q,l='es'):
    L=E.get(q,{}).get('labels',{}); return (L.get(l) or {}).get('value')
def cl(q,p):
    out=[]
    for c in E.get(q,{}).get('claims',{}).get(p,[]):
        try: out.append(c['mainsnak']['datavalue']['value']['id'])
        except: pass
    return out
# ---------- municipalities polygons
mp=json.load(open(RAW+'muni_poly.json'))['features']
mp=[f for f in mp if f.get('geometry')]
geoms=[shape(f['geometry']) for f in mp]; mnames=[f['properties']['NOMBRE_MUNICIPIO'] for f in mp]
print('poligonos',len(mp),len(set(mnames)))
tree=STRtree(geoms)
def muni_of(lat,lon):
    p=Point(lon,lat)
    for i in tree.query(p):
        if geoms[i].contains(p) or geoms[i].distance(p)<1e-9: return mnames[i]
    return None
# ---------- comarcas
mun_wd=json.load(open(RAW+'municipios.json'))
cr=json.load(open(RAW+'comarca_raw.json'))
def n2(s): return norm(re.sub(r'\s*\(.*\)','',s))
allm=sorted(set(mnames))
wd_name={q:v['nombre'] for q,v in mun_wd.items()}
byname={n2(v['nombre']):v for v in mun_wd.values()}
label_map={'Comarca de Anguiano':'Anguiano','Comarca de Ezcaray':'Ezcaray','Comarca de Haro':'Haro','Comarca de Nájera':'Nájera','Comarca de Santo Domingo de la Calzada':'Santo Domingo de la Calzada','Camero Nuevo':'Camero Nuevo','Camero Viejo':'Camero Viejo','Comarca de Logroño':'Logroño','Comarca de Cervera':'Cervera','Comarca de Alfaro':'Alfaro','Comarca de Arnedo':'Arnedo','Comarca de Calahorra':'Calahorra'}
cnt=C.defaultdict(list)
for p,qs in cr.items():
    for q in qs: cnt[q].append(label_map[p])
uniq={q:v[0] for q,v in cnt.items() if len(v)==1}
cent={}
for q,c in uniq.items(): cent[q]=c
com_of={}
for mn in allm:
    v=byname.get(n2(mn))
    com_of[mn]=None
    if v:
        q=[k for k,x in mun_wd.items() if x is v][0]
        if q in uniq: com_of[mn]=(uniq[q],'wikipedia')
# nearest-neighbour for the rest
def nn(mn):
    v=byname.get(n2(mn))
    if not v or not v['lat']: return None
    best=None
    for q,c in uniq.items():
        w=mun_wd[q]
        if not w['lat']: continue
        d=(w['lat']-v['lat'])**2+((w['lon']-v['lon'])*0.74)**2
        if best is None or d<best[0]: best=(d,c)
    return (best[1],'vecino_mas_cercano') if best else None
for mn in allm:
    if com_of[mn] is None: com_of[mn]=nn(mn) or (None,None)
for _mn,_c in {'Lumbreras':'Camero Viejo'}.items():
    if _mn in com_of and not com_of[_mn][0]: com_of[_mn]=(_c,'manual')
print('sin comarca:',[m for m in allm if not com_of[m][0]])
# ---------- classification
EXC_ARQ=re.compile(r'yacimiento|villa romana|ciudad (romana|celtiberica)|celtiber|poblado|necropolis|ninfeo|romano|romana|romanos|dolmen|\bcastro\b|arqueolog|paleontolog|geodesic|vertice|calzada romana|mosaico|cueva|abrigo|yacimientos')
EXC_MOD=re.compile(r'evangelic|testigos de jehova|adventista|mormon|ultimos dias|salon del reino|neoapostolica|ortodoxa|bautista|pentecostal|iglesia de cristo|protestante|mezquita|centro cultural|plaza de toros|estadio|cine|bodega|fabrica|silo|estacion|frontón|fronton|cementerio|tanatorio|colegio|instituto|museo|hotel|polideportivo|pabellon|vertice|deposito|embalse|presa|molino|central')
PATS=[('catedral',r'^(co)?catedral|^santa iglesia catedral'),('colegiata',r'^colegiata|^real colegiata'),('monasterio',r'^(real |antiguo )?(ex ?)?(monasterio|abadia|cartuja|priorato)'),('convento',r'(^|\bex ?)(convento|hospicio)'),('santuario',r'^(santuario|basilica)'),('ermita',r'^(ermita|ermitorio|eremitorio)|\bermita\b'),('capilla',r'^capilla|\bcapilla\b'),('iglesia',r'^(iglesia|parroquia|templo|nuestra senora|santa maria|san |santo |santa )|\b(iglesia|parroquia)\b'),('castillo',r'^(castillo|fortaleza|alcazaba|fuerte|torreon fortificado)|\bcastillo\b'),('torre',r'^(torre|torreon|atalaya|torre del homenaje)|\btorre\b'),('palacio',r'^(palacio|palacete)|\bpalacio\b'),('casa_consistorial',r'^casa consistorial|^ayuntamiento'),('casa_senorial',r'^(casa|casona|solar|caserio)|casa (solariega|blasonada|senorial|palacio|torre)|\bcasa\b'),('puente',r'^puente|\bpuente\b'),('muralla_puerta',r'^(muralla|puerta|arco|portal|cerca|lienzo|cubo|baluarte|revellin)|\b(muralla|puerta de|cubo del)\b'),('hospital',r'^(hospital|hospedería|hospederia|albergue|xenodochium)'),('cruz_rollo',r'^(crucero|humilladero|rollo|picota|cruz|calvario|crucifijo)|\b(rollo|humilladero)\b')]
P31MAP={'Q16970':'iglesia','Q108325':'capilla','Q56750657':'ermita','Q44613':'monasterio','Q23413':'castillo','Q12518':'torre','Q16560':'palacio','Q12280':'puente','Q537127':'puente','Q181348':'puente','Q56242215':'catedral','Q2577114':'catedral','Q163687':'santuario','Q1128397':'convento','Q82117':'muralla_puerta','Q16748868':'muralla_puerta','Q371752':'cruz_rollo','Q3851512':'cruz_rollo','Q48772482':'cruz_rollo','Q2309609':'cruz_rollo','Q1517445':'hospital','Q16917':'hospital','Q64578911':'hospital','Q112793351':'casa_consistorial','Q131862':'EXC','Q839954':'EXC','Q1223230':'EXC','Q2202509':'EXC','Q116798230':'EXC','Q9096832':'EXC','Q1081138':'EXC'}
def classify(name,p31=(),osmtags=None):
    n=norm(name)
    if not n: return None,'sin_nombre'
    if EXC_MOD.search(n) and not re.match(r'^(iglesia|ermita|monasterio|castillo|palacio|torre|capilla)',n): 
        m=EXC_MOD.search(n).group(0)
        return None,'tipo_no_incluido:'+m
    if EXC_ARQ.search(n) and not re.match(r'^(iglesia|ermita|monasterio|castillo|palacio|capilla|santuario)',n): return None,'arqueologico/romano/prehistorico'
    first=None
    for t,pat in PATS:
        if re.search(pat,n): first=t;break
    if osmtags:
        h=osmtags.get('historic');b=osmtags.get('building')
        om={'castle':'castillo','tower':'torre','manor':'casa_senorial','palace':'palacio','bridge':'puente','monastery':'monasterio','church':'iglesia','chapel':'capilla','city_gate':'muralla_puerta','city_walls':'muralla_puerta','fort':'castillo','wayside_cross':'cruz_rollo'}
        ot=om.get(h) or {'church':'iglesia','chapel':'capilla','cathedral':'catedral','monastery':'monasterio'}.get(b)
        # name pattern wins if it is a specific religious/castle word
        if first in ('ermita','capilla','santuario','catedral','colegiata','monasterio','convento','castillo','torre','palacio','puente') and not (first=='torre' and ot=='iglesia'): return first,None
        if ot: return ot,None
        if first: return first,None
        return None,'tipo_desconocido'
    for q in p31:
        t=P31MAP.get(q)
        if t=='EXC': return None,'arqueologico/romano/prehistorico'
    if first in ('ermita','capilla','santuario','catedral','colegiata','monasterio','convento','castillo','torre','palacio','puente','iglesia'): return first,None
    for q in p31:
        t=P31MAP.get(q)
        if t: return t,None
    if first: return first,None
    return 'otro',None
# ---------- dates & styles
STYLE={'Q46261':'románico','Q46805':'románico','Q176483':'gótico','Q46825':'gótico','Q2602891':'gótico','Q10924220':'gótico','Q840829':'barroco','Q54111':'neoclásico','Q236122':'renacentista','Q1614189':'renacentista','Q170292':'renacentista','Q2860353':'mudéjar','Q10412776':'prerrománico','Q2864605':'gótico','Q186363':'neogótico','Q223750':'romano','Q2494008':'paleocristiano'}
STYLE_C={'prerrománico':(5,10),'románico':(11,13),'gótico':(13,16),'mudéjar':(13,16),'renacentista':(15,17),'barroco':(17,18),'neoclásico':(18,19)}
def cent(y): return (y-1)//100+1 if y>0 else None
def wd_dates(q):
    out=[]
    for p in ('P571','P1619'):
        for c in E.get(q,{}).get('claims',{}).get(p,[]):
            try: v=c['mainsnak']['datavalue']['value']
            except: continue
            y=int(v['time'][:v['time'].index('-',1)]) if v['time'][0]=='+' else -int(v['time'][1:v['time'].index('-',1)])
            if y<=0: continue
            pr=v['precision']
            if pr==7: out.append((y//100 if y%100==0 else cent(y),'siglo(impreciso)'))
            elif pr==8: out.append((cent(y),'década'))
            elif pr>=9: out.append((cent(y),'año:%d'%y))
    return out
def osm_dates(tags):
    s=tags.get('start_date') or tags.get('construction_date') or ''
    if not s: return []
    cs=[int(x) for x in re.findall(r'C(\d{1,2})',s)]
    if cs:
        if '..' in s and len(cs)==2: cs=list(range(cs[0],cs[1]+1))
        return [(c,'osm:'+s) for c in cs]
    ys=[int(x) for x in re.findall(r'\b(\d{3,4})\b',s)]
    return [(cent(y),'osm:'+s) for y in ys]
# ---------- build candidate records
recs=[]
def mk(src,**k): d=dict(src=src);d.update(k);return d
def wd_coord(q):
    for c in E.get(q,{}).get('claims',{}).get('P625',[]):
        try: v=c['mainsnak']['datavalue']['value']; return v['latitude'],v['longitude']
        except: pass
wd_ids=set()
for f in ['A.json','B.json']:
    for x in json.load(open(RAW+f))['results']['bindings']: wd_ids.add(x['i']['value'].rsplit('/',1)[1])
osm_by_wd=C.defaultdict(list)
for k,v in OSM.items():
    for e in v:
        w=e['tags'].get('wikidata')
        if w and re.fullmatch(r'Q\d+',w) and w in E: wd_ids.add(w); osm_by_wd[w].append(e)
excluded=[]
def exclude(id_,name,reason,src,lat=None,lon=None): excluded.append(dict(id=id_,nombre=name,motivo=reason,fuente=src,lat=lat,lon=lon))
PROT_BIC={'Q23712','Q26932982','Q29438396'}
for q in sorted(wd_ids):
    e=E[q]; c=wd_coord(q); name=lab(q) or lab(q,'en')
    if not c:
        if osm_by_wd.get(q):
            oe=osm_by_wd[q][0]; c=(oe.get('lat') or oe['center']['lat'],oe.get('lon') or oe['center']['lon'])
        else: exclude(q,name,'sin_coordenadas','wikidata'); continue
    p31=cl(q,'P31')
    otags=osm_by_wd[q][0]['tags'] if osm_by_wd.get(q) else None
    tipo,why=classify(name,p31,None)
    if tipo is None and otags: pass
    if tipo is None: exclude(q,name,why,'wikidata',*c); continue
    if tipo=='casa_consistorial' : 
        tipo_cc=True
    else: tipo_cc=False
    prots=cl(q,'P1435'); prot='BIC' if set(prots)&PROT_BIC else ('ninguna')
    extra=[]
    if 'Q9259' in prots or 'Q43113623' in prots: extra.append('Patrimonio Mundial UNESCO')
    styles=[];
    for s in cl(q,'P149'):
        if s in STYLE: styles.append(STYLE[s])
    styles=list(dict.fromkeys(styles))
    dates=wd_dates(q)
    wp=E[q].get('sitelinks',{}).get('eswiki',{}).get('title')
    img=None
    for cc in E[q].get('claims',{}).get('P18',[]):
        try: img=cc['mainsnak']['datavalue']['value'];break
        except: pass
    bicid=[ (c2['mainsnak']['datavalue']['value']) for c2 in E[q].get('claims',{}).get('P808',[]) if 'datavalue' in c2['mainsnak']]
    recs.append(mk('wd',wikidata=q,nombre=name,en=lab(q,'en'),fr=lab(q,'fr'),tipo=tipo,styles=styles,dates=dates,lat=c[0],lon=c[1],prot=prot,wp=wp,img=img,extra=extra,cc=tipo_cc,bic_codigo=bicid,osm=[(x['type'],x['id']) for x in osm_by_wd.get(q,[])],tags=None))
# OSM-only (not wikidata-linked)
def ocoord(e): return (e.get('lat') or e['center']['lat'], e.get('lon') or e['center']['lon'])
seen_osm=set()
for k,v in OSM.items():
    for e in v:
        key=(e['type'],e['id'])
        if key in seen_osm: continue
        seen_osm.add(key)
        t=e['tags']; w=t.get('wikidata')
        if w and w in E: continue
        name=t.get('name') or ''
        c=ocoord(e)
        if not name: continue
        tipo,why=classify(name,(),t)
        if tipo is None: exclude('osm-%s-%s'%(e['type'][0],e['id']),name,why,'osm',*c); continue
        if t.get('historic')=='ruins' and tipo=='otro': exclude('osm-%s-%s'%(e['type'][0],e['id']),name,'ruina_sin_tipo','osm',*c); continue
        if tipo=='otro': exclude('osm-%s-%s'%(e['type'][0],e['id']),name,'tipo_desconocido','osm',*c); continue
        prot='BIC' if (t.get('heritage') or t.get('ref:ES:bic') or t.get('ref:ES:BIC')) else 'ninguna'
        recs.append(mk('osm',wikidata=None,nombre=name,en=t.get('name:en'),fr=t.get('name:fr'),tipo=tipo,styles=[],dates=osm_dates(t),lat=c[0],lon=c[1],prot=prot,wp=None,img=None,extra=(['ruinas'] if t.get('historic')=='ruins' or t.get('ruins')=='yes' else []),cc=False,bic_codigo=[t[x] for x in ('ref:ES:bic','ref:ES:BIC') if x in t],osm=[(e['type'],e['id'])],tags=t))
# IDERioja Camino BIC
for f in CS:
    p=f['properties'];lon,lat=f['geometry']['coordinates'][:2]
    name=p['T052_NOMBRE']
    tipo,why=classify(name,(),None)
    if tipo is None: exclude('ide-%s'%p['T052_ID'],name,why,'iderioja',lat,lon);continue
    recs.append(mk('ide',wikidata=None,nombre=name,en=None,fr=None,tipo=tipo,styles=[],dates=[],lat=lat,lon=lon,prot='BIC',wp=None,img=None,extra=['BIC Camino de Santiago'],cc=False,bic_codigo=[],osm=[],tags=None,ide=p['T052_ID']))
# ---------- dedupe
def dist(a,b):
    return math.hypot((a['lat']-b['lat'])*111320,(a['lon']-b['lon'])*111320*math.cos(math.radians(a['lat'])))
STOP={'de','del','la','el','los','las','y','en','iglesia','ermita','parroquia','parroquial','capilla','castillo','torre','palacio','casa','puente','monasterio','convento','antigua','antiguo','nuestra','senora','virgen','santuario','real'}
def toks(n): return {t for t in norm(n).split() if t not in STOP}
GRP={'iglesia':'rel','ermita':'rel','capilla':'rel','santuario':'rel','catedral':'rel','colegiata':'rel','monasterio':'rel','convento':'rel','castillo':'def','torre':'def','muralla_puerta':'def','palacio':'civ','casa_senorial':'civ','casa_consistorial':'civ','hospital':'civ','puente':'pte','cruz_rollo':'cruz','otro':'otro'}
def same(a,b):
    d=dist(a,b)
    ga,gb=GRP.get(a['tipo']),GRP.get(b['tipo'])
    if a['cc']!=b['cc']: return False
    if ga!=gb and 'otro' not in (ga,gb): return False
    if d>400: return False
    na,nb=norm(a['nombre']),norm(b['nombre'])
    if na==nb: return d<400
    ta,tb=toks(a['nombre']),toks(b['nombre'])
    if not ta or not tb: return False
    j=len(ta&tb)/len(ta|tb)
    return (j>=0.6 and d<300) or (ta<=tb or tb<=ta) and d<120
order={'wd':0,'ide':1,'osm':2}
recs.sort(key=lambda r:(order[r['src']],r['nombre']))
# grid index
grid=C.defaultdict(list)
def gk(r): return (int(r['lat']*200),int(r['lon']*200))
kept=[];merged=0
for r in recs:
    gx,gy=gk(r);found=None
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            for k in grid[(gx+dx,gy+dy)]:
                if k['tipo'] in ('cruz_rollo',) and r['tipo']!=k['tipo']: continue
                if same(r,k): found=k;break
            if found:break
        if found:break
    if found:
        merged+=1
        k=found
        k.setdefault('fuentes_extra',[]).append(r['src'])
        k['osm']=list(dict.fromkeys(k['osm']+r['osm']))
        if r['prot']=='BIC': k['prot']='BIC'
        k['extra']=list(dict.fromkeys(k['extra']+r['extra']))
        k['dates']=k['dates']+r['dates']
        k['styles']=list(dict.fromkeys(k['styles']+r['styles']))
        if r['src']=='ide': k['ide']=r.get('ide')
        if r['tags'] and not k.get('tags'): k['tags']=r['tags']
        k['bic_codigo']=list(dict.fromkeys(k['bic_codigo']+r['bic_codigo']))
        continue
    r['fuentes_extra']=[]
    kept.append(r);grid[gk(r)].append(r)
print('candidatos',len(recs),'tras dedupe',len(kept),'fusionados',merged)
# ---------- final decisions
pieces=[];
for r in kept:
    mun=muni_of(r['lat'],r['lon'])
    id_=r['wikidata'] or ('osm-%s-%s'%(r['osm'][0][0][0],r['osm'][0][1]) if r['osm'] else 'ide-%s'%r.get('ide'))
    if not mun: exclude(id_,r['nombre'],'fuera_de_La_Rioja','merge',r['lat'],r['lon']); continue
    dates=r['dates'];styles=r['styles']
    cents=sorted({c for c,_ in dates if c})
    motivos=[];por_rev=False;fecha_fuente=None
    # exclusions by date/style
    if 'romano' in styles and len(styles)==1: exclude(id_,r['nombre'],'estilo_romano','merge',r['lat'],r['lon']); continue
    if cents:
        fecha_fuente=';'.join(sorted({d for _,d in dates}))
        if max(cents)<5: exclude(id_,r['nombre'],'fecha_anterior_s_V','merge',r['lat'],r['lon']); continue
        if min(cents)>18: exclude(id_,r['nombre'],'fecha_posterior_s_XVIII','merge',r['lat'],r['lon']); continue
        cents=[c for c in cents if 5<=c<=18] or cents
        if any('impreciso' in d for _,d in dates): por_rev=True;motivos.append('siglo impreciso en Wikidata (convención ambigua)')
    else:
        if styles:
            st=[s for s in styles if s in STYLE_C]
            if st and all(s=='neoclásico' for s in st): por_rev=True;motivos.append('solo estilo neoclásico (s. XVIII-XIX)')
            if st:
                lo=min(STYLE_C[s][0] for s in st);hi=max(min(STYLE_C[s][1],18) for s in st)
                cents=list(range(lo,hi+1));fecha_fuente='inferido por estilo'
                por_rev=True;motivos.append('siglo inferido por estilo, sin fecha documental')
            elif all(s in ('neogótico',) for s in styles): exclude(id_,r['nombre'],'estilo_posterior_neo','merge',r['lat'],r['lon']); continue
            else: por_rev=True;motivos.append('fecha desconocida')
        else:
            por_rev=True;motivos.append('fecha desconocida')
    # unprotected generic buildings w/o date: drop noise
    if r['cc'] and not cents and r['prot']!='BIC': exclude(id_,r['nombre'],'casa_consistorial_sin_fecha','merge',r['lat'],r['lon']);continue
    if r['cc'] and cents and min(cents)>18: exclude(id_,r['nombre'],'casa_consistorial_moderna','merge',r['lat'],r['lon']);continue
    if r['tipo']=='casa_senorial' and r['prot']=='ninguna' and not cents: exclude(id_,r['nombre'],'casa_sin_proteccion_ni_fecha','merge',r['lat'],r['lon']);continue
    tipo='casa_consistorial' if r['cc'] else r['tipo']
    if tipo=='otro': exclude(id_,r['nombre'],'tipo_no_clasificado','merge',r['lat'],r['lon']); continue
    if r['tipo'] in ('castillo','torre') and not cents and 'fecha desconocida' in motivos: motivos[motivos.index('fecha desconocida')]='fecha desconocida (castillo/torre: probable medieval)'
    comarca,cm=com_of.get(mun,(None,None))
    fuentes=[]
    if r['wikidata']: fuentes.append({'fuente':'Wikidata','id':r['wikidata'],'url':'https://www.wikidata.org/wiki/'+r['wikidata'],'licencia':'CC0'})
    for t,i in r['osm']: fuentes.append({'fuente':'OpenStreetMap','id':'%s/%s'%(t,i),'url':'https://www.openstreetmap.org/%s/%s'%(t,i),'licencia':'ODbL'})
    if r.get('ide'): fuentes.append({'fuente':'IDERioja (Gobierno de La Rioja) BIC Camino de Santiago','id':str(r['ide']),'url':'https://github.com/iderioja/base_datos_geografica','licencia':'CC BY 4.0'})
    if r['wp']: fuentes.append({'fuente':'Wikipedia (es)','id':r['wp'],'url':'https://es.wikipedia.org/wiki/'+r['wp'].replace(' ','_'),'licencia':'CC BY-SA (solo enlace)'})
    pieces.append({'id':id_,'nombre':r['nombre'],'nombre_en':r['en'],'nombre_fr':r['fr'],'tipo':tipo,'estilos':styles,'siglos':cents,'fecha_fuente':fecha_fuente,'municipio':mun,'comarca':comarca,'comarca_metodo':cm,'lat':round(r['lat'],6),'lon':round(r['lon'],6),'proteccion':r['prot'],'proteccion_extra':r['extra'],'codigo_bic':r['bic_codigo'],'wikidata':r['wikidata'],'wikipedia_es':('https://es.wikipedia.org/wiki/'+r['wp'].replace(' ','_')) if r['wp'] else None,'osm':['%s/%s'%x for x in r['osm']],'fuentes':fuentes,'foto':{'commons_archivo':r['img']} if r['img'] else None,'por_revisar':por_rev,'motivo':'; '.join(motivos) if motivos else None,'ruinas':'ruinas' in r['extra']})
json.dump(pieces,open('pieces_pre.json','w'),ensure_ascii=False,indent=1)
json.dump(excluded,open('raw/excluded.json','w'),ensure_ascii=False,indent=1)
print('piezas',len(pieces),'excluidas',len(excluded))
print(C.Counter(p['tipo'] for p in pieces).most_common())
print(C.Counter(e['motivo'].split(':')[0] for e in excluded).most_common())
