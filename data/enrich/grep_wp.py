import sys,json,re,unicodedata,os
sys.path.insert(0,'.')
from extract import load,sents
t=sys.argv[1];pat=sys.argv[2];n=int(sys.argv[3]) if len(sys.argv)>3 else 12
x=load(t)
c=0
for s in sents(x['text']):
    if re.search(pat,s,re.I):
        print('-',s[:300]);c+=1
        if c>=n:break
