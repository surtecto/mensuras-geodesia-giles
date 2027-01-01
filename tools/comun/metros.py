"""metros.exacto(P,p,n,X,po,**kw): plano dado en metros (y hacia arriba). X={vértice:(x,y)}, po=[(clase,nombre,'v1 v2 …',sup)].
Agrega solo los vértices intermedios que caen sobre cada lado. och(X,c,a,b,d) corta d metros desde la esquina c hacia a y b."""
import numpy as np
def L(a,b,t): a,b=np.array(a,float),np.array(b,float); return a+(b-a)*t/np.hypot(*(b-a))
def corta(p,d,q,e):
    "intersección de p+t·d con q+s·e"
    p,d,q,e=[np.array(z,float) for z in (p,d,q,e)]; t=np.linalg.solve(np.array([d,-e]).T,q-p)[0]; return p+t*d
def och(X,c,a,b,d=3): X[c+'a']=L(X[c],X[a],d); X[c+'b']=L(X[c],X[b],d)
def exacto(P,p,n,X,po,**kw):
    X={k:np.array(v,float) for k,v in X.items()}; Q=[]
    for cl,nm,vs,s in po:
        v=vs.split(); w=[]
        for a,b in zip(v,v[1:]+v[:1]):
            w.append(a); A,B=X[a],X[b]; l=np.hypot(*(B-A)); u=(B-A)/l
            m=[]
            for k,z in X.items():
                if k in v: continue
                t=(z-A)@u; h=abs((z-A)@np.array([-u[1],u[0]]))
                if h<.03 and .05<t<l-.05: m.append((t,k))
            m.sort(); 
            for t,k in m:
                if all(np.hypot(*(X[k]-X[j]))>.05 for j in w): w.append(k)
        x,y=np.array([X[k] for k in w]).T; ar=abs((x*np.roll(y,-1)-y*np.roll(x,-1)).sum())/2
        if s and abs(ar/s-1)>.004: print(n,nm,'sup',round(ar,2),s)
        Q.append((cl,nm,w,s))
    us=[k for k in X if any(k in q[2] for q in Q)]; X={k:X[k] for k in us}; a,b=Q[0][2][:2]
    p(n,','.join(f'{k} {v[0]:.3f} {-v[1]:.3f}' for k,v in X.items()),f'{a}-{b} {np.hypot(*(X[b]-X[a])):.3f}','',f'{Q[0][0]}|{Q[0][1]}|{" ".join(Q[0][2])}|{Q[0][3]}',wh=None,**kw)
    P[n]['polys']=Q; P[n]['exact']={k:(float(v[0]),float(v[1])) for k,v in X.items()}
