# Ejercicios resueltos. Las soluciones numéricas se CALCULAN aquí (no se escriben a mano) y los ajustes
# de ecuaciones se comprueban contando átomos, para que no haya errores.
import math, re
from collections import Counter

NA = 6.02214076e23
M_AT = dict(H=1.008, C=12.01, N=14.01, O=16.00, Na=22.99, Mg=24.31, Al=26.98, P=30.97, S=32.07,
            Cl=35.45, K=39.10, Ca=40.08, Fe=55.85, Cu=63.55, Zn=65.38)

def num(x, d=2):
    s = f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')
    return s

def sci(x, d=2):
    e = int(math.floor(math.log10(abs(x)))); m = x / 10 ** e
    return f'{num(m, d)} · 10<sup>{e}</sup>'

def atomos(f):
    """Cuenta átomos de una fórmula con paréntesis e hidratos (CuSO4·5H2O)."""
    def grupo(t, i):
        c = Counter()
        while i < len(t):
            if t[i] == '(':
                sub_c, i = grupo(t, i + 1)
                m = re.match(r'\d+', t[i:]); n = int(m.group()) if m else 1; i += m.end() if m else 0
                for e, v in sub_c.items(): c[e] += v * n
            elif t[i] == ')':
                return c, i + 1
            else:
                m = re.match(r'([A-Z][a-z]?)(\d*)', t[i:]); c[m.group(1)] += int(m.group(2) or 1); i += m.end()
        return c, i
    total = Counter()
    for parte in f.split('·'):
        k = re.match(r'^(\d+)', parte); mult = int(k.group(1)) if k else 1
        c, _ = grupo(parte[k.end():] if k else parte, 0)
        for e, v in c.items(): total[e] += v * mult
    return total

def M(f): return sum(M_AT[e] * n for e, n in atomos(f).items())

def sub(f):  # fórmula con subíndices HTML
    return re.sub(r'(?<=[A-Za-z\)])(\d+)', r'<sub>\1</sub>', f)

E = []  # páginas de ejercicios

