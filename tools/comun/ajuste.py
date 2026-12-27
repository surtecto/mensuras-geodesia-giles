"""Tercer paso: lleva los limites del plano a los de las parcelas 2024. Mueve los vertices lo justo y conserva la forma donde hoy no hay limite."""
from refit import *
from shapely import get_parts,STRtree
def cal7(X,ps):
    K,A,B,J,H,C,D_=[X[k] for k in 'KABJHCD']; u=(B-A)/np.hypot(*(B-A)); dn=(J-K)/np.hypot(*(J-K)); ins=C-B; n=np.array([-u[1],u[0]]); n=n if n@ins>0 else -n
    K1=K+25*u; J1=K1+229*dn; L=B+655.1*(C-B)/np.hypot(*(C-B)); d=np.hypot(*(J1-L)); a=(1453.4**2-481.5**2+d*d)/(2*d); h=math.sqrt(max(0,1453.4**2-a*a)); e=(J1-L)/d; p=np.array([-e[1],e[0]]); M=max((L+a*e+h*p,L+a*e-h*p),key=lambda m:(m-L)@n)
    N=K1-912.4*u; z1,z2=M-L,C-L; s=np.sign(z1[0]*z2[1]-z1[1]*z2[0]); r=LineString([L-(M-L)*.05,M,J1,K1+(K1-J1)*.05]).buffer(50*s,single_sided=True,join_style=2)
    ang=math.radians(15+54/60+40/3600); v=-u*math.cos(ang)-n*math.sin(ang); w=n*math.cos(ang)-u*math.sin(ang)
    r2=Polygon([K1,N,N+50*w,K1+50*n+0*u]); r2=r2.union(Polygon([N-v*200,N+v*200,N+v*200+50*w,N-v*200+50*w]).intersection(Polygon([K1,K1-1500*u,K1-1500*u+50*n,K1+50*n])))
    P=K-501*u+50*n; O=H+389*(D_-H)/np.hypot(*(D_-H)); print('7 OP',round(np.hypot(*(P-O)),1),'plano 1329.4'); r3=LineString([P,O]).buffer(8,cap_style=3)
    I=next(g for t,l,g,s_ in ps if l=='I'); II=next(g for t,l,g,s_ in ps if l=='II'); R=r.union(r2)
    o=[]
    for nom,g in (('Camino de San Andrés de Giles a Carmen de Areco, fracción I',R.intersection(I)),('Camino de San Andrés de Giles a Carmen de Areco, fracción II',R.intersection(II)),('Camino de 16 m a San Andrés de Giles, fracción II',r3.intersection(II).difference(R))):
        g=max(get_parts(g),key=lambda z:z.area); print('  ',nom,round(g.area)); o.append(('afectada',nom,Polygon(g.exterior),None))
    return o
def extra(n,X,ps):
    if n==13:
        e=lambda a,b,d:X[a]+d*(X[b]-X[a])/np.hypot(*(X[b]-X[a])); E1,F1,K1,L1=e('D','H',55.8),e('D','H',97.65),e('J','N',41.85),e('J','N',83.7); i=next(i for i,p in enumerate(ps) if p[0]=='afectada'); ps.pop(i)
        return [('afectada','Afectación norte de la Ruta 7',Polygon([X['D'],E1,L1,X['M'],X['O'],X['P']]),None),('existente','Ruta 7 existente, 30 m',Polygon([E1,F1,K1,L1]),None),('afectada','Afectación sur de la Ruta 7',Polygon([F1,X['G'],X['J'],K1]),None)]
    if n==7: return cal7(X,ps)
    if n==19: return [('lote','Excedente (franja E-J-K-D)',Polygon([X[k] for k in 'EjKD']),2245)]
    if n==20:
        a,b=X['1'],X['8']; m=['1','10','15','16','27','28','8']; u=(b-a)/np.hypot(*(b-a)); q=np.array([-u[1],u[0]]); c=X['2']; q=q if q@(c-a)<0 else -q
        return [('afectada','Camino existente dentro del título',Polygon([X[k] for k in m]+[b+9*q,a+11.5*q]),11319)]
    if n==22:
        D_,C,A=X['D'],X['C'],X['A' if 'A' in X else 'a']; u=(C-D_)/np.hypot(*(C-D_)); q=np.array([-u[1],u[0]]); q=q if q@(A-D_)>0 else -q
        return [('afectada','Camino de servidumbre (591 m²)',Polygon([D_,C,C+3*q,D_+3*q]),591)]
    if n==49:
        pe=next(g for t,l,g,s in ps if t=='perimetro'); r=pe.difference(unary_union([g for t,l,g,s in ps if t=='lote'])).buffer(-1,join_style=2).buffer(1,join_style=2); g=[z for z in get_parts(r) if z.area>400]
        return [('afectada','Calles entre lotes',z,None) for z in g]
    return []
