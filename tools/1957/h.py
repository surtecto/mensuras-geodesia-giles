import math
from shapely.geometry import Polygon,box
from shapely.affinity import scale
from leer import *
P,p=nuevo()
FR='Ing. Héctor J. Franco'; MO='Ing. Toribio J. Mosca'; MZ='Agrim. Valentín A. Márquez'
def malla(polys):
    """polys: (clase,nombre,[(x,y)...],sup) en metros. Numera vertices y agrega en cada lado los de los vecinos."""
    N={}; k=lambda q:(round(q[0],2),round(q[1],2))
    for c,l,pt,s in polys:
        for q in pt: N.setdefault(k(q),f'v{len(N)}')
    r=[]
    for c,l,pt,s in polys:
        o=[]
        for a,b in zip(pt,pt[1:]+pt[:1]):
            a,b=k(a),k(b); dx,dy=b[0]-a[0],b[1]-a[1]; L=dx*dx+dy*dy; m=[]
            for q in N:
                t=((q[0]-a[0])*dx+(q[1]-a[1])*dy)/L
                if 1e-6<t<1-1e-6 and abs((q[0]-a[0])*dy-(q[1]-a[1])*dx)/L**.5<.03: m.append((t,q))
            o+=[N[a]]+[N[q] for t,q in sorted(m)]
        r.append(f"{c}|{l}|{' '.join(o)}|{s or ''}")
    return ','.join(f'{v} {x} {y}' for (x,y),v in N.items()),';'.join(r),lambda *q:N[k(q)]
p(51,'A 229 608,B 302 324,b 330 324,n 633 325,C 1047 325,D 1045 608,c 1044 598,m 631 598,d 255 598','A-B 282.22,B-b 24.85,b-n 285.55,n-C 404.9,C-c 265.5,c-D 7.5,c-m 397.22,m-d 362.82,d-b 274.47,n-m 265.61,D-A 786.85,B-C 715.3','d-b-n 104 41 30,b-d-m 75 18 50,n-C-c 90,C-c-m 90,m-n-C 88 20 30,n-m-c 91 39 30',
'perimetro|1420|A B b n C c D|205044.77;lote|1420a|b n m d|86071.12;lote|1420b|n C c m|106481.43;afectada|Calles|A B b d m c D|12492.22',rot=32,col='B-b-n-C,d-m-c,C-c-D',wh=(2000,1642),
t='Carlos Ángel Tava',f='jun. 1957',y=1957,pr=MZ,o='Mensura y división del lote 6 en 2 lotes, con calles',l='Camino de Giles a Mercedes',sup=205044.77,pd=[3893],nm='Circ. XI Parc. 1420a y 1420b',tipo='División')
p(52,'K 320 590,o 357 590,n 553 590,u 661 589,w 769 589,b 836 588,c 793 1062,e 757 1062,d 276 1058,q 318 623,f 303 793,g 549 795,h 290 925,j 547 927,k 655 928,l 760 930','o-n 17,n-u 9.58,u-w 9.57,w-b 6,K-b 45.15,K-o 3,K-q 3,q-f 14,f-h 11.85,h-d 11.9,f-g 21.32,n-g 17.26,g-j 11.81,h-j 22.23,j-k 9.58,k-l 9.57,n-j 29.07,u-k 29.22,w-l 29.37,l-e 11.86,w-e 41.23,d-e 42.31,e-c 2.85,b-c 41.45','o-K-q 95 30 30,h-d-e 85 22 50,w-b-c 84 35,b-c-e 94 31 40,h-f-g 94 37 10,j-n-u 91 03 20,k-j-n 89 50,l-w-u 88 56 40,w-l-k 90 10',
'perimetro|6 y 7|o n u w b c e d h f q|1844.3;lote|7b|o n g f q|348.64;lote|7a|f g j h|257.16;lote|7c|n u k j|279.15;lote|7d|u w l k|280.3;lote|6a|h j k l e d|496.28;lote|7e (sobrante)|w b c e l|182.77;ochava|Ochava|K o q|4.48',rot=70,col='K-o-n-u-w-b,K-q-f-h-d,h-j-k-l,d-e-c,n-g-j,w-l-e',wh=(1201,2000),
t='Ángel Cavallo',f='jun. 1957',y=1957,pr=MZ,o='Mensura y división en 5 lotes, más un sobrante',l='San Lorenzo esquina Carlos Pellegrini',sup=1848.78,pd=[2140],nm='Circ. I Secc. C Mz. 229 Parc. 6a, 7a, 7b, 7c, 7d y 7e',tipo='División')
def m53():
    th=math.radians(85+45/60+50/3600); q=lambda u,v:(u+v*math.cos(th),v*math.sin(th)); W,H=81.5,81.45; R=[]
    o={'a':[(0,3),(3,0)],'b':[(W-3,0),(W,3)],'c':[(W,H-3),(W-3,H)],'d':[(3,H),(0,H-3)]}
    R.append(('perimetro','1',[q(*z) for k in 'abcd' for z in o[k]],6602.32))
    for n,u0,u1,v0,v1,s,oc in ((1,0,21.44,0,10.03,209.97,'a'),(2,21.44,31.44,0,20.06,200.06,''),(3,31.44,41.44,0,30.06,299.8,''),(4,41.44,51.44,0,30.06,299.8,''),(5,51.44,61.44,0,20.06,200.06,''),(6,61.44,W,0,10.03,196.17,'b'),(7,61.44,W,10.03,20.06,200.66,''),(8,51.44,W,20.06,30.06,299.8,''),(9,41.44,W,30.06,40.06,399.52,''),(10,41.44,W,40.06,50.06,399.52,''),(11,51.44,W,50.06,60.06,299.8,''),(12,61.44,W,60.06,70.06,200.06,''),(13,61.44,W,70.06,H,223.37,'c'),(14,51.44,61.44,60.06,H,213.32,''),(15,41.44,51.44,50.06,H,313.05,''),(16,31.44,41.44,50.06,H,313.05,''),(17,21.44,31.44,60.06,H,213.32,''),(18,11.44,21.44,60.06,H,213.32,''),(19,0,11.44,60.06,H,239.55,'d'),(20,0,31.44,50.06,60.06,313.55,''),(21,0,41.44,40.06,50.06,413.28,''),(22,0,41.44,30.06,40.06,413.28,''),(23,0,31.44,20.06,30.06,313.55,''),(24,0,21.44,10.03,20.06,214.46,'')):
        pt=[]
        for k,z in zip('abcd',((u0,v0),(u1,v0),(u1,v1),(u0,v1))): pt+=o[k] if oc==k else [z]
        R.append(('lote',str(n),[q(*z) for z in pt],s))
    for k,z in zip('abcd',((0,0),(W,0),(W,H),(0,H))): R.append(('ochava','Ochava',[q(*o[k][0]),q(*z),q(*o[k][1])],4.49))
    return R,q
