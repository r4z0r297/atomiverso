# Moléculas 3D: coordenadas calculadas a partir de longitudes de enlace (Å) y ángulos reales.
# Masas molares y fórmulas verificadas en PubChem (CID indicado en cada una).
from math import cos, sin, radians, sqrt

def at(e, x, y, z=0.0): return dict(e=e, p=[round(x, 3), round(y, 3), round(z, 3)])
def pc(cid): return ('PubChem · ficha del compuesto (CID %d)' % cid, 'https://pubchem.ncbi.nlm.nih.gov/compound/%d' % cid)
VSEPR = ('Wikipedia · teoría de repulsión de pares electrónicos (TRePEV)', 'https://es.wikipedia.org/wiki/TRePEV')

def angular(c, l, d, ang):
    a = radians(ang / 2)
    return [at(c, 0, 0), at(l, d * sin(a), -d * cos(a)), at(l, -d * sin(a), -d * cos(a))], [[0, 1, 1], [0, 2, 1]]

def piramidal(c, l, d, ang):
    s2 = (1 - cos(radians(ang))) / 1.5; sa, ca = sqrt(s2), sqrt(1 - s2)
    A = [at(c, 0, 0.3)] + [at(l, d * sa * cos(radians(k * 120)), 0.3 - d * ca, d * sa * sin(radians(k * 120))) for k in range(3)]
    return A, [[0, i, 1] for i in (1, 2, 3)]

def tetra(c, l, d):
    v = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]; k = d / sqrt(3)
    return [at(c, 0, 0)] + [at(l, x * k, y * k, z * k) for x, y, z in v], [[0, i, 1] for i in (1, 2, 3, 4)]

def lineal(es, xs, bonds): return [at(e, x, 0) for e, x in zip(es, xs)], bonds

def trigonal(c, l, d):
    return [at(c, 0, 0)] + [at(l, d * cos(radians(90 + k * 120)), d * sin(radians(90 + k * 120))) for k in range(3)], [[0, i, 1] for i in (1, 2, 3)]

def octa(c, l, d):
    v = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    return [at(c, 0, 0)] + [at(l, x * d, y * d, z * d) for x, y, z in v], [[0, i, 1] for i in range(1, 7)]

def etileno():
    cc, ch, a = 1.34, 1.09, radians(180 - 121.3)
    A = [at('C', -cc / 2, 0), at('C', cc / 2, 0)]
    for sx, ci in ((-1, 0), (1, 1)):
        for sy in (1, -1): A.append(at('H', sx * (cc / 2 + ch * cos(a)), sy * ch * sin(a)))
    return A, [[0, 1, 2], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1]]

def benceno():
    A, B = [], []
    for k in range(6):
        t = radians(60 * k); A.append(at('C', 1.39 * cos(t), 1.39 * sin(t)))
    for k in range(6):
        t = radians(60 * k); A.append(at('H', 2.48 * cos(t), 2.48 * sin(t)))
    for k in range(6): B += [[k, (k + 1) % 6, 2 if k % 2 == 0 else 1], [k, k + 6, 1]]
    return A, B

def nacl():
    A, idx, a = [], {}, 2.82
    for i in range(3):
        for j in range(3):
            for k in range(3):
                idx[(i, j, k)] = len(A); A.append(at('Na' if (i + j + k) % 2 == 0 else 'Cl', (i - 1) * a, (j - 1) * a, (k - 1) * a))
    B = []
    for (i, j, k), n in idx.items():
        for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            m = idx.get((i + d[0], j + d[1], k + d[2]))
            if m is not None: B.append([n, m, 0])  # 0 = interacción iónica (línea fina)
    return A, B

M = []
def mol(slug, nombre, formula, cid, masa, geom, angulo, polar, ab, intro, texto, curiosidad, fuentes=()):
    A, B = ab
    M.append(dict(slug=slug, nombre=nombre, formula=formula, cid=cid, masa=masa, geom=geom, angulo=angulo, polar=polar,
                  atomos=A, enlaces=B, intro=intro, texto=texto, curiosidad=curiosidad, fuentes=[pc(cid), *fuentes]))