def topologia(P):
    V=[];
    def vid(p):
        for i,q in enumerate(V):
            if abs(q[0]-p[0])<.12 and abs(q[1]-p[1])<.12: return i
        V.append(np.array(p[:2],float)); return len(V)-1
    R=[[vid(c) for c in list(g.exterior.coords)[:-1]] for t,l,g,s in P]; Vv=np.array(V); out=[]
    for r in R:
        o=[]
        for a,b in zip(r,r[1:]+r[:1]):
            if a==b: continue
            o.append(a); d=Vv[b]-Vv[a]; L=np.hypot(*d); q=Vv-Vv[a]; t=q@d/L; h=np.abs(q[:,0]*d[1]-q[:,1]*d[0])/L
            o+=[i for i in np.argsort(t) if .3<t[i]<L-.3 and h[i]<.35 and i not in(a,b)]
        out.append(o)
    return Vv,out
import networkx as nx
class Red:
    """Limites 2024 como red: un lado del plano se reemplaza por el recorrido real entre sus dos extremos si es casi recto."""
    def __init__(s,ref):
        s.L=[np.array(l.coords) for l in getattr(ref,'geoms',[ref])]; s.k=lambda c:(round(c[0],2),round(c[1],2)); s.G=nx.Graph(); s.S=[]
        for l in s.L:
            for a,b in zip(l[:-1],l[1:]):
                if s.k(a)!=s.k(b): s.G.add_edge(s.k(a),s.k(b),weight=float(np.hypot(*(b-a)))); s.S.append((s.k(a),s.k(b)))
        s.T=STRtree([LineString(e) for e in s.S])
    def tramos(s,A,B,lim):
        """Partes de limites 2024 paralelas al lado A-B y a menos de lim: lista de (t0,h0,t1,h1) sobre el lado, sin superponer."""
        d=B-A; L=np.hypot(*d); u=d/L; q=np.array([-u[1],u[0]]); c=[]
        for i in s.T.query(LineString([A,B]).buffer(lim)):
            a,b=np.array(s.S[i][0])-A,np.array(s.S[i][1])-A; t0,t1,h0,h1=a@u,b@u,a@q,b@q
            if t0>t1: t0,t1,h0,h1=t1,t0,h1,h0
            if t1-t0<.3 or abs(h1-h0)>.035*(t1-t0): continue
            f=lambda t:h0+(h1-h0)*(t-t0)/(t1-t0); a0,a1=max(t0,0),min(t1,L)
            if a1-a0<.3 or max(abs(f(a0)),abs(f(a1)))>lim: continue
            c.append([a0,f(a0),a1,f(a1)])
        # une los que siguen la misma recta, y elige los mas largos y cercanos
        c.sort(); g=[]
        for z in c:
            for k in g:
                if -.5<z[0]-k[-1][2]<2 and abs(z[1]-k[-1][3])<.3: k.append(z); break
            else: g.append([z])
        lar=lambda k:k[-1][2]-k[0][0]; h=lambda k:np.mean([abs(z[1])+abs(z[3]) for z in k])/2
        g=[k for k in g if lar(k)>max(.05*L,2.5*h(k),1)]; g.sort(key=lambda k:-lar(k)*(1-.6*h(k)/lim)); r=[]
        for k in g:
            if all(k[-1][2]<=o[0][0]+.05*L or k[0][0]>=o[-1][2]-.05*L for o in r): r.append(k)
        r.sort(key=lambda k:k[0][0]); return r,u,q
    def partes(s,A,B,lim):
        r,u,q=s.tramos(A,B,lim); o=[]; t=0
        for k in r:
            for z in k:
                for x,h in((z[0],z[1]),(z[2],z[3])):
                    if x<t-1e-6: continue
                    p=A+x*u+h*q
                    if (not o or np.hypot(*(p-o[-1]))>.02) and np.hypot(*(p-A))>.05 and np.hypot(*(p-B))>.05: o.append(p); t=x
        return o
    def camino(s,A,B,lim):
        H=s.G; add=[]; ks=[]
        for P in (A,B):
            k=s.k(P); ks.append(k)
            if k in H: continue
            c=[i for i in s.T.query(Point(P).buffer(.05)) if LineString(s.S[i]).distance(Point(P))<.03]
            if not c: 
                for n in add: H.remove_node(n)
                return None
            for i in c:
                for q in s.S[i]: H.add_edge(k,q,weight=math.dist(k,q))
            add.append(k)
        if all(k in add for k in ks) and set(s.T.query(Point(A).buffer(.05)))&set(s.T.query(Point(B).buffer(.05))): H.add_edge(*ks,weight=math.dist(*ks))
        L=math.dist(*ks); r=None
        try:
            r=nx.dijkstra_path(H,*ks,weight='weight'); l=sum(math.dist(a,b) for a,b in zip(r,r[1:])); sg=LineString([A,B])
            r=[np.array(c) for c in r[1:-1]] if l<L*1.02+.5 and all(sg.distance(Point(c))<lim for c in r) else None
        except nx.NetworkXNoPath: pass
        for n in add: H.remove_node(n)
        return r
