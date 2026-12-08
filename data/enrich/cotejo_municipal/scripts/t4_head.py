import sys,os;sys.path.insert(0,os.path.dirname(__file__)+'/../tools');sys.path.insert(0,os.path.dirname(__file__))
from w import *
import ct
from t4_urls import URLS
B='https://porlarioja.blogspot.com/'
def D(s,conf,src,nota,est=()): return {'siglos':s,'estilos':list(est),'conf':conf,'src':src,'nota':nota}
NOLEE='la web no responde desde esta máquina (error TLS); no se ha podido leer'
SIN='el punto del blog cae en una parcela rústica sin edificio en OSM; no se puede verificar la ubicación'
NOV='sin edificio en OSM ni parcela catastral que confirme el punto del blog'
def U(slug,lat=None):
    if not slug.endswith('.html'): slug+='.html'
    v=URLS[slug]
    if len(v)==1 and lat is None: return B+v[0][1]
    c=[p for la,p in v if lat and la.startswith(lat)]
    if len(c)!=1: raise SystemExit('URL ambigua o no encontrada: %s %s %s'%(slug,lat,v))
    return B+c[0]
def rest(m,nota='coincide con la ficha',mun=None):
    used={l.get('id') for l in m.d['lugares']}
    for x in ct.have(mun or m.d['municipio']):
        if x['id'] not in used: m.ok(x['nombre'],x['id'],[],nota)
def q(m,s): m.src(B+'search?q='+s.replace(' ','+'),'blog Por La Rioja');return m
def web(m,url,ok=False,nota=None): m.src(url,'web municipal',leida=ok,nota=nota or (None if ok else NOLEE));return m
UNA=' Una sola fuente.'
NOWEB='la web no responde desde esta máquina (error TLS); leída con el buscador y el lector web'
NOINF=NOWEB+'; no trae datos de patrimonio'
def webr(m,url,nota=NOWEB): m.src(url,'web municipal',leida=True,nota=nota);return m
