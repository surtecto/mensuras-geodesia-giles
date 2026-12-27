"""Arma un solo archivo HTML con la web, los datos y los planos adentro. Uso: python3 tools/autonomo.py salida.html"""
import base64, json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
seguro = lambda t: re.sub(r'</(script)', r'<\\/\1', t, flags=re.I)
datos = {str(p.relative_to(R)): json.loads(p.read_text()) for p in sorted((R / 'data').rglob('*json'))}
for p in sorted((R / 'planos').rglob('*.webp')):
    datos[str(p.relative_to(R))] = 'data:image/webp;base64,' + b64(p)
h = (R / 'index.html').read_text()
def css(m):
    p = R / m[1]
    t = p.read_text()
    t = re.sub(r'url\(["\']?(images/[^)"\']+)["\']?\)', lambda u: f"url(data:image/png;base64,{b64(p.parent / u[1])})", t)
    return f'<style>{t}</style>'
h = re.sub(r'<link rel="stylesheet" href="([^"]+)">', css, h)
h = h.replace('href="favicon.svg"', f'href="data:image/svg+xml;base64,{b64(R / "favicon.svg")}"')
extra = ['lib/shp.min.js', 'lib/shpwrite.js']
h = h.replace('<script src="app.js"></script>', ''.join(f'<script src="{e}"></script>' for e in extra) + '<script>window.INCRUSTADO=' + seguro(json.dumps(datos, ensure_ascii=False, separators=(',', ':'))) + '</script><script src="app.js"></script>')
h = re.sub(r'<script src="([^"]+)"></script>', lambda m: '<script>' + seguro((R / m[1]).read_text()) + '</script>', h)
pathlib.Path(sys.argv[1]).write_text(h)
