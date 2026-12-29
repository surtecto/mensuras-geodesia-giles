from leer import *; P,p=nuevo()
MZ='Agrim. Valentín A. Márquez'; FR='Ing. Héctor J. Franco'; BO='Agrim. Mario B. Bouilly'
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
# --- 18: loteo, en metros
def lot18():
    T=275.98; H=103.86; sx=lambda y:43.21*(1-y/H); Y=[7.5,22.84,38.18,48.18,58.18,73.52,88.86]; R=[('perimetro','',[(43.21,0),(T,0),(T,H),(0,H)],26419.6)]
    def L(mz,n,x0,x1,i,j,s,oc=''):
        y0,y1=Y[i],Y[j]; pt=[]
        for t,(x,y),(ax,ay),(bx,by) in (('a',(x0,y0),(0,3),(3,0)),('b',(x1,y0),(-3,0),(0,3)),('c',(x1,y1),(0,-3),(-3,0)),('d',(x0,y1),(3,0),(0,-3))):
            if oc==t:
                pt+=[(x+ax,y+ay),(x+bx,y+by)]; R.append(('ochava','Ochava',[(x+ax,y+ay),(x,y),(x+bx,y+by)],4.5))
            else: pt.append((x,y))
        R.append(('lote',f'Mz. {mz}, {n}',pt,s))
    a=80.98; b=a-20.89; c=b-10
    L(322,1,b,a,0,1,315.95,'b'); L(322,2,b,a,1,2,320.45); L(322,3,c,a,2,3,308.9); L(322,4,c,a,3,4,308.9); L(322,5,b,a,4,5,320.45); L(322,6,b,a,5,6,315.95,'c'); L(322,7,c,b,4,6,306.8); L(322,8,c-11.8,c,3,6,480.02); L(322,9,c-23.6,c-11.8,3,6,480.02); L(322,12,c,b,0,2,306.8)
    u=112.49; d=(-43.21/u*3,H/u*3); e=(sx(88.86),88.86); f=(sx(7.5),7.5); z=(sx(48.18),48.18)
    R.append(('lote','Mz. 322, 10',[z,(c-23.6,48.18),(c-23.6,88.86),(e[0]+3,88.86),(e[0]-d[0],e[1]-d[1])],475.46)); R.append(('ochava','Ochava',[(e[0]+3,88.86),e,(e[0]-d[0],e[1]-d[1])],None))
    R.append(('lote','Mz. 322, 11',[(f[0]+3,7.5),(c,7.5),(c,48.18),z,(f[0]+d[0],f[1]+d[1])],747)); R.append(('ochava','Ochava',[(f[0]+d[0],f[1]+d[1]),f,(f[0]+3,7.5)],None))
    x=95.98
    for q in ((16,0,25,0,1,379,'a'),(15,0,25,1,2,383.5),(14,0,35,2,3,350),(13,0,35,3,4,350),(12,0,25,4,5,383.5),(11,0,25,5,6,379,'d'),(10,25,35,4,6,306.8),(9,35,45,3,6,406.8),(8,45,55,3,6,406.8),(7,55,65,4,6,306.8),(6,65,90,5,6,379,'c'),(5,65,90,4,5,383.5),(4,55,90,3,4,350),(3,55,90,2,3,350),(2,65,90,1,2,383.5),(1,65,90,0,1,379,'b'),(20,55,65,0,2,306.8),(19,45,55,0,3,406.8),(18,35,45,0,3,406.8),(17,25,35,0,2,306.8)): L(319,q[0],x+q[1],x+q[2],*q[3:])
    x=200.98
    for q in ((17,0,25,0,1,379,'a'),(16,0,25,1,2,383.5),(15,0,35,2,3,350),(14,0,35,3,4,350),(13,0,25,4,5,383.5),(12,0,25,5,6,379,'d'),(11,25,35,4,6,306.8),(10,35,45,3,6,406.8),(9,45,55,3,6,406.8),(8,55,65,3,6,406.8),(7,65,75,3,6,406.8),(18,25,35,0,2,306.8),(19,35,45,0,3,406.8),(20,45,55,0,3,406.8),(21,55,65,0,3,406.8),(22,65,75,0,3,406.8)): L(316,q[0],x+q[1],x+q[2],*q[3:])
    R.append(('afectada','Media calle (frente al lote 5)',[(43.21,0),(T,0),(T,7.5),f],None)); R.append(('afectada','Calle entre Mz. 322 y Mz. 319',[(a,7.5),(95.98,7.5),(95.98,88.86),(a,88.86)],None)); R.append(('afectada','Calle entre Mz. 319 y Mz. 316',[(185.98,7.5),(200.98,7.5),(200.98,88.86),(185.98,88.86)],None)); R.append(('afectada','Calle de 15 m (lado sudeste)',[e,(T,88.86),(T,H),(0,H)],None))
    return R