def ajustar(n,P,verts,fijo=False,Dmax=None,angostas=False):
    o=unary_union([g.buffer(0) for t,l,g,s in P if t=='perimetro']); size=math.sqrt(o.area); tol=max(.8,min(5,size*.006)); Dm=Dmax or max(1.3,min(26,size*.028))
    V,R=topologia(P); E=sorted({tuple(sorted(e)) for r in R for e in zip(r,r[1:]+r[:1])}); S=[(V[a],V[b]) for a,b in E]
    w=pesos(n,S,P); w=np.where(w<.1,0,1.); w=w if w.any() else np.ones(len(w))  # plano que es solo la franja
    if angostas: # calles internas mas angostas que lo que el ajuste puede distinguir: no buscan limite propio, siguen a los lotes
        fa=[g.boundary.buffer(.2) for t,l,g,s in P if t in('afectada','existente') and 2*g.area/g.length<4.5*tol]
        w=np.array([0 if any(f.contains(LineString([a,b])) for f in fa) else k for k,(a,b) in zip(w,S)])
    B=Blanco(o,Dm+30,max(.25,tol/4),Dm*6); step=max(.6,size/90); I=[];J=[];T=[];W=[]
    for k,(a,b) in enumerate(E):
        L=np.hypot(*(V[b]-V[a])); m=max(1,min(60,int(L/step))); t=(np.arange(m)+.5)/m; I+=[a]*m;J+=[b]*m;T+=list(t);W+=[w[k]*min(1,L/size*6)**.5/m**.5]*m
    I,J,T,W=map(np.array,(I,J,T,W)); X=V.copy(); N=len(V)
    if not fijo:
        for it in range(28):
            Y=X[I]*(1-T)[:,None]+X[J]*T[:,None]; e=X[J]-X[I]; A=np.arctan2(e[:,1],e[:,0]); d,i=B.q(Y,A); nn=np.c_[-np.sin(B.A[i]),np.cos(B.A[i])]; r=((Y-B.P[i])*nn).sum(1)
            sg=max(tol*.5,Dm*.55*.86**it); ww=W*np.where(d<Dm*1.05,1/(1+(d/sg)**2),0)
            H=np.zeros((2*N,2*N)); g=np.zeros(2*N); s0=(.35*tol)**-2
            for a,b,t,nv,rr,z in zip(I,J,T,nn,r,ww*s0):
                if z<1e-9: continue
                ix=[2*a,2*a+1,2*b,2*b+1]; c=np.r_[nv*(1-t),nv*t]; H[np.ix_(ix,ix)]+=z*np.outer(c,c); g[ix]-=z*c*rr
            for a,b in E:
                q=V[b]-V[a]; L=np.hypot(*q); tt=q/L; nv=np.array([-tt[1],tt[0]]); dq=(X[b]-V[b])-(X[a]-V[a])
                for vv,s in((tt,.006*L+min(.12*tol,.03*L+.02)),(nv,.008*L+min(.12*tol,.03*L+.02))):
                    ix=[2*a,2*a+1,2*b,2*b+1]; c=np.r_[-vv,vv]/s; H[np.ix_(ix,ix)]+=np.outer(c,c); g[ix]-=c*(dq@vv)/s
            H+=np.eye(2*N)*(Dm*2)**-2; g-=(X-V).ravel()*(Dm*2)**-2; X=X+np.linalg.solve(H,g).reshape(-1,2)
        # encastre exacto en vertices y lineas de 2024
        q=G.iloc[SI.query(o.buffer(Dm+30))]; ref=unary_union([z.boundary for z in q.geometry]); RV=np.array(sorted({tuple(np.round(c[:2],3)) for z in q.geometry for h in getattr(z,'geoms',[z]) for rr in [h.exterior,*h.interiors] for c in rr.coords})); tv=cKDTree(RV); ts=tol*1.3
        pos_={v for k,e in enumerate(E) if w[k]>0 for v in e}; ext={v for k,e in enumerate(E) if w[k]==0 for v in e}; mix=pos_&ext if angostas else set(); ext-=mix; act=pos_-ext; Z=X.copy(); usado={}
        for v in sorted(act-mix,key=lambda v:tv.query(X[v])[0]):
            d,i=tv.query(X[v])
            if d<ts and usado.get(i) is None: Z[v]=RV[i]; usado[i]=v
            else:
                p=Point(X[v]); 
                if ref.distance(p)<ts: c=ref.interpolate(ref.project(p)) if ref.geom_type=='LineString' else min((l.interpolate(l.project(p)) for l in ref.geoms if l.distance(p)<ts),key=p.distance); Z[v]=[c.x,c.y]
        for v in ext:
            ve=[(np.hypot(*(V[v]-V[a+b-v])),a+b-v) for a,b in E if v in(a,b) and (a+b-v) in act]
            if ve and (m:=min(ve))[0]<size*.12: Z[v]=X[v]+Z[m[1]]-X[m[1]]
        X=Z
        ti=max(.35,tol*.45); ins={}
        red=Red(ref); lim=1.5*tol; dom={}
        for k,(a,b) in enumerate(E):
            if w[k]==0 or np.hypot(*(X[a]-X[b]))<1: continue
            r,u,q=red.tramos(X[a],X[b],lim)
            if r: z=max(r,key=lambda k:k[-1][2]-k[0][0]); p0,p1=[X[a]+t*u+h*q for t,h in((z[0][0],z[0][1]),(z[-1][2],z[-1][3]))]; dom[k]=(z[-1][2]-z[0][0],p0,(p1-p0)/np.hypot(*(p1-p0)))
        Z=X.copy()
        for v in act:
            c=sorted((dom[k] for k,e in enumerate(E) if k in dom and v in e),key=lambda z:-z[0])
            if not c or tv.query(X[v])[0]<.01 and sum(abs(np.cross(np.r_[X[v]-p,0],np.r_[d,0])[2])<.3 for _,p,d in c)==len(c): continue
            _,p,d=c[0]; o_=next((z for z in c[1:] if abs(d[0]*z[2][1]-d[1]*z[2][0])>.3),None)
            if o_: q_=p+d*np.linalg.solve(np.c_[d,-o_[2]],o_[1]-p)[0]
            else: q_=p+d*((X[v]-p)@d)
            if np.hypot(*(q_-X[v]))<lim*1.5: Z[v]=q_
        X=Z
        # una calle angosta no se puede cerrar: si sus dos bordes cayeron sobre la misma linea, uno sigue al otro con el ancho del plano
        rec=set()
        for (t,l,g,s_),r in zip(P,R):
            if t not in('afectada','existente'): continue
            for i in range(len(r)):
                for j in range(i+1,len(r)):
                    a,b=r[i],r[j]; d0=np.hypot(*(V[a]-V[b])); 
                    if d0<4.5*tol and abs(np.hypot(*(X[a]-X[b]))/d0-1)>.2:
                        a,b=(a,b) if np.hypot(*(X[a]-V[a]))<np.hypot(*(X[b]-V[b])) else (b,a); X[b]=X[a]+V[b]-V[a]; rec.add(b)
        an={tuple(sorted(e)) for (t,l,g,s_),r in zip(P,R) if t in('afectada','existente') and rec&set(r) for e in zip(r,r[1:]+r[:1])}
        for k,(a,b) in enumerate(E):
            ins[(a,b)]=[]
            if a in rec or b in rec or (a,b) in an: continue
            if w[k]>0 and np.hypot(*(X[a]-X[b]))>.5 and (c:=red.camino(X[a],X[b],1.5*tol)) is not None: ins[(a,b)]=c; continue
            if w[k]>0 and np.hypot(*(X[a]-X[b]))>1: ins[(a,b)]=red.partes(X[a],X[b],lim); continue
            if w[k]==0: continue
            d=X[b]-X[a]; L=np.hypot(*d); 
            if L<.05: continue
            c=RV[tv.query_ball_point((X[a]+X[b])/2,L/2)]; 
            if len(c)==0: continue
            q_=c-X[a]; t=q_@d/L; h=np.abs(q_[:,0]*d[1]-q_[:,1]*d[0])/L; m=(t>ti*2)&(t<L-ti*2)&(h<ti); c=c[m][np.argsort(t[m])]
            u=[]; 
            for z in c:
                if not u or np.hypot(*(z-u[-1]))>ti*3: u.append(z)
            ins[(a,b)]=u
    else: ins={e:[] for e in E}; q=G.iloc[SI.query(o.buffer(Dm+30))]; ref=unary_union([z.boundary for z in q.geometry])
    Q=[]
    for (t,l,g,s),r in zip(P,R):
        c=[]
        for a,b in zip(r,r[1:]+r[:1]): c.append(X[a]); i=ins.get((a,b)); c+=i if i is not None else ins[(b,a)][::-1]
        g2=Polygon(c); g2=g2 if g2.is_valid else g2.buffer(0); g2=max(get_parts(g2),key=lambda z:z.area) if g2.geom_type!='Polygon' else g2; Q.append((t,l,g2,s))
    lin=unary_union([LineString([X[a],*ins[(a,b)],X[b]]) for k,(a,b) in enumerate(E) if w[k]>0 and np.hypot(*(X[a]-X[b]))>.05]); co=lin.intersection(ref.buffer(max(.25,tol*.12))).length/lin.length
    lx=lin.intersection(ref.buffer(1.5*tol)); ang=0; mv=np.hypot(*(X-V).T); vv={k:tuple(X[i]) if (i:=int(np.argmin(np.hypot(*(V-np.array(p)).T))))>=0 and np.hypot(*(V[i]-np.array(p)))<.2 else p for k,p in verts.items()}
    return dict(P=Q,V=vv,coinc=co,coinc_tol=lx.length/lin.length,mov_med=float(np.median(mv)),mov_max=float(mv.max()),tol=tol,size=size)
