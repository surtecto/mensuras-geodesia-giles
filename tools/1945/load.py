import json,geopandas as gpd
from shapely.geometry import Polygon
from shapely.validation import make_valid
def load():
    d=json.load(open('/tmp/parc.json')); rows=[]
    for i,p in enumerate(d['parcelas']):
        rs=[]
        for poly in p['g']:
            # g: list of rings (or polys)
            r=poly if isinstance(poly[0],(int,float)) else None
            rings=[poly] if r else poly
            pr=[]
            for a in rings:
                x,y=a[0],a[1]; pts=[(x/1e6,y/1e6)]
                for j in range(2,len(a),2): x+=a[j];y+=a[j+1]; pts.append((x/1e6,y/1e6))
                pr.append(pts)
            rs.append(Polygon(pr[0],pr[1:]))
        from shapely.geometry import MultiPolygon
        g=rs[0] if len(rs)==1 else MultiPolygon(rs)
        n=p['n']; rows.append(dict(i=i,c=p['c'],p=p['p'],t=p['t'],s=p['s'],ci=n[0],se=n[1],ch=n[2],qt=n[3],fr=n[4],mz=n[5],pa=n[6],geometry=g))
    G=gpd.GeoDataFrame(rows,crs=4326).to_crs(22185); G['geometry']=G.geometry.apply(make_valid); G['A']=G.area
    return G
if __name__=='__main__':
    G=load(); G.to_pickle('G.pkl'); print(len(G),(G.A/G.s.clip(lower=1)).describe()); print(G.head(3).drop(columns='geometry'))
