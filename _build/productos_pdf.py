# Genera los productos digitales de pago (FUERA del repositorio) y sus vistas previas (dentro, con marca de agua).
# Uso: py _build/productos_pdf.py
import os, sys, re, random
from fractions import Fraction
from math import gcd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
sys.path.insert(0, '_build'); sys.stdout.reconfigure(encoding='utf-8')
from config import SITE
from elementos import cargar, CATEGORIAS
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A3, A2, A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FD = '_build/fuentes_pdf'
for n in ('Inter-Regular', 'Inter-Bold', 'SpaceGrotesk-Bold'): pdfmetrics.registerFont(TTFont(n, f'{FD}/{n}.ttf'))
ELS = cargar(); BY = {e['s']: e for e in ELS}
OUT = SITE['carpeta_productos']; os.makedirs(OUT, exist_ok=True); os.makedirs('assets/tienda', exist_ok=True)
NOMBRE = SITE['name']
# Colores por familia (mismos que la web): (fondo, borde/tinta)
COL = {'nometal': ('#bff0d4', '#0c5a35'), 'noble': ('#e2d7ff', '#4a2a9e'), 'alcalino': ('#ffd3cc', '#8f2316'), 'alcalinoterreo': ('#ffe2c2', '#8a4400'),
       'metaloide': ('#c5f2ee', '#0b5b56'), 'halogeno': ('#fff1b8', '#735400'), 'postransicion': ('#d9e6ef', '#2c4558'), 'transicion': ('#cfe6ff', '#0d3f80'),
       'lantanido': ('#ffd9ec', '#8a1652'), 'actinido': ('#f5d6ff', '#6c1a86'), 'otro': ('#e6edf2', '#3b5161')}
AZUL, TURQ, TINTA = '#0b4f7c', '#10b5ae', '#0b2a3c'
def num(x, d=3): return '—' if x is None else f'{x:.{d}f}'.rstrip('0').rstrip('.').replace('.', ',')
def dec2(x): return f'{x:.2f}'.replace('.', ',')

