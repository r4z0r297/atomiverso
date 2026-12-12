# Generador de Atomiverso. Uso: py _build/build.py (desde la raíz de la web)
import os, json, html, re, shutil, sys
from urllib.parse import urlparse
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
sys.path.insert(0, '_build')
from config import SITE
from elementos import cargar, CATEGORIAS
from textos_elementos import T as TEXTOS
from moleculas import M
from guias import G
from ejercicios import E as EJ
from legal import paginas_legales
from herramientas import TOOLS
import svg, hashlib, imagenes_sociales
import monetizacion as MON
from historia import H as HISTORIA, FOTO
import retratos_util

SITE.setdefault('objeto', 'Esta web ofrece contenidos divulgativos y herramientas de química para estudiantes y curiosos. El acceso es gratuito y no requiere registro.')
E = lambda s: html.escape(str(s), quote=True)
D = SITE['domain'].rstrip('/'); N = SITE['name']
ELS = cargar(); BYS = {e['s']: e for e in ELS}
for e in ELS: e['url'] = f"/elementos/{e['slug']}/" if e['s'] in TEXTOS else ''
FIJAS = ['elementos', 'moleculas', 'herramientas', 'guias', 'ejercicios', 'sobre', 'contacto', 'fuentes', 'aviso-legal', 'privacidad', 'cookies']
PAGES = []
PUBCHEM_DATOS = ('PubChem (NIH) · tabla periódica: datos de los 118 elementos', 'https://pubchem.ncbi.nlm.nih.gov/periodic-table/')
TINTA = {cid: f'var(--{cid}-i)' for _, cid in CATEGORIAS.values()}
def rsc(e):
    n = {'Aluminum': 'aluminium', 'Cesium': 'caesium'}.get(e['en_name'], e['en_name'].lower())
    return (f"Royal Society of Chemistry · {e['n']}", f"https://periodic-table.rsc.org/element/{e['z']}/{n}")
def pubchem_el(e): return (f"PubChem · {e['n']} (elemento {e['z']})", f"https://pubchem.ncbi.nlm.nih.gov/element/{e['z']}")
def fmt(x, d=2):
    if x is None: return '—'
    s = f"{x:,.{d}f}".rstrip('0').rstrip('.') if d else f"{x:,.0f}"
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')
def kc(k): return '—' if k is None else f"{fmt(k - 273.15, 1)} °C"
def bohr(e, tam=200, anim=False): return svg.bohr(e['capas'], e['s'], '#0b4f7c', tam, anim)

def visor_atom(e): return f'<div class="visor" data-tipo="atom" data-capas="{",".join(map(str, e["capas"]))}" data-color="#{e["color"]}"><div class="fb">{bohr(e, 220)}</div><span class="hint">Arrástralo para girarlo</span></div>'
def visor_mol(m): return f'<div class="visor" data-tipo="mol" data-mol="{m["slug"]}"><div class="fb">{svg.molecula(m)}</div><span class="hint">Arrástrala para girarla</span></div>'

PIE_AVISO = (('Esta web muestra anuncios de Google AdSense, que usan cookies solo si das tu consentimiento. ' if SITE.get('adsense') else 'Esta web no usa cookies ni carga recursos de terceros. '))

def autor_ld():
    return ({"@type": "Person", "name": SITE['titular'], "url": D + '/sobre/'} if SITE.get('titular') else {"@type": "Organization", "name": N, "url": D + '/'})

def firma():
    return (f"Escrito y revisado por <a href=\"/sobre/\">{E(SITE['titular'])}</a>" if SITE.get('titular') else f"Por el equipo de <a href=\"/sobre/\">{E(N)}</a>")

def page(path, title, desc, body, *, nav='', head_extra='', crumbs=None, tipo='website', sitemap=True, visor=False):
    visor_tag = f'<script type="module" src="{V("/assets/visor3d.js")}"></script>' if visor else ''
    url = D + path
    ads = (f'<meta name="google-adsense-account" content="{E(SITE["adsense"])}"><script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={E(SITE["adsense"])}" crossorigin="anonymous"></script>' if SITE['adsense'] else '')
    if SITE.get('search_console'): ads = f'<meta name="google-site-verification" content="{E(SITE["search_console"])}">' + ads
    if tipo == 'article' and '"Article"' not in head_extra:
        head_extra += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "dateModified": SITE['updated_iso'], "author": autor_ld(), "publisher": {"@type": "Organization", "name": N, "url": D + '/'}, "mainEntityOfPage": D + path, "inLanguage": "es"}, ensure_ascii=False) + '</script>'
    navs = [('/', 'Tabla periódica', 'tabla'), ('/elementos/', 'Elementos', 'elementos'), ('/moleculas/', 'Moléculas 3D', 'moleculas'), ('/herramientas/', 'Herramientas', 'herramientas'), ('/guias/', 'Guías', 'guias'), ('/ejercicios/', 'Ejercicios', 'ejercicios')]
    navhtml = ''.join(f'<a href="{h}"{" aria-current=page" if k == nav else ""}>{t}</a>' for h, t, k in navs)
    ld = ''
    if crumbs:
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": D + u} for i, (n, u) in enumerate(crumbs)]}, ensure_ascii=False) + '</script>'
    full = title if N in title else f"{title} | {N}"
    _k = SITE.get('logo_resaltado', 2)
    logo = f'{svg.LOGO}<span>{E(N[:-_k])}<b>{E(N[-_k:])}</b></span>'
    doc = f'''<!DOCTYPE html>
<html lang="es"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="visor" content="{V('/assets/visor3d.js')}">
<title>{E(full)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}"><meta name="theme-color" content="#0b4f7c">
<meta property="og:type" content="{tipo}"><meta property="og:title" content="{E(full)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="{E(N)}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/social/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">
<meta property="og:image" content="{D}/assets/social/compartir.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fuentes/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fuentes/space-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{V('/assets/estilos.css')}">{ads}{ld}{head_extra}
<script>document.documentElement.classList.add('js')</script>
</head><body>
<header class="top"><div class="wrap"><a class="logo" href="/" aria-label="{E(N)}, inicio">{logo}</a>
<button class="menu-btn" aria-label="Abrir menú" aria-expanded="false">☰</button>
<nav class="nav" aria-label="Principal">{navhtml}</nav></div></header>
<main id="contenido">{body}</main>
<footer><div class="wrap"><div class="cols">
<div><a class="logo" href="/">{logo}</a><p>{E(SITE['tagline'])}. Datos de los elementos de PubChem (NIH) y explicaciones propias, con las fuentes citadas en cada página. Revisado en {SITE['updated']}.</p></div>
<div><strong>Explorar</strong><a href="/">Tabla periódica</a><a href="/elementos/">Lista de elementos</a><a href="/moleculas/">Moléculas 3D</a><a href="/herramientas/">Herramientas</a><a href="/guias/">Guías</a><a href="/ejercicios/">Ejercicios resueltos</a></div>
<div><strong>Sobre la web</strong><a href="/sobre/">Quiénes somos</a><a href="/contacto/">Contacto</a><a href="/fuentes/">Fuentes y método</a><a href="/aviso-legal/">Aviso legal</a><a href="/privacidad/">Privacidad</a><a href="/cookies/">Cookies</a></div>
</div><p class="afi">{PIE_AVISO} Datos de los elementos: PubChem, National Library of Medicine (EE. UU.).</p></div></footer>
<script src="{V('/assets/datos.js')}" defer></script><script src="{V('/assets/app.js')}" defer></script>{visor_tag}
</body></html>
'''
    out = path.lstrip('/') + ('index.html' if path.endswith('/') else '')
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    open(out, 'w', encoding='utf-8', newline='\n').write(doc)
    if sitemap: PAGES.append(path)

