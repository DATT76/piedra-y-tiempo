q="$1"; out="$2"
curl -s -m 170 -G https://query.wikidata.org/sparql -H "User-Agent: rioja-patrimonio-research/0.1 (DATT76)" -H 'Accept: application/sparql-results+json' --data-urlencode "query=$q" -o "$out"
