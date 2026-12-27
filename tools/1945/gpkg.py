"""Capas 1945 en GeoPackage, EPSG:22185."""
import geopandas as gpd,sys,os
R='/home/user/surtecto/mensuras-geodesia-giles/data/1945/'; o=sys.argv[1]
if os.path.exists(o): os.remove(o)
for f,l in(('mensuras','mensuras_1945'),('lotes','partes_1945'),('medidas','segun_medidas_1945')):
    g=gpd.read_file(R+f+'.geojson').to_crs(22185); g=g[[c for c in g.columns if g[c].dtype!=object or not g[c].map(lambda x:isinstance(x,(list,dict))).any()]]
    print(l,len(g),'invalidas',(~g.is_valid).sum()); g.to_file(o,layer=l,driver='GPKG')
