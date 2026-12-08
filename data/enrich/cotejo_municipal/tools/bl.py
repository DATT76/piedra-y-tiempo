import sys,json,math
from compare import dist
def run(mun,mind=35):
    f='/workspace/piedra-y-tiempo-cotejo/dossier/%s.txt'%mun.replace(' ','_')
    sec=None;H=[];B=[]
    for l in open(f):
        if l.startswith('=== '): sec=l[4:8];continue
        if l.startswith('{'):
            try:x=json.loads(l)
            except:continue
            if sec=='FICH':H.append(x)
            if sec=='BLOG':B.append(x)
    seen=set()
    for b in B:
        if b['url'] in seen: continue
        seen.add(b['url'])
        if b['coord'] and H:
            c=(float(b['coord'][0]),float(b['coord'][1]));d,n=min((dist(c,(h['lat'],h['lon'])),h['nombre']) for h in H)
        else: d,n=1e9,'-'
        if d<mind: continue
        print('*',b['t'],'|',b['coord'],'| near',n,int(d) if d<1e8 else '','\n   ',b['txt'][:420],'\n   ',b['url'])
if __name__=='__main__':
    for m in sys.argv[1:]: print('######',m);run(m)
