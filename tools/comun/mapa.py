"""python3 mapa.py salida.png archivo.pkl n[:k] ...  Dibuja cada plano sobre las parcelas 2024 (k = numero de alternativa)."""
import sys,pickle; sys.path.insert(0,'/home/user/work/s'); import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from engine import *
N=pickle.load(open(sys.argv[2],'rb')); ns=sys.argv[3:]; m=1.0
if ns[0].startswith('m='): m=float(ns.pop(0)[2:])
c=min(4,len(ns)); r=-(-len(ns)//c); S=6 if c>3 else 7.5; fig,ax=plt.subplots(r,c,figsize=(S*c,S*r),squeeze=False)
for a in ax.ravel(): a.axis('off')
for a,s in zip(ax.ravel(),ns):
    n,_,k=s.partition(':'); z=N[int(n)]; z=z[int(k or 0)] if isinstance(z,list) else z; P=z['P']
    u=unary_union([p.buffer(0) for t,l,p,_ in P]); x0,y0,x1,y1=u.bounds; h=max(x1-x0,y1-y0)*.62*m; cx,cy=(x0+x1)/2,(y0+y1)/2; W=box(cx-h,cy-h,cx+h,cy+h)
    for q in G.iloc[SI.query(W)].itertuples():
        for g in getattr(q.geometry,'geoms',[q.geometry]): a.plot(*g.exterior.xy,color='#222',lw=.7)
        g=q.geometry.intersection(W)
        if g.area>h*h/250: c0=g.representative_point(); a.text(c0.x,c0.y,(q.mz+'/' if q.mz else '')+q.pa,fontsize=7,color='#555',ha='center')
    for t,l,p,_ in P:
        a.plot(*p.exterior.xy,color={'perimetro':'#d00','lote':'#06c'}.get(t,'#090'),lw=1.6 if t=='perimetro' else 1.2)
        if t in('afectada','existente'): a.fill(*p.exterior.xy,color='#0a0',alpha=.25)
        if t=='lote': c0=p.representative_point(); a.text(c0.x,c0.y,l[:10],fontsize=8,color='#06c')
    a.set_xlim(cx-h,cx+h); a.set_ylim(cy-h,cy+h); a.set_aspect('equal'); a.set_title(f"{s}  "+' '.join(f'{q} {z[q]:.2f}' for q in('new','coinc_tol','cper2') if z.get(q) is not None)+f"  {2*h:.0f} m",fontsize=11)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=70)
