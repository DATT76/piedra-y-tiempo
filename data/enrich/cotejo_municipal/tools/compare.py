"""Cruce rápido: fichas actuales vs blog Por La Rioja vs OSM vs Wikidata (lee el dossier)."""
import sys,json,re,math,os
def dist(a,b):
    return 6371000*math.hypot(math.radians(a[0]-b[0]),math.radians(a[1]-b[1])*math.cos(math.radians(a[0])))
def run(mun):
    f='/workspace/piedra-y-tiempo-cotejo/dossier/%s.txt'%mun.replace(' ','_')
    sec=None;H=[];W=[];O=[];B=[]
    for l in open(f):
        if l.startswith('=== '): sec=l[4:8];continue
        if not l.startswith('{'): continue
        try: x=json.loads(l)
        except: continue
        {'FICH':H,'WIKI':W,'OSM ':O,'BLOG':B}.get(sec,[]).append(x)
    print('######',mun,'fichas',len(H))
    for h in H: print('  F',h['id'],'|',h['nombre'],h['siglos'],h['estilos'],(h['lat'],h['lon']),'ru' if h['ruinas'] else '')
    def near(c):
        if not H: return (1e9,'-')
        d=sorted((dist(c,(h['lat'],h['lon'])),h['nombre']) for h in H);return d[0]
    for b in B:
        tag='B' if b['ok'] else 'b'
        if b['coord']:
            c=(float(b['coord'][0]),float(b['coord'][1]));d,n=near(c)
            print('  %s %-55s %s,%s  -> %s (%dm)'%(tag,b['t'][:55],c[0],c[1],n,d))
        else: print('  %s %-55s sin coord'%(tag,b['t'][:55]))
    for o in O:
        if o.get('lat') is None: continue
        d,n=near((o['lat'],o['lon']))
        if d>40: print('  O %-14s %-40s %s,%s  near %s (%dm) %s'%(o['osm'],o.get('name','')[:40],o['lat'],o['lon'],n,d,{k:v for k,v in o.items() if k in('historic','building','amenity','ruins','start_date')}))
    import csv
    pts=[(h['lat'],h['lon']) for h in H]+[(float(b['coord'][0]),float(b['coord'][1])) for b in B if b['ok'] and b['coord']]
    if pts:
        c=(sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts))
        for x in csv.DictReader(open(os.path.dirname(__file__)+'/../../../excluidos.csv',encoding='utf-8-sig')):
            try: d=dist(c,(float(x['lat']),float(x['lon'])))
            except: continue
            if d<2500 and not x['motivo'].startswith('casa_consistorial'): print('  X %-12s %-40s %s'%(x['id'],x['nombre'][:40],x['motivo'][:70]))
    for w in W:
        if 'capital de municipio' in w['tipos'] or 'municipio de España' in w['tipos']: continue
        m=re.match(r'Point\(([-\d.]+) ([-\d.]+)\)',w['coord'] or '')
        d,n=near((float(m.group(2)),float(m.group(1)))) if m else (0,'?')
        if d>40 or not m: print('  W %-10s %-45s %s %s near %s (%dm)'%(w['q'],w['label'][:45],w['tipos'][:2],w['prot'],n,d))
if __name__=='__main__':
    for m in sys.argv[1:]: run(m)