# ---------- 1. Configuración electrónica ----------
E.append(dict(slug='configuracion-electronica', icono='🌀', guia='configuracion-electronica-paso-a-paso', herramienta='/herramientas/configuracion-electronica/',
 titulo='Ejercicios resueltos de configuración electrónica',
 desc='10 ejercicios resueltos de configuración electrónica: átomos neutros, iones, excepciones como el cromo y el cobre e identificar un elemento por su configuración.',
 intro='Para cada ejercicio, intenta escribir tú la configuración antes de abrir la solución. Recuerda el orden de llenado (diagrama de Moeller): 1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p…',
 items=[
  ('Escribe la configuración electrónica del sodio (Z = 11) e indica su grupo y período.', '1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>6</sup> 3s<sup>1</sup>, abreviada [Ne] 3s<sup>1</sup>. Tiene 3 capas (período 3) y 1 electrón de valencia en un orbital s (grupo 1, metales alcalinos).'),
  ('Escribe la configuración del cloro (Z = 17). ¿Cuántos electrones de valencia tiene?', '1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>6</sup> 3s<sup>2</sup> 3p<sup>5</sup>. En la última capa (n = 3) hay 2 + 5 = <strong>7 electrones de valencia</strong>: le falta uno para completar el octeto, por eso forma el ion Cl<sup>−</sup>.'),
  ('Escribe la configuración del calcio (Z = 20).', '1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>6</sup> 3s<sup>2</sup> 3p<sup>6</sup> 4s<sup>2</sup>, abreviada [Ar] 4s<sup>2</sup>. El 4s se llena antes que el 3d porque tiene menor energía.'),
  ('Escribe la configuración del hierro (Z = 26).', '[Ar] 3d<sup>6</sup> 4s<sup>2</sup> (en orden de llenado, 1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>6</sup> 3s<sup>2</sup> 3p<sup>6</sup> 4s<sup>2</sup> 3d<sup>6</sup>). Tras el argón (18 electrones) se llena el 4s con 2 y quedan 6 para el 3d.'),
  ('Escribe la configuración del bromo (Z = 35).', '[Ar] 3d<sup>10</sup> 4s<sup>2</sup> 4p<sup>5</sup>. Es un halógeno: como el cloro, termina en ns<sup>2</sup> np<sup>5</sup>.'),
  ('Escribe la configuración del ion óxido, O<sup>2−</sup> (Z del oxígeno = 8).', 'El oxígeno neutro tiene 8 electrones; el ion O<sup>2−</sup> ha ganado 2, así que tiene 10: 1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>6</sup>. Es <strong>isoelectrónico con el neón</strong>.'),
  ('Escribe la configuración del ion Ca<sup>2+</sup>.', 'El calcio tiene 20 electrones y pierde 2 (los del 4s): quedan 18, 1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>6</sup> 3s<sup>2</sup> 3p<sup>6</sup>, es decir, [Ar]. También es isoelectrónico con un gas noble.'),
  ('Escribe la configuración del ion Fe<sup>3+</sup>.', 'El hierro neutro es [Ar] 3d<sup>6</sup> 4s<sup>2</sup>. Al formar iones, los metales de transición pierden <strong>primero los electrones 4s</strong> y después los 3d: Fe<sup>3+</sup> = [Ar] 3d<sup>5</sup>. Es un error típico quitar los tres del 3d.'),
  ('¿Por qué la configuración del cromo (Z = 24) es [Ar] 3d<sup>5</sup> 4s<sup>1</sup> y no [Ar] 3d<sup>4</sup> 4s<sup>2</sup>? ¿Qué otro elemento del período 4 tiene una excepción parecida?', 'Porque tener los cinco orbitales 3d semillenos (3d<sup>5</sup>) es especialmente estable, y compensa pasar un electrón del 4s al 3d. El <strong>cobre</strong> (Z = 29) hace lo mismo para completar el 3d: [Ar] 3d<sup>10</sup> 4s<sup>1</sup>.'),
  ('¿Qué elemento tiene la configuración [Kr] 4d<sup>10</sup> 5s<sup>2</sup> 5p<sup>2</sup>?', 'El kriptón tiene 36 electrones; sumamos 10 + 2 + 2 = 14: en total 50 electrones. Es el elemento de Z = 50, el <strong>estaño (Sn)</strong>, del grupo 14 (termina en np<sup>2</sup>, como el carbono).'),
 ],
 fuentes=[('IUPAC · tabla periódica oficial de los elementos', 'https://iupac.org/what-we-do/periodic-table-of-elements/'), ('Wikipedia · configuración electrónica', 'https://es.wikipedia.org/wiki/Configuraci%C3%B3n_electr%C3%B3nica')]))

# ---------- 2. Masa molar ----------
def ej_masa(f, nombre):
    c = atomos(f)
    partes = ' + '.join(f'{n} × {num(M_AT[e], 2)} ({e})' for e, n in c.items())
    return (f'Calcula la masa molar del {nombre}, {sub(f)}.', f'Sumamos las masas atómicas de todos sus átomos: {partes} = <strong>{num(M(f), 2)} g/mol</strong>.')
masas = [('H2O', 'agua'), ('CO2', 'dióxido de carbono'), ('NaCl', 'cloruro de sodio'), ('H2SO4', 'ácido sulfúrico'), ('CaCO3', 'carbonato de calcio'),
         ('C6H12O6', 'glucosa'), ('Ca(OH)2', 'hidróxido de calcio'), ('Al2(SO4)3', 'sulfato de aluminio'), ('NH4NO3', 'nitrato de amonio'), ('CuSO4·5H2O', 'sulfato de cobre(II) pentahidratado')]
