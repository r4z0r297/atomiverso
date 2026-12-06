# Control de calidad antes de publicar. Uso:
#   py _build/calidad.py            -> revisa enlaces internos, SEO y contenido
#   py _build/calidad.py --externos -> además comprueba que las fuentes externas responden
# Devuelve código 1 si hay errores: no publiques hasta que salga «TODO CORRECTO».
import os, re, sys, json, glob, html
from collections import Counter
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
sys.path.insert(0, '_build')
from config import SITE
sys.stdout.reconfigure(encoding="utf-8")

ERR, AVISO = [], []
def err(p, m): ERR.append(f'✗ {p}: {m}')
def aviso(p, m): AVISO.append(f'! {p}: {m}')

def texto(s):
    s = re.sub(r'<(script|style|header|footer|nav)[^>]*>.*?</\1>', ' ', s, flags=re.S)
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s))).strip()

def existe(ruta):
    ruta = ruta.split('#')[0].split('?')[0]
    if ruta == '' or ruta == '/': return os.path.exists('index.html')
    local = ruta.lstrip('/')
    return os.path.isfile(local) or os.path.isfile(os.path.join(local, 'index.html'))

paginas = [p for p in glob.glob('**/*.html', recursive=True) if not p.startswith('_build')]
titulos, descs, externos = Counter(), Counter(), set()
for p in paginas:
    s = open(p, encoding='utf-8').read(); rel = '/' + p.replace('\\', '/').replace('index.html', '')
    t = re.search(r'<title>(.*?)</title>', s); d = re.search(r'<meta name="description" content="([^"]*)"', s)
    if not t: err(rel, 'sin <title>')
    else:
        titulos[t.group(1)] += 1
        if len(html.unescape(t.group(1))) > 70: aviso(rel, f'título largo ({len(html.unescape(t.group(1)))} caracteres)')
    if not d: err(rel, 'sin meta description')
    else:
        descs[d.group(1)] += 1; n = len(html.unescape(d.group(1)))
        if not 70 <= n <= 165: aviso(rel, f'description de {n} caracteres (ideal 70–165)')
    if p != '404.html' and 'rel="canonical"' not in s: err(rel, 'sin canonical')
    if len(re.findall(r'<h1[\s>]', s)) != 1: err(rel, f'{len(re.findall(r"<h1[\\s>]", s))} etiquetas h1 (debe haber 1)')
    if 'name="viewport"' not in s: err(rel, 'sin meta viewport (móvil)')
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: json.loads(m)
        except Exception as e: err(rel, f'JSON-LD inválido: {e}')
    for img in re.findall(r'<img\b[^>]*>', s):
        if 'alt=' not in img: err(rel, 'imagen sin alt')
    for href in re.findall(r'(?:href|src)="([^"]+)"', s):
        if href.startswith(('http://', 'https://')):
            if urlparse(SITE['domain']).netloc not in href and 'googlesyndication' not in href and 'amazon.es' not in href: externos.add(href)
        elif href.startswith('/'):
            if not existe(href): err(rel, f'enlace interno roto: {href}')
        elif href.startswith(('mailto:', '#', 'tel:')): pass
        else: aviso(rel, f'enlace relativo: {href}')
    for a in re.findall(r'<a [^>]*href="https://www\.amazon\.es[^"]*"[^>]*>', s):
        if 'sponsored' not in a: err(rel, 'enlace de afiliado sin rel="sponsored"')
    palabras = len(texto(s).split())
    if any(x in rel for x in SITE.get('secciones_contenido', ('/guias/', '/elementos/', '/moleculas/', '/herramientas/'))) and rel.count('/') >= 3 and palabras < 300:
        err(rel, f'contenido fino: {palabras} palabras (mínimo 300)')
    if 'example.com' in s or 'contacto@example' in s: aviso(rel, 'contiene un dato de ejemplo (example.com)')

for t, n in titulos.items():
    if n > 1: err('SEO', f'título repetido {n} veces: {html.unescape(t)}')
for d, n in descs.items():
    if n > 1: err('SEO', f'description repetida {n} veces')

# Sitemap: todas sus URLs deben existir
for loc in re.findall(r'<loc>([^<]+)</loc>', open('sitemap.xml', encoding='utf-8').read()):
    if not existe(urlparse(loc).path): err('sitemap', f'URL inexistente: {loc}')

PUBLICAR = '--publicar' in sys.argv
for campo in ('titular', 'nif', 'domicilio'):
    if not SITE.get(campo):
        (err if PUBLICAR else aviso)('legal', f'falta «{campo}» en config.py (obligatorio por la LSSI antes de publicar)')
