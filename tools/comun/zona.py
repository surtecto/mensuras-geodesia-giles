"""python3 zona.py salida.png 'consulta pandas sobre G' ... [@metros de margen]  Muestra las parcelas 2024 de una zona."""
import sys; sys.path.insert(0,'/home/user/work/s'); import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from engine import *
G['r']=pd.to_numeric(G.pa.str.extract(r'^(\d+)')[0]); Q=sys.argv[2:]; c=min(4,len(Q)); r=-(-len(Q)//c); fig,ax=plt.subplots(r,c,figsize=(6.6*c,6.6*r),squeeze=False)
for a in ax.ravel(): a.axis('off')
for a,s in zip(ax.ravel(),Q):
    e,_,m=s.partition('@'); q=G.query(e)
    if not len(q): a.set_title(e+' VACIO'); continue
    x0,y0,x1,y1=q.total_bounds; h=max(x1-x0,y1-y0)/2+float(m or 100); cx,cy=(x0+x1)/2,(y0+y1)/2; W=box(cx-h,cy-h,cx+h,cy+h)
    for z in q.geometry:
        for g in getattr(z,'geoms',[z]): a.fill(*g.exterior.xy,color='#fd6',alpha=.5)
    for z in G.iloc[SI.query(W)].itertuples():
        for g in getattr(z.geometry,'geoms',[z.geometry]): a.plot(*g.exterior.xy,color='#222',lw=.7)
        g=z.geometry.intersection(W)
        if g.area>h*h/300: c0=g.representative_point(); a.text(c0.x,c0.y,(z.mz+'/' if z.mz else '')+z.pa,fontsize=7,color='#444',ha='center')
    a.set_xlim(cx-h,cx+h); a.set_ylim(cy-h,cy+h); a.set_aspect('equal'); a.set_title(f"{e} {2*h:.0f} m",fontsize=10)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=66)
