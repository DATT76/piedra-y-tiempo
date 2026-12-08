import sys,re
R=re.compile(r'sigl|s\. ?[XVI]{2,}|\b1[0-8]\d\d\b|románic|gótic|barroc|renacent|neoclás|ruina',re.I)
def run(mun,w=260):
    f='/workspace/piedra-y-tiempo-cotejo/dossier/%s.txt'%mun.replace(' ','_')
    p=False;hdr=None;seen=set()
    for l in open(f):
        if l.startswith('=== WEB'): p=True;continue
        if l.startswith('=== BLOG'): p=False
        if not p: continue
        if l.startswith('#####'): hdr=l.strip()[6:];continue
        s=l.strip()
        if R.search(s) and s not in seen and len(s)>15:
            seen.add(s)
            if hdr: print(' @',hdr);hdr=None
            print('   ',s[:w])
if __name__=='__main__':
    for m in sys.argv[1:]: print('####',m);run(m)