E.append(dict(slug='masa-molar', icono='🧮', guia='masa-molar-y-mol', herramienta='/herramientas/masa-molar/',
 titulo='Ejercicios resueltos de masa molar',
 desc='10 ejercicios resueltos de masa molar, desde el agua hasta compuestos con paréntesis e hidratos como el CuSO4·5H2O, con el cálculo detallado.',
 intro=f'Masas atómicas usadas (g/mol): ' + ', '.join(f'{e} = {num(v, 2)}' for e, v in M_AT.items() if e in 'H C N O Na Al S Ca Cu'.split()) + '. Recuerda: el subíndice de fuera de un paréntesis multiplica a todo lo que hay dentro, y en los hidratos se suma el agua.',
 items=[ej_masa(f, n) for f, n in masas],
 fuentes=[('IUPAC · pesos atómicos estándar', 'https://iupac.qmul.ac.uk/AtWt/'), ('BIPM · definición del mol', 'https://www.bipm.org/en/si-base-units/mole')]))

# ---------- 3. Moles, gramos y partículas ----------
mH2O, mNaCl, mCO2, mG, mH2SO4 = M('H2O'), M('NaCl'), M('CO2'), M('C6H12O6'), M('H2SO4')
E.append(dict(slug='moles-gramos-particulas', icono='⚖️', guia='masa-molar-y-mol', herramienta='/herramientas/masa-molar/',
 titulo='Ejercicios resueltos de moles, gramos y número de partículas',
 desc='10 ejercicios resueltos para pasar de gramos a moles, de moles a moléculas y átomos con el número de Avogadro, y de moles a litros de gas en condiciones normales.',
 intro='Fórmulas: n = m / M; N = n · N<sub>A</sub> (con N<sub>A</sub> = 6,022 · 10<sup>23</sup>); y, para gases en condiciones normales (0 °C y 1 atm), V = n · 22,4 L.',
 items=[
  ('¿Cuántos moles hay en 90 g de agua?', f'M(H<sub>2</sub>O) = {num(mH2O)} g/mol. n = 90 / {num(mH2O)} = <strong>{num(90 / mH2O)} mol</strong>.'),
  ('¿Cuántos gramos son 0,25 mol de cloruro de sodio?', f'M(NaCl) = {num(mNaCl)} g/mol. m = 0,25 × {num(mNaCl)} = <strong>{num(0.25 * mNaCl)} g</strong>.'),
  ('¿Cuántas moléculas hay en 2 mol de CO<sub>2</sub>?', f'N = 2 × 6,022 · 10<sup>23</sup> = <strong>{sci(2 * NA)} moléculas</strong>.'),
  ('¿Cuántas moléculas hay en 11 g de CO<sub>2</sub>?', f'n = 11 / {num(mCO2)} = {num(11 / mCO2, 3)} mol. N = {num(11 / mCO2, 3)} × 6,022 · 10<sup>23</sup> ≈ <strong>{sci(11 / mCO2 * NA)} moléculas</strong>.'),
  ('¿Cuántos átomos de hidrógeno hay en 1 mol de agua?', f'Cada molécula de H<sub>2</sub>O tiene 2 átomos de H, así que en 1 mol hay 2 mol de átomos de H: 2 × 6,022 · 10<sup>23</sup> = <strong>{sci(2 * NA)} átomos</strong>.'),
  ('¿Cuántos moles son 3,011 · 10<sup>23</sup> moléculas de oxígeno?', f'n = N / N<sub>A</sub> = 3,011 · 10<sup>23</sup> / 6,022 · 10<sup>23</sup> = <strong>{num(3.011e23 / NA)} mol</strong>.'),
  ('¿Cuánto pesa una sola molécula de agua?', f'm = M / N<sub>A</sub> = {num(mH2O)} g / 6,022 · 10<sup>23</sup> ≈ <strong>{sci(mH2O / NA)} g</strong>. Por eso los químicos cuentan por moles.'),
  ('¿Cuántos moles de átomos de oxígeno hay en 0,5 mol de H<sub>2</sub>SO<sub>4</sub>?', 'Cada molécula tiene 4 átomos de O: 0,5 × 4 = <strong>2 mol de átomos de O</strong>.'),
  ('¿Cuántos gramos son 0,1 mol de glucosa, C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>?', f'M = {num(mG)} g/mol. m = 0,1 × {num(mG)} = <strong>{num(0.1 * mG)} g</strong>.'),
  ('¿Qué volumen ocupan 11 g de CO<sub>2</sub> en condiciones normales?', f'n = 11 / {num(mCO2)} = {num(11 / mCO2, 3)} mol. V = {num(11 / mCO2, 3)} × 22,4 ≈ <strong>{num(11 / mCO2 * 22.4)} L</strong>.'),
 ],
 fuentes=[('BIPM · definición del mol y constante de Avogadro', 'https://www.bipm.org/en/si-base-units/mole'), ('Wikipedia · volumen molar', 'https://es.wikipedia.org/wiki/Volumen_molar')]))

