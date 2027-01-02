"""Paso 3 para cualquier año: python3 publicar.py 1946
Con las fichas (tAAAA), los ajustes (aj.pkl) y dudasAAAA.json escribe data/AAAA, planos/AAAA y la linea de anios.json."""
import sys,json,pickle,math,os; sys.path.insert(0,'/home/user/work/s')
from engine import *; from ubicar import cargar,G as _g
from pyproj import Transformer
from PIL import Image
from collections import Counter
import datetime
Image.MAX_IMAGE_PIXELS=None
y=sys.argv[1]; RESERVA=int(y)>=1970 # años con titulares que pueden vivir: la web publica no lleva nombre, imagen ni enlace al plano, hasta que Juan decida
R='/home/user/surtecto/mensuras-geodesia-giles/'; W=f'/home/user/work/{y}/'; TR=Transformer.from_crs(22185,4326,always_xy=True)
D=cargar(y); AJ=pickle.load(open(W+'aj.pkl','rb')); U=pickle.load(open(W+'ubi.pkl','rb')); cad={p['n']:p for p in json.load(open('/tmp/cadena.json'))['PL'] if p['y']==int(y)}
f=f'/home/user/work/s/dudas{y}.json'; Q=json.load(open(f)) if os.path.exists(f) else dict(cert={},obs={},sin={})
for _k in ('cert','obs','sin'): Q.setdefault(_k,{})
MET={'nomenclatura':'Nomenclatura catastral sellada en el plano','partida':'Partida (Guía de Contribución) anotada en el plano','parcela, otra circ.':'Número de parcela sellado en el plano; la circunscripción cambió'}
for d in('data',)+(() if RESERVA else ('planos',)): os.makedirs(R+f'{d}/{y}',exist_ok=True)
def ll(g,nd=7):
    def ring(r):
        x,z=TR.transform(*zip(*r.coords)); return [[round(a,nd),round(b,nd)] for a,b in zip(x,z)]
    g=g.buffer(-.02,join_style=2).buffer(.02,join_style=2).simplify(.02); ps=[g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.area>.5]
    c=[[ring(p.exterior)]+[ring(h) for h in p.interiors] for p in ps]; return dict(type='Polygon',coordinates=c[0]) if len(c)==1 else dict(type='MultiPolygon',coordinates=c)
