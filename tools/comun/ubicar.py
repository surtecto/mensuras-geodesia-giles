"""Paso 1 para cualquier año: python3 ubicar.py 1946 [n ...]
Lee las transcripciones de tAAAA/, busca las parcelas 2024 por nomenclatura y partida y calza cada plano ahi."""
import sys,importlib,pickle,glob,os,re
sys.path.insert(0,'/home/user/work/s'); import refit as RF; from refit import *
def cargar(y):
    D={}
    for f in sorted(glob.glob(f'/home/user/work/s/t{y}/*.py')): D.update(getattr(importlib.import_module(f't{y}.'+os.path.basename(f)[:-3]),'P',{}))
    RF.D.clear(); RF.D.update(D); RF.VIAL.clear(); RF.VIAL.update(k for k,q in D.items() if any(p[0]=='afectada' for p in q['polys'])); return D
root=G.pa.str.extract(r'^(\d+)')[0].astype(float)
def nomen(s):
    c=re.search(r'Circ\. ([IVX]+)',s); se=re.search(r'Secc\. (\w)',s); mz=re.findall(r'Mz\. (\w+)',s); qt=re.search(r'Qta\. (\w+)',s)
    r=sum((re.findall(r'(\d+)\s*[a-zñ]{0,2}\b',x) for x in re.findall(r'Parc\. ([^P]*?)(?= y Mz|$)',s)),[])
    return c and c[1],se and se[1] or '',mz,qt and qt[1],[int(x) for x in r]
def candidatas(q):
    f=q['ficha']; c,se,mz,qt,rs=nomen(f.get('nm','')); o=[]
    if mz: 
        for m in mz: o.append(('nomenclatura',G[(G.ci==c)&(G.se==se)&(G.mz==m)]))
    elif qt: o.append(('nomenclatura',G[(G.ci==c)&(G.se==se)&(G.qt==qt)]))
    elif rs:
        g=G[(G.ci==c)&root.isin(rs)&(G.se==se)]
        if len(g): o.append(('nomenclatura',g))
        g=G[(G.ci!=c)&root.isin(rs)&(G.se=='')]
        if len(g) and not o: o.append(('parcela, otra circ.',g))
    if f.get('pd'):
        g=G[G.p.isin(f['pd'])|G.p.isin([str(x) for x in f['pd']])]
        if len(g): o.append(('partida',g))
    return [(m,g) for m,g in o if len(g)]
def grupos(g,d=60):
    u=unary_union(list(g.geometry.buffer(d))); return [g[g.intersects(z)] for z in getattr(u,'geoms',[u])]
MAN={}
def correr(n,man,O):
    """Ubicacion con dato puesto a mano. en: consulta sobre las parcelas 2024; con: parte del plano que va ahi;
    lado: (a,b,otro plano,c,d) hace coincidir el lado a-b con c-d de otro plano; mueve/dr: cuanto puede buscar."""
    q=RF.D[n]; X,ps,rs=build(q); ks=list(X); P=np.array([X[k] for k in ks]); o=unary_union([g for t,l,g,s in ps if t=='perimetro']); a=math.radians(q['rot'] or 0); dr=man.get('dr',6)
    if 'lado' in man:
        i,j,m,c,d=man['lado']; V=O[m][0]['V'] if m else {}; c,d=[np.array(V[z] if isinstance(z,str) else z) for z in (c,d)]; a=math.atan2(*(d-c)[::-1])-math.atan2(*(X[j]-X[i])[::-1]); V=(rot(P-(X[i]+X[j])/2,a)+(c+d)/2)
    else:
        t=unary_union(list(G.query(man['en']).geometry)); c=np.array(t.centroid.coords[0])+np.array(man.get('corre',(0,0)))
        g=next(g for t_,l,g,s in ps if l.startswith(man['con'])) if 'con' in man else o; V=rot(P-np.array(g.centroid.coords[0]),a)+c
    V=dict(zip(ks,V))
    if man.get('mueve',1)==0: th,ma,mb=procr(P,np.array([V[k] for k in ks])); f=lambda Q:rot(np.asarray(Q,float)-ma,th)+mb; r=dict(n=n,size=math.sqrt(o.area),tol=1,act=1,new=1,alt=None,mov=0,gir=0)
    else: r=refit(n,{n:dict(verts=V)},R=man.get('mueve',60),dr=dr); f=r.pop('f')
    r['V']={k:tuple(z) for k,z in zip(ks,f(P))}; r['P']=[(t_,l,Polygon(f(np.array(z.exterior.coords))),s) for t_,l,g_,s in ps for z in getattr(g_,'geoms',[g_])]; r.update(metodo=man['por'],sobre=0,cub=0,polys=None,X=None,man=True); return r
