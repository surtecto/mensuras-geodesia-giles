"""Formato corto para transcribir planos. Sirve para cualquier anio.
p(n, 'A x y,B x y', 'A-B 100,...', 'A-B-C 90 05', 'lote|1|A B C D|sup;afectada|Ruta|...', rot=, col='A-B-C', wh=(ancho,alto de la imagen leida), **ficha)
rot: giro antihorario que hay que darle al dibujo para que el norte quede arriba."""
CA='Agrim. Oscar V. Caminos'; CT='Ing. Victorio M. Cataldi (Vialidad Nacional)'; MA='Ing. Máximo E. Mantel (Vialidad Nacional)'; DV='Agrim. Daniel S. Achával (Dirección de Vialidad de Buenos Aires)'
D='División'; V='Afectación vial'; O='Otra'
def nuevo():
    P={}
    def p(n,v,s,a,polys,rot=None,col='',wh=None,wp=None,**f):
        q=dict(v={},s=[],a=[],col=[],polys=[],rot=rot,wh=wh,ficha=f)
        for t in v.replace('\n',' ').split(','):
            k,x,y=t.split(); q['v'][k]=(float(x),float(y))
        for t in filter(None,(t.strip() for t in s.replace('\n',' ').split(','))):
            k,l=t.split(); q['s'].append((*k.split('-'),float(l)))
        for t in filter(None,(t.strip() for t in a.split(','))): k,g=t.split(' ',1); q['a'].append((*k.split('-'),g))
        for t in filter(None,(t.strip() for t in col.split(','))):
            k=t.split('-'); q['col']+=[(k[0],m,k[-1]) for m in k[1:-1]]
        for t in filter(None,(t.strip() for t in polys.replace('\n',' ').split(';'))):
            tp,l,vs,sup=t.split('|'); q['polys'].append((tp,l,vs.split(),float(sup) if sup.strip() else None))
        if wp: q['wp']=wp
        assert not {x for t in q['polys'] for x in t[2]}-set(q['v']),(n,{x for t in q['polys'] for x in t[2]}-set(q['v']))
        P[n]=q
    return P,p
