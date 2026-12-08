"""Ayuda para redactar fichas municipales: from w import *"""
import json,os,sys,re,unicodedata
sys.path.insert(0,os.path.dirname(__file__))
from skel import skel
OUT=os.path.dirname(os.path.abspath(__file__))+'/..'
class M:
    def __init__(s,mun,tanda=None): s.d=skel(mun,tanda or os.environ.get('TANDA','1'))
    def src(s,url,tipo,leida=True,nota=None):
        x={'url':url,'tipo':tipo,'leida':leida}
        if nota:x['nota']=nota
        s.d['fuentes'].append(x);return s
    def ok(s,nombre,id,fuentes=(),nota='coincide con la ficha'):
        s.d['lugares'].append({'nombre':nombre,'accion':'existe','id':id,'fuentes':list(fuentes),'nota':nota});return s
    def desc(s,nombre,nota,fuentes=()):
        s.d['lugares'].append({'nombre':nombre,'accion':'descartado','fuentes':list(fuentes),'nota':nota});return s
    def duda(s,nombre,nota,fuentes=()):
        s.d['lugares'].append({'nombre':nombre,'accion':'duda','fuentes':list(fuentes),'nota':nota});return s
    def alta(s,id,nombre,tipo,lat,lon,siglos,estilos,conf,src,nota,coord_src,osm=(),ruinas=False,estado=None,segun=None,wikidata=None,extra_fuentes=()):
        """coord_src: lista de dicts {'fuente','id','url'} para las coordenadas (Catastro/OSM/blog)"""
        F=[]
        for u in src:
            F.append({'fuente':fuente_de(u),'id':None,'url':u,'licencia':'fuente consultada (solo dato factual)'})
        for c in coord_src:
            lic='ODbL' if 'openstreetmap' in c['url'] else 'fuente consultada (solo dato factual, coordenadas)'
            F.append({'fuente':c['fuente'],'id':c.get('id'),'url':c['url'],'licencia':lic})
        for e in extra_fuentes: F.append(e)
        a={'id':id,'nombre':nombre,'tipo':tipo,'lat':lat,'lon':lon,'siglos':siglos,'estilos':estilos,'conf':conf,'src':list(src),'nota':nota,'fuentes':F,'osm':list(osm),'ruinas':ruinas}
        if estado:a['estado']=estado
        if segun:a['segun']=segun
        if wikidata:a['wikidata']=wikidata
        s.d['altas'].append(a)
        s.d['lugares'].append({'nombre':nombre,'accion':'alta','id':id,'fuentes':list(src),'nota':nota[:300]});return s
    def corr(s,id,nombre,motivo,src,set=None,datacion=None):
        c={'id':id,'motivo':motivo,'src':list(src)}
        if set:c['set']=set
        if datacion:c['datacion']=datacion
        s.d['correcciones'].append(c)
        s.d['lugares'].append({'nombre':nombre,'accion':'correccion','id':id,'fuentes':list(src),'nota':motivo});return s
    def save(s,estado='revisado',nota=None):
        s.d['estado']=estado
        if nota:s.d['nota']=nota
        f=OUT+'/'+slug(s.d['municipio'])+'.json'
        json.dump(s.d,open(f,'w'),ensure_ascii=False,indent=1);print('guardado',f,len(s.d['altas']),'altas',len(s.d['correcciones']),'corr',len(s.d['lugares']),'lugares')
def slug(t):
    t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',t).strip('-')
NOMB={'turismocasalarreina.es':'Turismo Casalarreina (Ayuntamiento)','porlarioja.blogspot.com':'blog Por La Rioja','es.wikipedia.org':'Wikipedia (es)','lariojaturismo.com':'La Rioja Turismo','enoturismoriojaalta.com':'Enoturismo Rioja Alta','www.enoturismoriojaalta.com':'Enoturismo Rioja Alta'}
def fuente_de(u):
    import urllib.parse
    h=urllib.parse.urlparse(u).netloc.replace('www.','')
    for k,v in NOMB.items():
        if h==k.replace('www.',''): return v
    return h
def osmc(o): return {'fuente':'OpenStreetMap','id':o,'url':'https://www.openstreetmap.org/'+o}
def catc(rc,dirr): return {'fuente':'Catastro (%s)'%dirr,'id':rc,'url':'https://www1.sedecatastro.gob.es/Cartografia/mapa.aspx?refcat='+rc}
def blogc(url,coord): return {'fuente':'blog Por La Rioja (coordenadas %s)'%coord,'id':None,'url':url}
def SG(es,en,fr): return {'es':es,'en':en,'fr':fr}
