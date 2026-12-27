"""python3 revisa.py 1946 a b: controla lados, angulos y superficies de lo transcripto."""
import sys,importlib; sys.path[:0]=['/home/user/work/s']; from chk import *
def prueba(k,q):
    X,ps,rs=build(q); bad=[(a,L,d) for a,L,d in rs if abs(d)>max(.4,L*.004)]; ba=[]
    for a,b,c,g in q['a']:
        u,w=X[a]-X[b],X[c]-X[b]; t=abs(math.degrees(math.atan2(u[0]*w[1]-u[1]*w[0],u@w))); g=dms(g); g=360-g if g>180 else g
        if abs(t-g)>.6: ba.append((a+b+c,round(g,2),round(t-g,2)))
    print(k,'LADOS',bad or 'ok','ANG',ba or 'ok'); print('   ',' '.join(f"{t[0]}:{l[:9]}:{g.area:.0f}{'' if not s else f'({(g.area/s-1)*100:+.1f}%)'}{'' if g.is_valid else '!INV'}" for t,l,g,s in ps))
if __name__=='__main__':
    for m in sys.argv[2:]:
        for k,q in importlib.import_module(f't{sys.argv[1]}.{m}').P.items(): prueba(k,q)