mol('agua', 'Agua', 'H<sub>2</sub>O', 962, 18.015, 'Angular', '104,5°', 'Polar', angular('O', 'H', 0.96, 104.5),
 'La molécula más importante para la vida: un átomo de oxígeno unido a dos de hidrógeno.',
 ['El oxígeno tiene cuatro pares de electrones a su alrededor: dos forman enlaces con los hidrógenos y dos son pares libres. Los cuatro se repelen y se colocan casi en tetraedro, pero los pares libres empujan más que los enlaces y cierran el ángulo H–O–H hasta unos 104,5°, por debajo de los 109,5° de un tetraedro perfecto.',
  'Como el oxígeno es mucho más electronegativo que el hidrógeno, atrae los electrones de los enlaces: el oxígeno queda con carga parcial negativa y los hidrógenos con carga parcial positiva. Esa polaridad, junto a la forma angular, permite los <strong>puentes de hidrógeno</strong> entre moléculas, que explican que el agua sea líquida a temperatura ambiente pese a ser una molécula tan pequeña.'],
 'El hielo flota porque los puentes de hidrógeno ordenan las moléculas en una red hexagonal con mucho espacio vacío: el agua sólida es un 9 % menos densa que la líquida.', [VSEPR])
mol('dioxido-de-carbono', 'Dióxido de carbono', 'CO<sub>2</sub>', 280, 44.009, 'Lineal', '180°', 'Apolar', lineal(['O', 'C', 'O'], [-1.16, 0, 1.16], [[0, 1, 2], [1, 2, 2]]),
 'Un carbono unido a dos oxígenos mediante dobles enlaces, en línea recta.',
 ['El carbono no tiene pares libres y forma dos dobles enlaces C=O. Las dos zonas de densidad electrónica se repelen al máximo colocándose a 180°, así que la molécula es lineal.',
  'Cada enlace C=O es polar, pero al estar en línea y en sentidos opuestos sus efectos se anulan: la molécula en conjunto es <strong>apolar</strong>. Por eso el CO<sub>2</sub> se disuelve poco en agua comparado con otras moléculas de su tamaño.'],
 'A presión atmosférica el CO₂ sólido (hielo seco) no se funde: pasa directamente a gas a −78,5 °C. Es lo que se usa para crear «niebla» en espectáculos.', [VSEPR])
mol('metano', 'Metano', 'CH<sub>4</sub>', 297, 16.043, 'Tetraédrica', '109,5°', 'Apolar', tetra('C', 'H', 1.09),
 'El hidrocarburo más sencillo y el principal componente del gas natural.',
 ['El carbono forma cuatro enlaces sencillos con cuatro hidrógenos. Cuatro zonas de electrones se separan al máximo apuntando a los vértices de un <strong>tetraedro</strong>, con ángulos de 109,5° entre enlaces.',
  'La geometría tetraédrica del carbono es la base de toda la química orgánica: aparece en cada carbono con cuatro enlaces sencillos, desde el etanol hasta el ADN. Al ser simétrica, la molécula es apolar.'],
 'El metano es un gas de efecto invernadero mucho más potente que el CO₂ a corto plazo, aunque permanece menos tiempo en la atmósfera.', [VSEPR])
mol('amoniaco', 'Amoníaco', 'NH<sub>3</sub>', 222, 17.031, 'Piramidal trigonal', '107°', 'Polar', piramidal('N', 'H', 1.01, 107),
 'Un nitrógeno con tres hidrógenos y un par de electrones libre que le da forma de pirámide.',
 ['El nitrógeno tiene cuatro zonas de electrones: tres enlaces N–H y un par libre. Como en el agua, se colocan en tetraedro, pero solo «vemos» los átomos: el resultado es una <strong>pirámide trigonal</strong> con el nitrógeno en el vértice.',
  'El par libre repele a los enlaces y cierra el ángulo H–N–H hasta unos 107°. Ese mismo par libre es el que permite al amoníaco aceptar un protón y comportarse como <strong>base</strong>, formando el ion amonio (NH<sub>4</sub><sup>+</sup>).'],
 'El proceso Haber-Bosch, que fabrica amoníaco a partir del nitrógeno del aire, produce los fertilizantes que alimentan a una gran parte de la población mundial.', [VSEPR])
