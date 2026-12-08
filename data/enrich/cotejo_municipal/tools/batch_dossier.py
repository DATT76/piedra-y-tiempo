import sys,csv,ct
from concurrent.futures import ProcessPoolExecutor as ThreadPoolExecutor
com=sys.argv[1:]
rows=[r for r in csv.DictReader(open('../excel/Municipios.csv')) if r['Comarca'] in com]
def go(r):
    w=r['Web'] if r['Web'].startswith('http') and 'ayuntamiento.es/' not in r['Web'] else None
    try: return ct.dossier(r['Municipio'],w)
    except Exception as e: return 'ERR %s %s'%(r['Municipio'],e)
if __name__=='__main__':
  with ThreadPoolExecutor(4) as ex:
    for f in ex.map(go,rows): print(f,flush=True)
