import urllib.request,urllib.parse,json,time
res=json.load(open('osm.json'))
A='area(3600348991)->.a;'
parts={
'pw_named_a':'nwr["name"~"^(Iglesia|Ermita|Capilla|Santuario|Basílica|Parroquia|Monasterio|Convento|Colegiata|Catedral|Concatedral|Abadía|Templo)"](area.a);',
'pw_named_b':'nwr["amenity"="place_of_worship"]["name"]["building"!="church"](area.a);',
'pw_named_c':'nwr["historic"]["name"~"Castillo|Torre|Palacio|Puente|Ermita|Iglesia|Monasterio|Convento|Casa"](area.a);',
}
eps=["https://overpass-api.de/api/interpreter","https://overpass.kumi.systems/api/interpreter","https://overpass.private.coffee/api/interpreter"]
for k,p in parts.items():
    if k in res: continue
    q='[out:json][timeout:120];'+A+'('+p+');out center tags;'
    for t in range(6):
        ep=eps[t%3]
        try:
            req=urllib.request.Request(ep,data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'rioja-patrimonio-research/0.1 (DATT76)','Accept':'application/json'})
            d=json.load(urllib.request.urlopen(req,timeout=150));res[k]=d['elements'];print(k,len(d['elements']),ep);json.dump(res,open('osm.json','w'));break
        except Exception as e: print(k,t,ep,str(e)[:60]);time.sleep(10)