V18,L18,K=malla(lot18()); A,B,C_,D_=K(0,103.86),K(43.21,0),K(275.98,0),K(275.98,103.86)
p(18,V18,f'{A}-{B} 112.49,{B}-{C_} 232.77,{C_}-{D_} 103.86,{D_}-{A} 275.98',f'{B}-{A}-{D_} 67 24 30',L18,rot=74,wh=None,
t='Donato Pepe',f='may. 1954',y=1954,pr=MZ,o='Mensura y división del lote 6 de la quinta 1 en 3 manzanas, con apertura de calles',l='Al sur de la ciudad, junto a la calle vecinal, cerca de la Ruta 7 y la avenida 25 de Mayo',sup=26419.6,nm='Circ. I Secc. E Mz. 316, Mz. 319 y Mz. 322',tipo='División',obs='Se ceden 8.291,18 m² para calles.')
p(20,'A 0 0,a 0 -6.2,B 0 -392.04,n 235.5 -471.98,C 649.21 -612.41,D 839.44 -613.6,E 844.78 -8.07,e 844.73 -13.67,m 235.5 -8.32','A-a 6.2,a-B 385.8,B-n 248.7,n-C 436.89,C-D 190.23,D-e 599.95,e-E 5.6,a-m 235.5,m-e 609.27,n-m 463.66,A-E 844.82','E-A-B 89 27 10,A-B-C 108 45,B-C-D 161 36 30,C-D-E 90 08 50,D-E-A 90 02 30',
'perimetro|1736|A a B n C D e E|440902.28;lote|1736a|a B n m|100024;lote|1736b|n C D e m|335894;afectada|Media calle existente|A a m e E|4984.28',rot=-32,col='A-a-B,B-n-C,D-e-E,a-m-e',wh=None,
t='Pedro Hayet',f='12 abr. 1954',y=1954,pr=MZ,o='Mensura y división de una fracción de campo en 2 lotes',l='Villa Ruiz, en el cruce de las vías de los ferrocarriles Mitre y Urquiza',sup=440902.28,nm='Circ. XIII Parc. 1736a y 1736b',tipo='División')
p(21,'A 481 793,B 738 790,b1 745 876,b2 753 965,b3 768 1080,C 781 1207,D 357 1205,d1 344 1087,E 325 941,F 501 942,f 505 967,g 493 880','A-B 23.2,B-b1 8,b1-b2 8,b2-b3 11.12,b3-C 11.13,D-C 38.6,d1-D 10.98,E-d1 13.52,E-F 16.15,F-f 2.37,g-f 8.01,A-g 8.01,g-b1 23.09,f-b2 22.98,d1-b3 38.81','F-A-B 84 11 40,A-B-C 95 00 25,B-C-D 84 44,C-D-E 96 24 25,D-E-F 83 36,E-F-f 96 03 30',
'perimetro|4|A B b1 b2 b3 C D d1 E F g|1263.66;lote|4a|A B b1 g|184.47;lote|4b|g b1 b2 f F|183.59;lote|4c|E F f b2 b3 d1|469.51;lote|4d|d1 b3 C D|425.79',rot=-18,col='A-g-F-f,B-b1-b2-b3-C,E-d1-D',wh=(2000,1684),
t='Juana Estela Romero y Chaves',f='abr. 1954',y=1954,pr=BO,o='Mensura y división de los lotes 2 y 3 en 4 lotes',l='25 de Mayo (antes Felipe S. Espil) entre Domingo Hidalgo y Saavedra',sup=1263.66,nm='Circ. I Secc. A Mz. 20 Parc. 4a, 4b, 4c y 4d',tipo='División')
p(22,'A 265 842,n 615 844,B 973 846,C 972 1356,D 617 1353,E 616 1167,F 263 1166','A-n 199.71,n-B 203.19,B-C 291.91,D-C 201.49,E-D 108.41,F-E 200.8,A-F 183.5,n-E 183.5','F-A-B 90,A-B-C 90,B-C-D 90,E-D-C 90 20 20,A-F-E 90',
'perimetro|1725|A n B C D E F|95811.86;lote|1725c|A n E F|36746.79;lote|1725b|n B C D E|59065.07',rot=35.6,col='A-n-B,n-E-D',wh=(2000,1645),
t='Reynaldo San Martín y Aníbal Julio Garavano y Ceriani',f='jun. 1954',y=1954,pr='Ing. Luis H. Scorzato',o='Subdivisión del lote 2 en 2 lotes',l='Cuartel 12, cerca de Villa Ruiz',sup=95811.86,nm='Circ. XIII Parc. 1725b y 1725c',tipo='División')
p(23,'A 540 1206,B 1034 1193,C 995 702,D 489 702,D1 528 702,D2 491 740','A-B 40,B-C 40.8,D1-C 38.6,D-D1 3,D-D2 3,D1-D2 4.03,D2-A 38.8','A-D-C 84 21 40,D-C-B 93 30 40,C-B-A 87 44 20,B-A-D 94 23 15',
'perimetro|1a|A B C D1 D2|1676.1;lote|1a|A B C D1 D2|1676.1;ochava|Ochava|D1 D D2|4.48',rot=-18,col='D-D1-C,D-D2-A',wh=(1310,2000),
t='Evangelisto Javier Cruz',f='10 abr. 1954',y=1954,pr=CA,o='Mensura por posesión',l='Manuel Quintana esquina Maipú',sup=1680.58,nm='Circ. I Secc. B Mz. 133 Parc. 1a',tipo='Otra')
p(24,'A 590 797,o1 638 797,o2 587 842,B 761 796,C 697 1592,D 728 1593,E 724 1612,F 520 1614,w1 568 1031,e1 744 1021,w2 554 1197,e2 731 1196','A-o1 3,A-o2 3,o1-o2 4.44,o1-B 8.05,o2-w1 12.25,w1-w2 10.5,w2-F 14.8,B-e1 14.33,e1-e2 11.42,e2-C 13.48,C-D 2.15,D-E 0.95,F-E 13.31,w1-e1 11.21,w2-e2 11.1','o1-A-o2 95 30,A-B-C 84 37 10,B-C-D 87 14 20,C-D-E 76 02 26,D-E-F 107 49 29,E-F-A 83 15 15',
'perimetro||o1 B e1 e2 C D E F w2 w1 o2|444.23;lote|9a|o1 B e1 w1 o2|158.45;lote|8b|w1 e1 e2 w2|121.01;lote|8a|w2 e2 C D E F|164.77;ochava|Ochava|o1 A o2|',rot=70,col='A-o1-B,A-o2-w1-w2-F,B-e1-e2-C',wh=(1377,1999),
t='Angélica, Juan, José, Alberto y Oscar De Paola y Bocconi, y Antonio Lorenzo De Paola',f='jun. 1954',y=1954,pr=MZ,o='Mensura y división del lote 1 (plano 94-7-1950) y del lote 2a (plano 94-19-1951) en 3 lotes',l='25 de Mayo esquina Carlos Pellegrini',sup=444.23,nm='Circ. I Secc. B Mz. 108 Parc. 8a, 8b y 9a',tipo='División',obs='Antecedentes: 94-7-1950 y 94-19-1951.')
