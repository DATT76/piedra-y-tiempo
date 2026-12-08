"""Candidatos por municipio: fichas, entradas del blog (filtradas por municipio en el título)
con distancia a la ficha más cercana y, si no hay ficha cerca, comprobación OSM+Catastro (chk2)."""
import sys,json,unicodedata,re
from compare import dist
import ct
from concurrent.futures import ProcessPoolExecutor
def N(t): return unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().upper()
def load(mun):
    f='/workspace/piedra-y-tiempo-cotejo/dossier/%s.txt'%mun.replace(' ','_')
    sec=None;H=[];B=[]
    for l in open(f):
        if l.startswith('=== '): sec=l[4:8];continue
        if l.startswith('{'):
            try:x=json.loads(l)
            except:continue
            if sec=='FICH':H.append(x)
            if sec=='BLOG' and N(mun) in N(x['t']): B.append(x)
    return H,B
def c2(p):
    try:
        d=ct.chk2(*p)
        co=[(x['osm'],x['tags'].get('name'),x['tags'].get('building')) for x in d['contiene']]
        ce=[(x['osm'],x['m'],x['tags'].get('name'),x['tags'].get('building') or x['tags'].get('bridge') or x['tags'].get('historic')) for x in sorted(d['cerca'],key=lambda x:x['m'])][:3]
        c=d.get('cat0') or {}
        return 'CONT %s | CERCA %s | CAT %s %s %s %s (%.5f,%.5f) d=%s'%(co,ce,c.get('rc'),c.get('dir'),c.get('usos'),c.get('año'),c.get('lat') or 0,c.get('lon') or 0,(d['catastro'] or [{}])[0].get('dist_m'))
    except Exception as e: return 'chk err %s'%e
if __name__=='__main__':
    jobs=[];out=[]
    for mun in sys.argv[1:]:
        H,B=load(mun);seen=set();rows=[]
        for b in B:
            if b['url'] in seen: continue
            seen.add(b['url'])
            if b.get('coord'):
                c=(float(b['coord'][0]),float(b['coord'][1]))
                d,n=min(((dist(c,(h['lat'],h['lon'])),h['nombre']) for h in H),default=(1e9,'-'))
            else: c=None;d,n=1e9,'-'
            rows.append([b,c,d,n,None])
        out.append((mun,H,rows))
    with ProcessPoolExecutor(6) as ex:
        fl=[(r,ex.submit(c2,r[1])) for m,H,rows in out for r in rows if r[1] and r[2]>=45]
        for r,f in fl: r[4]=f.result()
    for mun,H,rows in out:
        print('######',mun,'fichas',len(H))
        for h in H: print('  F',h['id'],'|',h['nombre'],h['siglos'],h['estilos'],(h['lat'],h['lon']),'ru' if h.get('ruinas') else '','|',(h.get('nota') or '')[:120])
        for b,c,d,n,k in rows:
            print('  B',b['t'],'|',b['url'][31:],'|',b.get('coord'),'| near',n,int(d) if d<1e8 else '')
            print('     ',b['txt'][:380].replace('\n',' '))
            if k: print('     >>',k)
