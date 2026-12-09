# Descarga retratos de los descubridores desde Wikimedia Commons, SOLO si la licencia es libre
# (dominio público, CC0, CC BY o CC BY-SA), y guarda el crédito para mostrarlo en la web.
# Uso: py _build/retratos.py   (se puede repetir: no vuelve a descargar lo que ya existe)
import json, os, re, subprocess, sys, html, urllib.parse, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
sys.path.insert(0, '_build'); sys.stdout.reconfigure(encoding='utf-8')
from historia import H, FOTO
DIR = 'assets/retratos'; os.makedirs(DIR, exist_ok=True)
CRED = '_build/datos/retratos.json'
creditos = json.load(open(CRED, encoding='utf-8')) if os.path.exists(CRED) else {}
UA = 'AtomiversoBot/1.0 (divulgacion; contacto en la web)'

def get(url):
    r = subprocess.run(['curl', '-s', '-L', '-m', '40', '-A', UA, url], capture_output=True)
    return r.stdout
def api(base, **p):
    p.update(format='json', formatversion='2')
    for intento in range(4):
        time.sleep(1.2 + intento * 3)  # respetar los límites de Wikimedia
        try: return json.loads(get(base + '?' + urllib.parse.urlencode(p)) or b'{}')
        except json.JSONDecodeError: continue
    return {}
def limpio(t): return html.unescape(re.sub(r'<[^>]+>', '', t or '')).strip()
def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

# Revisadas a mano: no son retratos de la persona (grabado de instrumentos / otro santo)
EXCLUIR = {'adair-crawford', 'albertus-magnus', 'bernard-courtois', 'curie-institute-paris'}
LIBRES = ('public domain', 'pd', 'cc0', 'fal', 'free art', 'cc by', 'cc-by', 'cc by-sa', 'cc-by-sa')
personas = {wt: n for e in H.values() for n, wt in e['quien']}
for sim, (pie, wt) in FOTO.items(): personas[wt] = pie
ok = no = 0
for wt, nombre in sorted(personas.items()):
    s = slug(wt); destino = f'{DIR}/{s}.jpg'
    if s in EXCLUIR: print('· excluida tras revisión manual:', nombre); continue
    if s in creditos and os.path.exists(destino): ok += 1; continue
    pg = api('https://en.wikipedia.org/w/api.php', action='query', prop='pageimages', piprop='name', titles=wt, redirects=1)
    pages = pg.get('query', {}).get('pages', [])
    fichero = pages[0].get('pageimage') if pages else None
    if not fichero: print('· sin imagen:', nombre); no += 1; continue
    ii = api('https://commons.wikimedia.org/w/api.php', action='query', prop='imageinfo', titles='File:' + fichero, iiprop='url|extmetadata', iiurlwidth=320)
    ip = ii.get('query', {}).get('pages', [{}])[0].get('imageinfo', [None])[0]
    if not ip: print('· no está en Commons (posible uso no libre):', nombre); no += 1; continue
    md = ip.get('extmetadata', {})
    lic = limpio(md.get('LicenseShortName', {}).get('value', ''))
    if not lic.lower().startswith(LIBRES) and 'public domain' not in lic.lower():
        print(f'· licencia no libre ({lic}):', nombre); no += 1; continue
    datos = get(ip['thumburl'])
    if len(datos) < 2000: print('· descarga fallida:', nombre); no += 1; continue
    open(destino, 'wb').write(datos)
    creditos[s] = dict(nombre=nombre, wiki=wt, licencia=lic, autor=limpio(md.get('Artist', {}).get('value', ''))[:120] or 'Autor desconocido',
                       fuente=ip.get('descriptionurl', ''), archivo=f'/{destino}')
    if wt in {w for _, w in FOTO.values()}: creditos[s]['pie'] = nombre
    print(f'✓ {nombre} · {lic}'); ok += 1
    json.dump(creditos, open(CRED, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(creditos, open(CRED, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'\nRetratos con licencia libre: {ok} · descartados: {no}')