def nom(q): return f'Circ. {q.ci}'+''.join(f' {b} {getattr(q,a)}' for a,b in(('se','Secc.'),('ch','Ch.'),('qt','Qta.'),('fr','Fr.'),('mz','Mz.'),('pa','Parc.')) if getattr(q,a))
def tipo(t,l): return ('afectada',l or 'Ochava') if t=='ochava' else (t,l)
per=[];lot=[];med=[];pl=[]
for n in sorted(D):
    q=D[n]; k=q['ficha']; im=Image.open(f'/home/user/work/planos/94-{n:03d}-{y}.png'); w,h=im.size; fn=f'planos/{y}/94-{n:03d}-{y}.webp'
    if not RESERVA and not os.path.exists(R+fn):
        g=im.convert('L'); s=min(1,2200/max(w,h)); g=g.resize((int(w*s),int(h*s)),Image.LANCZOS) if s<1 else g; g.save(R+fn,quality=60,method=4)
    a=dict(n=n,fecha=k.get('f',''),anio_plano=k.get('y'),titular='' if RESERVA else k.get('t',''),profesional=k.get('pr',''),objeto=k.get('o',''),lugar=k.get('l',''),sup_m2=k.get('sup'),partidas_plano=k.get('pd',[]),nomencla_plano=k.get('nm',''),tipo=k.get('tipo','Otra'),obs=' '.join(filter(None,(k.get('obs'),Q['obs'].get(str(n)),Q['cert'].get(str(n))))))
    if RESERVA:
        import re; a['obs']=re.sub(r'[^.]*\ba nombre de\b[^.]*\.\s*','',a['obs']).strip() # las notas tampoco llevan dueños
    base=dict(id=f'94-{n}-{y}',anio=int(y),**a,drive=None if RESERVA else 'https://drive.google.com/file/d/'+cad[f'94-{n}-{y}']['g']+'/view',imagen=None if RESERVA else fn,img_w=w,img_h=h)
    if RESERVA: base['reservado']=True
    if str(n) in Q['sin'] or n not in AJ:
        base.update(certeza='sin ubicar',motivo=Q['sin'][str(n)],lotes=sum(p[0]=='lote' for p in q['polys'])); pl.append(base); continue
    J=AJ[n]; JP=J['P'] if len(J['P'])!=len(U[n][0]['P']) else [p if p[2].area>.2*r[2].area else (*p[:2],r[2],p[3]) for p,r in zip(J['P'],U[n][0]['P'])] # una parte minima que el ajuste aplasta queda como en el plano
    P=[(*tipo(t,l),g,s) for t,l,g,s in JP if t!='contexto']; RG=[(*tipo(t,l),g) for t,l,g,s in U[n][0]['P'] if t!='contexto']
    o=unary_union([g.buffer(0) for t,l,g,s in P if t=='perimetro']); size=math.sqrt(o.area); cert='firme' if max(J['coinc_tol'],J['cper2'])>=.55 and str(n) not in Q['cert'] else 'aproximada'; m=U[n][0]['metodo']; inter=[]
    for z in G.iloc[SI.query(o,predicate='intersects')].itertuples():
        A=z.geometry.intersection(o).area
        if A>.5*z.A or A>.04*o.area: inter.append(dict(nom=nom(z),partida='094'+str(z.p).zfill(6),m2=round(z.A,1),pct=round(100*A/z.A)))
    inter.sort(key=lambda z:-z['m2']*z['pct']); d=None if not a['sup_m2'] else round(100*(o.area/a['sup_m2']-1),2)
    if d is not None and abs(d)>9: print('OJO superficie',n,d,a['sup_m2'],round(o.area),k.get('obs','')[:80]); d=None
    c=o.representative_point(); base.update(certeza=cert,metodo=MET.get(m,m),coincide_pct=round(100*J['cper']),mov_max_m=round(J['mov_max'],1),sup_dibujada_m2=round(o.area,1),dif_sup_pct=d,lotes=sum(t=='lote' for t,*_ in P),parcelas_2024=len(inter),centro=[round(z,6) for z in TR.transform(c.x,c.y)])
    med+=[dict(type='Feature',id=f"{base['id']}-m{i}",properties=dict(mensura=base['id'],n=n,anio=int(y),tipo=t,nombre=l,sup_dibujada_m2=round(g.area,1)),geometry=ll(g)) for i,(t,l,g) in enumerate(RG)]
    per.append(dict(type='Feature',id=base['id'],properties=base|{'nom_2024':'; '.join(i['nom'] for i in inter[:12])},geometry=ll(o)))
    lot+=[dict(type='Feature',id=f"{base['id']}-{i}",properties=dict(mensura=base['id'],n=n,anio=int(y),tipo=t,nombre=l,sup_plano_m2=s,sup_dibujada_m2=round(g.area,1),certeza=cert),geometry=ll(g)) for i,(t,l,g,s) in enumerate(P) if t!='perimetro']
    base=base|{'parcelas_2024_lista':inter}
    if 'de' not in q and not RESERVA: # plano escaneado sobre el mapa: semejanza entre los vertices del dibujo y los del poligono
        e=w/q['wh'][0] if q['wh'] else 1; ks=[v for v in q['v'] if v in J['V']]; x=np.array([q['v'][v] for v in ks],float)*e*[1,-1]; Y=np.array([J['V'][v] for v in ks]); mx,my=x.mean(0),Y.mean(0); A,B=x-mx,Y-my; t=(A**2).sum(); c1,c2=(A*B).sum()/t,(A[:,0]*B[:,1]-A[:,1]*B[:,0]).sum()/t; M=np.array([[c1,-c2],[c2,c1]]); res=np.sqrt((((A@M.T)-B)**2).sum(1).mean())
        if res<.045*size and not(not q['wh'] and abs(math.hypot(c1,c2)-1)<.03): base['georef']=[[round(z,7) for z in TR.transform(*((np.array(p)*[1,-1]-mx)@M.T+my))][::-1] for p in((0,0),(w,0),(0,h))]; base['georef_error_m']=round(res,1)
        else: print('sin superponer',n,round(100*res/size,1),'%')
    pl.append(base)
def esc(n,o): json.dump(o,open(R+f'data/{y}/{n}','w'),default=lambda x:x.tolist(),ensure_ascii=False,separators=(',',':'))
for a,b in(('mensuras',per),('lotes',lot),('medidas',med)): esc(a+'.geojson',dict(type='FeatureCollection',name=f'{a}_{y}',features=b))
esc('planos.json',pl); f=R+'data/anios.json'; A=json.load(open(f)); A['anios']=sorted([a for a in A['anios'] if a['anio']!=int(y)]+[dict(anio=int(y),carpeta=y,planos=len(pl),faltan=[i for i in range(1,max(D)+1) if i not in D])],key=lambda a:a['anio']); A['actualizado']=str(datetime.date.today()); json.dump(A,open(f,'w'),ensure_ascii=False,indent=1)
print(Counter(p['certeza'] for p in pl),len(per),len(lot),'superponibles',sum('georef' in p for p in pl)); print('aproximadas',[p['n'] for p in pl if p['certeza']=='aproximada']); print('afectadas',sum(z['properties']['tipo']=='afectada' for z in lot),Counter(p['tipo'] for p in pl))
