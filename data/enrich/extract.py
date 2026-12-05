import json,re,unicodedata,os,urllib.parse
P=json.load(open('../pieces.json'))
def norm(s): return re.sub(r'\s+',' ',re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFD',(s or '').lower()).encode('ascii','ignore').decode())).strip()
def load(title):
    fn='wp/'+re.sub(r'[^A-Za-z0-9]','_',unicodedata.normalize('NFD',title))[:80]+'.json'
    return json.load(open(fn)) if os.path.exists(fn) else {'title':title,'text':''}
MP=json.load(open('muni_pages.json'));MON=json.load(open('mon_pages.json'))
ROM={'I':1,'V':5,'X':10,'L':50}
def rom(s):
    t=0;prev=0
    for ch in reversed(s):
        v=ROM[ch];t+=-v if v<prev else v;prev=max(prev,v)
    return t
CENT=re.compile(r'\b(?:siglos?|s\.)\s*((?:[IVXL]+)(?:\s*(?:,|y|e|o|al|a|-|–|—|/)\s*(?:el\s+|los\s+)?(?:siglos?\s+)?[IVXL]+)*)',re.I)
STY={'prerrománic':'prerrománico','visigod':'prerrománico','mozárab':'prerrománico','románic':'románico','gótic':'gótico','renacentist':'renacentista','plateresc':'renacentista','manierist':'renacentista','herreriano':'renacentista','barroc':'barroco','mudéjar':'mudéjar','neoclásic':'neoclásico','neogótic':'neogótico','neorrománic':'neorrománico','cisterciens':'gótico','churriguer':'barroco'}
def sents(text):
    text=re.sub(r'\n+','. ',text)
    return [s.strip() for s in re.split(r'(?<=[\.\?\!])\s+(?=[A-ZÁÉÍÓÚÑ"“¿¡(])',text) if len(s.strip())>20]
def cents_of(s):
    cs=[]
    for m in CENT.finditer(s):
        for r in re.findall(r'[IVXLivxl]+',m.group(1)):
            if r.upper()==r and re.fullmatch(r'[IVXL]+',r):
                try:
                    v=rom(r)
                    if 1<=v<=21: cs.append(v)
                except: pass
        if '–' in m.group(1) or '-' in m.group(1) or re.search(r'\bal\b|\ba\b',m.group(1)):
            pass
    cs=sorted(set(cs))
    if len(cs)==2 and re.search(r'(?:-|–|—|\bal\b|\ba\b)',CENT.search(s).group(1)) and cs[1]-cs[0]>1: cs=list(range(cs[0],cs[1]+1))
    yrs=[int(y) for y in re.findall(r'\b(\d{3,4})\b',s) if 400<=int(y)<=2020]
    return cs,yrs
def styles_of(s):
    t=s.lower();out=[]
    for k,v in STY.items():
        if k in t and v not in out: out.append(v)
    return out
CONS=re.compile(r'constru|edific|levant|fund|data |datan|datad|erig|origen|obra|fábrica|fabrica|reform|ampli|reedific|reconstru|trazas|trazó|inaugur|consagr|primitiv|románic|gótic|barroc|renacent|mudéjar|plateresc|manierist|herrer|neoclás|ruina|restaur|portada|torre|nave|cabecera|retablo|cubierta|bóveda|boveda',re.I)
def digest(text,maxn=8):
    out=[]
    for s in sents(text):
        cs,ys=cents_of(s);st=styles_of(s)
        if (cs or ys or st) and CONS.search(s):
            out.append({'s':s[:260],'cs':cs,'ys':ys,'st':st})
    return out[:maxn]
STOP=set('de del la el los las y en iglesia ermita parroquia parroquial capilla castillo torre palacio casa puente monasterio convento antigua antiguo nuestra senora virgen santuario real a o con por al un una su'.split())
def toks(n): return [t for t in norm(re.sub(r'\(.*?\)','',n)).split() if t not in STOP and len(t)>2]
def muni_sents(p):
    m=MP.get(p['municipio']);
    if not m: return []
    text=load(m)['text']
    tk=toks(p['nombre']);tk=[t for t in tk if t!=norm(p['municipio'])]
    typ={'iglesia':'iglesia|parroquia|templo','ermita':'ermita|ermitorio','castillo':'castillo|fortaleza','torre':'torre','palacio':'palacio|casa','monasterio':'monasterio|convento|abadia','convento':'convento|monasterio','puente':'puente','catedral':'catedral|concatedral','colegiata':'colegiata','capilla':'capilla','santuario':'santuario|basilica','hospital':'hospital|albergue','cruz_rollo':'crucero|rollo|humilladero|cruz|picota','muralla_puerta':'muralla|puerta|cubo|cerca','casa_senorial':'casa|palacio|solar'}.get(p['tipo'],'')
    res=[]
    for s in sents(text):
        ns=norm(s)
        if typ and not re.search(r'\b(%s)\b'%typ,ns): continue
        hit=[t for t in tk if t in ns.split()]
        if tk and not hit: continue
        cs,ys=cents_of(s);st=styles_of(s)
        if cs or ys or st:
            res.append({'s':s[:260],'cs':cs,'ys':ys,'st':st,'hit':len(hit)/max(1,len(tk))})
    res.sort(key=lambda x:-x['hit'])
    return res[:6]
if __name__=='__main__':
    out={}
    for p in P:
        r={'own':[],'muni':[],'wp_title':None,'muni_title':MP.get(p['municipio'])}
        if p['id'] in MON:
            t=MON[p['id']]
            if norm(t)!=norm(MP.get(p['municipio']) or '') and norm(t)!=norm(p['municipio']):
                r['wp_title']=t;r['own']=digest(load(t)['text'])
        r['muni']=muni_sents(p)
        out[p['id']]=r
    json.dump(out,open('digest.json','w'),ensure_ascii=False)
    print(sum(1 for v in out.values() if v['own']),sum(1 for v in out.values() if v['muni']))
