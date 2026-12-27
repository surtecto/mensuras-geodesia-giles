import sys; sys.path.insert(0,'/home/user/work/s')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from engine import *
def overlay(items,fn,pad=.35,labels=True,S=None):
    S=S or (11 if len(items)==1 else 9 if len(items)==2 else 6.3)
    n=len(items); c=min(3,n); r=(n+c-1)//c; fig,ax=plt.subplots(r,c,figsize=(S*c,S*r),squeeze=False)
    for a in ax.ravel(): a.axis('off')
    for a,(t,polys,vs,target) in zip(ax.ravel(),items):
        u=unary_union([p for _,p in polys]).union(target); x0,y0,x1,y1=u.bounds; d=max(x1-x0,y1-y0)*pad; cx,cy=(x0+x1)/2,(y0+y1)/2; h=max(x1-x0,y1-y0)/2+d
        for q in G.iloc[SI.query(box(cx-h,cy-h,cx+h,cy+h))].itertuples():
            for g in getattr(q.geometry,'geoms',[q.geometry]):
                if g.geom_type=='Polygon': a.plot(*g.exterior.xy,color='#888',lw=.7)
            c0=q.geometry.representative_point()
            if labels and abs(c0.x-cx)<h and abs(c0.y-cy)<h: a.text(c0.x,c0.y,(q.mz+'/' if q.mz else '')+q.pa,fontsize=6,color='#666',ha='center')
        for g in getattr(target,'geoms',[target]):
            if g.geom_type=='Polygon': a.fill(*g.exterior.xy,color='#ffe08a',alpha=.5)
        for ty,p in polys:
            for g in getattr(p,'geoms',[p]): a.plot(*g.exterior.xy,color={'perimetro':'#c00','lote':'#06c','afectada':'#090'}.get(ty,'#a0a'),lw=1.4 if ty=='perimetro' else .9)
        for k,(x,y) in vs.items(): a.text(x,y,k,fontsize=8,color='#c00')
        a.set_xlim(cx-h,cx+h);a.set_ylim(cy-h,cy+h);a.set_aspect('equal');a.set_title(t,fontsize=9)
    plt.tight_layout(); plt.savefig(fn,dpi=75); plt.close()