R,q=m53(); V,L,K=malla(R); A,B,C,D=[K(*q(*z)) for z in ((0,0),(81.5,0),(81.5,81.45),(0,81.45))]
p(53,V,f'{A}-{B} 81.5,{B}-{C} 81.45,{C}-{D} 81.5,{D}-{A} 81.45',f'{D}-{A}-{B} 85 45 50,{A}-{B}-{C} 94 14 10',L,rot=-18,wh=None,
t='Costabile Spinelli',f='oct. 1957',y=1957,pr=MZ,o='Mensura y división de una manzana en 24 lotes',l='J. B. Etcheverry, Cecilio Manchi, José Pichetto y Nicolás Méndez',sup=6620.28,pd=[190],nm='Circ. I Secc. C Mz. 280 Parc. 1 a 24',tipo='División',obs='El título da 7.499 m², 878,73 m² más que la mensura.')
p(54,'D 185 195,d 197 195,n 600 193,A 976 189,B 986 962,m 609 965,c 200 968,C 189 969','D-d 7.5,d-n 382.97,n-A 352.04,A-B 730.29,B-m 352.21,m-c 383.14,c-C 7.5,C-D 731,d-c 731,n-m 730.63,D-A 742.51,B-C 742.85','C-D-A 89 46 20,n-A-B 90 15 20,A-B-m 89 48,m-c-d 90 10 20,m-n-d 90 14 30,c-m-n 89 48 50',
'perimetro|1080|D d n A B m c C|542633.75;lote|1080b|d n m c|279940.5;lote|1080a|n A B m|257211.95;afectada|Calle|D d c C|5481.3',rot=44,col='D-d-n-A,B-m-c-C',wh=(2000,1697),
t='Bárbara, María Adelina, María, Margarita y Eugenio Juan Ratto y Callegari, Ilda Juana Ratto y Maggiolo y Catalina Callegari de Ratto',f='feb. 1957',y=1957,pr=MZ,o='Mensura y división en 2 lotes, con calle',l='Cerca de Villa Espil, a unos 1.500 m de la Ruta 7',sup=542633.75,pd=[1444],nm='Circ. XI Parc. 1080a y 1080b',tipo='División')
def m55():
    t1,t2=math.tan(math.radians(27/60)),math.tan(math.radians(50/60+34/3600)); X1=lambda x,y:x-y*t1; X2=lambda x,y:x-y*t2
    g=lambda a,dx,dy=None:None; r=math.radians; A=(X1(0,754),754.); B=(A[0]+452.2,754.); C=(B[0]+193.5*math.cos(r(58+29/60)),754-193.5*math.sin(r(58+29/60))); D=(C[0]+158*math.cos(r(51+10/60)),C[1]-158*math.sin(r(51+10/60))); E=(932.2,0.); F=(0.,0.)
    O=Polygon([F,A,B,C,D,E]); R=[('perimetro','1498 y 1499',[F,A,B,C,D,E],525553.16)]; used=[]
    def cel(n,l0,l1,y0,y1,s):  # l=(tipo,x) borde izquierdo y derecho; l1 None = camino
        f=lambda l,y:(X1 if l[0]==1 else X2)(l[1],y) if l else 2000
        G=Polygon([(f(l0,y0),y0),(f(l1,y0),y0),(f(l1,y1),y1),(f(l0,y1),y1)]).intersection(O); R.append(('lote',n,list(G.exterior.coords)[:-1],s)); used.append(G)
    y=[0,63.66,127.32,190.99,254.66,318.33,382]
    for i,(a,b) in enumerate(zip((9898.83,9898.83,9900.39,9900.39,9900.39,9900.39),(10522.25,10494.66,10468.29,10440.27,10412.26,10384.24))): cel(f'Ch. 5, {7+i}',(1,7.5),(1,163),y[i],y[i+1],a); cel(f'Ch. 5, {6-i}',(1,163),(2,328.5),y[i],y[i+1],b)
    for i in range(6): s=8408.01 if i==5 else 8406.69; cel(f'Ch. 6, {7+i}',(2,343.5),(2,475.55),y[i],y[i+1],s); cel(f'Ch. 6, {6-i}',(2,475.55),(2,607.6),y[i],y[i+1],s)
    cel('Ch. 7, 5',(2,622.6),(2,789.76),0,75,12535.62); cel('Ch. 7, 4',(2,789.76),None,0,75,8999.01); cel('Ch. 7, 6',(2,622.6),(2,765.5),75,172,13859.77); cel('Ch. 7, 3',(2,765.5),None,75,172,9000.6); cel('Ch. 7, 2',(2,622.6),None,172,243,13164.42); cel('Ch. 7, 1',(2,622.6),None,243,382,17041.81)
    z=[397+71.4*i for i in range(6)]
    for i in range(5): cel(f'Ch. 2, {7+i}',(1,7.5),(1,146.17),z[i],z[i+1],9900.74)
    cel('Ch. 2, 6',(1,146.17),(1,202.17),397,573.82,9901.62); cel('Ch. 2, 5',(1,202.17),(1,258.17),397,573.82,9901.62); cel('Ch. 2, 4',(1,258.17),(2,328.5),397,573.82,11847.47)
    for n,a,b,s in ((3,573.82,633.88,10702.07),(2,633.88,693.94,10677.44),(1,693.94,754,10652.82)): cel(f'Ch. 2, {n}',(1,146.17),(2,328.5),a,b,s)
    for n,a,b,s in ((5,397,456,9002.4),(6,456,515,9002.4),(7,515,574,9002.4),(8,574,633,9006.97)): cel(f'Ch. 3, {n}',(2,343.5),(2,496.1),a,b,s)
    cel('Ch. 3, 9',(2,343.5),(2,418.3),633,754,9049.8); cel('Ch. 3, 1',(2,418.3),None,633,754,9105.45); cel('Ch. 3, 4',(2,496.1),(2,576.5),397,509,9003.8); cel('Ch. 3, 3',(2,576.5),None,397,509,9294.91); cel('Ch. 3, 2',(2,496.1),None,509,633,9390.15)
    c=O
    for u in used: c=c.difference(u.buffer(.003,join_style=2))
    from shapely.geometry import LineString
    bx=lambda l0,l1,y0,y1:Polygon([((X1 if l0[0]==1 else X2)(l0[1],y0),y0),((X1 if l1[0]==1 else X2)(l1[1],y0),y0),((X1 if l1[0]==1 else X2)(l1[1],y1),y1),((X1 if l0[0]==1 else X2)(l0[1],y1),y1)])
    for l0,l1,y0,y1,n in (((1,0),(1,7.5),0,754,'Calle a ceder, oeste'),((2,328.5),(2,343.5),0,382,'Calle a ceder entre Ch. 5 y 6'),((2,607.6),(2,622.6),0,382,'Calle a ceder entre Ch. 6 y 7'),((2,328.5),(2,343.5),397,754,'Calle a ceder entre Ch. 2 y 3'),((1,7.5),(2,2000),382,397,'Calle a ceder, central')):
        G=bx(l0,l1,y0,y1).intersection(O); R.append(('afectada',n,list(G.exterior.coords)[:-1],None))
    fl=lambda pt:[(x,-w) for x,w in pt]
    return [(a,b,fl(pt),s) for a,b,pt,s in R],[(x,-w) for x,w in (A,B,C,D,E,F)]
