"""python3 textos.py  Pone al dia README e index.html con los años cargados y sus totales."""
import json,re
from collections import Counter
R='/home/user/surtecto/mensuras-geodesia-giles/'; A=json.load(open(R+'data/anios.json'))['anios']; ys=[a['anio'] for a in A]
y=lambda l:' y '.join([', '.join(map(str,l[:-1])),str(l[-1])]) if len(l)>1 else ''.join(map(str,l))
rg=[]; 
for a in ys: rg=rg[:-1]+[[rg[-1][0],a]] if rg and a==rg[-1][1]+1 else rg+[[a,a]]
tx=y([str(a) if a==b else f'{a} a {b}' for a,b in rg]) if len(ys)>2 else y(ys)
F=[]
for a in A:
    P=json.load(open(R+f"data/{a['carpeta']}/planos.json")); P=P if isinstance(P,list) else P['planos']; c=Counter(p['certeza'] for p in P); s=[p['n'] for p in P if p['certeza']=='sin ubicar']
    F.append(f"| {a['anio']} | {a['planos']} | {c['firme']} | {c['aproximada']} | {len(s)}{' ('+y(s)+')' if s else ''} | {y(a['faltan']) or 'ninguno'} |")
t=open(R+'README.md').read(); t=re.sub(r'\*\*Cargado hasta ahora: [^*]*\*\*',f'**Cargado hasta ahora: {tx}.**',t); t=re.sub(r'(\|---\|---\|---\|---\|---\|---\|\n)(\| \d{4} .*\n)+',lambda m:m[1]+'\n'.join(F)+'\n',t); open(R+'README.md','w').write(t)
h=open(R+'index.html').read(); h=re.sub(r'Están cargados [^<]*\.',f'Están cargados {tx}.',h); open(R+'index.html','w').write(h); print(tx); print('\n'.join(F))