def _uno(n): return n,correr(n,MAN[n],{})
def go(n):
    q=RF.D[n]; X,ps,rs=build(q); ks=list(X); P=np.array([X[k] for k in ks]); o=unary_union([g for t,l,g,s in ps if t=='perimetro']); size=math.sqrt(o.convex_hull.area); a=math.radians(q['rot'] if q['rot'] is not None else 0); dr=14 if q['rot'] is not None else 180
    C=np.array(o.centroid.coords[0]); res=[]
    for m,g in candidatas(q):
        for h in grupos(g):
            t=unary_union(list(h.geometry)); c=np.array(t.envelope.centroid.coords[0]); b=t.bounds; R=max(b[2]-b[0],b[3]-b[1])*.5+size*.25; R=min(R,size*.9+80) if not q['ficha'].get('solo') else R
            V=dict(zip(ks,rot(P-C,a)+c)); r=refit(n,{n:dict(verts=V)},R=R,dr=dr); f=r.pop('f'); r['V']={k:tuple(z) for k,z in zip(ks,f(P))}; r['P']=[(t_,l,Polygon(f(np.array(z.exterior.coords))),s) for t_,l,g_,s in ps for z in getattr(g_,'geoms',[g_])]
            u=unary_union([p.buffer(0) for t_,l,p,s in r['P'] if t_=='perimetro']); r.update(metodo=m,sobre=u.intersection(t).area/u.area,cub=u.intersection(t).area/t.area,polys=None,X=None); res.append(r)
    res.sort(key=lambda r:-(r['new']+.25*(r['sobre']>.3))); return n,res
if __name__=='__main__':
    y=sys.argv[1]; D=cargar(y); G['r']=pd.to_numeric(G.pa.str.extract(r'^(\d+)')[0]); os.makedirs(f'/home/user/work/{y}',exist_ok=True); fn=f'/home/user/work/{y}/ubi.pkl'; ns=[int(a) for a in sys.argv[2:]] or sorted(D); O=pickle.load(open(fn,'rb')) if os.path.exists(fn) else {}
    if os.path.exists(f'/home/user/work/s/t{y}/a_mano.json'): import json; MAN.update({int(k):v for k,v in json.load(open(f'/home/user/work/s/t{y}/a_mano.json')).items()})
    from multiprocessing import Pool
    nm=[n for n in ns if n not in MAN]
    with Pool() as p:
        for n,r in p.imap_unordered(go,nm):
            O[n]=r
            if not r: print(n,'SIN CANDIDATA',D[n]['ficha'].get('nm'),D[n]['ficha'].get('pd'),flush=True); continue
            print(n,' || '.join('%s cal %.2f alt %s sobre %.2f cub %.2f gir %.1f'%(z['metodo'],z['new'],z['alt'],z['sobre'],z['cub'],z['gir']) for z in r[:3]),D[n]['ficha'].get('nm'),flush=True)
    pend=[n for n in MAN if n in ns]; sue=[n for n in pend if 'lado' not in MAN[n]]
    with Pool() as p:
        for n,r in p.imap_unordered(_uno,sue): O[n]=[r]+[z for z in O.get(n,[]) if not z.get('man')]; pend.remove(n); print(n,'A MANO cal %.2f alt %s mov %.0f gir %.1f'%(r['new'],r['alt'],r['mov'],r['gir']),MAN[n]['por'],flush=True)
    while pend: # primero los que no dependen de otro
        n=next(n for n in pend if 'lado' not in MAN[n] or MAN[n]['lado'][2] not in pend); pend.remove(n); r=correr(n,MAN[n],O); O[n]=[r]+[z for z in O.get(n,[]) if not z.get('man')]; print(n,'A MANO cal %.2f alt %s mov %.0f gir %.1f'%(r['new'],r['alt'],r['mov'],r['gir']),MAN[n]['por'],flush=True)
    pickle.dump(O,open(fn,'wb'))