R,H=m55(); V,L,K=malla(R); A,B,C,D,E,F=[K(*z) for z in H]
p(55,V,f'{A}-{B} 452.2,{B}-{C} 193.5,{C}-{D} 158,{D}-{E} 546,{E}-{F} 932.2,{F}-{A} 754',f'{F}-{A}-{B} 89 33,{E}-{F}-{A} 90 27,{D}-{E}-{F} 58 29,{A}-{B}-{C} 121 31',L,rot=64,wh=None,
t='Emilio Doura',f='ago. 1957',y=1957,pr='Agrim. Héctor Oscar Scafu',o='Mensura y división de los lotes 24 y 25 en 50 lotes, con calles a ceder',l='Solís, a unos 3.700 m de la Ruta 8, km 97',sup=525553.16,pd=[5830,8906],nm='Circ. XII Parc. 1498 y 1499',tipo='División',obs='Calles a ceder: 32.902,80 m². Según el plano, la fracción estaba forestada por completo con eucaliptus.')
p(56,'a1 866 759,a2 858 996,a3 471 993,a7 559 722,a8 684 326,a4 687 321,a10 745 312,a13 744 307,a9 750 307,a5 1012 236,a6 1152 680,a12 889 752,a11 884 755','a3-a7 793.67,a7-a8 1156.01,a8-a4 8.94,a4-a13 171.25,a13-a9 15,a9-a5 768.82,a4-a5 955.07,a5-a6 1297.99,a6-a12 768.37,a12-a11 15,a11-a1 54.07,a6-a1 837.44,a1-a2 654.24,a2-a3 1094.15,a1-a7 877.48,a8-a10 176.47,a10-a13 7.51,a10-a11 1302.35,a9-a12 1309.68,a3-a4 1958.62','a12-a9-a5 87 21 10,a9-a5-a6 92 38 50,a5-a6-a12 88 13 30,a9-a12-a6 91 46 30,a7-a8-a10 123,a8-a10-a11 92 38 50,a10-a11-a1 88 13 30,a11-a1-a7 156 54,a1-a7-a8 79 13 40,a1-a7-a3 100 46 20,a7-a1-a2 95 19 50,a1-a2-a3 91 23 30,a2-a3-a7 72 30 20',
'perimetro|1894|a1 a2 a3 a7 a8 a4 a13 a9 a5 a6 a12 a11|2370560;lote|1894a|a9 a5 a6 a12|1001354;lote|1894b|a7 a8 a10 a11 a1|648356;lote|1894c|a1 a2 a3 a7|699899;afectada|Calles|a4 a13 a9 a12 a11 a10 a8|20951',rot=31,col='a3-a7-a8-a4,a4-a13-a9-a5,a6-a12-a11-a1,a13-a10-a11',wh=(1999,1269),
t='Julio César Pedro Manlio Poletto',f='mar. 1957',y=1957,pr='Ing. Rafael Lanusse Gelly',o='Mensura y división en 3 lotes, con calles',l='Cuartel 14º',sup=2370560,pd=[252],nm='Circ. XV Parc. 1894a, 1894b y 1894c',tipo='División')
