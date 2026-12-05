import json,sys
P={p['id']:p for p in json.load(open('../pieces.json'))}
D=json.load(open('digest.json'))
ids=[l.strip() for l in open(sys.argv[1]) if l.strip()][int(sys.argv[2]):int(sys.argv[3])]
for i in ids:
    p=P[i];d=D[i]
    print('##',i,'|',p['nombre'],'|',p['municipio'],'|',p['tipo'],'| cur:',p['siglos'],p['estilos'],'| WP:',d['wp_title'])
    for x in d['own'][:3]: print('  O',x['cs'] or x['ys'],x['st'],x['s'][:150])
    for x in d['muni'][:2]: print('  M%.1f'%x['hit'],x['cs'] or x['ys'],x['st'],x['s'][:150])