# ---------- 4. Molaridad ----------
mNaOH, mKCl, mHCl = M('NaOH'), M('KCl'), M('HCl')
E.append(dict(slug='molaridad', icono='🧪', guia='molaridad-y-concentracion', herramienta='/herramientas/masa-molar/',
 titulo='Ejercicios resueltos de molaridad y diluciones',
 desc='10 ejercicios resueltos de molaridad: calcular la concentración, preparar disoluciones, diluciones con C1·V1 = C2·V2 y pasar del % en masa a molaridad.',
 intro='Fórmulas: M = n / V (V en litros de disolución); n = m / M<sub>molar</sub>; diluciones: C<sub>1</sub> · V<sub>1</sub> = C<sub>2</sub> · V<sub>2</sub>.',
 items=[
  ('Se disuelven 20 g de NaOH en agua hasta 500 mL de disolución. ¿Cuál es la molaridad?', f'n = 20 / {num(mNaOH)} = {num(20 / mNaOH, 3)} mol; V = 0,500 L. M = {num(20 / mNaOH, 3)} / 0,500 = <strong>{num(20 / mNaOH / 0.5)} M</strong>.'),
  ('¿Cuántos gramos de KCl hacen falta para preparar 250 mL de disolución 0,2 M?', f'n = 0,2 × 0,250 = 0,05 mol. m = 0,05 × {num(mKCl)} = <strong>{num(0.05 * mKCl)} g</strong>.'),
  ('¿Cuántos moles de soluto hay en 150 mL de una disolución 0,4 M?', f'n = M · V = 0,4 × 0,150 = <strong>{num(0.4 * 0.15, 3)} mol</strong>.'),
  ('¿Qué volumen de disolución 0,5 M contiene 0,1 mol de soluto?', f'V = n / M = 0,1 / 0,5 = 0,2 L = <strong>200 mL</strong>.'),
  ('Se toman 25 mL de HCl 2 M y se diluyen hasta 100 mL. ¿Qué concentración queda?', f'C<sub>2</sub> = C<sub>1</sub> · V<sub>1</sub> / V<sub>2</sub> = 2 × 25 / 100 = <strong>{num(2 * 25 / 100, 1)} M</strong>.'),
  ('¿Qué volumen de una disolución 6 M necesitas para preparar 300 mL de disolución 0,5 M?', f'V<sub>1</sub> = C<sub>2</sub> · V<sub>2</sub> / C<sub>1</sub> = 0,5 × 300 / 6 = <strong>{num(0.5 * 300 / 6, 0)} mL</strong>, que se completan con agua hasta 300 mL.'),
  ('Una disolución contiene 5,85 g de NaCl en 200 mL. ¿Cuál es su concentración en g/L y en mol/L?', f'En g/L: 5,85 / 0,200 = <strong>{num(5.85 / 0.2)} g/L</strong>. En mol/L: n = 5,85 / {num(mNaCl)} = {num(5.85 / mNaCl, 4)} mol; M = {num(5.85 / mNaCl, 4)} / 0,200 = <strong>{num(5.85 / mNaCl / 0.2)} M</strong>.'),
  ('El ácido clorhídrico comercial tiene un 37 % en masa y una densidad de 1,19 g/mL. ¿Cuál es su molaridad?', f'En 1 L: masa = 1.190 g; HCl puro = 1.190 × 0,37 = {num(1190 * 0.37, 1)} g; n = {num(1190 * 0.37, 1)} / {num(mHCl)} = {num(1190 * 0.37 / mHCl)} mol. Como es 1 L: <strong>{num(1190 * 0.37 / mHCl, 1)} M</strong>.'),
  ('Se mezclan 100 mL de NaCl 0,2 M con 300 mL de NaCl 0,6 M. ¿Qué concentración tiene la mezcla?', f'Moles totales: 0,2 × 0,1 + 0,6 × 0,3 = {num(0.02 + 0.18, 2)} mol. Volumen total: 0,4 L. M = {num(0.2, 2)} / 0,4 = <strong>{num(0.2 / 0.4, 1)} M</strong>.'),
  ('Se disuelven 10 g de glucosa en 250 g de agua. ¿Cuál es la molalidad?', f'n = 10 / {num(mG)} = {num(10 / mG, 4)} mol. La molalidad es mol de soluto por kg de disolvente: {num(10 / mG, 4)} / 0,250 = <strong>{num(10 / mG / 0.25, 3)} mol/kg</strong>.'),
 ],
 fuentes=[('Wikipedia · concentración molar', 'https://es.wikipedia.org/wiki/Concentraci%C3%B3n_molar'), ('Wikipedia · molalidad', 'https://es.wikipedia.org/wiki/Molalidad')]))

