"""Segundo ajuste: compara linea contra linea (posicion y direccion) usando perimetro, lotes y franjas."""
import sys,pickle,math,importlib; sys.path.insert(0,'/home/user/work/s')
from engine import *; from chk import build; import d1,d2,d3,d4,d5
D={}
for m in (d1,d2,d3,d4,d5): D.update(m.P)
def segs(g):
    o=[]
    for l in ([g] if g.geom_type in('LineString','LinearRing') else getattr(g,'geoms',[])):
        c=np.array(l.coords)[:,:2]; o+=[(a,b) for a,b in zip(c[:-1],c[1:]) if np.hypot(*(b-a))>.02]
    return o
def muestra(S,step):
    P=[];A=[];W=[]
    for a,b in S:
        L=np.hypot(*(b-a)); n=max(1,int(L/step)); t=(np.arange(n)+.5)/n; P.append(a+(b-a)*t[:,None]); th=math.atan2(*(b-a)[::-1]); A+=[th]*n; W+=[L/n]*n
    return np.vstack(P),np.array(A),np.array(W)
class Blanco:
    def __init__(s,geom,buf,step,kw):
        q=G.iloc[SI.query(geom.buffer(buf),predicate='intersects')]; s.S=sum([segs(g.boundary) for g in q.geometry],[])
        s.P,s.A,_=muestra(s.S,step); s.kw=kw; s.T=cKDTree(np.c_[s.P,kw*np.cos(2*s.A),kw*np.sin(2*s.A)])
    def q(s,P,A,k=1): return s.T.query(np.c_[P,s.kw*np.cos(2*A),s.kw*np.sin(2*A)],k=k)
def aristas(polys):
    vis={};
    for t,l,g,sup in polys:
        for h in getattr(g,'geoms',[g]):
            for a,b in segs(h.exterior):
                k=tuple(sorted((tuple(np.round(a,1)),tuple(np.round(b,1))))); vis[k]=(a,b)
    return list(vis.values())
VIAL={4,6,13,26,40,41,43,44,46,52,54}
def pesos(n,S,polys):
    """En las afectaciones viales el borde interior de la franja es el limite actual; el exterior era el borde del camino viejo y ya no existe."""
    w=np.ones(len(S))
    if n not in VIAL: return w
    pe=unary_union([p for t,l,p,s in polys if t=='perimetro']).boundary; fr=unary_union([p.buffer(.05) for t,l,p,s in polys if t in('afectada','existente')]); bo=fr.boundary
    for i,(a,b) in enumerate(S):
        m=LineString([a,b]).buffer(.3); L=np.hypot(*(b-a)); en=lambda g:g.intersection(m).length>.75*L
        if en(bo): w[i]=.05 if en(pe) else 3
        elif fr.contains(Point((a+b)/2)): w[i]=.05
    return w
def procr(A,B):
    ma,mb=A.mean(0),B.mean(0); a,b=A-ma,B-mb; th=math.atan2((a[:,0]*b[:,1]-a[:,1]*b[:,0]).sum(),(a*b).sum()); return th,ma,mb
