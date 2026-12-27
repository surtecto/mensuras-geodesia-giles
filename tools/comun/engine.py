import numpy as np,pandas as pd,re,sys,math,json
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from shapely.geometry import Polygon,LineString,MultiLineString,box,Point
from shapely.ops import unary_union
from shapely import affinity
G=pd.read_pickle('/home/user/work/G.pkl'); SI=G.sindex
def dms(s):
    if isinstance(s,(int,float)): return float(s)
    a=[float(t) for t in re.split(r'[^\d.]+',s) if t]; return a[0]+(a[1]/60 if len(a)>1 else 0)+(a[2]/3600 if len(a)>2 else 0)
def solve(P):
    """Forma en metros a partir del croquis (px), lados y angulos del plano."""
    names=list(P['v']); idx={n:i for i,n in enumerate(names)}
    px=np.array([P['v'][n] for n in names],float); px[:,1]*=-1
    S=[(idx[s[0]],idx[s[1]],s[2]) for s in P.get('s',[])]
    A=[(idx[a[0]],idx[a[1]],idx[a[2]],dms(a[3])) for a in P.get('a',[])]
    C=[(idx[c[0]],idx[c[1]],idx[c[2]]) for c in P.get('col',[])]
    k=P.get('k') or np.median([L/np.hypot(*(px[i]-px[j])) for i,j,L in S])
    X0=(px-px.mean(0))*k; size=np.ptp(X0,axis=0).max(); wp=P.get('wp',0.02)
    def f(x):
        X=x.reshape(-1,2); r=[]
        for i,j,L in S: r.append((np.hypot(*(X[i]-X[j]))-L)/max(0.05,L*0.0008))
        for i,j,l,d in A:
            u,v=X[i]-X[j],X[l]-X[j]; t=abs(math.degrees(math.atan2(u[0]*v[1]-u[1]*v[0],u@v)))
            dd=d if d<=180 else 360-d; r.append((t-dd)/0.08)
        for i,j,l in C:
            u=X[l]-X[i]; w=X[j]-X[i]; r.append((u[0]*w[1]-u[1]*w[0])/(np.hypot(*u)+1e-9)/max(.05,size*0.0005))
        r+=list(((X-X0)/(size*wp)).ravel()*0.3)
        return np.array(r)
    R=least_squares(f,X0.ravel(),loss='soft_l1',f_scale=3,max_nfev=400); X=R.x.reshape(-1,2)
    rs=[(P['s'][n][0]+P['s'][n][1],L,round(float(np.hypot(*(X[i]-X[j])))-L,2)) for n,(i,j,L) in enumerate(S)]
    return names,X,rs
def pts_of(g,step):
    ls=[g] if g.geom_type=='LineString' else list(getattr(g,'geoms',[]))
    o=[]
    for l in ls:
        if l.geom_type!='LineString':
            o+=pts_of(l,step); continue
        n=max(2,int(l.length/step)+1); o+=[l.interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,n)]
    return o
def lines_near(geom,buf):
    q=G.iloc[SI.query(geom.buffer(buf))]; return [g.boundary for g in q.geometry]
def fit(outer,target,step=None,tol=None,rot=None,free=None,extra=None,scale=False,tr=None):
    """outer: Polygon local; target: geom actual. Devuelve transf rigida (rot,dx,dy) y calidad."""
    size=math.sqrt(outer.area); step=step or max(.5,size/60); tol=tol or max(1.0,min(6,size*0.012))
    L=lines_near(target,size*0.25+10)
    T=np.array(sum([pts_of(b,step/2) for b in L],[])); tree=cKDTree(T)
    c0=np.array(outer.centroid.coords[0]); S0=np.array(pts_of(outer.boundary,step))-c0
    tc=np.array(target.centroid.coords[0]) if tr is None else np.array(tr)
    best=[]
    rots=np.arange(0,360,6) if rot is None else np.arange(rot-14,rot+15,3.5)
    offs=[(0,0)] if free is None else [(a*free,b*free) for a in(-1,-.5,0,.5,1) for b in(-1,-.5,0,.5,1)]
    def tf(p,Q): 
        c,s=math.cos(p[0]),math.sin(p[0]); return np.c_[c*Q[:,0]-s*Q[:,1]+p[1],s*Q[:,0]+c*Q[:,1]+p[2]]
    sub=S0[::max(1,len(S0)//120)]
    for a in rots:
        for o in offs:
            p=np.array([math.radians(a),tc[0]+o[0],tc[1]+o[1]])
            for sig in (size*.1,size*.04,tol*1.5,tol*1.5):
                for _ in range(6):
                    Y=tf(p,sub); d,i=tree.query(Y); w=1/(1+(d/sig)**2)**2; X=T[i]
                    mx,my=np.average(Y,axis=0,weights=w),np.average(X,axis=0,weights=w); y,x=Y-mx,X-my
                    th=math.atan2((w*(y[:,0]*x[:,1]-y[:,1]*x[:,0])).sum(),(w*(y*x).sum(1)).sum())
                    p[0]+=th; c,s=math.cos(th),math.sin(th); q=np.array([p[1],p[2]])-mx; p[1:]=[c*q[0]-s*q[1]+my[0],s*q[0]+c*q[1]+my[1]]
            Y=tf(p,S0); d,_=tree.query(Y)
            g=Polygon(tf(p,np.array(outer.exterior.coords)-c0)); 
            try: iou=g.intersection(target).area/g.union(target).area
            except Exception: iou=0
            best.append((np.mean(1/(1+(d/tol)**2))+iou*.7,p.copy(),d,iou))
    best.sort(key=lambda t:-t[0]); b=best[0]
    alt=next((t for t in best if abs((t[1][0]-b[1][0]+math.pi)%(2*math.pi)-math.pi)>.2 or np.hypot(*(t[1][1:]-b[1][1:]))>size*.1),None)
    p=b[1]
    # refinado
    def r(x): 
        d,_=tree.query(tf(x*np.array([1e-3,1,1])+p*np.array([1,0,0]),S0)); return d
    R=least_squares(r,np.array([0,p[1],p[2]]),loss='cauchy',f_scale=tol*.4,max_nfev=200); pr=np.array([p[0]+R.x[0]*1e-3,R.x[1],R.x[2]])
    d,_=tree.query(tf(pr,S0))
    return dict(p=pr,c0=c0,tol=tol,frac=float((d<tol).mean()),med=float(np.median(d)),rms=float(np.sqrt((np.minimum(d,3*tol)**2).mean())),iou=b[3],score=b[0],alt=None if alt is None else (round(alt[0],3),round(math.degrees(alt[1][0]),1)),tf=lambda Q:tf(pr,np.asarray(Q,float)-c0),cos=[len(best)])
def sel(circ,roots=None,secc='',mz=None,pas=None,pdas=None):
    m=pd.Series(True,index=G.index)
    if pdas: return G[G.p.isin(pdas)]
    m&=(G.ci==circ)&(G.se==secc)
    if mz: m&=(G.mz==str(mz))
    if roots: m&=G.pa.str.extract(r'^(\d+)')[0].astype(float).isin(roots)
    if pas: m&=G.pa.isin(pas)
    return G[m]