# ---------- 5. Ajuste de ecuaciones (comprobado automáticamente) ----------
AJ = [('H2 + O2 → H2O', [2, 1, 2]), ('N2 + H2 → NH3', [1, 3, 2]), ('CH4 + O2 → CO2 + H2O', [1, 2, 1, 2]), ('Fe + O2 → Fe2O3', [4, 3, 2]),
      ('Al + O2 → Al2O3', [4, 3, 2]), ('C3H8 + O2 → CO2 + H2O', [1, 5, 3, 4]), ('Na + H2O → NaOH + H2', [2, 2, 2, 1]), ('KClO3 → KCl + O2', [2, 2, 3]),
      ('Fe2O3 + CO → Fe + CO2', [1, 3, 2, 3]), ('C2H6 + O2 → CO2 + H2O', [2, 7, 4, 6])]
def comprobar(ec, cs):
    izq, der = [s.split(' + ') for s in ec.split(' → ')]
    def tot(lado, cc):
        t = Counter()
        for f, c in zip(lado, cc):
            for e, n in atomos(f).items(): t[e] += n * c
        return t
    a, b = tot(izq, cs[:len(izq)]), tot(der, cs[len(izq):])
    assert a == b, (ec, cs, a, b)
    fmt = lambda lado, cc: ' + '.join((f'{c} ' if c > 1 else '') + sub(f) for f, c in zip(lado, cc))
    return fmt(izq, cs[:len(izq)]) + ' → ' + fmt(der, cs[len(izq):]), a
items_aj = []
for ec, cs in AJ:
    aj, cuenta = comprobar(ec, cs)
    izq, der = ec.split(' → ')
    items_aj.append((f'Ajusta: {" + ".join(sub(x) for x in izq.split(" + "))} → {" + ".join(sub(x) for x in der.split(" + "))}',
                     f'<strong>{aj}</strong>. Comprobación: ' + ', '.join(f'{n} {e}' for e, n in sorted(cuenta.items())) + ' a cada lado.'))
