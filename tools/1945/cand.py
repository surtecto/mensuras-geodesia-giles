import pandas as pd,re
G=pd.read_pickle('G.pkl')
Q={ # plan: (circ, secc, mz, parcel numeric roots, partidas)
17:('',None,None,[],[885]),18:('',None,None,[],[4241]),19:('',None,None,[],[1155]),20:('VIII',None,None,[713,714,715],[4226,3369,650]),21:('',None,None,[],[482,480,4148]),22:('XI',None,None,[1272,1273],[]),26:('II',None,None,[83,84],[]),27:('',None,None,[],[1874]),28:('',None,None,[1144],[562]),30:('X',None,None,[1215,1216],[]),31:('XIV',None,None,[1848,1859],[]),33:('I','A','61',[],[2293,2294]),34:('I','B','144',[],[3314]),35:('IX',None,None,[927],[]),36:('I','B','139',[],[1628]),37:('IX',None,None,[941],[960]),38:('I','B','123',[],[]),39:('XVI',None,None,[2049,2050],[1223,1224]),40:('V',None,None,[458],[]),41:('IX',None,None,[1042],[2]),43:('II',None,None,[179],[]),44:('IX',None,None,[1041],[688]),45:('I','B','105',[],[2368]),46:('II',None,None,[124],[1785]),47:('I','A','98',[],[2032]),49:('II',None,None,[118],[4756,4499]),48:('II',None,None,[179],[4494,4495]),50:('XII',None,None,[1594,1595,1596,1597],[435,440,448,449]),51:('XII',None,None,[1598],[453]),52:('IX',None,None,[1054],[]),54:('VII',None,None,[659],[])}
root=G.pa.str.extract(r'^(\d+)')[0].astype(float)
for k,(c,se,mz,rs,ps) in Q.items():
    m=G.p.isin(ps)&False
    if mz: m=(G.ci==c)&(G.se==se)&(G.mz==mz)
    elif rs: m=((G.ci==c)|(c==''))&(root.isin(rs))&(G.t=='R')
    a=G[m]; b=G[G.p.isin(ps)]
    f=lambda r:f"{r.ci}{'-'+r.se if r.se else ''} ch{r.ch} q{r.qt} f{r.fr} m{r.mz} P{r.pa} pda{r.p} {r.A:.0f}"
    print(k,'NOM',len(a),'|',' ; '.join(f(r) for r in a.itertuples())); print('   PDA |',' ; '.join(f(r) for r in b.itertuples()))
