from leer import *; import math; P,p=nuevo()
from t1961.a import MQ,FR,CH,pxs
Z={}
def q(x,y):
    k=f'P{x:g}_{y:g}'.replace('.','p'); Z[k]=(x,y); return k
def rc(a,b,c,d): return f'{q(a,b)} {q(a,d)} {q(c,d)} {q(c,b)}'
L=[]
for n,y in ((17,82),(16,70),(15,58)): L.append((f'198-{n}',rc(12,y,48,y+12),432))
for n,y in ((2,130),(3,118),(4,106),(5,94),(6,82),(7,70),(8,58)): L.append((f'198-{n}',rc(48,y,84,y+12),432))
L.append(('198-14',f'{q(15,22)} {q(12,25)} {q(12,58)} {q(24,58)} {q(24,22)}',427.5))
for n,x in ((13,24),(12,36),(11,48),(10,60)): L.append((f'198-{n}',rc(x,22,x+12,58),432))
L.append(('198-9',f'{q(72,22)} {q(72,58)} {q(84,58)} {q(84,25)} {q(81,22)}',427.5))
for i,n in enumerate(range(2,10)): L.append((f'199-{n}',rc(132,142-12*i,168.1,154-12*i),433.2))
L.append(('199-15',f'{q(99,22)} {q(96,25)} {q(96,58)} {q(108,58)} {q(108,22)}',427.5))
for n,x in ((14,108),(13,120),(12,132),(11,144)): L.append((f'199-{n}',rc(x,22,x+12,58),432))
L.append(('199-10',f'{q(156,22)} {q(156,58)} {q(168.1,58)} {q(168.1,25)} {q(165.1,22)}',''))
L.append(('199-16',f'{q(96,58)} {q(96,142)} {q(132,142)} {q(132,58)}',3024))
L.append(('Fracción I',rc(12,0,168.1,10),''))
L.append(('Fracción sobre Lavalle',f'{q(180.1,0)} {q(180.1,154)} {q(192.04,154)} {q(183.15,0)}',''))
per=[(0,0),(0,94),(48,94),(48,142),(96,142),(132,142),(132,154),(180.1,154),(192.04,154),(183.15,0),(180.1,0)]
per=' '.join(q(*t) for t in per)
cal=[('Calle oeste',f'{q(0,0)} {q(0,94)} {q(12,94)} {q(12,0)}'),('Calle central',f'{q(84,22)} {q(84,142)} {q(96,142)} {q(96,22)}'),('Calle este',f'{q(168.1,0)} {q(168.1,154)} {q(180.1,154)} {q(180.1,0)}'),('Calle paralela a la ruta',rc(12,10,168.1,22))]
och=[f'{q(12,22)} {q(12,25)} {q(15,22)}',f'{q(84,22)} {q(84,25)} {q(81,22)}',f'{q(96,22)} {q(96,25)} {q(99,22)}',f'{q(168.1,22)} {q(168.1,25)} {q(165.1,22)}']
ps=f'perimetro|Barrio Obrero|{per}|;'+';'.join(f'lote|{a}|{b}|{c}' for a,b,c in L)+';'+';'.join(f'afectada|{a}|{b}|' for a,b in cal)+';'+';'.join(f'ochava|Ochava|{b}|4.5' for b in och)
sd=[((0,0),(0,94)),((0,94),(48,94)),((48,94),(48,142)),((48,142),(96,142)),((96,142),(132,142)),((132,142),(132,154)),((132,154),(180.1,154)),((183.15,0),(192.04,154)),((180.1,154),(180.1,0)),((0,0),(180.1,0))]
p(6,pxs(Z),','.join(f'{q(*a)}-{q(*b)} {math.dist(a,b):.2f}' for a,b in sd),'',ps,rot=8,wh=None,
t='Provincia de Buenos Aires',f='1961 (nota de mayo de 1961)',y=1961,pr='Agrim. Daniel S. Achával (Dirección de Geodesia)',o='Mensura, unificación y subdivisión para el Barrio Obrero',l='Entre Lavalle y Rivadavia, sobre la Ruta 7',sup=25248.63,nm='Circ. I Secc. B Mz. 198 y 199 (175c y 175d en el dibujo), y Fracción I',tipo='División',obs='Se dibuja el barrio: parcelas, calles nuevas y Fracción I. Las manzanas punteadas son del plano 94-22-1947. Tiene correcciones posteriores: suspensión provisoria de 1970 y planos 94-17-1970 y 94-27-1980. El ancho de la fracción sobre Lavalle se dedujo de la superficie total de fracciones (2.715,59 m²).')
p(14,'A 569 197,B 902 197,b 901 409,a 571 408,D 566 850,q 844 850,Q 898 851,c 898 795','A-B 18,B-b 12,A-a 12,a-b 18.01,a-D 23.62,b-c 20.73,D-q 15.05,q-Q 3,Q-c 3,q-c 3.97','B-A-D 83 23,A-B-Q 96 40 42,A-D-Q 96 57 34,D-Q-B 82 58 44',
'perimetro||A B b c q D a|634.02;lote|4a|A B b a|214.62;lote|4b|a b c q D|419.4;ochava|Ochava|q Q c|4.46',rot=0,col='A-a-D,B-b-c-Q,D-q-Q',wh=(2000,1696),
t='Ángela Antonia Di Paolo de Bava',f='sin fecha de plano',y=None,pr='Agrim. Juan Adolfo Ojeda',o='Mensura y división en 2 parcelas',l='Esquina de Moreno e Italia',sup=638.48,pd=[2292],nm='Circ. I Secc. A Mz. 49 Parc. 4a y 4b (antes 4)',tipo='División')
p(15,'H 685 100,J 905 100,K 1151 712,L 1014 752,M 997 758,F 761 560,G 757 537,E 772 624,D 776 646,C 831 969,B 1167 971,A 1190 971,n 971 790',
'H-J 316.7,J-K 940.7,K-L 203.34,L-M 23.96,M-F 440.78,F-G 30.68,G-H 637.28,G-L 477.24,F-E 92,E-A 774.15,D-B 726.86,D-E 30.68,C-D 468.3,C-B 480.8,B-A 31.5',
'F-G-L 40 41 10,G-F-M 139 18 50,G-L-M 56 34 40,F-M-L 123 25 20,D-E-A 40 41 10,E-D-B 139 18 50,D-B-A 140 35,E-A-B 39 25,M-n-A 90',
'perimetro|571b y 571n|H J K L M n A B C D E F G|;lote|Remanente 571b|H J K L G|341796;lote|Remanente 571n|D B C|110905;afectada|Ruta 41, ensanche|G L M F|9180;afectada|Ruta 41, ensanche|E A B D|15007;existente|Ruta 41|F M n E|',
rot=-42,col='H-G-F-E-D-C,M-L-K,E-n-A,C-B-A',wh=(2000,1124),
t='José Alfredo Cervigni',f='abr. 1961',y=1961,pr=CH,o='Mensura y desmembración para camino, Ruta 41',l='Próximo a la estación Vagues, camino San Andrés de Giles a San Antonio de Areco, km 11,062 a 11,836',sup=24187,pd=[8741,8745],nm='Circ. VI Parc. 571b y 571n',tipo='Afectación vial',obs='El plano mide solo las dos franjas del ensanche; el resto de las parcelas sale del título y del plano 94-29-1956.')
p(16,'A 274 938,B 903 937,b 882 1100,c 856 1296,e 833 1466,Q 827 1514,q 776 1514,D 516 1512,m2 545 1294,m1 572 1099,a 253 1098','A-B 39.1,B-b 10,b-c 12,c-e 11,e-q 4.5,e-Q 3,Q-q 3,q-D 16.3,D-m2 14,m2-m1 12,m1-a 20,a-A 11.1,m1-b 19.25,m2-c 19.25','B-A-a 95 44,A-B-b 84 24,A-a-m1 82 41,D-Q-e 97 11,m2-D-q 82 41,a-b-B 97 11',
'perimetro|1g|A B b c e q D m2 m1 a|903.22;lote|1k|A B b m1 a|410.74;lote|1m|m1 b c m2|229.15;lote|1n|m2 c e q D|263.33',rot=90,col='B-b-c-e-Q,a-m1-b,m1-m2-D,D-q-Q',wh=(1484,2480),
t='Marcos Teotino Casas',f='20 may. 1961',y=1961,pr=MQ,o='Mensura y división en 3 parcelas',l='Esquina de Carlos Pellegrini y Bernardo de Irigoyen',sup=903.22,pd=[5226],nm='Circ. I Secc. B Mz. 115 Parc. 1k, 1m y 1n (antes 1g)',tipo='División')
p(17,'A 633 275,a1 663 274,B 989 270,D 1000 1607,e1 674 1606,C 640 1606,b1 666 657,b2 992 653,c1 668 966,c2 994 963,d1 671 1271,d2 996 1266,dm 838 1269,em 844 1605',
'A-a1 7.5,a1-B 168.9,b1-b2 166.97,c1-c2 165.4,d1-dm 80.05,dm-d2 83.78,e1-em 80.05,em-D 82.05,C-e1 7.5,a1-b1 199.1,b1-c1 162.8,c1-d1 162.8,d1-e1 177.75,A-C 702.45,B-b2 199.11,b2-c2 162.8,c2-d2 162.8,d2-D 177.76,dm-em 177.75',
'a1-B-b2 89 26 45,em-D-d2 90 33 15','perimetro|56|A a1 B b2 c2 d2 D em e1 C|121563;lote|56a|a1 B b2 b1|33495;lote|56b|b1 b2 c2 c1|27054;lote|56c|c1 c2 d2 dm d1|26799;lote|56d|dm d2 D em|14738;lote|56e|d1 dm em e1|14209;afectada|Media calle a ceder|A a1 b1 c1 d1 e1 C|5268',
rot=-35.5,col='A-a1-B,a1-b1-c1-d1-e1,B-b2-c2-d2-D,C-e1-em-D,d1-dm-d2',wh=(2000,1731),
t='Ángela Siri de Rossi, y Ambrosio José, Ana María, Calixto Baldomero, María Concepción Antonia e Higinia Teresa Rossi',f='mar. 1961',y=1961,pr='Agrim. Reynaldo M. Cabana',o='Mensura y división en 5 parcelas',l='Próximo a San Andrés de Giles, cuartel 1º',sup=121563,pd=[1532],nm='Circ. II Parc. 56a a 56e (antes 56)',tipo='División',obs='Cede media calle de 7,50 m sobre el límite con la parcela 55.')
p(18,'A 191 770,m 530 770,B 945 770,C 947 1131,D 815 1131,E 815 1468,E1 815 1466,n 530 1481,F 194 1499,F1 194 1497','A-m 583.12,m-B 704.38,B-C 625.15,C-D 223.9,D-E 583.2,E-n 480.86,n-F 583.74,F-A 1258.4,m-n 1231.45,E-E1 3.5,F-F1 3.5','B-A-F 90,A-B-C 89 57,B-C-D 90 06,C-D-E 269 57,D-E-n 92 38,n-F-A 87 22',
'perimetro|907|A m B C D E1 E n F F1|1451704;lote|907b|A m n F|725852;lote|907a|m B C D E n|725852;afectada|Reserva para futuro ensanche del camino|F1 E1 E n F|',rot=30,col='A-m-B,D-E1-E,E-n-F,A-F1-F',wh=(1992,1848),
t='José y Juan Bautista Garaventa',f='mar. 1960 (mensura); 13 abr. 1961 (aprobación)',y=1961,pr='Ing. Civil Julio César Juanilla Gogna',o='Mensura y división en 2 parcelas',l='Cuartel 8º, camino a Cucullú, a unos 4 km de la Ruta 7, km 92,7',sup=1451704,pd=[734],nm='Circ. IX Parc. 907a y 907b (antes 907)',tipo='División',obs='La franja de 3,50 m para ensanchar el camino está reservada dentro de las dos parcelas.')