E.append(dict(slug='ajuste-de-ecuaciones', icono='⚖️', guia='como-ajustar-ecuaciones-quimicas', herramienta='/herramientas/ajustar-ecuaciones/',
 titulo='Ejercicios resueltos de ajuste de ecuaciones químicas',
 desc='10 ejercicios resueltos de ajuste de ecuaciones químicas, de la formación del agua a combustiones, con la comprobación de átomos de cada elemento.',
 intro='Método por tanteo: ajusta primero los elementos que aparecen en una sola sustancia a cada lado, deja el hidrógeno y el oxígeno para el final y comprueba siempre contando átomos. Solo se cambian los coeficientes, nunca los subíndices.',
 items=items_aj,
 fuentes=[('Wikipedia · ecuación química', 'https://es.wikipedia.org/wiki/Ecuaci%C3%B3n_qu%C3%ADmica'), ('IUPAC · tabla periódica oficial', 'https://iupac.org/what-we-do/periodic-table-of-elements/')]))

# ---------- 6. Estequiometría ----------
mCH4, mO2, mH2, mZn, mCaCO3, mCaO, mNH3, mN2, mFe2O3, mFe = M('CH4'), M('O2'), M('H2'), M_AT['Zn'], M('CaCO3'), M('CaO'), M('NH3'), M('N2'), M('Fe2O3'), M_AT['Fe']
nZn, nHCl = 13 / mZn, 0.3 * 0.5
lim = 'cinc' if nZn < nHCl / 2 else 'HCl'
E.append(dict(slug='estequiometria', icono='🔥', guia='estequiometria-reactivo-limitante', herramienta='/herramientas/ajustar-ecuaciones/',
 titulo='Ejercicios resueltos de estequiometría y reactivo limitante',
 desc='8 ejercicios resueltos de estequiometría: masa de producto, volumen de gas, reactivo limitante, reactivo en exceso, rendimiento y pureza, paso a paso.',
 intro='Método: 1) ajusta la ecuación; 2) pasa los datos a moles; 3) usa la proporción de los coeficientes; 4) pasa el resultado a la unidad pedida.',
 items=[
  ('CH<sub>4</sub> + 2 O<sub>2</sub> → CO<sub>2</sub> + 2 H<sub>2</sub>O. ¿Cuántos gramos de CO<sub>2</sub> se forman al quemar 32 g de metano?', f'n(CH<sub>4</sub>) = 32 / {num(mCH4)} = {num(32 / mCH4, 3)} mol. Proporción 1:1, así que se forman {num(32 / mCH4, 3)} mol de CO<sub>2</sub>: m = {num(32 / mCH4, 3)} × {num(mCO2)} = <strong>{num(32 / mCH4 * mCO2, 1)} g</strong>.'),
  ('Con la misma reacción, ¿cuántos gramos de O<sub>2</sub> hacen falta para quemar 32 g de metano?', f'Por cada mol de CH<sub>4</sub> hacen falta 2 de O<sub>2</sub>: 2 × {num(32 / mCH4, 3)} = {num(64 / mCH4, 3)} mol; m = {num(64 / mCH4, 3)} × {num(mO2)} = <strong>{num(64 / mCH4 * mO2, 1)} g</strong>.'),
  ('N<sub>2</sub> + 3 H<sub>2</sub> → 2 NH<sub>3</sub>. ¿Cuántos gramos de amoníaco se obtienen con 56 g de N<sub>2</sub>?', f'n(N<sub>2</sub>) = 56 / {num(mN2)} = {num(56 / mN2, 3)} mol → se forman el doble de moles de NH<sub>3</sub>: {num(112 / mN2, 3)} mol × {num(mNH3)} = <strong>{num(112 / mN2 * mNH3, 1)} g</strong>.'),
  ('CaCO<sub>3</sub> → CaO + CO<sub>2</sub>. ¿Qué volumen de CO<sub>2</sub>, en condiciones normales, se obtiene al descomponer 50 g de CaCO<sub>3</sub>?', f'n = 50 / {num(mCaCO3)} = {num(50 / mCaCO3, 3)} mol de CO<sub>2</sub> (proporción 1:1). V = {num(50 / mCaCO3, 3)} × 22,4 = <strong>{num(50 / mCaCO3 * 22.4, 1)} L</strong>.'),
  ('Zn + 2 HCl → ZnCl<sub>2</sub> + H<sub>2</sub>. Se hacen reaccionar 13 g de cinc con 500 mL de HCl 0,3 M. ¿Cuál es el reactivo limitante?', f'n(Zn) = 13 / {num(mZn)} = {num(nZn, 3)} mol; n(HCl) = 0,3 × 0,5 = {num(nHCl, 3)} mol. Para todo el cinc harían falta {num(2 * nZn, 3)} mol de HCl y solo hay {num(nHCl, 3)}: el limitante es el <strong>{lim}</strong>.'),
  ('En el ejercicio anterior, ¿cuántos gramos de H<sub>2</sub> se desprenden y cuánto cinc sobra?', f'El HCl ({num(nHCl, 3)} mol) produce la mitad de moles de H<sub>2</sub>: {num(nHCl / 2, 3)} mol × {num(mH2)} = <strong>{num(nHCl / 2 * mH2, 3)} g de H<sub>2</sub></strong>. Reacciona {num(nHCl / 2, 3)} mol de Zn, así que sobran {num(nZn - nHCl / 2, 3)} mol × {num(mZn)} = <strong>{num((nZn - nHCl / 2) * mZn, 2)} g de cinc</strong>.'),
  ('Fe<sub>2</sub>O<sub>3</sub> + 3 CO → 2 Fe + 3 CO<sub>2</sub>. A partir de 1 kg de Fe<sub>2</sub>O<sub>3</sub> se obtienen 600 g de hierro. ¿Cuál es el rendimiento?', f'Teórico: 1.000 / {num(mFe2O3)} = {num(1000 / mFe2O3, 3)} mol de Fe<sub>2</sub>O<sub>3</sub> → {num(2000 / mFe2O3, 3)} mol de Fe × {num(mFe)} = {num(2000 / mFe2O3 * mFe, 1)} g. Rendimiento = 600 / {num(2000 / mFe2O3 * mFe, 1)} × 100 = <strong>{num(600 / (2000 / mFe2O3 * mFe) * 100, 1)} %</strong>.'),
  ('¿Cuánto CaO se obtiene al calentar 200 g de una caliza con un 80 % de CaCO<sub>3</sub>?', f'CaCO<sub>3</sub> puro: 200 × 0,80 = 160 g → 160 / {num(mCaCO3)} = {num(160 / mCaCO3, 3)} mol. Proporción 1:1: m(CaO) = {num(160 / mCaCO3, 3)} × {num(mCaO)} = <strong>{num(160 / mCaCO3 * mCaO, 1)} g</strong>.'),
 ],
 fuentes=[('Wikipedia · estequiometría', 'https://es.wikipedia.org/wiki/Estequiometr%C3%ADa'), ('Wikipedia · reactivo limitante', 'https://es.wikipedia.org/wiki/Reactivo_limitante')]))

