from leer import *; import math,re; P,p=nuevo()
br="""A B N63.48.17O 130.35
B C S17.52.32O 80.40
C D N48.03.03O 233.30
D E N76.44.53O 10.40
E F N47.22.05O 62.00
F G N47.22.05O 194.00
G H N16.18.33E 279.40
H I N38.09.50O 41.40
I J N11.11.58E 64.05
J K N32.39.56E 200.00
K L N36.34.24E 149.85
L M N43.52.52E 668.10
M N S47.17.00E 281.60
N O S37.14.56O 344.10
O P S13.33.33O 230.20
P Q S00.04.07O 159.20
Q R S49.54.15O 203.85
R S S10.02.22O 174.95
S T S10.14.00E 206.10
T U S21.59.54O 30.93
U A S04.25.43E 64.10"""
def rumbos(t):
    x=y=0; v={}; 
    for l in t.split('\n'):
        a,b,r,d=l.split(); m=re.match(r'([NS])([\d.]+)([EO])',r); q=[float(z) for z in m[2].split('.')]; g=math.radians(q[0]+q[1]/60+q[2]/3600); d=float(d); v[a]=(x,y)
        x+=d*math.sin(g)*(1 if m[3]=='E' else -1); y+=d*math.cos(g)*(1 if m[1]=='N' else -1)
    return v,(x,y)
v,cl=rumbos(br); P46cl=cl
def at(p,q,t): L=math.hypot(q[0]-p[0],q[1]-p[1]); return (p[0]+(q[0]-p[0])*t/L,p[1]+(q[1]-p[1])*t/L)
v['a']=at(v['T'],v['F'],130.44); v['b']=at(v['G'],v['H'],140.87); v['c']=at(v['T'],v['S'],34.48); v['d']=at(v['K'],v['J'],166.87)

sp=lambda q:' '.join(q)
L=[('perimetro','','ABCDEFGHIJKLMNOPQRSTU',612781.21),('afectada','Ruta 7','TUDEF',10884.35),('lote','1','ABCDU',17626.12),('lote','2','aFGb',42561.73),('lote','3','cTabH',60187.85),('lote','4','ScHIJd',60187.85),('lote','5','dKLMNOPQRS',421333.31)]
p(46,','.join(f'{k} {x:.3f} {-y:.3f}' for k,(x,y) in v.items()),'','',';'.join(f'{t}|{n}|{sp(q)}|{a}' for t,n,q,a in L),wh=None,rot=0,
t='Familia Vanini y Ciapessoni',f='sin fecha de plano (sello de Catastro 21 dic. 1945)',y=1945,pr='Agrim. José M. Cerdá',o='Mensura de afectación vial y división en 5 fracciones',l='Cuartel 1º; Ruta 7',sup=612781.21,pd=[1785],nm='Circ. II Parc. 124a a 124d',tipo='Afectación vial'); P[46]['exact']={k:(float(x),float(y)) for k,(x,y) in v.items()}