def rot(P,th): c,s=math.cos(th),math.sin(th); return P@np.array([[c,s],[-s,c]])
def refit(n,F,R=None,dr=3):
    X,polys,rs=build(D[n]); V=F[n]['verts']; ks=[k for k in X if k in V]; th,ma,mb=procr(np.array([X[k] for k in ks]),np.array([V[k] for k in ks]))
    o=unary_union([p for t,l,p,s in polys if t=='perimetro'] or [p for t,l,p,s in polys]); size=math.sqrt(o.area)
    tol=max(.8,min(5,size*.006)); R=R if R is not None else max(6,min(260,size*.16)); S=aristas(polys)
    pe=pesos(n,S,polys); T_=[muestra([e],max(.7,size/70)) for e in S]; P0=np.vstack([t[0] for t in T_]); A0=np.concatenate([t[1] for t in T_]); W0=np.concatenate([np.array(t[2])*k for t,k in zip(T_,pe)]); W0=W0/W0.sum()
    pos=Polygon(rot(np.array(o.convex_hull.exterior.coords)-ma,th)+mb); B=Blanco(pos,R+size*.1,max(.4,tol/2.5),tol*12)
    def sc(p,tl):
        d,_=B.q(rot(P0-ma,p[0])+p[1:],A0+p[0]); return (W0*np.exp(-(d/tl)**2)).sum()
    act=sc(np.r_[th,mb],tol)
    sub=np.random.default_rng(0).permutation(len(P0))[:140]; ps,as_,ws=P0[sub],A0[sub],W0[sub]/W0[sub].sum(); tl=max(tol*2.2,R/14); C=[]
    of=np.arange(-R,R+1e-9,tl*1.1); ox,oy=np.meshgrid(of,of); O=np.c_[ox.ravel(),oy.ravel()]
    for a in np.radians(np.arange(-dr,dr+.01,1.)):
        Q=rot(ps-ma,th+a)+mb; al=np.tile(as_+th+a,len(O)); PP=(Q[None]+O[:,None]).reshape(-1,2); d,_=B.q(PP,al); s=(np.exp(-(d.reshape(len(O),-1)/tl)**2)*ws).sum(1)
        C+=[(v,a,*o_) for v,o_ in zip(s,O)]
    C.sort(reverse=True); best=[]
    for v,a,x,y in C[:14]+[(0,0,0,0)]:
        p=np.r_[th+a,mb+[x,y]]
        for tt in (tl,tl*.6,tol*1.5,tol,tol*.7):
            for _ in range(6):
                Y=rot(P0-ma,p[0]); Z=Y+p[1:]; d,i=B.q(Z,A0+p[0]); t=B.P[i]; nn=np.c_[-np.sin(B.A[i]),np.cos(B.A[i])]; r=((Z-t)*nn).sum(1); w=W0/(1+(d/tt)**2)**2
                J=np.c_[(np.c_[-Y[:,1],Y[:,0]]*nn).sum(1),nn]; H=J.T@(J*w[:,None])+np.diag([1e-9*size**2,1e-6,1e-6]); dx=np.linalg.solve(H,-(J*(w*r)[:,None]).sum(0)); p=p+dx
        best.append((sc(p,tol),p))
    best.sort(key=lambda t:-t[0]); b=best[0]
    alt=next((round(s,3) for s,p in best if np.hypot(*(p[1:]-b[1][1:]))>tol*3),None)
    f=lambda Q:rot(np.asarray(Q,float)-ma,b[1][0])+b[1][1:]
    return dict(n=n,size=size,tol=tol,act=act,new=b[0],alt=alt,mov=np.hypot(*(b[1][1:]-mb)),gir=math.degrees(b[1][0]-th),f=f,X=X,polys=polys)
if __name__=='__main__':
    F=pickle.load(open('/home/user/work/fits.pkl','rb')); ns=[int(a) for a in sys.argv[2:]] or sorted(F); out={}
    from multiprocessing import Pool
    def go(n):
        r=refit(n,F); r['P']=[(t,l,type(g)(r['f'](np.array(g.exterior.coords))) if g.geom_type=='Polygon' else affinity.affine_transform(g,[1,0,0,1,0,0]),s) for t,l,g,s in r['polys'] if g.geom_type=='Polygon']; r['V']={k:tuple(r['f'](np.array([x]))[0]) for k,x in r['X'].items()}; r.pop('f');return r
    with Pool(4) as p:
        for r in p.imap_unordered(go,ns): out[r['n']]=r; print(r['n'],'tam',round(r['size']),'tol',round(r['tol'],1),'antes %.2f ahora %.2f alt %s mueve %.1f m gira %.2f'%(r['act'],r['new'],r['alt'],r['mov'],r['gir']),flush=True)
    pickle.dump(out,open(sys.argv[1],'wb'))
