import sys,json,re,csv,unicodedata,glob
sys.path.insert(0,'/workspace/piedra-y-tiempo/data/enrich/cotejo_municipal/tools')
import ct
from concurrent.futures import ThreadPoolExecutor
def N(t): return re.sub(r'[^A-Z]','',unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().upper())
B='/workspace/piedra-y-tiempo/data/enrich/cotejo_municipal/'
EX={r['Municipio']:r['Comarca'] for r in csv.DictReader(open(B+'excel/Municipios.csv'))}
M=set()
for f in glob.glob(B+'*.json'):
    d=json.load(open(f))
    if isinstance(d,dict) and str(d.get('tanda')) in('1','2'): M.add(d['municipio'])
P=json.load(open('/workspace/piedra-y-tiempo/data/pieces.json'));P=P if isinstance(P,list) else P['pieces']
L=[p for p in P if p['municipio'] in M or p['comarca'] in ('Haro','Ezcaray','Nájera','Santo Domingo de la Calzada')]
print('fichas',len(L))
for p in L:
    if p['municipio'] not in EX: print('NOEXCEL',p['id'],p['nombre'],p['municipio'],p['comarca'])
    elif EX[p['municipio']]!=p['comarca']: print('COMARCA',p['id'],'|',p['nombre'],'|',p['municipio'],'|',p['comarca'],'-> Excel',EX[p['municipio']])
def f(p):
    try: return p,ct.cat(p['lat'],p['lon'])
    except Exception as e: return p,None
with ThreadPoolExecutor(6) as ex:
    for p,c in ex.map(f,L):
        if not c: print('NOCAT',p['id'],'|',p['nombre'],'|',p['municipio'],p['lat'],p['lon']);continue
        d=c[0]['dir'];m=re.search(r'([^.]*)\(LA RIOJA\)',d);mm=m.group(1).strip() if m else d
        if not N(d).endswith(N(p['municipio'])+'LARIOJA'):
            print('DIF',p['id'],'|',p['nombre'],'|',p['municipio'],'|',p['comarca'],'| cat:',d,c[0]['dist_m'],p['lat'],p['lon'])