def V(ruta):
    try: return ruta + '?v=' + hashlib.md5(open(ruta.lstrip('/'), 'rb').read()).hexdigest()[:8]
    except OSError: return ruta

def crumbs_html(c): return '<nav class="crumbs" aria-label="Migas">' + ' › '.join(f'<a href="{u}">{E(n)}</a>' for n, u in c[:-1]) + f' › <span>{E(c[-1][0])}</span></nav>'
def fuentes_html(fs, titulo='Fuentes consultadas'):
    items = ''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(n)}</a> <span class="dom">· {E(urlparse(u).netloc.replace("www.", ""))} · consultado en {SITE["updated"]}</span></li>' for n, u in fs)
    return f'<section class="fuentes" id="fuentes"><h2>Fuentes consultadas</h2><p class="sub">Contrastamos los datos con estas fuentes y los explicamos con nuestras propias palabras. Si ves un error, <a href="mailto:{E(SITE["email"])}">avísanos</a>.</p><ol>{items}</ol></section>'.replace('Fuentes consultadas', titulo, 1)

def card_el(e):
    return f'<a class="card rv cat-{e["catid"]}" href="{e["url"]}"><span class="ilu">{bohr(e, 150)}</span><span class="cuerpo"><span class="tag">{E(e["cat"])}</span><h3>{E(e["n"])} · {e["s"]}</h3><p>Número atómico {e["z"]} · {fmt(e["masa"], 3)} u</p></span></a>'
def card_mol(m):
    return f'<a class="card rv" href="/moleculas/{m["slug"]}/"><span class="ilu">{svg.molecula(m, 150)}</span><span class="cuerpo"><span class="tag">{E(m["geom"])}</span><h3>{E(m["nombre"])} · {m["formula"]}</h3><p>{m["intro"]}</p></span></a>'
def card_tool(t):
    return f'<a class="card card-tool rv" href="{t["url"]}"><span class="icon">{t["icono"]}</span><h3>{E(t["nombre"])}</h3><p>{E(t["desc"])}</p></a>'
def card_guia(g):
    return f'<a class="card card-tool rv" href="/guias/{g["slug"]}/"><span class="icon">{g["icono"]}</span><h3>{E(g["titulo"])}</h3><p>{E(g["desc"])}</p><p style="margin-top:10px"><span class="tag">{g["min"]} min de lectura</span></p></a>'

def card_ej(x):
    return f'<a class="card card-tool rv" href="/ejercicios/{x["slug"]}/"><span class="icon">{x["icono"]}</span><h3>{E(x["titulo"])}</h3><p>{E(x["desc"])}</p><p style="margin-top:10px"><span class="tag">{len(x["items"])} ejercicios con solución</span></p></a>'

def clase_metal(e):
    if e['catid'] == 'metaloide': return 'un <strong>metaloide</strong> (o semimetal): tiene propiedades intermedias entre los metales y los no metales'
    if e['catid'] in ('nometal', 'halogeno', 'noble'): return 'un <strong>no metal</strong>'
    return 'un <strong>metal</strong>'

