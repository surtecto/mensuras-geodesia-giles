import sys; from ajuste import *
F=pickle.load(open('/home/user/work/fits.pkl','rb')); A=pickle.load(open('/home/user/work/rf.pkl','rb')); A.update(pickle.load(open('/home/user/work/rv.pkl','rb')))
def base(n):
    X,ps,rs=build(D[n]); return X,ps+extra(n,X,ps)
def poner(n,Vd):
    X,ps=base(n); ks=[k for k in X if k in Vd]; th,ma,mb=procr(np.array([X[k] for k in ks]),np.array([Vd[k] for k in ks])); f=lambda Q:rot(np.asarray(Q,float)-ma,th)+mb
    return [(t,l,Polygon(f(np.array(z.exterior.coords))),s) for t,l,g,s in ps for z in getattr(g,'geoms',[g])],{k:tuple(f(np.array([x]))[0]) for k,x in X.items()}
def lin(n,pa,pb,ta,tb):
    X,_=base(n); a,b=X[pa],X[pb]; ta,tb=np.array(ta),np.array(tb); r=math.atan2(*(tb-ta)[::-1])-math.atan2(*(b-a)[::-1]); return {k:tuple((rot(np.array([x])-(a+b)/2,r)+(ta+tb)/2)[0]) for k,x in X.items()}
VJ={19,48,20,10,12}  # se conserva la primera posicion (medida hasta el eje o el borde lejano del camino)
R={}
for n in sorted(F): R[n]=poner(n,F[n]['verts'] if n in VJ else A[n]['V'])
v=R[41][1]; R[44]=poner(44,lin(44,'C','B',v['B'],v['H']))
v=R[50][1]; R[51]=poner(51,lin(51,'E','G',v['E'],v['G']))
pickle.dump(R,open('/home/user/work/rig.pkl','wb'))
if __name__=='__main__':
    ns=[int(a) for a in sys.argv[1:]] or sorted(R)
    from multiprocessing import Pool
    def go(n): r=ajustar(n,*R[n]); return n,r
    O={}
    with Pool() as p:
        for n,r in p.imap_unordered(go,ns):
            O[n]=r; a=[f"{l[:8] or t[:4]}{(g.area/s-1)*100:+.1f}" for t,l,g,s in r['P'] if s]
            print(n,'coincide %.0f%%'%(100*r['coinc']),'t1.5 %.0f%%'%(100*r['coinc_tol']),'mueve med %.1f max %.1f'%(r['mov_med'],r['mov_max']),' '.join(a)[:230],flush=True)
    pickle.dump({n:dict(O[n],n=n,act=O[n]['coinc'],new=O[n]['mov_max'],alt=None) for n in O},open('/home/user/work/aj.pkl','wb'))
