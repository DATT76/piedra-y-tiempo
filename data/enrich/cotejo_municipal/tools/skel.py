"""Esqueleto de ficha municipal a partir del Excel del usuario (Municipios)."""
import csv,json,sys,os,re
sys.path.insert(0,os.path.dirname(__file__));import ct
R={r['Municipio']:r for r in csv.DictReader(open(os.path.dirname(__file__)+'/../excel/Municipios.csv'))}
def skel(mun,tanda):
    r=R[mun];red={}
    for k in('Facebook','Instagram','X/Twitter','YouTube','Otras'):
        if r.get(k): red[k.lower()]=r[k]
    fu=[]
    if r['Web'].startswith('http'): fu.append({'url':r['Web'],'tipo':'web municipal (Excel)','leida':True})
    for k,v in red.items():
        if k in('facebook','instagram','x/twitter','youtube'):
            for u in re.findall(r'https?://\S+',v): fu.append({'url':u.rstrip(' |'),'tipo':'red social (Excel)','leida':False,'nota':'publicaciones no legibles sin sesión; solo metadatos públicos'})
    return {'municipio':mun,'comarca':r['Comarca'],'tanda':tanda,'fecha':'2026-12-08','estado':'revisado',
      'excel':{'web':r['Web'],'redes':red,'notas':r['Notas / fuente']},
      'fichas_previas':len(ct.have(mun)),'fuentes':fu,'lugares':[],'altas':[],'correcciones':[]}
if __name__=='__main__': print(json.dumps(skel(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else '1'),ensure_ascii=False,indent=1))
