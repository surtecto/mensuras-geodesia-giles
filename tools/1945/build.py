import sys,json,pickle,math,os; sys.path.insert(0,'/home/user/work/s')
from engine import *; import meta,d1,d2,d3,d4,d5
from pyproj import Transformer
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R='/home/user/surtecto/mensuras-geodesia-giles/'
TR=Transformer.from_crs(22185,4326,always_xy=True)
AJ=pickle.load(open('aj.pkl','rb')); RG=pickle.load(open('rig.pkl','rb')); F={n:dict(polys=o['P'],verts=o['V'],**{k:o[k] for k in('coinc','coinc_tol','cper','cper2','mov_max','mov_med')}) for n,o in AJ.items()}; cad={p['n']:p for p in json.load(open('/tmp/cadena.json'))['PL'] if p['y']==1945}
D={}; DM={}
for m in (d1,d2,d3,d4,d5):
    for k,v in m.P.items(): D[k]=v; DM[k]=m.__name__
def ll(g,nd=7):
    def ring(r): 
        x,y=TR.transform(*zip(*r.coords)); return [[round(a,nd),round(b,nd)] for a,b in zip(x,y)]
    g=g.buffer(-.02,join_style=2).buffer(.02,join_style=2).simplify(.02)  # saca espinas de milimetros
    ps=[g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.area>.5]
    c=[[ring(p.exterior)]+[ring(h) for h in p.interiors] for p in ps]
    return dict(type='Polygon',coordinates=c[0]) if len(c)==1 else dict(type='MultiPolygon',coordinates=c)
def nom(q):
    s=f'Circ. {q.ci}'
    for a,b in (('se','Secc.'),('ch','Ch.'),('qt','Qta.'),('fr','Fr.'),('mz','Mz.'),('pa','Parc.')):
        if getattr(q,a): s+=f' {b} {getattr(q,a)}'
    return s
# --- fraccion de imagen de cada vertice (para superponer el plano escaneado)
CR={9:(0,.33,1,.97),10:(0,.38,1,.84),11:(0,.45,1,.85),12:(0,.44,1,.86),15:(0,.45,1,.85),18:(0,.35,1,.92),23:(.1,.4,1,.92),8:(0,.33,1,.9)}
MON=[[9,10,11,12],[15,18,23,8]]
def frac(k,W,H):
    v=D[k].get('v'); 
    if k in (46,): v=dict(A=(1230,371),B=(1259,461),C=(1311,440),F=(1313,667),G=(1313,812),H=(1126,902),J=(1079,957),K=(931,981),L=(822,991),M=(322,973),N=(327,765),O=(590,740),P=(732,663),Q=(821,583),R=(972,604),S=(1082,531)); s=1500/max(W,H); return {a:(x/s/W,y/s/H) for a,(x,y) in v.items()}
    if k==26: v=dict(A=(778,688),B=(966,66),C=(612,65),D=(611,256),E=(292,254),F=(290,661),G=(433,663),H=(433,688),P=(541,404),O=(858,404)); s=1200/max(W,H); return {a:(x/s/W,y/s/H) for a,(x,y) in v.items()}
    if k==1: return None
    if k==49:
        v={'144':(285,71),'145':(306,71),'146':(446,71),'142':(285,183),'141':(446,183),'139':(537,184),'131':(285,295),'132':(446,296)}; s=1000/W; return None
    v={a:p for a,p in v.items() if not (a[0]=='r' and a[1:].isdigit())}
    if k in CR:
        n=[i for i,l in enumerate(MON) if k in l][0]; L=MON[n]; i=L.index(k); f=CR[k]
        def hh(q): w,h=Image.open(f'planos/94-{q:03d}-1945.png').size; g=CR[q]; cw=int(g[2]*w)-int(g[0]*w); ch=int(g[3]*h)-int(g[1]*h); return int(ch*990/cw)
        ox=1000*(i%2); oy=0 if i<2 else max(hh(L[0]),hh(L[1]))+10; cw=(f[2]-f[0])*W; s=990/cw
        return {a:((x-ox)/s/W+f[0],(y-oy)/s/H+f[1]) for a,(x,y) in v.items()}
    if DM[k]=='d5':
        ox={27:0,33:590,34:1192,36:1779-1683,38:2367-1683}[k]; s=(1000 if k!=38 else 1000)/max(W,H); return {a:((x-ox)/s/W,y/s/H) for a,(x,y) in v.items()}
    if k==45: s=1
    elif k==54: s=1
    elif k==47: return {a:(.22+x/1000*.58,.44+y/476*.16) for a,(x,y) in v.items()}
    elif DM[k]=='d1': s=min(1,2000/max(W,H))
    elif DM[k]=='d2': s=1300/max(W,H)
    elif k==51: s=1000/max(W,H)
    else: s=1200/max(W,H)
    return {a:(x/s/W,y/s/H) for a,(x,y) in v.items()}