# ======================= PÓSTER =======================
def poster(tam, ruta):
    W, H = landscape(tam); c = canvas.Canvas(ruta, pagesize=(W, H)); k = W / landscape(A3)[0]
    c.setTitle(f'Tabla periódica de los elementos · {NOMBRE}'); c.setAuthor(NOMBRE)
    c.setFillColor(HexColor('#f4fafc')); c.rect(0, 0, W, H, stroke=0, fill=1)
    m = 34 * k; c.setFillColor(HexColor(AZUL)); c.rect(0, H - 92 * k, W, 92 * k, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('SpaceGrotesk-Bold', 34 * k); c.drawString(m, H - 56 * k, 'Tabla periódica de los elementos')
    c.setFont('Inter-Regular', 12 * k); c.drawString(m, H - 76 * k, f'{NOMBRE} · datos oficiales de PubChem (NIH) · {SITE["updated"]}')
    c.setFont('SpaceGrotesk-Bold', 20 * k); c.drawRightString(W - m, H - 60 * k, NOMBRE)
    top = H - 112 * k; gw = (W - 2 * m) / 18; gh = min(gw * 1.12, (top - 40 * k) / 10.35); gap = 3 * k
    for e in ELS:
        fila = e['fila'] - (0.65 if e['fila'] > 7 else 0)
        x = m + (e['col'] - 1) * gw; y = top - fila * gh
        fondo, tinta = COL.get(e['catid'], COL['otro'])
        c.setFillColor(HexColor(fondo)); c.setStrokeColor(HexColor(tinta)); c.setLineWidth(.6 * k)
        c.roundRect(x + gap / 2, y + gap / 2, gw - gap, gh - gap, 5 * k, stroke=1, fill=1)
        c.setFillColor(HexColor(tinta))
        c.setFont('Inter-Bold', 6.2 * k); c.drawString(x + 5 * k, y + gh - 11 * k, str(e['z']))
        c.setFont('Inter-Regular', 5.2 * k); c.drawRightString(x + gw - 5 * k, y + gh - 11 * k, num(e['masa'], 3))
        c.setFont('SpaceGrotesk-Bold', 17 * k); c.drawCentredString(x + gw / 2, y + gh * .43, e['s'])
        nombre = e['n'] if len(e['n']) <= 11 else e['n'][:10] + '.'
        c.setFont('Inter-Regular', 5.6 * k); c.drawCentredString(x + gw / 2, y + gh * .25, nombre)
        conf = e['conf'] if len(e['conf']) <= 16 else e['conf'][:15] + '…'
        c.setFont('Inter-Regular', 4.3 * k); c.drawCentredString(x + gw / 2, y + 6 * k, conf)
    for fila, txt in ((6, '57–71'), (7, '89–103')):
        x = m + 2 * gw; y = top - fila * gh
        c.setStrokeColor(HexColor('#9fb4c4')); c.setDash(2 * k, 2 * k); c.roundRect(x + gap / 2, y + gap / 2, gw - gap, gh - gap, 5 * k, stroke=1, fill=0); c.setDash()
        c.setFillColor(HexColor('#4a6577')); c.setFont('Inter-Regular', 6 * k); c.drawCentredString(x + gw / 2, y + gh / 2, txt)
    # Leyenda en el hueco central
    lx, ly = m + 2.4 * gw, top - 1.2 * gh
    c.setFillColor(HexColor(TINTA)); c.setFont('SpaceGrotesk-Bold', 13 * k); c.drawString(lx, ly, 'Familias')
    for i, (nombre, cid) in enumerate(CATEGORIAS.values()):
        col, fil = i % 3, i // 3; xx = lx + col * 2.9 * gw; yy = ly - 18 * k - fil * 15 * k
        fondo, tinta = COL.get(cid, COL['otro'])
        c.setFillColor(HexColor(fondo)); c.setStrokeColor(HexColor(tinta)); c.roundRect(xx, yy - 2 * k, 11 * k, 11 * k, 2.5 * k, stroke=1, fill=1)
        c.setFillColor(HexColor(TINTA)); c.setFont('Inter-Regular', 8 * k); c.drawString(xx + 16 * k, yy + 1 * k, nombre)
    c.setFont('Inter-Regular', 6.5 * k); c.setFillColor(HexColor('#4a6577'))
    c.drawString(lx, ly - 82 * k, 'Cada casilla: número atómico · masa atómica (u) · símbolo · nombre · configuración electrónica')
    c.drawString(m, 16 * k, f'© {NOMBRE} · {SITE["domain"].replace("https://", "")} · Uso personal y educativo. Datos: PubChem, National Library of Medicine (EE. UU.).')
    c.showPage(); c.save()

# ======================= QUÍMICA PARA LAS FICHAS =======================
ORDEN = ['1s', '2s', '2p', '3s', '3p', '4s', '3d', '4p', '5s', '4d', '5p', '6s', '4f', '5d', '6p', '7s', '5f', '6d', '7p']; CAP = {'s': 2, 'p': 6, 'd': 10, 'f': 14}
def moeller(z):
    r, out = z, []
    for o in ORDEN:
        if r <= 0: break
        k = min(r, CAP[o[1]]); out.append((o, k)); r -= k
    return out
def expandir(conf):
    m = re.match(r'\[(\w+)\]\s*(.*)', conf)
    return expandir(BY[m.group(1)]['conf']) + ' ' + m.group(2) if m else conf
def mapa(txt): return sorted(re.findall(r'(\d[spdf])(\d+)', txt))
def parsear(f):
    f = f.replace('·', '.').replace('*', '.'); tot = {}
    def grupo(s):
        c, i = {}, 0
        while i < len(s):
            if s[i] == '(':
                j, prof = i + 1, 1
                while prof: prof += {'(': 1, ')': -1}.get(s[j], 0); j += 1
                sub = grupo(s[i + 1:j - 1]); mm = re.match(r'\d+', s[j:]); n = int(mm.group()) if mm else 1; j += len(mm.group()) if mm else 0
                for k, v in sub.items(): c[k] = c.get(k, 0) + v * n
                i = j
            else:
                mm = re.match(r'([A-Z][a-z]?)(\d*)', s[i:]); el, n = mm.group(1), int(mm.group(2) or 1)
                assert el in BY, el; c[el] = c.get(el, 0) + n; i += len(mm.group())
        return c
    for parte in f.split('.'):
        mm = re.match(r'(\d*)(.*)', parte); k = int(mm.group(1) or 1)
        for el, n in grupo(mm.group(2)).items(): tot[el] = tot.get(el, 0) + n * k
    return tot
def masa(f): return sum(n * BY[e]['masa'] for e, n in parsear(f).items())
def ajustar(ec):
    izq, der = [[s.strip() for s in l.split('+')] for l in ec.split('->')]
    sp = izq + der; comp = [parsear(s) for s in sp]; els = sorted({e for c in comp for e in c}); n = len(sp)
    A = [[Fraction(c.get(e, 0) * (1 if j < len(izq) else -1)) for j, c in enumerate(comp)] for e in els]
    piv, fila = [], 0
    for col in range(n):
        p = next((i for i in range(fila, len(A)) if A[i][col] != 0), None)
        if p is None: continue
        A[fila], A[p] = A[p], A[fila]; pv = A[fila][col]; A[fila] = [x / pv for x in A[fila]]
        for i in range(len(A)):
            if i != fila and A[i][col] != 0: k = A[i][col]; A[i] = [a - k * b for a, b in zip(A[i], A[fila])]
        piv.append(col); fila += 1
    libres = [c for c in range(n) if c not in piv]; assert len(libres) == 1, ec
    L = libres[0]; x = [Fraction(0)] * n; x[L] = Fraction(1)
    for i, c in enumerate(piv): x[c] = -A[i][L]
    mcm = 1
    for v in x: mcm = mcm * v.denominator // gcd(mcm, v.denominator)
    ent = [int(v * mcm) for v in x]; g = 0
    for v in ent: g = gcd(g, abs(v))
    ent = [v // g for v in ent]
    if ent[0] < 0: ent = [-v for v in ent]
    assert all(v > 0 for v in ent), ec
    for e in els:   # comprobación independiente
        assert sum(comp[j].get(e, 0) * ent[j] for j in range(len(izq))) == sum(comp[j].get(e, 0) * ent[j] for j in range(len(izq), n)), ec
    return izq, der, ent

# ======================= FICHAS PDF =======================
class Doc:
    def __init__(s, ruta):
        s.W, s.H = A4; s.c = canvas.Canvas(ruta, pagesize=A4); s.c.setTitle(f'Fichas de ejercicios de química · {NOMBRE}'); s.c.setAuthor(NOMBRE)
        s.m = 52; s.pag = 0; s.nueva()
    def nueva(s):
        if s.pag: s.pie(); s.c.showPage()
        s.pag += 1; s.y = s.H - 60
    def pie(s):
        s.c.setFont('Inter-Regular', 8); s.c.setFillColor(HexColor('#4a6577'))
        s.c.drawString(s.m, 28, f'{NOMBRE} · Fichas de ejercicios de química · uso personal y en el aula'); s.c.drawRightString(s.W - s.m, 28, str(s.pag))
    def espacio(s, h):
        if s.y - h < 60: s.nueva()
    def titulo(s, t, sub=''):
        s.espacio(76); s.c.setFillColor(HexColor(AZUL)); s.c.roundRect(s.m - 8, s.y - 42, s.W - 2 * s.m + 16, 54, 10, stroke=0, fill=1)
        s.c.setFillColor(white); s.c.setFont('SpaceGrotesk-Bold', 17); s.c.drawString(s.m + 6, s.y - 14, t)
        if sub: s.c.setFont('Inter-Regular', 9); s.c.setFillColor(HexColor('#d8f1f6')); s.c.drawString(s.m + 6, s.y - 31, sub)
        s.y -= 66
    def parrafo(s, txt, fuente='Inter-Regular', t=10, color=TINTA, sang=0, interl=14):
        s.c.setFont(fuente, t); s.c.setFillColor(HexColor(color)); ancho = s.W - 2 * s.m - sang; linea = ''
        for pal in txt.split(' '):
            prueba = (linea + ' ' + pal).strip()
            if pdfmetrics.stringWidth(prueba, fuente, t) > ancho:
                s.espacio(interl); s.c.drawString(s.m + sang, s.y, linea); s.y -= interl; linea = pal
            else: linea = prueba
        if linea: s.espacio(interl); s.c.drawString(s.m + sang, s.y, linea); s.y -= interl
    def quimica(s, x, y, txt, t=10.5, fuente='Inter-Regular'):
        """Escribe fórmulas con subíndices (H2SO4 → H₂SO₄) y superíndices (^5); devuelve la x final."""
        for tok in re.findall(r'\^\d+|(?<=[A-Za-z\)\]])\d+|[^\^\d]+|\d+', txt):
            if tok.startswith('^'):
                s.c.setFont(fuente, t * .66); s.c.drawString(x, y + t * .38, tok[1:]); x += pdfmetrics.stringWidth(tok[1:], fuente, t * .66)
            elif tok.isdigit() and re.search(r'[A-Za-z\)\]]$', txt[:txt.find(tok)] if False else 'a'):
                s.c.setFont(fuente, t); s.c.drawString(x, y, tok); x += pdfmetrics.stringWidth(tok, fuente, t)
            else:
                s.c.setFont(fuente, t); s.c.drawString(x, y, tok); x += pdfmetrics.stringWidth(tok, fuente, t)
        return x
    def formula(s, x, y, f, t=10.5, fuente='Inter-Regular'):
        """Fórmula química: los números tras un símbolo o paréntesis van como subíndice; el coeficiente inicial, normal."""
        mm = re.match(r'(\d*)(.*)', f); coef, resto = mm.group(1), mm.group(2)
        s.c.setFont(fuente, t)
        if coef: s.c.drawString(x, y, coef + ' '); x += pdfmetrics.stringWidth(coef + ' ', fuente, t)
        for tok in re.findall(r'\d+|[^\d]+', resto):
            if tok.isdigit(): s.c.setFont(fuente, t * .7); s.c.drawString(x, y - t * .22, tok); x += pdfmetrics.stringWidth(tok, fuente, t * .7)
            else: s.c.setFont(fuente, t); s.c.drawString(x, y, tok); x += pdfmetrics.stringWidth(tok, fuente, t)
        return x
    def flecha(s, x, y, t=10.5):
        s.c.setLineWidth(.9); s.c.line(x + 4, y + t * .32, x + 22, y + t * .32)
        p = s.c.beginPath(); p.moveTo(x + 22, y + t * .32 + 3); p.lineTo(x + 27, y + t * .32); p.lineTo(x + 22, y + t * .32 - 3); p.close(); s.c.drawPath(p, fill=1, stroke=0)
        return x + 32
    def config(s, x, y, pares, t=10.5):
        for o, k in pares:
            s.c.setFont('Inter-Regular', t); s.c.drawString(x, y, o); x += pdfmetrics.stringWidth(o, 'Inter-Regular', t)
            s.c.setFont('Inter-Regular', t * .66); s.c.drawString(x, y + t * .4, str(k)); x += pdfmetrics.stringWidth(str(k), 'Inter-Regular', t * .66) + 4
        return x

def fichas(ruta):
    rnd = random.Random(2026)
    d = Doc(ruta); c = d.c
    # Portada
    c.setFillColor(HexColor(AZUL)); c.rect(0, d.H - 300, d.W, 300, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('SpaceGrotesk-Bold', 30); c.drawString(d.m, d.H - 150, 'Fichas de ejercicios')
    c.drawString(d.m, d.H - 186, 'de química'); c.setFont('Inter-Regular', 12)
    c.drawString(d.m, d.H - 216, 'Configuración electrónica · Masa molar · Ajuste de ecuaciones'); c.drawString(d.m, d.H - 236, f'60 ejercicios con soluciones paso a paso · {NOMBRE}')
    d.y = d.H - 340
    d.parrafo('Cómo usar estas fichas', 'SpaceGrotesk-Bold', 14)
    for t in ['Resuelve cada ejercicio en un papel antes de mirar la solución. Las soluciones están al final, separadas por apartados.',
              'Los datos de masas atómicas proceden de PubChem (NIH). Redondea como te indique tu profesor; aquí se dan con dos decimales.',
              'Las soluciones se han calculado y comprobado automáticamente: en el ajuste de ecuaciones se verifica que haya los mismos átomos a cada lado.',
              f'Puedes repasar la teoría y comprobar más ejercicios gratis en {SITE["domain"].replace("https://", "")}.']:
        d.parrafo('• ' + t, sang=6); d.y -= 4
    # --- Apartado 1: configuración electrónica
    candidatos = [e for e in ELS if 3 <= e['z'] <= 56]; rnd.shuffle(candidatos)
    elegidos = sorted(candidatos[:18] + [BY['Cr'], BY['Cu']], key=lambda e: e['z'])
    d.nueva(); d.titulo('1. Configuración electrónica', 'Escribe la configuración electrónica de cada elemento y di cuántos electrones tiene en su última capa.')
    for i, e in enumerate(elegidos, 1):
        d.espacio(26); c.setFillColor(HexColor(TINTA)); c.setFont('Inter-Bold', 10.5); c.drawString(d.m, d.y, f'{i}.')
        c.setFont('Inter-Regular', 10.5); c.drawString(d.m + 22, d.y, f'{e["n"]} ({e["s"]}), Z = {e["z"]}')
        c.setStrokeColor(HexColor('#cfe1e9')); c.line(d.m + 190, d.y - 2, d.W - d.m, d.y - 2); d.y -= 26
    # --- Apartado 2: masa molar
    COMP = ['H2O', 'CO2', 'NH3', 'CH4', 'NaCl', 'KCl', 'NaOH', 'HNO3', 'H2SO4', 'H3PO4', 'CaCO3', 'MgCl2', 'Na2CO3', 'Fe2O3', 'C2H5OH', 'Ca(OH)2', 'KMnO4', 'NH4NO3', 'Al2(SO4)3', 'CuSO4·5H2O']
    d.nueva(); d.titulo('2. Masa molar y composición', 'Calcula la masa molar de cada compuesto y el porcentaje en masa del primer elemento de la fórmula.')
    for i, f in enumerate(COMP, 1):
        d.espacio(26); c.setFillColor(HexColor(TINTA)); c.setFont('Inter-Bold', 10.5); c.drawString(d.m, d.y, f'{i}.')
        d.formula(d.m + 22, d.y, f); c.setStrokeColor(HexColor('#cfe1e9')); c.line(d.m + 150, d.y - 2, d.W - d.m, d.y - 2); d.y -= 26
    # --- Apartado 3: ajuste
    EC = ['H2 + O2 -> H2O', 'Mg + O2 -> MgO', 'Na + Cl2 -> NaCl', 'N2 + H2 -> NH3', 'Fe + O2 -> Fe2O3', 'Al + O2 -> Al2O3', 'CH4 + O2 -> CO2 + H2O',
          'C2H6 + O2 -> CO2 + H2O', 'C3H8 + O2 -> CO2 + H2O', 'C8H18 + O2 -> CO2 + H2O', 'C6H12O6 + O2 -> CO2 + H2O', 'CaCO3 -> CaO + CO2', 'KClO3 -> KCl + O2',
          'Zn + HCl -> ZnCl2 + H2', 'Al + HCl -> AlCl3 + H2', 'Fe2O3 + CO -> Fe + CO2', 'NaOH + H2SO4 -> Na2SO4 + H2O', 'P4 + O2 -> P4O10',
          'Cu + HNO3 -> Cu(NO3)2 + NO + H2O', 'KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2']
    ajustes = [ajustar(ec) for ec in EC]
    d.nueva(); d.titulo('3. Ajuste de ecuaciones químicas', 'Escribe los coeficientes que ajustan cada reacción.')
    for i, (izq, der, _) in enumerate(ajustes, 1):
        d.espacio(28); c.setFillColor(HexColor(TINTA)); c.setFont('Inter-Bold', 10.5); c.drawString(d.m, d.y, f'{i}.')
        x = d.m + 22
        for j, sp in enumerate(izq):
            if j: c.setFont('Inter-Regular', 10.5); c.drawString(x + 3, d.y, '+'); x += 14
            c.setFont('Inter-Regular', 10.5); c.drawString(x, d.y, '___'); x += 22; x = d.formula(x, d.y, sp) + 4
        x = d.flecha(x, d.y)
        for j, sp in enumerate(der):
            if j: c.setFont('Inter-Regular', 10.5); c.drawString(x + 3, d.y, '+'); x += 14
            c.setFont('Inter-Regular', 10.5); c.drawString(x, d.y, '___'); x += 22; x = d.formula(x, d.y, sp) + 4
        d.y -= 28
    # ================= SOLUCIONES =================
    d.nueva(); d.titulo('Soluciones · 1. Configuración electrónica', 'Configuración según el diagrama de Moeller; si la real es distinta, se indica.')
    for i, e in enumerate(elegidos, 1):
        d.espacio(40); c.setFillColor(HexColor(TINTA)); c.setFont('Inter-Bold', 10); c.drawString(d.m, d.y, f'{i}. {e["n"]} ({e["s"]}, Z = {e["z"]})')
        d.y -= 15; x = d.config(d.m + 14, d.y, moeller(e['z']), 9.5)
        real_distinta = mapa(expandir(e['conf'])) != mapa(' '.join(f'{o}{k}' for o, k in moeller(e['z'])))
        d.y -= 14; c.setFont('Inter-Regular', 9); c.setFillColor(HexColor('#4a6577'))
        ult = e['capas'][-1]
        nota = f'Electrones por capa: {" · ".join(map(str, e["capas"]))} · última capa: {ult} {"electrón" if ult == 1 else "electrones"}.'
        c.drawString(d.m + 14, d.y, nota)
        if real_distinta:
            d.y -= 14; c.setFillColor(HexColor('#8a4400')); c.setFont('Inter-Bold', 9); txt = 'Excepción · configuración real: '
            c.drawString(d.m + 14, d.y, txt); x = d.m + 14 + pdfmetrics.stringWidth(txt, 'Inter-Bold', 9)
            nucleo = re.match(r'\[\w+\]', e['conf']); c.setFont('Inter-Regular', 9)
            if nucleo: c.drawString(x, d.y, nucleo.group() + ' '); x += pdfmetrics.stringWidth(nucleo.group() + ' ', 'Inter-Regular', 9)
            d.config(x, d.y, re.findall(r'(\d[spdf])(\d+)', e['conf']), 9)
        d.y -= 16
    d.nueva(); d.titulo('Soluciones · 2. Masa molar y composición', 'Masas atómicas de PubChem; resultados redondeados a dos decimales.')
    for i, f in enumerate(COMP, 1):
        comp = parsear(f); M = masa(f); prim = next(iter(comp))
        d.espacio(34); c.setFillColor(HexColor(TINTA)); c.setFont('Inter-Bold', 10); c.drawString(d.m, d.y, f'{i}.')
        x = d.formula(d.m + 22, d.y, f, 10, 'Inter-Bold'); c.setFont('Inter-Regular', 10); c.drawString(x + 8, d.y, f'M = {dec2(M)} g/mol')
        d.y -= 14; c.setFont('Inter-Regular', 8.8); c.setFillColor(HexColor('#4a6577'))
        partes = ' + '.join(f'{n}·{dec2(BY[e]["masa"])}' if n > 1 else dec2(BY[e]['masa']) for e, n in comp.items())
        c.drawString(d.m + 22, d.y, f'{partes} = {dec2(M)} g/mol · % de {BY[prim]["n"].lower()}: {dec2(comp[prim] * BY[prim]["masa"] / M * 100)} %'); d.y -= 18
    d.nueva(); d.titulo('Soluciones · 3. Ajuste de ecuaciones', 'Coeficientes mínimos enteros, comprobados átomo a átomo.')
    for i, (izq, der, ent) in enumerate(ajustes, 1):
        d.espacio(24); c.setFillColor(HexColor(TINTA)); c.setFont('Inter-Bold', 10.5); c.drawString(d.m, d.y, f'{i}.')
        x = d.m + 22; sp = izq + der
        for j, s in enumerate(sp):
            if j == len(izq): x = d.flecha(x, d.y)
            elif j: c.setFont('Inter-Regular', 10.5); c.drawString(x + 3, d.y, '+'); x += 14
            coef = f'{ent[j]}' if ent[j] > 1 else ''
            if coef: c.setFont('Inter-Bold', 10.5); c.drawString(x, d.y, coef); x += pdfmetrics.stringWidth(coef, 'Inter-Bold', 10.5) + 3
            x = d.formula(x, d.y, s) + 4
        d.y -= 24
    d.pie(); c.showPage(); c.save()
    return len(elegidos), len(COMP), len(ajustes)

# ======================= VISTAS PREVIAS (con marca de agua) =======================
def fuente(n, t): return ImageFont.truetype(f'{FD}/{n}.ttf', t)
def marca(im):
    capa = Image.new('RGBA', im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(capa); f = fuente('SpaceGrotesk-Bold', int(im.width * .06))
    for k in range(-2, 4):
        g.text((im.width * .1 + k * im.width * .28, im.height * .55 - k * im.height * .18), 'VISTA PREVIA', font=f, fill=(11, 79, 124, 60))
    return Image.alpha_composite(im.convert('RGBA'), capa.rotate(18, resample=Image.BICUBIC)).convert('RGB')
def vista_poster(ruta):
    W, H = 1400, 990; im = Image.new('RGB', (W, H), '#f4fafc'); g = ImageDraw.Draw(im)
    g.rectangle((0, 0, W, 96), fill=AZUL); g.text((40, 22), 'Tabla periódica de los elementos', font=fuente('SpaceGrotesk-Bold', 38), fill='white')
    g.text((40, 66), f'{NOMBRE} · datos oficiales de PubChem (NIH)', font=fuente('Inter-Regular', 16), fill='#d8f1f6')
    m = 30; gw = (W - 2 * m) / 18; top = 118; gh = min(gw * 1.12, (H - top - 20) / 10.35); fs, fz, fn = fuente('SpaceGrotesk-Bold', 24), fuente('Inter-Bold', 10), fuente('Inter-Regular', 9)
    for e in ELS:
        fila = e['fila'] - (0.65 if e['fila'] > 7 else 0); x = m + (e['col'] - 1) * gw; y = top + (fila - 1) * gh
        fondo, tinta = COL.get(e['catid'], COL['otro'])
        g.rounded_rectangle((x + 2, y + 2, x + gw - 2, y + gh - 2), 7, fill=fondo, outline=tinta)
        g.text((x + 6, y + 4), str(e['z']), font=fz, fill=tinta); g.text((x + gw / 2, y + gh * .5), e['s'], font=fs, fill=tinta, anchor='mm')
        g.text((x + gw / 2, y + gh * .8), e['n'][:10], font=fn, fill=tinta, anchor='mm')
    marca(im).save(ruta, 'JPEG', quality=82, optimize=True, progressive=True)
def vista_fichas(ruta):
    W, H = 1000, 1300; im = Image.new('RGB', (W, H), 'white'); g = ImageDraw.Draw(im)
    g.rectangle((0, 0, W, 420), fill=AZUL); g.text((70, 170), 'Fichas de ejercicios', font=fuente('SpaceGrotesk-Bold', 64), fill='white')
    g.text((70, 245), 'de química', font=fuente('SpaceGrotesk-Bold', 64), fill='white')
    g.text((70, 335), 'Configuración electrónica · Masa molar · Ajuste', font=fuente('Inter-Regular', 26), fill='#d8f1f6')
    y = 480
    for i, t in enumerate(['1. Configuración electrónica: 20 ejercicios', '2. Masa molar y composición: 20 ejercicios', '3. Ajuste de ecuaciones: 20 ejercicios', 'Soluciones paso a paso, comprobadas'], 1):
        g.rounded_rectangle((70, y, W - 70, y + 92), 18, fill='#eef8fb', outline='#cfe1e9'); g.text((100, y + 30), t, font=fuente('Inter-Bold', 28), fill=TINTA); y += 120
    marca(im).save(ruta, 'JPEG', quality=82, optimize=True, progressive=True)

if __name__ == '__main__':
    poster(A3, f'{OUT}/{NOMBRE.lower()}-tabla-periodica-A3.pdf'); poster(A2, f'{OUT}/{NOMBRE.lower()}-tabla-periodica-A2.pdf')
    n = fichas(f'{OUT}/{NOMBRE.lower()}-fichas-de-ejercicios.pdf')
    vista_poster('assets/tienda/poster-vista.jpg'); vista_fichas('assets/tienda/fichas-vista.jpg')
    print('Productos en', OUT, '·', os.listdir(OUT)); print('Ejercicios (configuración, masa molar, ajuste):', n)