mol('oxigeno', 'Oxígeno molecular', 'O<sub>2</sub>', 977, 31.999, 'Lineal (diatómica)', '—', 'Apolar', lineal(['O', 'O'], [-0.605, 0.605], [[0, 1, 2]]),
 'Dos átomos de oxígeno unidos por un doble enlace: el gas que respiramos.',
 ['Toda molécula de dos átomos es lineal. En el O<sub>2</sub> los dos átomos son iguales, así que el enlace no tiene polaridad.',
  'El modelo de Lewis dibuja un doble enlace, pero la teoría de orbitales moleculares muestra que el O<sub>2</sub> tiene dos electrones desapareados. Por eso es <strong>paramagnético</strong>: el oxígeno líquido se queda pegado entre los polos de un imán.',
  'Es el comburente de todas las combustiones: sin oxígeno no hay fuego. También es el aceptor final de electrones en la respiración celular, el proceso con el que nuestras células obtienen energía de la glucosa y en el que se produce CO<sub>2</sub> y agua. Constituye alrededor del 21 % del aire seco.'],
 'El oxígeno líquido es de color azul pálido.')
mol('nitrogeno', 'Nitrógeno molecular', 'N<sub>2</sub>', 947, 28.014, 'Lineal (diatómica)', '—', 'Apolar', lineal(['N', 'N'], [-0.55, 0.55], [[0, 1, 3]]),
 'Dos nitrógenos unidos por un triple enlace: el 78 % del aire.',
 ['El triple enlace N≡N es uno de los más fuertes que existen. Por eso el nitrógeno del aire es muy poco reactivo y los seres vivos no pueden aprovecharlo directamente.',
  'Romper ese triple enlace requiere mucha energía: en la naturaleza lo hacen algunas bacterias y los rayos, y en la industria el proceso Haber-Bosch.',
  'Al ser tan poco reactivo, el nitrógeno se usa como gas inerte: se inyecta en envases de alimentos para desplazar el oxígeno, en los neumáticos de aviones y para evitar explosiones en depósitos de combustible. Su enlace mide unos 1,10 Å, uno de los más cortos entre dos átomos distintos del hidrógeno.'],
 'El nitrógeno líquido hierve a −196 °C y se usa para conservar muestras biológicas y en cocina de vanguardia.')
mol('cloruro-de-hidrogeno', 'Cloruro de hidrógeno', 'HCl', 313, 36.46, 'Lineal (diatómica)', '—', 'Polar', lineal(['H', 'Cl'], [-0.64, 0.64], [[0, 1, 1]]),
 'Un hidrógeno unido a un cloro. Disuelto en agua forma el ácido clorhídrico.',
 ['El cloro es mucho más electronegativo que el hidrógeno, así que el enlace H–Cl es muy polar: el cloro concentra la carga negativa.',
  'En agua, la molécula cede su protón (H<sup>+</sup>) casi por completo: es un <strong>ácido fuerte</strong>. El jugo gástrico del estómago contiene ácido clorhídrico diluido para digerir los alimentos.',
  'Conviene distinguir los nombres: el gas puro HCl se llama <strong>cloruro de hidrógeno</strong>, y su disolución en agua, <strong>ácido clorhídrico</strong>. Es la misma molécula, pero en agua se disocia en iones H<sub>3</sub>O<sup>+</sup> y Cl<sup>−</sup>, y eso es lo que le da su carácter ácido y corrosivo.'],
 'El ácido clorhídrico comercial se conoce también como «salfumán».')
mol('etileno', 'Etileno (eteno)', 'C<sub>2</sub>H<sub>4</sub>', 6325, 28.05, 'Plana trigonal en cada carbono', '≈ 121° (H–C=C)', 'Apolar', etileno(),
 'El alqueno más sencillo: dos carbonos unidos por un doble enlace.',
 ['Cada carbono tiene tres zonas de electrones (el doble enlace cuenta como una), así que se rodea de forma <strong>trigonal plana</strong>. Toda la molécula queda en un mismo plano.',
  'El doble enlace impide que los carbonos giren uno respecto al otro. Esa rigidez explica la existencia de isómeros <em>cis</em> y <em>trans</em> en moléculas más grandes.'],
 'Las plantas producen etileno como hormona: es lo que hace que una fruta madure más rápido al lado de un plátano maduro.')
