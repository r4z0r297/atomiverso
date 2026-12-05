# Retoque tras revisar a mano las imágenes: excluye las que no sirven, añade pies de foto y recomprime a 320 px.
import json, os, re, glob
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
CRED = '_build/datos/retratos.json'
d = json.load(open(CRED, encoding='utf-8'))
# Revisadas a mano: no son retratos ni imágenes relevantes
for k in ('adair-crawford', 'albertus-magnus', 'bernard-courtois', 'curie-institute-paris'):
    d.pop(k, None)
    if os.path.exists(f'assets/retratos/{k}.jpg'): os.remove(f'assets/retratos/{k}.jpg')
PIES = {
    'hennig-brand': '«El alquimista descubriendo el fósforo», de Joseph Wright of Derby (1771)',
    'smithson-tennant': 'Placa en su casa natal de Selby, que recuerda el descubrimiento del osmio y el iridio',
    'georgy-flyorov': 'Sello ruso de 2013 dedicado a Fliórov y al flerovio',
    'johan-gadolin': 'Sello finlandés de 1960, bicentenario de su nacimiento',
    'mus-e-curie': 'Caja de plomo para transportar tubos de radón, expuesta en el Museo Curie de París',
}
for k, v in d.items():
    v['autor'] = re.sub(r'(Unknown author)+', 'Autor desconocido', v.get('autor', '')).strip() or 'Autor desconocido'
    if k in PIES: v['pie'] = PIES[k]
json.dump(d, open(CRED, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
antes = despues = 0
for f in glob.glob('assets/retratos/*.jpg'):
    antes += os.path.getsize(f)
    im = Image.open(f).convert('RGB')
    if im.width > 320: im = im.resize((320, round(im.height * 320 / im.width)), Image.LANCZOS)
    im.save(f, 'JPEG', quality=78, optimize=True, progressive=True)
    despues += os.path.getsize(f)
print(f'{len(d)} imágenes · {antes // 1024} KB -> {despues // 1024} KB')
