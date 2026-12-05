import json,re
D=json.load(open('digest.json'))
STRONG=re.compile(r'constru|edific|levant|data[nd]? |datad|fecha|origen|erig|obra|reedific|ampli|reform|fundó|terminad|finaliz|contrat|siglo|del XV|románic|gótic|barroc|renacent|mudéjar|plateresc',re.I)
BAD=re.compile(r'mención|documento|dona[dr]|compr|declarad|señorío|municipal|fundador|censo|incoad|escritur|población|habitantes|deuda|nace|naci|falleci|bautiz|conced',re.I)
def cent_y(y): return (y-1)//100+1
def prop(i):
    d=D[i];out=[]
    for src,lst in (('own',d['own']),('muni',d['muni'])):
        cs=set();st=[];used=[]
        for x in lst:
            if src=='muni' and x['hit']<0.99: continue
            if BAD.search(x['s']) and not re.search(r'constru|edific|levant|erig',x['s'],re.I): continue
            c=[v for v in x['cs'] if 5<=v<=18]
            c+= [cent_y(y) for y in x['ys'] if 400<=y<=1800]
            late=[v for v in x['cs'] if v>=19]
            if c or x['st']:
                cs|=set(c);used.append(x['s'][:120])
                for s in x['st']:
                    if s not in st: st.append(s)
            if src=='own' and len(used)>=3: break
        if cs or st: out.append({'src':src,'siglos':sorted(cs),'estilos':st,'ev':used[:3]})
    return out
if __name__=='__main__':
    import sys
    P={p['id']:p for p in json.load(open('../pieces.json'))}
    ids=[l.strip() for l in open(sys.argv[1]) if l.strip()][int(sys.argv[2]):int(sys.argv[3])]
    for i in ids:
        p=P[i];print('##',i,'|',p['nombre'],'|',p['municipio'],'|',p['tipo'],'| cur',p['siglos'],p['estilos'],'| WP',D[i]['wp_title'])
        for o in prop(i): print('  ',o['src'],o['siglos'],o['estilos'],'||',' / '.join(e[:100] for e in o['ev'][:2]))