def bloque_particulas(e):
    z, n = e['z'], e['n']
    radiactivo = z in (43, 61) or z >= 84  # sin isótopos estables
    A = {'Og': 294}.get(e['s']) or (int(round(e['masa'])) if e['masa'] else None)  # Og: el isótopo detectado es el 294
    previsto = 'previsto' in (e['estado'] or '')
    fam = '' if e['catid'] in ('nometal', 'metaloide') else f' Dentro de la tabla periódica, es un {E(e["cat"].lower())}.'
    metal = (f'<h2>¿El {E(n.lower())} es un metal o un no metal?</h2><p>El {E(n.lower())} es {clase_metal(e)}'
             + (' (según las predicciones, porque solo se han obtenido unos pocos átomos)' if previsto else '') + f'.{fam}</p>')
    if not A: return metal
    N = A - z
    return (metal + f'<h2>Protones, neutrones y electrones del {E(n.lower())}</h2>'
            f'<ul><li><strong>Protones:</strong> {z}, igual a su número atómico.</li>'
            f'<li><strong>Electrones:</strong> {z} en el átomo neutro (los iones tienen más o menos).</li>'
            + (f'<li><strong>Neutrones:</strong> depende del isótopo, porque todos son radiactivos. Por ejemplo, en el de número másico {A}: N = A − Z = {A} − {z} = <strong>{N}</strong>.</li></ul>' if radiactivo else
               f'<li><strong>Neutrones:</strong> {N}, tomando el número másico como la masa atómica redondeada (A ≈ {A}): N = A − Z = {A} − {z} = {N}.</li></ul>')
            + ('' if radiactivo else '<p>En la naturaleza, los átomos de un mismo elemento pueden tener distinto número de neutrones (isótopos); el cálculo con la masa redondeada es el que se usa en los ejercicios de clase.</p>'))

def tabla_html():
    cel = [f'<button class="el cat-{e["catid"]}" data-s="{e["s"]}" style="grid-row:{e["fila"]};grid-column:{e["col"]}" aria-label="{E(e["n"])}, número atómico {e["z"]}"><span class="z">{e["z"]}</span><span class="s">{e["s"]}</span><span class="nm">{E(e["n"])}</span></button>' for e in ELS]
    cel.append('<div class="el-hueco" style="grid-row:6;grid-column:3">57–71</div><div class="el-hueco" style="grid-row:7;grid-column:3">89–103</div><div class="tp-sep" style="grid-row:8"></div>')
    c = BYS['C']
    cel.append(f'''<div class="tp-info cat-{c['catid']}" id="tp-info" aria-live="polite"><div class="gran"><span class="z">{c['z']}</span><span class="s">{c['s']}</span><span class="m">{fmt(c['masa'], 3)}</span></div>
<div class="txt"><h3>{c['n']}</h3><span class="cat">{c['cat']}</span><p>Pasa el cursor o toca cualquier elemento para verlo aquí. Pulsa para abrir su ficha con el átomo en 3D.</p><a class="btn" href="#" data-abrir="C">Abrir ficha</a></div>
<div class="bohr">{bohr(c, 140)}</div></div>''')
    chips = ''.join(f'<button class="chip cat-{cid}" data-cat="{cid}" aria-pressed="false">{E(n)}</button>' for n, cid in CATEGORIAS.values())
    return f'''<div class="tp-panel"><div class="tp-tools"><input class="tp-buscar" id="tp-buscar" type="search" placeholder="Busca por nombre, símbolo o número: oro, Fe, 26…" aria-label="Buscar elemento"></div>
<p class="girar">📱↻ Gira el móvil para ver la tabla más grande, o usa el buscador.</p><div class="tp-wrap"><div class="tp" id="tp">{''.join(cel)}</div></div>
<div class="leyenda" aria-label="Filtrar por familia">{chips}</div></div>'''

FICHA_OV = '''<div class="ficha-ov" hidden role="dialog" aria-modal="true" aria-labelledby="f-nombre"><div class="ficha"><button class="cerrar" type="button" aria-label="Cerrar">✕</button>
<div class="ficha-in"><div class="ficha-izq"><div class="ficha-tabs" role="tablist"><button type="button" data-tab="hist" aria-pressed="true">Historia</button><button type="button" data-tab="3d" aria-pressed="false">Átomo 3D</button></div>
<div class="hist-panel"></div>
<div class="atom-panel" hidden><div class="visor" data-tipo="atom" data-capas="1"><div class="fb"></div><span class="hint">Arrástralo para girarlo</span></div></div>
<div class="ficha-nav"><button type="button" data-ir="-1" aria-label="Elemento anterior">←</button><button type="button" data-ir="1" aria-label="Elemento siguiente">→</button></div></div>
<div class="ficha-datos"><div class="big-s"></div><h2 id="f-nombre"></h2><span class="tag" id="f-cat"></span> <span class="sub" id="f-z"></span><dl class="datos"></dl><p id="f-links"></p>
<p class="nota-afi">Datos: PubChem (NIH). Temperaturas convertidas de kelvin a grados Celsius.</p></div></div></div></div>'''