per=[];lot=[];med_=[];NOTA={7:'Afectado por caminos según el plano: 9 ha 62 a 45 ca en la fracción I y 7 ha 41 a 17 ca en la II.',13:'Superficie afectada según el plano: 11 ha 73 a 51 ca, sin contar la ruta de 30 m que ya existía.'};pl=[];geo={}
for n in sorted(meta.M):
    a=meta.M[n]; im=Image.open(f'planos/94-{n:03d}-1945.png'); W,H=im.size
    fn=f'planos/1945/94-{n:03d}-1945.webp'
    if not os.path.exists(R+fn):
        g=im.convert('L'); s=min(1,2200/max(W,H)); g=g.resize((int(W*s),int(H*s)),Image.LANCZOS) if s<1 else g; g.save(R+fn,quality=60,method=4)
    base=dict(id=f'94-{n}-1945',anio=1945,**{k:v for k,v in a.items()},drive='https://drive.google.com/file/d/'+cad[f'94-{n}-1945']['g']+'/view',imagen=fn,img_w=W,img_h=H)
    if n in F and n not in meta.SIN:
        f=F[n]; ps=[p for t,l,p,z in f['polys'] if t=='perimetro']; o=ps[0] if len(ps)==1 else unary_union(ps); size=math.sqrt(o.area); sim=max(f['coinc_tol'],f['cper2'])
        cert='firme' if sim>=.55 and n not in (1,49,50,51) else 'aproximada'
        inter=[]
        for q in G.iloc[SI.query(o,predicate='intersects')].itertuples():
            A=q.geometry.intersection(o).area
            if A>.5*q.A or A>.04*o.area: inter.append(dict(nom=nom(q),partida='094'+str(q.p).zfill(6),m2=round(q.A,1),pct=round(100*A/q.A)))
        inter.sort(key=lambda z:-z['m2']*z['pct'])
        A_=sum(p.area for t,l,p,s in f['polys'] if t=='lote')
        nl=sum(t=='lote' for t,*_ in f['polys']); decl=f['polys'][0][3]
        base.update(certeza=cert,metodo=meta.U[n],coincide_pct=round(100*f['cper']),mov_max_m=round(f['mov_max'],1),sup_dibujada_m2=round(o.area,1),dif_sup_pct=None if not a['sup_m2'] else round(100*(o.area/a['sup_m2']-1),2) if n!=1 else None,lotes=nl,parcelas_2024=len(inter))
        lbl=o.representative_point(); base['centro']=[round(z,6) for z in TR.transform(lbl.x,lbl.y)]
        if n in NOTA: base['obs']=(base['obs']+' '+NOTA[n]).strip()
        rg=[g for t,l,g,z in RG[n][0] if t!='vecino51']; med_+=[dict(type='Feature',id=f"{base['id']}-m{i}",properties=dict(mensura=base['id'],n=n,anio=1945,tipo=t,nombre=l,sup_dibujada_m2=round(g.area,1)),geometry=ll(g)) for i,(t,l,g,z) in enumerate(RG[n][0]) if t!='vecino51']
        per.append(dict(type='Feature',id=base['id'],properties=base|{'nom_2024':'; '.join(i['nom'] for i in inter[:12])},geometry=ll(o)))
        for i,(t,l,p,s) in enumerate(f['polys'][1:]):
            if t in('vecino51','perimetro'): continue
            if t=='afectada' and l in('','a','b'): l='Ruta 7'+(', franja '+l if l else '')
            lot.append(dict(type='Feature',id=f"{base['id']}-{i+1}",properties=dict(mensura=base['id'],n=n,anio=1945,tipo=t,nombre=l,sup_plano_m2=s,sup_dibujada_m2=round(p.area,1),certeza=cert),geometry=ll(p)))
        base=base|{'parcelas_2024_lista':inter}
        fr=frac(n,W,H)
        if fr:
            ks=[k for k in fr if k in f['verts']]; X=np.array([fr[k] for k in ks]); Y=np.array([f['verts'][k] for k in ks]); s=np.array([W,H]); Xp=X*s
            # semejanza (sin deformar el plano)
            x=Xp*np.array([1,-1]); mx,my=x.mean(0),Y.mean(0); U=x-mx;V=Y-my; c=(U*V).sum()/(U**2).sum(); d=(U[:,0]*V[:,1]-U[:,1]*V[:,0]).sum()/(U**2).sum(); M=np.array([[c,-d],[d,c]])
            res=np.sqrt((((U@M.T)-V)**2).sum(1).mean())/size
            tf=lambda q:(np.array(q)*np.array([1,-1])-mx)@M.T+my
            co=[tf((0,0)),tf((W,0)),tf((0,H))]
            print(n,'georref err',round(100*res,2),'%',cert)
            if res<.045: base['georef']=[[round(z,7) for z in TR.transform(*q)][::-1] for q in co]; base['georef_error_m']=round(res*size,1)
        else: print(n,'sin georref',cert)
    else: base.update(certeza='sin ubicar',motivo=meta.SIN[n],lotes=sum(p[0]=='lote' for p in D[n]['polys']))
    # croquis local
    pl.append(base)
json.dump(dict(type='FeatureCollection',name='mensuras_1945',features=per),open(R+'data/1945/mensuras.geojson','w'),ensure_ascii=False,separators=(',',':'))
json.dump(dict(type='FeatureCollection',name='lotes_1945',features=lot),open(R+'data/1945/lotes.geojson','w'),ensure_ascii=False,separators=(',',':'))
json.dump(dict(type='FeatureCollection',name='medidas_1945',features=med_),open(R+'data/1945/medidas.geojson','w'),ensure_ascii=False,separators=(',',':'))
json.dump(pl,open(R+'data/1945/planos.json','w'),ensure_ascii=False,separators=(',',':'))
from collections import Counter; print(Counter(p['certeza'] for p in pl),len(per),len(lot),'georef',sum('georef' in p for p in pl))
for p in pl: 
    if p.get('dif_sup_pct') is not None and abs(p['dif_sup_pct'])>1: print('sup',p['n'],p['dif_sup_pct'],p['sup_m2'],p['sup_dibujada_m2'])
