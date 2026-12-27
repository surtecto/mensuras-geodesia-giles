import sys,importlib; sys.path.insert(0,'/home/user/work/s')
from engine import *; from chk import build
R=G[(G.A>15000)]
if __import__('os').path.exists('Tr.npy'): T=np.load('Tr.npy');V=np.load('Vr.npy')
else:
    T=np.array(sum([pts_of(b,8) for b in R.boundary],[])); T=np.unique(np.round(T),axis=0)
    vs=[]
    for g in R.geometry.simplify(3):
        for q in getattr(g,'geoms',[g]):
            if q.geom_type=='Polygon': vs+=list(q.exterior.coords)[:-1]
    V=np.unique(np.round(np.array(vs)/2)*2,axis=0); np.save('Tr.npy',T);np.save('Vr.npy',V)
tree=cKDTree(T); vt=cKDTree(V)
def search(outer,rot,drot=15,top=4,rel=.012,edges=None,tolk=.02,reg=None):
    c=np.array(outer.exterior.coords)[:-1]; o=outer.centroid.coords[0]; c=c-o
    S=np.array(pts_of(outer.boundary,outer.length/70))-o; size=math.sqrt(outer.area); tol=max(6,min(25,size*tolk))
    if edges is not None: E_=MultiLineString([LineString(e) for e in edges]); S=np.array(pts_of(E_,E_.length/70))-o
    # pares de vertices largos (incluye no consecutivos)
    n=len(c); prs=[(i,j,np.hypot(*(c[i]-c[j]))) for i in range(n) for j in range(i+1,n)]; prs.sort(key=lambda t:-t[2]); 
    side=[(i,(i+1)%n,np.hypot(*(c[i]-c[(i+1)%n]))) for i in range(n)]; side.sort(key=lambda t:-t[2]); use=side[:5]+prs[:4]
    H=[]
    for i,j,L in use:
        th=np.radians(rot)+math.atan2(*(c[j]-c[i])[::-1])
        rad=L*math.sin(math.radians(drot))+5
        tgt=V+L*np.array([math.cos(th),math.sin(th)])
        for a,l in enumerate(vt.query_ball_point(tgt,rad)):
            if not l: continue
            D=V[l]-V[a]; d=np.hypot(D[:,0],D[:,1]); ok=np.abs(d-L)<L*rel+4
            for D1 in D[ok]:
                r=math.atan2(D1[1],D1[0])-math.atan2(*(c[j]-c[i])[::-1]); cs,sn=math.cos(r),math.sin(r); mid=V[a]+D1/2; m=(c[i]+c[j])/2
                H.append((r,mid[0]-(cs*m[0]-sn*m[1]),mid[1]-(sn*m[0]+cs*m[1])))
    H=np.array(H); 
    if not len(H): return []
    if reg is not None: H=H[(np.abs(H[:,1]-reg[0])<reg[2])&(np.abs(H[:,2]-reg[1])<reg[2])]
    H=H[np.unique(np.round(H/np.array([.01,4,4])),axis=0,return_index=True)[1]]
    sc=np.zeros(len(H))
    for b in range(0,len(H),3000):
        h=H[b:b+3000]; cs,sn=np.cos(h[:,0]),np.sin(h[:,0]); X=np.stack([cs[:,None]*S[:,0]-sn[:,None]*S[:,1]+h[:,1:2],sn[:,None]*S[:,0]+cs[:,None]*S[:,1]+h[:,2:3]],-1)
        d,_=tree.query(X.reshape(-1,2),distance_upper_bound=60); d=np.minimum(d,60).reshape(len(h),-1); sc[b:b+3000]=(1/(1+(d/tol)**2)).mean(1)
    out=[]
    for i in np.argsort(-sc):
        if all(np.hypot(*(H[i,1:]-o2[1:]))>size*.15 for _,o2 in out): out.append((sc[i],H[i]))
        if len(out)>=top: break
    return out
if __name__=='__main__':
    M=importlib.import_module(sys.argv[1]); 
    for a in sys.argv[2:]:
        k,r=a.split(':'); k=int(k); X,polys,_=build(M.P[k]); o=[g for t,l,g,s in polys if t=='perimetro'][0]
        for s,h in search(o,float(r)): 
            p=G.iloc[SI.query(Point(h[1],h[2]),predicate='within')]; print(k,round(s,3),'rot',round(math.degrees(h[0]),1),'c',round(h[1]),round(h[2]),list(p.ci+'/'+p.pa+' '+(p.A/1e4).round(1).astype(str)))
