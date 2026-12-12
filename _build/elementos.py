# Datos de los 118 elementos a partir del conjunto oficial de PubChem (NIH),
# con nombres en español, posición en la tabla y capas electrónicas calculadas.
import json, os, re
AQUI = os.path.dirname(__file__)

NOMBRES = ('Hidrógeno Helio Litio Berilio Boro Carbono Nitrógeno Oxígeno Flúor Neón Sodio Magnesio Aluminio Silicio Fósforo Azufre Cloro Argón '
 'Potasio Calcio Escandio Titanio Vanadio Cromo Manganeso Hierro Cobalto Níquel Cobre Zinc Galio Germanio Arsénico Selenio Bromo Kriptón '
 'Rubidio Estroncio Itrio Circonio Niobio Molibdeno Tecnecio Rutenio Rodio Paladio Plata Cadmio Indio Estaño Antimonio Telurio Yodo Xenón '
 'Cesio Bario Lantano Cerio Praseodimio Neodimio Prometio Samario Europio Gadolinio Terbio Disprosio Holmio Erbio Tulio Iterbio Lutecio '
 'Hafnio Tantalio Wolframio Renio Osmio Iridio Platino Oro Mercurio Talio Plomo Bismuto Polonio Astato Radón '
 'Francio Radio Actinio Torio Protactinio Uranio Neptunio Plutonio Americio Curio Berkelio Californio Einstenio Fermio Mendelevio Nobelio Laurencio '
 'Rutherfordio Dubnio Seaborgio Bohrio Hasio Meitnerio Darmstatio Roentgenio Copernicio Nihonio Flerovio Moscovio Livermorio Teneso Oganesón').split()
assert len(NOMBRES) == 118

CATEGORIAS = {
 'Nonmetal': ('No metal', 'nometal'), 'Noble gas': ('Gas noble', 'noble'), 'Alkali metal': ('Metal alcalino', 'alcalino'),
 'Alkaline earth metal': ('Metal alcalinotérreo', 'alcalinoterreo'), 'Metalloid': ('Metaloide', 'metaloide'), 'Halogen': ('Halógeno', 'halogeno'),
 'Post-transition metal': ('Metal del bloque p', 'postransicion'), 'Transition metal': ('Metal de transición', 'transicion'),
 'Lanthanide': ('Lantánido', 'lantanido'), 'Actinide': ('Actínido', 'actinido'),
}
ESTADOS = {'Gas': 'Gas', 'Liquid': 'Líquido', 'Solid': 'Sólido', 'Expected to be a Solid': 'Sólido (previsto)', 'Expected to be a Gas': 'Gas (previsto)'}

def posicion(z):
    """Devuelve (fila, columna) de la tabla larga de 18 columnas; filas 9 y 10 para lantánidos y actínidos."""
    lim = [0, 2, 10, 18, 36, 54, 86, 118]
    p = next(i for i in range(1, 8) if z <= lim[i]); i = z - lim[p - 1] - 1
    if p == 1: return 1, (1 if z == 1 else 18)
    if p in (2, 3): return p, (i + 1 if i < 2 else i + 11)
    if p in (4, 5): return p, i + 1
    if i < 2: return p, i + 1
    if i <= 16: return (9 if p == 6 else 10), i + 1   # bloque f: columnas 3..17
    return p, i - 13

def slug(nombre):
    t = nombre.lower()
    for a, b in zip('áéíóúñ', 'aeioun'): t = t.replace(a, b)
    return t

def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None

def cargar():
    raw = json.load(open(os.path.join(AQUI, 'datos', 'pubchem_tabla.json'), encoding='utf-8'))['Table']
    cols = raw['Columns']['Column']
    filas = [dict(zip(cols, r['Cell'])) for r in raw['Row']]
    conf = {f['Symbol']: f['ElectronConfiguration'] for f in filas}
    def expandir(c, prof=0):
        m = re.match(r'\[(\w+)\]\s*(.*)', c)
        if m and prof < 6: return expandir(conf[m.group(1)], prof + 1) + ' ' + m.group(2)
        return c
    els = []
    for f in filas:
        z = int(f['AtomicNumber']); fila, col = posicion(z)
        capas = {}
        for n, l, e in re.findall(r'(\d)([spdf])(\d+)', expandir(f['ElectronConfiguration'])):
            capas[int(n)] = capas.get(int(n), 0) + int(e)
        capas = [capas.get(n, 0) for n in range(1, max(capas) + 1)] if capas else []
        cat_es, cat_id = CATEGORIAS.get(f['GroupBlock'], (f['GroupBlock'], 'otro'))
        anio = f['YearDiscovered']
        els.append(dict(
            z=z, s=f['Symbol'], n=NOMBRES[z - 1], slug=slug(NOMBRES[z - 1]), en_name=f['Name'],
            masa=num(f['AtomicWeight']), color=f['CPKHexColor'] or 'cccccc', conf=re.sub(r'\s*\(.*?\)', '', f['ElectronConfiguration']).strip(),
            eneg=num(f['Electronegativity']), radio=num(f['AtomicRadius']), ion=num(f['IonizationEnergy']), afin=num(f['ElectronAffinity']),
            ox=f['OxidationStates'], estado=ESTADOS.get(f['StandardState'], f['StandardState'] or '—'),
            fus=num(f['MeltingPoint']), ebu=num(f['BoilingPoint']), dens=num(f['Density']),
            cat=cat_es, catid=cat_id, anio=('Antigüedad' if anio == 'Ancient' else anio),
            fila=fila, col=col, periodo=(fila if fila <= 7 else fila - 3), grupo=(col if fila <= 7 else None), capas=capas))
    return els

if __name__ == '__main__':
    E = cargar()
    for z in (1, 6, 8, 26, 57, 79, 92, 118):
        e = E[z - 1]; print(e['z'], e['s'], e['n'], e['fila'], e['col'], e['periodo'], e['grupo'], e['cat'], e['capas'], e['estado'], e['anio'])
    print(len({(e['fila'], e['col']) for e in E}), 'posiciones únicas')