for p in paginas:
    s = open(p, encoding='utf-8').read()
    if '[PENDIENTE' in s: (err if PUBLICAR else aviso)('legal', f'{p} contiene datos [PENDIENTE]')
    for tag in re.findall(r'<(?:script|link|img|iframe)[^>]*>', s):
        m = re.search(r'(?:src|href)="(https?://[^"]+)"', tag)
        if not m or 'rel="canonical"' in tag: continue
        ext = m.group(1)
        if 'googlesyndication' not in ext: err('privacidad', f'{p} carga un recurso de terceros (envía la IP del visitante): {ext}')
# ---------- Monetización ----------
if SITE.get('adsense'):
    pub = SITE['adsense'].replace('ca-', '')
    if not os.path.exists('ads.txt') or pub not in open('ads.txt', encoding='utf-8').read(): err('adsense', 'falta ads.txt con tu ID de editor')
    for p in paginas:
        if p != '404.html' and 'adsbygoogle.js?client=' + SITE['adsense'] not in open(p, encoding='utf-8').read(): err('adsense', f'{p} no carga el script de AdSense')
    if 'consentimiento' not in open('cookies/index.html', encoding='utf-8').read(): err('adsense', 'la política de cookies no explica el consentimiento')
    aviso('adsense', 'recuerda: AdSense → Privacidad y mensajes → activa el mensaje del RGPD (consentimiento en Europa)')
if SITE.get('amazon_tag'):
    for p in paginas:
        for a in re.findall(r'<a [^>]*href="https://www\.amazon\.es[^"]*"[^>]*>', open(p, encoding='utf-8').read()):
            if 'tag=' + SITE['amazon_tag'] not in a: err('afiliados', f'{p}: enlace de Amazon sin tu ID')
    if 'En calidad de Afiliado de Amazon' not in open('aviso-legal/index.html', encoding='utf-8').read(): err('afiliados', 'falta la frase obligatoria de Amazon en el aviso legal')
tienda = any((SITE.get('tienda') or {}).values())
if tienda and not os.path.exists('tienda/index.html'): err('tienda', 'hay enlaces de compra pero no se ha generado /tienda/')
for raiz, _, fs in os.walk('.'):
    if raiz.startswith(('.' + os.sep + '.git', './.git')): continue
    for f in fs:
        if f.lower().endswith('.pdf'): err('tienda', f'hay un PDF dentro de la web ({os.path.join(raiz, f)}): los productos de pago deben estar fuera del repositorio')
if SITE.get('usa_afiliados') and not SITE['amazon_tag']: aviso('config', 'amazon_tag vacío: los enlaces a Amazon no generarán comisión')
if 'kitestudiante.es' in SITE['email'] and SITE['email'].startswith('contacto@'): aviso('config', f'revisa que el correo {SITE["email"]} exista de verdad')

if '--externos' in sys.argv:
    def comprobar(u):
        for metodo in ('HEAD', 'GET'):
            try:
                r = urlopen(Request(u, method=metodo, headers={'User-Agent': 'Mozilla/5.0 (verificador de enlaces)'}), timeout=15)
                return u, r.status
            except Exception as e:
                code = getattr(e, 'code', None)
                if code in (403, 429): return u, code  # la web existe pero bloquea robots
                last = code or type(e).__name__
        import shutil, subprocess
        if shutil.which('curl'):
            try:
                r = subprocess.run(['curl', '-s', '-o', os.devnull, '-w', '%{http_code}', '-L', '-m', '20', '-A', 'Mozilla/5.0', u], capture_output=True, text=True)
                if r.stdout.strip().isdigit(): return u, int(r.stdout.strip())
            except Exception: pass
        return u, last
    with ThreadPoolExecutor(8) as ex:
        for u, st in ex.map(comprobar, sorted(externos)):
            if st in (403, 429): aviso('fuente', f'{st} (bloquea comprobaciones automáticas, revisar a mano): {u}')
            elif st != 200: err('fuente', f'{st}: {u}')
    print(f'Fuentes externas comprobadas: {len(externos)}')

print(f'Páginas revisadas: {len(paginas)}')
for a in AVISO: print(a)
for e in ERR: print(e)
print('\nTODO CORRECTO ✓' if not ERR else f'\n{len(ERR)} ERRORES: corrígelos antes de publicar')
sys.exit(1 if ERR else 0)
