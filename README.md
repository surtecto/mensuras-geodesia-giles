# Mensuras de Geodesia · San Andrés de Giles

SIG web de las mensuras de la Dirección de Geodesia de la Provincia de Buenos Aires para el partido 94, año por año desde 1945, sobre el parcelario completo de 2024.

**Cargado hasta ahora: 1945.** 48 planos: 36 con ubicación firme, 10 aproximada y 2 sin ubicar (94-14-1945 y 94-16-1945). Faltan en la carpeta de origen los números 3, 24, 25, 29, 42 y 53.

## Método

1. Se leen en cada plano los lados, los ángulos, las superficies, los linderos y los sellos.
2. Con esas medidas se arma el polígono por mínimos cuadrados y se compara su superficie con la escrita.
3. Se busca el lugar por la nomenclatura sellada, la partida (la Guía de Contribución de 1945 sigue siendo el número de partida actual), la esquina, un plano vecino o la forma.
4. Se gira y traslada el polígono, sin deformarlo, a la posición en que más lados caen sobre límites de 2024 con la misma dirección (`refit.py`). En las rutas pesa el borde interior de la franja, que es el límite actual. Los planos vecinos se atan entre sí (43 con 48, 44 con 41, 51 con 50).
5. Se llevan lados y vértices a los de las parcelas 2024 (`ajuste.py`, `final.py`). Donde hoy no hay límite se conserva la forma del plano. `coincide_pct` es la parte del perímetro que queda a menos de 1 m de un límite de 2024 y `mov_max_m` el mayor corrimiento de un vértice.
6. Toda superficie extraída o reservada para rutas, vías y calles se dibuja como parte propia. Control: perímetro menos lotes tiene que dar esas franjas.

| Certeza | Qué quiere decir |
|---|---|
| firme | Un dato identifica el lugar, o la forma es inconfundible, y más de la mitad de sus límites cae sobre límites de 2024 |
| aproximada | El lugar es el correcto o muy probable, pero el calce es más flojo o los límites cambiaron |
| sin ubicar | El plano no trae con qué ubicarlo sin suponer. Va en la lista, sin geometría |

No reemplaza una mensura ni un informe catastral. Los titulares son los que figuran en los planos de 1945.

## Datos

- `data/1945/mensuras.geojson`: perímetros. `lotes.geojson`: partes y franjas afectadas. `medidas.geojson`: los mismos polígonos según las medidas del plano, sin ajustar. `planos.json`: ficha de los 48, incluidos los que no tienen ubicación. Todo en WGS84.
- `data/base/`: parcelas 2024 (comprimidas), límite, catastro urbano c. 1938, caminos y mensuras 1825 a 1923.
- `planos/1945/`: imagen de cada plano.
- `tools/1945/`: medidas transcriptas (`d1.py` a `d5.py`), atributos (`meta.py`) y cálculo. Son los scripts de trabajo, con rutas de la máquina donde se corrieron.

## Cómo se suma un año

1. Crear `data/AAAA/` con `mensuras.geojson`, `lotes.geojson`, `medidas.geojson` y `planos.json`, con los mismos campos que 1945.
2. Poner las imágenes en `planos/AAAA/`.
3. Agregar en `data/anios.json` la línea `{"anio": AAAA, "carpeta": "AAAA", "planos": N, "faltan": []}`.

La línea de tiempo, los filtros y el análisis lo toman solos.

## Uso local

`python3 -m http.server` en esta carpeta y abrir `http://localhost:8000`. `python3 tools/autonomo.py mapa.html` arma un solo archivo que funciona sin servidor.

## Fuentes

Planos: Dirección de Geodesia (PBA). Parcelario 2024: Consulta COU, Municipalidad de San Andrés de Giles. Catastro c. 1938 y mensuras 1825 a 1923: Atlas de Mensuras de Giles. Bibliotecas: Leaflet, Leaflet-Geoman, Turf, proj4js, shpjs, shp-write, togeojson.

Juan Patricio Addesso · Surtectura
