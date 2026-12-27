"""Capas de un año en GeoPackage, EPSG:22185. Uso: python3 gpkg.py AAAA salida.gpkg"""
import geopandas as gpd,sys,os
y,o=sys.argv[1:3]; R=f'/home/user/surtecto/mensuras-geodesia-giles/data/{y}/'
if os.path.exists(o): os.remove(o)
for f,l in(('mensuras','mensuras'),('lotes','partes'),('medidas','segun_medidas')):
    g=gpd.read_file(R+f+'.geojson').to_crs(22185); g=g[[c for c in g.columns if g[c].dtype!=object or not g[c].map(lambda x:isinstance(x,(list,dict))).any()]]
    print(l,len(g),'invalidas',(~g.is_valid).sum()); g.to_file(o,layer=f'{l}_{y}',driver='GPKG')