def build():
    for d in FIJAS:
        if os.path.isdir(d): shutil.rmtree(d)
    imagenes_sociales.generar(SITE)
    open('manifest.webmanifest', 'w', encoding='utf-8').write(json.dumps({'name': N, 'short_name': N, 'lang': 'es', 'start_url': '/', 'display': 'standalone',
        'background_color': '#e8f2f6', 'theme_color': '#0b4f7c', 'icons': [{'src': '/assets/social/icono-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/assets/social/icono-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, ensure_ascii=False))
    dominio = urlparse(D).netloc
    if dominio and not dominio.endswith('.github.io'): open('CNAME', 'w', encoding='utf-8').write(dominio + chr(10))
    for viejo in ('assets/mundo3d.js',):
        if os.path.exists(viejo): os.remove(viejo)
    campos = ['z', 's', 'n', 'slug', 'masa', 'conf', 'capas', 'grupo', 'periodo', 'estado', 'eneg', 'radio', 'ion', 'fus', 'ebu', 'dens', 'ox', 'anio', 'cat', 'catid', 'color', 'url']
    open('assets/datos.js', 'w', encoding='utf-8', newline='\n').write(
        'window.ELS=' + json.dumps([{k: e[k] for k in campos} for e in ELS], ensure_ascii=False, separators=(',', ':')) + ';\n' +
        'window.MOLS=' + json.dumps({m['slug']: dict(atomos=m['atomos'], enlaces=m['enlaces']) for m in M}, ensure_ascii=False, separators=(',', ':')) + ';\n' +
        'window.HIST=' + json.dumps(retratos_util.historias(HISTORIA, FOTO), ensure_ascii=False, separators=(',', ':')) + ';\n')

    # ---------- Portada ----------
    flotan = [('H', 1, '60%', '12%', '0s'), ('O', 8, '93%', '10%', '-2s'), ('Fe', 26, '94%', '68%', '-4s'), ('Au', 79, '62%', '76%', '-6s'), ('Ne', 10, '66%', '44%', '-3s')]
    fl = ''.join(f'<span class="flota" style="left:{x};top:{y};animation-delay:{d}"><small>{z}</small>{s}</span>' for s, z, x, y, d in flotan)
    destacadas = [m for m in M if m['slug'] in ('agua', 'metano', 'amoniaco', 'dioxido-de-carbono', 'benceno', 'cloruro-de-sodio')]
    body = f'''<section class="hero">{fl}<div class="wrap"><div class="hero-in">
<div><span class="kicker">Tabla periódica interactiva · datos de PubChem</span>
<h1>Toda la química, <em>explicada y en 3D</em></h1>
<p class="lead">Los 118 elementos con sus propiedades, átomos que puedes girar, moléculas en 3D y herramientas que resuelven tus ejercicios paso a paso. Con las fuentes citadas en cada página.</p>
<div class="hero-cta"><a class="btn btn-p" href="#tabla">Explorar la tabla</a><a class="btn btn-claro" href="/herramientas/ajustar-ecuaciones/">Ajustar una ecuación</a></div>
<div class="stats"><div><b>118</b><span>elementos</span></div><div><b>{len(M)}</b><span>moléculas 3D</span></div><div><b>{len(TOOLS)}</b><span>herramientas</span></div><div><b>{len(G)}</b><span>guías</span></div></div></div>
{svg.HERO}</div></div></section>
<section class="sec" id="tabla"><div class="wrap"><div class="sec-h"><div><span class="kicker">Interactiva</span><h2>Tabla periódica de los elementos</h2><p class="sub">Toca un elemento para ver su ficha y su átomo en 3D. Filtra por familia o búscalo por su nombre.</p></div></div>
{tabla_html()}</div></section>
<section class="sec"><div class="wrap"><div class="sec-h"><div><span class="kicker">Geometría real</span><h2>Moléculas en 3D</h2><p class="sub">Construidas con las longitudes y ángulos de enlace reales.</p></div><a class="btn" href="/moleculas/">Ver todas →</a></div>
<div class="grid">{''.join(card_mol(m) for m in destacadas)}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-h"><div><span class="kicker">Para tus ejercicios</span><h2>Herramientas</h2><p class="sub">Muestran el procedimiento, no solo el resultado.</p></div></div><div class="grid">{''.join(card_tool(t) for t in TOOLS)}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-h"><div><span class="kicker">Aprende</span><h2>Guías explicadas paso a paso</h2><p class="sub">Con ejemplos resueltos.</p></div><a class="btn" href="/guias/">Todas →</a></div><div class="grid">{''.join(card_guia(g) for g in G)}</div></div></section>
{FICHA_OV}'''
    page('/', f'Tabla periódica interactiva con átomos y moléculas 3D | {N}', 'Tabla periódica interactiva con los 118 elementos: propiedades, átomos en 3D, moléculas que puedes girar y herramientas de química paso a paso.', body, nav='tabla')

    # ---------- Lista de elementos ----------
    c = [('Inicio', '/'), ('Elementos', '/elementos/')]
    filas = ''.join(f'<tr class="cat-{e["catid"]}"><td>{e["z"]}</td><td><strong>{e["s"]}</strong></td><td>{f"<a href=\"{e["url"]}\">{E(e["n"])}</a>" if e["url"] else E(e["n"])}</td><td>{fmt(e["masa"], 4)}</td><td><span class="tag">{E(e["cat"])}</span></td><td>{E(e["estado"])}</td><td><button class="chip" data-abrir="{e["s"]}">Ver ficha</button></td></tr>' for e in ELS)
    body = f'''<div class="page"><div class="wrap">{crumbs_html(c)}<h1>Los 118 elementos químicos</h1>
<p class="lead">Lista completa con número atómico, símbolo, masa atómica, familia y estado a temperatura ambiente. Los elementos con nombre enlazado tienen ficha completa con explicación; en todos puedes abrir la ficha rápida con su átomo en 3D.</p>
<div class="grid" style="margin:22px 0">{''.join(card_el(BYS[s]) for s in TEXTOS)}</div>
<div class="tabla-scroll"><table class="tabla"><thead><tr><th>Z</th><th>Símbolo</th><th>Nombre</th><th>Masa atómica (u)</th><th>Familia</th><th>Estado</th><th></th></tr></thead><tbody>{filas}</tbody></table></div>
{fuentes_html([PUBCHEM_DATOS, ('IUPAC · tabla periódica oficial', 'https://iupac.org/what-we-do/periodic-table-of-elements/')])}</div></div>{FICHA_OV}'''
    page('/elementos/', 'Los 118 elementos químicos: símbolo y masa atómica', 'Lista completa de los 118 elementos de la tabla periódica: número atómico, símbolo, nombre, masa atómica, familia y estado, con fichas y átomos en 3D.', body, nav='elementos', crumbs=c)

    for s, t in TEXTOS.items():
        e = BYS[s]; c = [('Inicio', '/'), ('Elementos', '/elementos/'), (e['n'], e['url'])]
        vec = [BYS[x] for x in TEXTOS if x != s and (BYS[x]['grupo'] == e['grupo'] or abs(BYS[x]['z'] - e['z']) <= 2)][:3]
        datos = [('Número atómico', e['z']), ('Masa atómica', f"{fmt(e['masa'], 4)} u"), ('Familia', e['cat']), ('Grupo · período', f"{e['grupo'] or 'bloque f'} · {e['periodo']}"),
                 ('Configuración electrónica', e['conf']), ('Electrones por capa', ' · '.join(map(str, e['capas']))), ('Estado a 25 °C', e['estado']),
                 ('Electronegatividad (Pauling)', fmt(e['eneg'])), ('Radio atómico', f"{e['radio']:.0f} pm" if e['radio'] else '—'), ('Punto de fusión', kc(e['fus'])),
                 ('Punto de ebullición', kc(e['ebu'])), ('Densidad', (fmt(e['dens'], 5) + (' g/L' if e['estado'].startswith('Gas') else ' g/cm³')) if e['dens'] else '—'),
                 ('Energía de ionización', f"{fmt(e['ion'], 3)} eV ({fmt(e['ion'] * 96.485, 0)} kJ/mol)" if e.get('ion') else '—'),
                 ('Afinidad electrónica', f"{fmt(e['afin'], 3)} eV" if e.get('afin') else '—'),
                 ('Estados de oxidación', e['ox'] or '—'), ('Descubrimiento', e['anio'] or '—')]
        body = f'''<div class="page cat-{e['catid']}"><div class="wrap">{crumbs_html(c)}
<div class="prod-hero">{visor_atom(e)}<div><span class="tag">{E(e['cat'])} · grupo {e['grupo'] or 'f'} · período {e['periodo']}</span>
<h1>{E(e['n'])} ({e['s']}): propiedades, usos y configuración electrónica</h1><p class="lead">{t['intro']}</p><p class="firma">{firma()} · Revisado en {SITE['updated']}</p></div></div>
<div class="art"><main class="prose">{''.join(f'<p>{p}</p>' for p in t['parrafos'])}{bloque_particulas(e)}
{retratos_util.seccion(HISTORIA.get(s), E, retratos_util.foto(s, FOTO))}<h2>Para qué se usa</h2><ul>{''.join(f'<li>{u}</li>' for u in t['usos'])}</ul>
<h2>Curiosidad</h2><p>{t['curiosidad']}</p>
<h2>Su átomo, explicado</h2><p>El modelo muestra sus {e['z']} electrones repartidos en {len(e['capas'])} {'capa' if len(e['capas']) == 1 else 'capas'} ({' · '.join(map(str, e['capas']))}). La última capa tiene {e['capas'][-1]} {'electrón' if e['capas'][-1] == 1 else 'electrones'}, que son los que participan en sus enlaces. Su configuración electrónica abreviada es <strong>{E(e['conf'])}</strong>; puedes ver cómo se obtiene paso a paso en la <a href="/herramientas/configuracion-electronica/">calculadora de configuración electrónica</a>.</p>
{('<h2>Elementos relacionados</h2><div class="grid">' + ''.join(card_el(x) for x in vec) + '</div>') if vec else ''}
{MON.anuncio('articulo', SITE)}{fuentes_html([pubchem_el(e), rsc(e), PUBCHEM_DATOS])}</main>
<aside class="side"><div class="box"><h3>Ficha técnica</h3><dl class="datos" style="grid-template-columns:1fr">{''.join(f'<div><dt>{k}</dt><dd>{E(v)}</dd></div>' for k, v in datos)}</dl><p class="nota-afi">Datos de PubChem (NIH).</p></div>{MON.anuncio('lateral', SITE)}</aside></div></div></div>'''
        page(e['url'], f"{e['n']} ({e['s']}): propiedades, usos y configuración electrónica", f"{e['n']}, elemento {e['z']} de la tabla periódica: masa atómica, configuración electrónica, propiedades, usos y su átomo en 3D. Con fuentes.", body, nav='elementos', crumbs=c, tipo='article', visor=True)

    # ---------- Moléculas ----------
    c = [('Inicio', '/'), ('Moléculas 3D', '/moleculas/')]
    page('/moleculas/', 'Moléculas en 3D: geometría molecular interactiva', 'Moléculas en 3D que puedes girar: agua, metano, amoníaco, CO₂, benceno y más, con su geometría, ángulo de enlace y polaridad explicados.',
         f'<div class="page"><div class="wrap">{crumbs_html(c)}<h1>Moléculas en 3D</h1><p class="lead">Cada modelo está calculado con las longitudes y ángulos de enlace reales. Entra en una molécula para girarla y leer por qué tiene esa forma, o aprende el método en la guía de <a href="/guias/geometria-molecular/">geometría molecular</a>.</p><div class="grid" style="margin-top:22px">{"".join(card_mol(m) for m in M)}</div></div></div>',
         nav='moleculas', crumbs=c)
    for m in M:
        c = [('Inicio', '/'), ('Moléculas 3D', '/moleculas/'), (m['nombre'], f"/moleculas/{m['slug']}/")]
        comp = {}
        for a in m['atomos']: comp[a['e']] = comp.get(a['e'], 0) + 1
        elem = ' · '.join((f'<a href="{BYS[s]["url"]}">{BYS[s]["n"]}</a>' if BYS[s]['url'] else BYS[s]['n']) + (f' ×{n}' if n > 1 else '') for s, n in comp.items())
        otras = [x for x in M if x is not m][:3]
        datos = [('Fórmula', m['formula']), ('Masa molar', f"{fmt(m['masa'], 3)} g/mol"), ('Geometría', m['geom']), ('Ángulo de enlace', m['angulo']), ('Polaridad', m['polar']), ('Átomos', elem)]
        body = f'''<div class="page"><div class="wrap">{crumbs_html(c)}
<div class="prod-hero">{visor_mol(m)}<div><span class="tag">{E(m['geom'])} · {E(m['polar'])}</span><h1>{E(m['nombre'])} ({re.sub('<[^>]+>', '', m['formula'])}) en 3D: geometría y propiedades</h1><p class="lead">{m['intro']}</p></div></div>
<div class="art"><main class="prose">{''.join(f'<p>{p}</p>' for p in m['texto'])}
<h2>Curiosidad</h2><p>{m['curiosidad']}</p>
<h2>Cómo leer el modelo</h2><p>Cada esfera es un átomo con su color convencional (CPK): blanco el hidrógeno, gris oscuro el carbono, rojo el oxígeno, azul el nitrógeno, verde el cloro. Las varillas son enlaces; los dobles y triples se dibujan con dos o tres varillas. Arrastra el modelo para verlo desde cualquier ángulo.</p>
<h2>Otras moléculas</h2><div class="grid">{''.join(card_mol(x) for x in otras)}</div>
{MON.anuncio('articulo', SITE)}{fuentes_html(m['fuentes'])}</main>
<aside class="side"><div class="box"><h3>Datos</h3><dl class="datos" style="grid-template-columns:1fr">{''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in datos)}</dl><p class="nota-afi">Fórmula y masa molar verificadas en PubChem (CID {m['cid']}).</p>
<a class="btn" href="/herramientas/masa-molar/" style="width:100%">Calcular otra masa molar</a></div>{MON.anuncio('lateral', SITE)}</aside></div></div></div>'''
        page(f"/moleculas/{m['slug']}/", f"{m['nombre']} en 3D: geometría y propiedades", f"{m['nombre']} ({re.sub('<[^>]+>', '', m['formula'])}) en 3D: geometría {m['geom'].lower()}, ángulo de enlace, polaridad, masa molar y curiosidades. Modelo interactivo.", body, nav='moleculas', crumbs=c, tipo='article', visor=True)

    # ---------- Herramientas ----------
    c = [('Inicio', '/'), ('Herramientas', '/herramientas/')]
    page('/herramientas/', 'Herramientas de química online', 'Herramientas gratuitas de química: calculadora de masa molar, ajustador de ecuaciones químicas y configuración electrónica de cualquier elemento.',
         f'<div class="page"><div class="wrap">{crumbs_html(c)}<h1>Herramientas de química</h1><p class="lead">Para comprobar tus ejercicios: todas muestran el procedimiento, no solo el resultado, y funcionan en tu navegador sin enviar datos a ningún servidor.</p><div class="grid" style="margin-top:22px">{"".join(card_tool(t) for t in TOOLS)}</div></div></div>', nav='herramientas', crumbs=c)
    for t in TOOLS:
        c = [('Inicio', '/'), ('Herramientas', '/herramientas/'), (t['nombre'], t['url'])]
        ejs = ' '.join(f'<button class="chip" type="button" data-ej="{E(x)}">{E(x)}</button>' for x in t['ejemplos'])
        body = f'''<div class="page"><div class="wrap">{crumbs_html(c)}<h1>{E(t['h1'])}</h1><p class="lead">{t['lead']}</p>
<div class="panel" style="margin-top:18px"><form id="{t['id']}-form" class="tool-in"><input id="{t['id']}-in" value="{E(t['ejemplos'][0])}" aria-label="{E(t['label'])}" autocomplete="off" spellcheck="false"><button class="btn btn-p" type="submit">{E(t['boton'])}</button></form>
<p class="sub" style="margin-top:12px;display:flex;flex-wrap:wrap;gap:8px;align-items:center">Prueba con: {ejs}</p><div class="resultado" id="{t['id']}-out" aria-live="polite"></div></div>
<div class="art" style="margin-top:26px"><main class="prose">{t['cuerpo']}{MON.anuncio('articulo', SITE)}{fuentes_html(t['fuentes'])}</main>
<aside class="side"><div class="box"><h3>Aprende el método</h3><p><a href="/guias/{t['guia']}/">{E(next(g['titulo'] for g in G if g['slug'] == t['guia']))}</a></p></div>{MON.anuncio('lateral', SITE)}</aside></div></div></div>{FICHA_OV if t['id'] == 'ce' else ''}'''
        page(t['url'], t['h1'], t['desc'], body, nav='herramientas', crumbs=c)

    # ---------- Guías ----------
    c = [('Inicio', '/'), ('Guías', '/guias/')]
    page('/guias/', 'Guías de química explicadas paso a paso', f'{len(G)} guías de química con ejemplos resueltos: enlace químico, formulación, estequiometría, pH, redox, configuración electrónica, modelos atómicos y más.',
         f'<div class="page"><div class="wrap">{crumbs_html(c)}<h1>Guías de química</h1><p class="lead">Explicaciones originales con ejemplos resueltos y enlaces a los modelos 3D y a las herramientas para practicar.</p><div class="grid" style="margin-top:22px">{"".join(card_guia(g) for g in G)}</div></div></div>', nav='guias', crumbs=c)
    for g in G:
        c = [('Inicio', '/'), ('Guías', '/guias/'), (g['titulo'], f"/guias/{g['slug']}/")]
        cuerpo = re.sub(r'(<table class="tabla">.*?</table>)', r'<div class="tabla-scroll">\1</div>', g['cuerpo'], flags=re.S).replace('/#tabla">vista en relieve 3D de la tabla</a>: elige «Electronegatividad» o «Radio atómico» y observa cómo suben y bajan las columnas', '/#tabla">tabla periódica interactiva</a>: abre los elementos de un mismo grupo y compara su radio y su electronegatividad en la ficha')
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": g['titulo'], "description": g['desc'], "dateModified": SITE['updated_iso'], "author": autor_ld(), "publisher": {"@type": "Organization", "name": N, "url": D + '/'}, "mainEntityOfPage": D + f"/guias/{g['slug']}/", "inLanguage": "es"}, ensure_ascii=False) + '</script>'
        body = f'''<div class="page"><div class="wrap">{crumbs_html(c)}<div class="art"><main><span class="tag">{g['min']} min de lectura · actualizada en {SITE['updated']}</span><h1>{E(g['titulo'])}</h1><p class="lead">{E(g['desc'])}</p><p class="firma">{firma()}</p>
<div class="prose">{cuerpo}</div>{MON.anuncio('articulo', SITE)}{fuentes_html(g['fuentes'])}</main>
<aside class="side"><div class="box"><h3>Practica</h3>{''.join(f'<p><a href="{t["url"]}">{t["icono"]} {E(t["nombre"])}</a></p>' for t in TOOLS)}</div>
<div class="box"><h3>Más guías</h3>{''.join(f'<p><a href="/guias/{x["slug"]}/">{x["icono"]} {E(x["titulo"])}</a></p>' for x in G if x is not g)}</div>{MON.anuncio('lateral', SITE)}</aside></div></div></div>'''
        page(f"/guias/{g['slug']}/", g['titulo'], g['desc'], body, nav='guias', crumbs=c, head_extra=ld, tipo='article')

    # ---------- Ejercicios resueltos ----------
    c = [('Inicio', '/'), ('Ejercicios resueltos', '/ejercicios/')]
    page('/ejercicios/', 'Ejercicios resueltos de química', f'{sum(len(x["items"]) for x in EJ)} ejercicios de química resueltos paso a paso: configuración electrónica, masa molar, moles, molaridad, ajuste de ecuaciones, estequiometría y pH.',
         f'<div class="page"><div class="wrap">{crumbs_html(c)}<h1>Ejercicios resueltos de química</h1><p class="lead">Practica con ejercicios típicos de ESO, bachillerato y FP. Intenta resolver cada uno y despliega la solución para comprobarla paso a paso.</p><div class="grid" style="margin-top:22px">{"".join(card_ej(x) for x in EJ)}</div></div></div>', nav='ejercicios', crumbs=c)
    for x in EJ:
        c = [('Inicio', '/'), ('Ejercicios resueltos', '/ejercicios/'), (x['titulo'], f"/ejercicios/{x['slug']}/")]
        g = next((g for g in G if g['slug'] == x['guia']), None)
        lista = ''.join(f'<li class="ej"><p class="ej-enun"><strong>{i}.</strong> {q}</p><details><summary>Ver la solución</summary><div class="ej-sol">{a}</div></details></li>' for i, (q, a) in enumerate(x['items'], 1))
        cuerpo = f'<p>{x["intro"]}</p><ol class="ejercicios">{lista}</ol>'
        otros = ''.join(f'<p><a href="/ejercicios/{y["slug"]}/">{y["icono"]} {E(y["corto"])}</a></p>' for y in EJ if y is not x)
        body = f'''<div class="page"><div class="wrap">{crumbs_html(c)}<div class="art"><main><span class="tag">{len(x['items'])} ejercicios · actualizado en {SITE['updated']}</span><h1>{E(x['titulo'])}</h1><p class="lead">{E(x['desc'])}</p><p class="firma">{firma()}</p>
<div class="prose">{cuerpo}</div>{MON.anuncio('articulo', SITE)}{fuentes_html(x['fuentes'])}</main>
<aside class="side"><div class="box"><h3>Repasa la teoría</h3><p><a href="/guias/{x['guia']}/">{E(g['titulo']) if g else 'Guía relacionada'}</a></p><p><a href="{x['herramienta']}">{next((t['icono'] + ' ' + E(t['nombre']) for t in TOOLS if t['url'] == x['herramienta']), 'Abrir la herramienta')}</a></p></div>
<div class="box"><h3>Más ejercicios</h3>{otros}</div>{MON.anuncio('lateral', SITE)}</aside></div></div></div>'''
        page(f"/ejercicios/{x['slug']}/", x['titulo'], x['desc'], body, nav='ejercicios', crumbs=c, tipo='article')

    # ---------- Institucionales ----------
    todas = sorted({f for g in G for f in g['fuentes']} | {f for m in M for f in m['fuentes']} | {PUBCHEM_DATOS}, key=lambda x: x[1])
    inst = {
     '/sobre/': ('Quiénes somos', f'{N} es un proyecto de divulgación de química: tabla periódica interactiva, átomos y moléculas en 3D y herramientas explicadas paso a paso.', f'''
<p>{E(N)} nace de una idea sencilla: la química se entiende mucho mejor cuando puedes <strong>ver</strong> los átomos y las moléculas, en lugar de imaginarlos a partir de un dibujo plano.</p>
<p>Por eso cada elemento tiene su átomo animado, cada molécula se puede girar y cada herramienta enseña el procedimiento, no solo el resultado. Está pensado para estudiantes de ESO, bachillerato y FP, y para cualquiera con curiosidad.</p>
<h2>Qué vas a encontrar</h2>
<ul><li><a href="/elementos/">Los 118 elementos</a>, cada uno con sus datos, su átomo en 3D y la historia de quién lo descubrió.</li>
<li><a href="/moleculas/">{len(M)} moléculas en 3D</a> con su geometría y sus ángulos de enlace reales.</li>
<li><a href="/herramientas/">{len(TOOLS)} herramientas</a> que resuelven los ejercicios y explican cada paso.</li>
<li><a href="/guias/">{len(G)} guías</a> para entender los temas que más cuestan en clase.</li></ul>
<h2>Quién está detrás</h2>
<p>{(f'{E(N)} es un proyecto personal de <strong>{E(SITE["titular"])}</strong>.' if SITE.get('titular') else f'{E(N)} es un proyecto personal e independiente.')} No trabajamos para ninguna editorial ni empresa química, y ningún anunciante decide qué se publica.</p>
<h2>Cómo escribimos y revisamos</h2>
<p>Todos los textos son propios. Los datos se contrastan con fuentes de referencia (PubChem, IUPAC y la Royal Society of Chemistry) y cada página enlaza a las suyas. Los resultados de las herramientas se comprueban con casos resueltos a mano. Puedes ver el detalle en <a href="/fuentes/">Fuentes y método</a>.</p>
<h2>Errores y sugerencias</h2>
<p>Si encuentras un error, escríbenos a <a href="mailto:{E(SITE['email'])}">{E(SITE['email'])}</a> indicando la página. Lo revisamos y, si tienes razón, lo corregimos y actualizamos la fecha de revisión. También puedes proponer un elemento, una molécula o una guía que eches en falta.</p>'''),
     '/contacto/': ('Contacto', f'Cómo contactar con {N}: correo para avisar de errores, proponer contenidos o hacer cualquier consulta sobre la web.', f'''
<p>¿Has encontrado un error, echas en falta un elemento o una guía, o tienes una duda sobre la web? Escríbenos:</p>
<p style="font-size:1.2em"><strong>Correo: <a href="mailto:{E(SITE['email'])}">{E(SITE['email'])}</a></strong></p>
<h2>Para que podamos ayudarte mejor</h2>
<ul><li><strong>Si es un error:</strong> indica la página (copia su dirección) y qué dato o frase crees que está mal. Si tienes una fuente que lo confirme, añádela.</li>
<li><strong>Si es una propuesta:</strong> cuéntanos qué tema, elemento, molécula o herramienta te gustaría encontrar y para qué curso.</li>
<li><strong>Si eres docente:</strong> puedes usar y enlazar la web en clase libremente. Si quieres sugerir mejoras para el aula, nos encantará leerlas.</li></ul>
<p>Respondemos normalmente en unos días. No usamos formularios para no tratar más datos de los necesarios: tu correo solo se usa para contestarte, como explica la <a href="/privacidad/">política de privacidad</a>.</p>
<p>Más información sobre el proyecto en <a href="/sobre/">Quiénes somos</a> y sobre el titular de la web en el <a href="/aviso-legal/">aviso legal</a>.</p>'''),
     '/fuentes/': ('Fuentes y método', f'De dónde salen los datos de {N}, cómo se construyen los modelos 3D y cómo revisamos que todo sea correcto.', f'''
<h2>Datos de los elementos</h2><p>Los datos numéricos de los 118 elementos (masa atómica, configuración electrónica, electronegatividad, radios, puntos de fusión y ebullición, densidad y año de descubrimiento) proceden del conjunto de datos oficial de la tabla periódica de <strong>PubChem</strong>, mantenido por la Biblioteca Nacional de Medicina de EE. UU. (NIH). Las temperaturas se convierten de kelvin a grados Celsius.</p>
<h2>Textos</h2><p>Las explicaciones, usos y curiosidades están escritos por nosotros y se contrastan con PubChem, la Royal Society of Chemistry y la IUPAC. No copiamos textos de otras webs: resumimos y citamos.</p>
<h2>Modelos 3D</h2><p>Los átomos siguen el modelo de Bohr con los electrones repartidos por capas según su configuración real. Las moléculas se construyen con longitudes y ángulos de enlace reales; sus fórmulas y masas molares se verifican en PubChem. Es una representación didáctica: los electrones no giran en órbitas fijas, sino que ocupan orbitales.</p>
<h2>Imágenes y tipografías</h2><p>Los retratos de los descubridores proceden de Wikimedia Commons y solo se usan si su licencia es libre (dominio público, CC0, CC BY o CC BY-SA); cada imagen muestra su autor y su licencia. Las imágenes se sirven desde nuestro propio dominio. Las tipografías Inter y Space Grotesk se usan bajo la licencia SIL Open Font License, y la biblioteca 3D Three.js bajo licencia MIT.</p>
<h2>Revisión automática</h2><p>Antes de publicar, un control automático comprueba que todas las fuentes siguen respondiendo, que no hay enlaces rotos y que ninguna página tiene contenido pobre o duplicado.</p>
{fuentes_html(todas, 'Fuentes principales')}'''),
    }
    for path, (t, d, b) in {**inst, **paginas_legales(SITE, E)}.items():
        c = [('Inicio', '/'), (t, path)]
        page(path, t, d, f'<div class="page"><div class="wrap">{crumbs_html(c)}<div class="art solo"><main><h1>{E(t)}</h1><div class="prose">{b}</div></main></div></div></div>', crumbs=c)

    page('/404.html', 'Página no encontrada', 'La página que buscas no existe. Vuelve a la tabla periódica interactiva o consulta la lista de los 118 elementos químicos.',
         '<div class="page"><div class="wrap" style="text-align:center;padding:60px 0"><h1>Esta página no existe</h1><p class="lead" style="margin:auto">Puede que el enlace esté mal escrito.</p><p style="margin-top:22px"><a class="btn btn-p" href="/">Ir a la tabla periódica</a> <a class="btn" href="/elementos/">Lista de elementos</a></p></div></div>', sitemap=False)
    open('robots.txt', 'w', encoding='utf-8', newline='\n').write(f'User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n')
    open('sitemap.xml', 'w', encoding='utf-8', newline='\n').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{D}{p}</loc><lastmod>{SITE["updated_iso"]}</lastmod></url>\n' for p in PAGES) + '</urlset>\n')
    open('assets/favicon.svg', 'w', encoding='utf-8', newline='\n').write(svg.LOGO.replace('class="logo-mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))
    if SITE['adsense']: open('ads.txt', 'w', encoding='utf-8', newline='\n').write(f"google.com, {SITE['adsense'].replace('ca-', '')}, DIRECT, f08c47fec0942fa0\n")
    print(f'{len(PAGES) + 1} páginas generadas ({len(TEXTOS)} fichas de elementos, {len(M)} moléculas, {len(TOOLS)} herramientas, {len(G)} guías)')

if __name__ == '__main__':
    build()