# ---------- 7. pH ----------
ph = lambda h: -math.log10(h)
x_ac = math.sqrt(1.8e-5 * 0.1); x_nh3 = math.sqrt(1.8e-5 * 0.05)
E.append(dict(slug='ph', icono='🍋', guia='acidos-y-bases-ph', herramienta='/herramientas/masa-molar/',
 titulo='Ejercicios resueltos de pH y pOH',
 desc='10 ejercicios resueltos de pH y pOH: ácidos y bases fuertes, bases con dos OH, ácidos débiles con Ka, diluciones y cálculo de la concentración a partir del pH.',
 intro='Fórmulas: pH = −log [H<sub>3</sub>O<sup>+</sup>]; pOH = −log [OH<sup>−</sup>]; pH + pOH = 14 (a 25 °C). Los ácidos y bases fuertes se disocian por completo.',
 items=[
  ('Calcula el pH de una disolución de HCl 0,001 M.', f'Ácido fuerte: [H<sub>3</sub>O<sup>+</sup>] = 0,001 = 10<sup>−3</sup> M. pH = <strong>{num(ph(1e-3), 0)}</strong>.'),
  ('Calcula el pH de una disolución de HNO<sub>3</sub> 0,05 M.', f'[H<sub>3</sub>O<sup>+</sup>] = 0,05 M. pH = −log 0,05 = <strong>{num(ph(0.05))}</strong>.'),
  ('Calcula el pH de una disolución de NaOH 0,01 M.', f'Base fuerte: [OH<sup>−</sup>] = 0,01 M → pOH = 2 → pH = 14 − 2 = <strong>{num(14 - ph(0.01), 0)}</strong>.'),
  ('Calcula el pH de una disolución de Ca(OH)<sub>2</sub> 0,005 M.', f'Cada unidad libera 2 OH<sup>−</sup>: [OH<sup>−</sup>] = 0,01 M → pOH = 2 → pH = <strong>{num(14 - ph(0.01), 0)}</strong>.'),
  ('Una disolución tiene pH = 3,5. ¿Cuál es su [H<sub>3</sub>O<sup>+</sup>]?', f'[H<sub>3</sub>O<sup>+</sup>] = 10<sup>−pH</sup> = 10<sup>−3,5</sup> ≈ <strong>{sci(10 ** -3.5)} M</strong>.'),
  ('Una disolución tiene pH = 9. ¿Cuál es su [OH<sup>−</sup>]?', 'pOH = 14 − 9 = 5, así que [OH<sup>−</sup>] = <strong>10<sup>−5</sup> M</strong>.'),
  ('Calcula el pH de un ácido acético 0,1 M (K<sub>a</sub> = 1,8 · 10<sup>−5</sup>).', f'Al ser débil, x ≈ √(K<sub>a</sub> · C) = √(1,8 · 10<sup>−6</sup>) = {sci(x_ac)} M. pH = <strong>{num(ph(x_ac))}</strong>. La aproximación es válida porque x es mucho menor que 0,1.'),
  ('Calcula el pH de un amoníaco 0,05 M (K<sub>b</sub> = 1,8 · 10<sup>−5</sup>).', f'[OH<sup>−</sup>] ≈ √(K<sub>b</sub> · C) = √(9 · 10<sup>−7</sup>) = {sci(x_nh3)} M → pOH = {num(ph(x_nh3))} → pH = <strong>{num(14 - ph(x_nh3))}</strong>.'),
  ('Se diluyen 10 mL de HCl 0,1 M hasta 1 L. ¿Qué pH tiene la disolución final?', f'C<sub>2</sub> = 0,1 × 10 / 1.000 = 0,001 M → pH = <strong>{num(ph(1e-3), 0)}</strong>. Al diluir 100 veces, el pH sube 2 unidades.'),
  ('¿Cuántas veces más ácida es una disolución de pH 2 que una de pH 5?', 'Cada unidad de pH es un factor 10: 10<sup>5 − 2</sup> = <strong>1.000 veces</strong> más concentrada en H<sub>3</sub>O<sup>+</sup>.'),
 ],
 fuentes=[('Wikipedia · pH', 'https://es.wikipedia.org/wiki/PH'), ('Wikipedia · constante de disociación ácida', 'https://es.wikipedia.org/wiki/Constante_de_disociaci%C3%B3n_%C3%A1cida')]))

CORTO = {'configuracion-electronica': 'Configuración electrónica', 'masa-molar': 'Masa molar', 'moles-gramos-particulas': 'Moles, gramos y partículas',
         'molaridad': 'Molaridad y diluciones', 'ajuste-de-ecuaciones': 'Ajuste de ecuaciones', 'estequiometria': 'Estequiometría', 'ph': 'pH y pOH'}
for _x in E: _x['corto'] = CORTO[_x['slug']]
