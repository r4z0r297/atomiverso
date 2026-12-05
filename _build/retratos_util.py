# Une las historias con los retratos descargados (solo los de licencia libre y revisados a mano).
import json, os, re
CRED = os.path.join(os.path.dirname(__file__), 'datos', 'retratos.json')
_c = json.load(open(CRED, encoding='utf-8')) if os.path.exists(CRED) else {}
def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

def persona(nombre, wiki):
    c = _c.get(slug(wiki))
    if not c or not os.path.exists(c['archivo'].lstrip('/')): return dict(nombre=nombre)
    return dict(nombre=nombre, img=c['archivo'], autor=c['autor'], licencia=c['licencia'], fuente=c['fuente'], pie=c.get('pie', ''))

def foto(s, FOTO):
    if s not in FOTO: return None
    pie, wt = FOTO[s]; f = persona(pie, wt)
    return f if f.get('img') else None

def historias(H, FOTO={}):
    return {s: dict(anio=h['anio'], texto=h['texto'], quien=[persona(n, w) for n, w in h['quien']], foto=foto(s, FOTO)) for s, h in H.items()}

def seccion(h, E, f=None):
    if not h: return ''
    gente = [persona(n, w) for n, w in h['quien']]
    quien = [q for q in gente if q.get('img')] or ([f] if f else [])
    sin_foto = [q['nombre'] for q in gente if not q.get('img')]
    figs = ''.join(f'<figure class="retrato"><img src="{q["img"]}" alt="{"Retrato de " if h["quien"] else ""}{E(q["nombre"])}" loading="lazy" width="160" height="200"><figcaption>{E(q.get("pie") or q["nombre"]) if not h["quien"] or q is f else E(q["nombre"])}</figcaption></figure>' for q in quien if q.get('img'))
    cred = '; '.join(f'{E(q["pie"]) + " · " if q.get("pie") else ""}{E(q["nombre"])}: {E(q["autor"])} (<a href="{E(q["fuente"])}" target="_blank" rel="noopener">{E(q["licencia"])}</a>)' for q in quien if q.get('img'))
    titulo = 'Historia de su descubrimiento' if h['quien'] else 'Historia'
    anio = ('Descubierto en ' + h['anio']) if h['anio'][:1].isdigit() or h['anio'].startswith('h.') else h['anio']
    quien_txt = f'<p class="quien">Descubierto por <strong>{E(" y ".join(q["nombre"] for q in gente))}</strong></p>' if gente and not any(q.get('img') for q in gente) else ''
    return (f'<h2>{titulo}</h2><div class="historia">{f"<div class=caras>{figs}</div>" if figs else ""}<div>{quien_txt}<p class="anio">{E(anio)}</p><p>{h["texto"]}</p>'
            + (f'<p class="credito">Imágenes vía Wikimedia Commons — {cred}.</p>' if cred else '') + '</div></div>')
