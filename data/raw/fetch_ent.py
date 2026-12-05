import json,urllib.request,urllib.parse,time,os,re
ids=set()
for f in ['A.json','B.json']:
    for x in json.load(open(f))['results']['bindings']: ids.add(x['i']['value'].rsplit('/',1)[1])
osm=json.load(open('osm.json'))
for k,v in osm.items():
    for e in v:
        w=e['tags'].get('wikidata')
        if w and re.fullmatch(r'Q\d+',w): ids.add(w)
print(len(ids))
ents=json.load(open('entities.json')) if os.path.exists('entities.json') else {}
def fetch(batch):
    u='https://www.wikidata.org/w/api.php?'+urllib.parse.urlencode({'action':'wbgetentities','ids':'|'.join(batch),'format':'json','props':'labels|claims|sitelinks','languages':'es|en|fr','sitefilter':'eswiki|enwiki|frwiki'})
    for t in range(2):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'rioja-patrimonio-research/0.1 (DATT76)'}),timeout=60))['entities']
        except Exception as e: print(e);time.sleep(5)
    return {}
def run(idset):
    todo=[i for i in idset if i not in ents]
    for n in range(0,len(todo),50):
        ents.update(fetch(todo[n:n+50]))
run(ids)
# resolve P131 chains and P31 classes (depth)
for depth in range(2):
    extra=set()
    for e in list(ents.values()):
        for p in ('P131','P31','P1435','P149','P2348','P279'):
            for c in e.get('claims',{}).get(p,[]):
                try: extra.add(c['mainsnak']['datavalue']['value']['id'])
                except: pass
    extra-=set(ents); print(depth,len(extra))
    if not extra: break
    run(extra)
json.dump(ents,open('entities.json','w'),ensure_ascii=False)
print(len(ents))
