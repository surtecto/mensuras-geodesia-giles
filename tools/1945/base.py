import json,collections,re
R='/home/user/surtecto/mensuras-geodesia-giles/data/'; A='/home/user/surtecto/atlas-mensuras-giles/descargas/sig/'
d=json.load(open('/tmp/parc.json')); 
json.dump(dict(fuente=d['fuente'],parcelas=[{k:p[k] for k in 'cptsnzg'} for p in d['parcelas']]),open(R+'base/parcelas_2024.json','w'),ensure_ascii=False,separators=(',',':'))
def rd(g,n=6): return [rd(x,n) for x in g] if isinstance(g,list) else round(g,n)
def cp(src,dst,keep):
    g=json.load(open(A+src)); 
    for f in g['features']: f['properties']={k:v for k,v in f['properties'].items() if k in keep}; f['geometry']['coordinates']=rd(f['geometry']['coordinates'])
    print(src,len(g['features']),g['features'][0]['properties']); json.dump(g,open(R+'base/'+dst,'w'),ensure_ascii=False,separators=(',',':'))
cp('varios_catastro1938_parcelas.geojson','catastro_1938.geojson',('guia','dudosa','hoja_titulo','m2_1938','nomenclatura_2024','ha_2024'))
cp('partido_contorno.geojson','contorno.geojson',()); cp('caminos.geojson','caminos.geojson',('anio','tipo','nombre','origen'))
g=json.load(open(A+'mensuras_ahg.geojson')); print(g['features'][0]['properties'])
cp('mensuras_ahg.geojson','mensuras_ahg.geojson',tuple(k for k in g['features'][0]['properties']))
c=collections.Counter(p['y'] for p in json.load(open('/tmp/cadena.json'))['PL']); print(sorted(c.items()))
json.dump(dict(actualizado='2026-12-27',anios=[dict(anio=1945,carpeta='1945',planos=48,faltan=[3,24,25,29,42,53])],inventario={str(k):v for k,v in sorted(c.items())}),open(R+'anios.json','w'),ensure_ascii=False,indent=1)