mol('acetileno', 'Acetileno (etino)', 'C<sub>2</sub>H<sub>2</sub>', 6326, 26.04, 'Lineal', '180°', 'Apolar', lineal(['H', 'C', 'C', 'H'], [-1.66, -0.6, 0.6, 1.66], [[0, 1, 1], [1, 2, 3], [2, 3, 1]]),
 'Dos carbonos con un triple enlace y un hidrógeno en cada extremo, todo en línea.',
 ['Cada carbono tiene dos zonas de electrones (el triple enlace y el enlace con el hidrógeno), que se colocan a 180°. La molécula entera es una línea recta.',
  'El triple enlace concentra mucha energía. Al quemarse con oxígeno puro alcanza más de 3.000 °C, por eso se usa en soldadura oxiacetilénica.',
  'Cada carbono usa orbitales híbridos sp: uno forma el enlace con el hidrógeno y otro el enlace sencillo entre carbonos, mientras que dos enlaces pi adicionales completan el triple enlace. Es el ejemplo clásico de hibridación sp que aparece en bachillerato, junto al sp<sup>2</sup> del etileno y el sp<sup>3</sup> del metano.'],
 'Antes de la electricidad, las lámparas de carburo producían acetileno al echar agua sobre carburo de calcio.')
mol('trifluoruro-de-boro', 'Trifluoruro de boro', 'BF<sub>3</sub>', 6356, 67.81, 'Trigonal plana', '120°', 'Apolar', trigonal('B', 'F', 1.31),
 'Un boro rodeado por tres flúor en un triángulo perfecto.',
 ['El boro solo tiene tres electrones de valencia y forma tres enlaces, sin pares libres. Las tres zonas de electrones se reparten a 120° en un mismo plano: geometría <strong>trigonal plana</strong>.',
  'Es una excepción a la regla del octeto: el boro se queda con solo seis electrones. Por eso acepta pares de electrones de otras moléculas y actúa como <strong>ácido de Lewis</strong>.',
  'Cuando el BF<sub>3</sub> se une al amoníaco, el par libre del nitrógeno ocupa el hueco del boro y se forma un aducto en el que el boro pasa a tener cuatro enlaces en disposición tetraédrica. Es el ejemplo clásico de enlace covalente coordinado (dativo) que aparece en bachillerato.'],
 'Se usa como catalizador en la industria química precisamente por esa «sed» de electrones.')
mol('hexafluoruro-de-azufre', 'Hexafluoruro de azufre', 'SF<sub>6</sub>', 17358, 146.06, 'Octaédrica', '90°', 'Apolar', octa('S', 'F', 1.56),
 'Un azufre unido a seis flúor que apuntan a los vértices de un octaedro.',
 ['Seis zonas de electrones se separan al máximo formando un <strong>octaedro</strong>: cuatro flúor en un plano cuadrado y dos por encima y por debajo, todos a 90° de sus vecinos.',
  'Es un ejemplo de «octeto expandido»: el azufre se rodea de doce electrones. La molécula es muy estable y no reactiva.'],
 'Es mucho más denso que el aire: si lo respiras, la voz se vuelve grave (lo contrario que el helio). Aun así es un gas de efecto invernadero muy potente.')
mol('benceno', 'Benceno', 'C<sub>6</sub>H<sub>6</sub>', 241, 78.11, 'Hexagonal plana', '120°', 'Apolar', benceno(),
 'Seis carbonos en un anillo plano con electrones compartidos por todo el anillo.',
 ['Los seis carbonos forman un hexágono regular plano, con un hidrógeno en cada vértice. Se suele dibujar con dobles enlaces alternos, pero en realidad los seis enlaces C–C miden lo mismo (1,39 Å).',
  'Los electrones de los dobles enlaces están <strong>deslocalizados</strong> por todo el anillo: es lo que se llama aromaticidad, y hace al benceno mucho más estable de lo que cabría esperar.'],
 'August Kekulé contó que la estructura en anillo se le ocurrió al soñar con una serpiente que se mordía la cola.')
mol('cloruro-de-sodio', 'Cloruro de sodio (sal común)', 'NaCl', 5234, 58.44, 'Red cristalina cúbica', '90°', 'Iónico', nacl(),
 'No es una molécula sino una red de iones: sodio y cloro alternados en un cubo.',
 ['El sodio cede un electrón al cloro y se forman iones Na<sup>+</sup> y Cl<sup>−</sup>. No hay enlaces entre pares concretos: cada ion se rodea de seis iones de carga opuesta, formando una <strong>red cúbica</strong> que se repite en las tres dimensiones.',
  'La fórmula NaCl indica la proporción (1:1), no una molécula aislada. Por eso hablamos de «fórmula unidad». Esa red tan ordenada es la que hace que los cristales de sal tengan forma de cubo.'],
 'Si miras sal gorda con una lupa, verás pequeños cubos casi perfectos: es la red cristalina a escala visible.')
