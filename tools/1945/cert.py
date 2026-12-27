import sys; sys.path.insert(0,'/home/user/work/s')
from ajuste import *
O=pickle.load(open('/home/user/work/aj.pkl','rb')); R=pickle.load(open('/home/user/work/rig.pkl','rb'))
for n in sorted(O):
    o=unary_union([g.buffer(.05) for t,l,g,s in O[n]['P']]).buffer(-.05).simplify(.05); rg=unary_union([g for t,l,g,s in R[n][0]]).buffer(0)
    q=G.iloc[SI.query(o.buffer(60))]; ref=unary_union([z.boundary for z in q.geometry]); b=o.boundary
    c1=b.intersection(ref.buffer(1)).length/b.length; c2=b.intersection(ref.buffer(O[n]['tol']*1.5)).length/b.length; O[n]['cper']=c1; O[n]['cper2']=c2
    print(n,'perim en limite 1m %.0f%%'%(c1*100),'a tol*1.5 %.0f%%'%(c2*100),'iou rigido %.3f'%(o.intersection(rg).area/o.union(rg).area),'size',round(O[n]['size']))
pickle.dump(O,open('/home/user/work/aj.pkl','wb'))
