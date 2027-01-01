from leer import *
P,p=nuevo()
from t1961.a import MQ,pxs
from t1962.b import BR
from t1963.i import D
from t1964.b import CS,OR,R7,nr
import math
p(17,'A 331 132,B 938 129,C 940 491,D 333 493,m 332 314,n 940 314','A-B 882.5,B-n 260.75,n-C 260.75,C-D 882.5,D-m 260.75,A-m 260.75,m-n 882.5','D-A-B 90 00,A-B-C 90 00',
'perimetro|2005 y 2026|A B n C D m|460224;lote|2005a|A B n m|230112;lote|2026a|m n C D|230112',rot=-51,col='A-m-D,B-n-C',wh=(2000,1599),
t='Margarita Cerisola de Larrea y Dora Beatriz Courtade de Sheehan',f='mar. 1964',y=1964,pr='Ing. Toribio J. Mosca',o='Mensura, unificación y división en 2 parcelas',l='Cerca de la estación Km 125',sup=460224,pd=[240,244],nm='Circ. XV Parc. 2005a y 2026a (antes 2005 y 2026)',tipo='División',obs='La mensura da 4.437 m² menos que el título, por la calle abierta de antigua data.')
p(18,'B 310 668,C 810 716,n 810 835,o 808 955,D 806 1229,s 688 1218,t 570 1205,E 350 1185,A 310 1147,q 309 908,l 310 789,u 570 933,v 688 945','B-l 10,l-q 10,q-A 20.3,B-C 42,C-n 10,n-o 10,o-D 23,D-s 10,s-t 10,t-E 18.95,l-n 42,q-u 21.98,u-v 10.01,v-o 10.01,u-t 23.14,v-s 23.07','l-B-C 84 15,B-C-n 95 45,o-D-s 84 40',
'perimetro|10a|B C n o D s t E A q l|1798.49;lote|10f|B C n l|417.89;lote|10e|l n o v u q|417.89;lote|10d|q u t E A|503.24;lote|10c|u v s t|230.08;lote|10b|v o D s|229.39',rot=-20,col='B-l-q-A,C-n-o-D,E-t-s-D,q-u-v-o',wh=(1300,1891),
t='Ernesto Méndez',f='24 mar. 1964',y=1964,pr=BR,o='Mensura y división en 5 parcelas',l='Esquina de Avenida España y Urquiza',sup=1798.49,pd=[2119],nm='Circ. I Secc. B Mz. 135 Parc. 10b, 10c, 10d, 10e y 10f (antes 10a)',tipo='División',obs='La ochava ya estaba descontada. Plano de origen: 94-26-1962.')
Z={'A':(0,0),'E':(404.1,0),'e':(416.8,0),'k':(98.55,0)}
Z['j']=D(Z['A'],16.033,103.65);Z['B']=D(Z['A'],16.033,140.7);Z['C']=D(Z['B'],27.967,131.85);Z['D']=D(Z['C'],54.217,100.7);Z['d']=D(Z['C'],54.217,133.8)
print('D-E',math.dist(Z['D'],Z['E']),'206.35'); a=math.degrees(math.atan2(Z['E'][1]-Z['D'][1],Z['E'][0]-Z['D'][0])); w=[]
for i,(d,o) in enumerate([(6.35,34),(31.35,37.6),(56.35,37.5),(81.35,36),(106.35,28.6),(131.35,20.5),(156.35,19.6),(181.35,19.9)]): Z[f'w{i}']=D(D(Z['D'],a,d),a+90,o); w.append(f'w{i}')
w=' '.join(w)
p(19,pxs(Z),'A-k 98.55,k-E 305.55,E-e 12.7,A-j 103.65,j-B 37.05,B-C 131.85,C-D 100.7,D-d 33.1,j-k 28.7','',
f'perimetro|688 (parte)|A j B C D d {w} e E k|33502;lote|688b|A j k|1411;lote|688c|k j B C D d {w} e E|32091',rot=-55,wh=None,
t='San Antonio Sociedad en Comandita por Acciones',f='mar. 1964',y=1964,pr='Ing. Vicente M. Tyrrell',o='Mensura y división',l='Cuartel 7º, junto al arroyo Giles',sup=33502,pd=[1564],nm='Circ. VII Parc. 688b y 688c (antes 688, parte)',tipo='División',obs='El remanente (688a), de 421 ha según título, no se midió y no se dibuja. La orilla del arroyo sale de las distancias del plano a la línea poligonal. El plano suma dos veces la 688b: da 34.913 m² en total y 33.502 a la 688c, pero sus medidas dan 33.502 para las dos juntas; se usa eso. Hay restricción para construir a menos de 50 m del arroyo.')
g=85.3167;Z={'E':(0,0),'A':(0,23),'B':(21.88,23),'D':(17,0)};Z['C']=D(Z['B'],180+g,20.08)
p(20,pxs(Z),'A-B 21.88,B-C 20.08,C-D 4.424,D-E 17,A-E 23','E-A-B 90 00',
'perimetro|6 (parte)|A B C D E|477.13;afectada|Ruta Nacional 7|A B C D E|477.13',rot=-16,wh=None,
t='Guillermo Alberto Méndez',f='set. 1963',y=1963,pr=CS,o='Mensura y afectación para la Ruta 7',l='Ruta Nacional 7 y San Martín',sup=477.13,pd=[7023],nm='Circ. I Secc. B Mz. 185e Parc. 6 (parte)',tipo='Afectación vial',obs=nr+' Sigue en el plano 94-26-1964.')
p(21,pxs({'B':(0,0),'C':(0,32.81),'D':(110,40.27),'A':(110,0)}),'B-C 32.81,C-D 110.25,A-D 40.27,A-B 110','A-B-C 90 00',
'perimetro|7 (parte)|A B C D|4019;afectada|Ruta Nacional 7|A B C D|4019',rot=-20,wh=None,
t='Pedro Ramón Gallo',f='ene. 1964',y=1964,pr=CS,o='Mensura y afectación para la Ruta 7',l=R7+'28.874 a 28.984',sup=4019,pd=[8859],nm='Circ. II Secc. A Fr. VI Parc. 7 (parte)',tipo='Afectación vial',obs=nr)
Z={'A':(0,0),'B':(164.58,0)};Z['D']=D(Z['A'],-70.653,21.2);Z['C']=(Z['D'][0]+189.95,Z['D'][1])
p(22,pxs(Z),'A-B 164.58,B-C 38.07,C-D 189.95,A-D 21.2','D-A-B 70 39 10',
'perimetro|179h (parte)|A B C D|3545;afectada|Ruta Nacional 7|A B C D|3545',rot=46,wh=None,
t='Terreri Hermanos y Compañía',f='jun. 1963',y=1963,pr=CS,o='Mensura y afectación para la Ruta 7',l=R7+'34.866 a 35.031',sup=3545,pd=[4493],nm='Circ. II Parc. 179h (parte)',tipo='Afectación vial',obs=nr+' Plano antecedente: 94-72-1959.')
p(23,pxs({'B':(0,0),'C':(0,25),'D':(100,25),'A':(100,0)}),'B-C 25,C-D 100,A-D 25,A-B 100','A-B-C 90 00',
'perimetro|7 (parte)|A B C D|2500;afectada|Ruta Nacional 7|A B C D|2500',rot=-20,wh=None,
t='Emma Angélica Gotelli de Dipaula y María Isabel Maliberto de Silva',f='mar. 1963',y=1963,pr=CS,o='Mensura y afectación para la Ruta 7',l=R7+'29.514 a 29.614',sup=2500,pd=[8785],nm='Circ. II Secc. A Qta. 1 Parc. 7 (parte)',tipo='Afectación vial',obs=nr)
Z={'B':(0,0),'C':(.176,15),'D':(26.426,15),'A':(26.25,0)}
p(24,pxs(Z),'B-C 15,C-D 26.25,A-D 15,A-B 26.25','A-B-C 89 19 40',
'perimetro|1050k (parte)|A B C D|394;afectada|Ruta Nacional 7|A B C D|394',rot=-58,wh=None,
t='Ángela María Troia de Gastaldi',f='jun. 1963',y=1963,pr=CS,o='Mensura y afectación para la Ruta 7',l=R7+'27.813 a 27.839',sup=394,pd=[5822],nm='Circ. IX Parc. 1050k (parte)',tipo='Afectación vial',obs=nr)
p(25,pxs(Z),'B-C 15,C-D 26.25,A-D 15,A-B 26.25','A-B-C 89 19 40',
'perimetro|1050m (parte)|A B C D|394;afectada|Ruta Nacional 7|A B C D|394',rot=-58,wh=None,
t='Néstor Huber Freggiaro',f='may. 1963',y=1963,pr=CS,o='Mensura y afectación para la Ruta 7',l=R7+'27.839 a 27.865',sup=394,pd=[5813],nm='Circ. IX Parc. 1050m (parte)',tipo='Afectación vial',obs=nr)
W=14/math.sin(math.radians(g)); Rd=-W; Ld=Rd-81.47; Rc=Ld-W
Z={'e1':(3,0),'e2':(21.29,0),'e3':(41.29,0),'e4':(61.29,0),'e5':(61.29,23),'e6':(41.29,23.65),'e7':(21.29,24.3),'e8':D((0,0),g,25.01),'e9':D((0,0),g,3)}
Z.update({'d1':(Ld+3,0),'d2':(Ld+21.47,0),'d3':(Ld+41.47,0),'d4':(Ld+61.47,0),'d5':(Rd-3,0),'d6':D((Rd,0),g,3),'d7':D((Rd,0),g,25.084),'d8':(Ld+61.47,25),'d9':(Ld+41.47,25),'da':(Ld+21.47,25),'db':D((Ld,0),g,25.084),'dc':D((Ld,0),g,3)})
Z.update({'c1':(Rc-51.14,0),'c2':(Rc-40,0),'c3':(Rc-20,0),'c4':(Rc-3,0),'c5':D((Rc,0),g,3),'c6':D((Rc,0),g,25.084),'c7':(Rc-20,25),'c8':(Rc-40,25),'c9':(Rc-81.67,25),'ca':D((Rc-81.67,25),-94.455,7.15)})
A=lambda m,n,v,s:f'afectada|Ruta Nacional 7 (mz. 185{m}, parc. {n})|{v}|{s}'
p(26,pxs(Z),'e1-e2 18.29,e2-e3 20,e3-e4 20,e4-e5 23,e5-e6 20.01,e6-e7 20.01,e7-e8 19.26,e8-e9 22,e9-e1 4.07,d1-d2 18.47,d2-d3 20,d3-d4 20,d4-d5 17,d6-d7 22.08,d7-d8 22.05,d8-d9 20,d9-da 20,da-db 19.42,db-dc 22.08,c1-c2 11.14,c2-c3 20,c3-c4 17,c5-c6 22.08,c6-c7 22.05,c7-c8 20,c8-c9 41.67,c9-ca 7.15,ca-c1 35.85,e1-d5 '+f'{6+W:.2f},d1-c4 {6+W:.2f}','',
';'.join(['perimetro|Mz. 185e, parc. 7, 8 y 9 (parte)|e1 e2 e3 e4 e5 e6 e7 e8 e9|1440.84','perimetro|Mz. 185d, parc. 7 a 10 (parte)|d1 d2 d3 d4 d5 d6 d7 d8 d9 da db dc|2027.94','perimetro|Mz. 185c, parc. 7, 8 y 9 (parte)|c1 c2 c3 c4 c5 c6 c7 c8 c9 ca|1796.87',
A('e',9,'e1 e2 e7 e8 e9',494.84),A('e',8,'e2 e3 e6 e7',479.5),A('e',7,'e3 e4 e5 e6',466.5),A('d',10,'d1 d2 da db dc',506.77),A('d',9,'d2 d3 d9 da',500),A('d',8,'d3 d4 d8 d9',500),A('d',7,'d4 d5 d6 d7 d8',521.17),A('c',7,'c3 c4 c5 c6 c7',521.17),A('c',8,'c2 c3 c7 c8',500),A('c',9,'c1 c2 c8 c9 ca',775.7)]),rot=-16,wh=None,
t='Laura Blanca Guevara y Pichetto (Blanca Guevara de Guevara Lynch) y María Elena Guevara y Pichetto (María Elena Guevara de Hadcock)',f='nov. 1963',y=1963,pr='Agrim. Manuel María Gómez García',o='Mensura y afectación para la Ruta 7',l='Ruta Nacional 7, entre Francia y San Martín',sup=5265.65,pd=[7024,7025,7026,7011,7012,7013,7014,6988,6989,6990],nm='Circ. I Secc. B Mz. 185e, 185d y 185c (parte)',tipo='Afectación vial',obs='Los remanentes no se dibujan. Plano antecedente: 94-36-1951.')
