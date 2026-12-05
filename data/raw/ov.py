import urllib.request,urllib.parse,json,time
A='area(3600348991)->.a;'
parts={
'historic':'nwr["historic"~"^(church|monastery|castle|manor|tower|bridge|wayside_cross|city_gate|city_walls|building|palace|fort|chapel|ruins)$"](area.a);',
'church':'nwr["building"~"^(church|chapel|cathedral)$"](area.a);nwr["amenity"="place_of_worship"]["name"](area.a);',
'tower':'nwr["man_made"="tower"]["tower:type"="defensive"](area.a);'}
import os
res=json.load(open('osm.json')) if os.path.exists('osm.json') else {}
for k,p in parts.items():
    if k in res: continue
    q='[out:json][timeout:150];'+A+'('+p+');out center tags;'
    for t in range(6):
        try:
            req=urllib.request.Request("https://overpass-api.de/api/interpreter",data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'rioja-patrimonio-research/0.1 (DATT76)','Accept':'application/json'})
            d=json.load(urllib.request.urlopen(req,timeout=170));res[k]=d['elements'];print(k,len(d['elements']));break
        except Exception as e: print(k,t,e);time.sleep(30)
json.dump(res,open('osm.json','w'))
