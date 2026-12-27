"""python3 juntos.py salida.png AAAA 74,75,73 20,68 ...  Varios planos vecinos en el mismo dibujo, con sus vertices."""
import sys,pickle; sys.path.insert(0,'/home/user/work/s')
from engine import *
from shapely.geometry import box
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
W=f'/home/user/work/{sys.argv[2]}/'; O=pickle.load(open(W+'aj.pkl','rb')); gs=[[int(x) for x in a.split(',')] for a in sys.argv[3:]]
fig,ax=plt.subplots(1,len(gs),figsize=(11*len(gs),11),squeeze=False)
for a,ns in zip(ax[0],gs):
    b=unary_union([g.buffer(0) for n in ns for t,l,g,s in O[n]['P'] if t!='contexto']).bounds
    for z in G.iloc[SI.query(box(*b).buffer(100))].itertuples():
        for p in getattr(z.geometry,'geoms',[z.geometry]): a.plot(*p.exterior.xy,'k',lw=.7)
        c=z.geometry.representative_point(); a.text(c.x,c.y,z.pa,fontsize=8,clip_on=True)
    for n,c in zip(ns,'rbgmc'):
        for t,l,g,s in O[n]['P']: a.plot(*g.exterior.xy,c,lw=1.3)
        for k,v in O[n]['V'].items(): a.text(*v,k,color=c,fontsize=9,clip_on=True)
    a.set_xlim(b[0]-60,b[2]+60); a.set_ylim(b[1]-60,b[3]+60); a.set_aspect('equal'); a.set_title(' '.join(map(str,ns)))
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=75)
