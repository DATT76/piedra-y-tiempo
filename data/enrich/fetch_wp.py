import json,re,urllib.request,urllib.parse,time,os,unicodedata
UA={'User-Agent':'rioja-patrimonio-research/0.1 (DATT76)'}
P=json.load(open('../pieces.json'))
def api(params):
    u='https://es.wikipedia.org/w/api.php?'+urllib.parse.urlencode(params)
    for t in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60))
        except Exception as e: time.sleep(3)
    return {}
def fulltext(title):
    fn='wp/'+re.sub(r'[^A-Za-z0-9]','_',unicodedata.normalize('NFD',title))[:80]+'.json'
    if os.path.exists(fn): return json.load(open(fn))
    d=api({'action':'query','prop':'extracts','explaintext':1,'exsectionformat':'wiki','titles':title,'format':'json','redirects':1})
    pg=list(d.get('query',{}).get('pages',{}).values())
    r={'title':pg[0].get('title') if pg else title,'text':pg[0].get('extract','') if pg else ''}
    json.dump(r,open(fn,'w'),ensure_ascii=False);return r
def norm(s): return re.sub(r'\s+',' ',re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFD',(s or '').lower()).encode('ascii','ignore').decode())).strip()
# 1 municipality pages
muns=sorted({p['municipio'] for p in P})
mp={}
for m in muns:
    cands=[m,m+' (La Rioja)',m+' (La Rioja, España)']
    got=None
    for c in cands:
        r=fulltext(c)
        if r['text'] and ('La Rioja' in r['text'][:600]): got=r;break
    mp[m]=got['title'] if got else None
json.dump(mp,open('muni_pages.json','w'),ensure_ascii=False,indent=0)
print('municipios con pagina',sum(1 for v in mp.values() if v),len(mp))
# 2 monument articles
mon={}
for p in P:
    if p['wikipedia_es']:
        t=urllib.parse.unquote(p['wikipedia_es'].rsplit('/',1)[1]).replace('_',' ')
        mon[p['id']]=fulltext(t)['title'];continue
    if p['proteccion']!='BIC' and not p['foto']: continue
    q=p['nombre']+' '+p['municipio']
    d=api({'action':'query','list':'search','srsearch':q,'srlimit':3,'format':'json'})
    for h in d.get('query',{}).get('search',[]):
        t=h['title'];nt=norm(t);nm=norm(p['municipio'])
        toks={x for x in norm(p['nombre']).split() if len(x)>3 and x not in ('iglesia','ermita','parroquial','nuestra','senora','castillo','palacio','monasterio','capilla','santuario','torre','puente','casa','convento')}
        if nm in nt and (toks&set(nt.split()) or not toks):
            mon[p['id']]=fulltext(t)['title'];break
json.dump(mon,open('mon_pages.json','w'),ensure_ascii=False,indent=0)
print('articulos monumento',len(mon))
