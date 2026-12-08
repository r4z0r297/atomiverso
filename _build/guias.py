# Guías originales. Fuentes como tuplas (nombre, url).
IUPAC_TP = ('IUPAC · tabla periódica oficial de los elementos', 'https://iupac.org/what-we-do/periodic-table-of-elements/')
PUBCHEM_TP = ('PubChem (NIH) · tabla periódica y datos de los elementos', 'https://pubchem.ncbi.nlm.nih.gov/periodic-table/')
RSC = ('Royal Society of Chemistry · tabla periódica interactiva', 'https://periodic-table.rsc.org/')
WIKI_CONF = ('Wikipedia · configuración electrónica', 'https://es.wikipedia.org/wiki/Configuraci%C3%B3n_electr%C3%B3nica')
WIKI_VSEPR = ('Wikipedia · teoría de repulsión de pares electrónicos (TRePEV)', 'https://es.wikipedia.org/wiki/TRePEV')
BIPM_MOL = ('BIPM · definición del mol en el Sistema Internacional', 'https://www.bipm.org/en/si-base-units/mole')
WIKI_AJ = ('Wikipedia · ecuación química', 'https://es.wikipedia.org/wiki/Ecuaci%C3%B3n_qu%C3%ADmica')

G = []
G.append(dict(slug='como-leer-la-tabla-periodica', icono='🧭', min=7,
 titulo='Cómo leer la tabla periódica: grupos, períodos y bloques',
 desc='Qué significan las filas y columnas de la tabla periódica, por qué los elementos de un mismo grupo se parecen y cómo predecir propiedades solo con mirar su posición.',
 cuerpo='''
<p>La tabla periódica no es una lista ordenada al azar: la posición de cada elemento resume cómo están colocados sus electrones, y de ahí salen casi todas sus propiedades. Aprender a leerla te ahorra memorizar.</p>
<h2>Orden: el número atómico</h2>
<p>Los elementos se ordenan por su <strong>número atómico (Z)</strong>, que es el número de protones del núcleo. El hidrógeno tiene 1, el helio 2… hasta el oganesón, con 118. En un átomo neutro, Z también es el número de electrones.</p>
<h2>Períodos: las filas</h2>
<p>Hay 7 períodos. El número del período indica cuántas <strong>capas de electrones</strong> tiene el átomo. El sodio está en el período 3, así que sus 11 electrones se reparten en tres capas (2, 8 y 1). Puedes comprobarlo con su <a href="/elementos/sodio/">átomo en 3D</a>.</p>
<h2>Grupos: las columnas</h2>
<p>Hay 18 grupos. Los elementos de un mismo grupo tienen el mismo número de electrones en su última capa (electrones de valencia), y por eso <strong>reaccionan de forma parecida</strong>:</p>
<table class="tabla"><thead><tr><th>Grupo</th><th>Nombre</th><th>Comportamiento típico</th></tr></thead><tbody>
<tr><td>1</td><td>Metales alcalinos</td><td>Pierden 1 electrón con facilidad; muy reactivos con el agua</td></tr>
<tr><td>2</td><td>Alcalinotérreos</td><td>Pierden 2 electrones; forman iones 2+</td></tr>
<tr><td>3–12</td><td>Metales de transición</td><td>Varios estados de oxidación, compuestos de colores</td></tr>
<tr><td>17</td><td>Halógenos</td><td>Ganan 1 electrón; forman sales con los metales</td></tr>
<tr><td>18</td><td>Gases nobles</td><td>Capa completa: casi no reaccionan</td></tr>
</tbody></table>
<h2>Bloques s, p, d y f</h2>
<p>La tabla también se divide según el tipo de orbital que se está llenando en cada elemento: el <strong>bloque s</strong> (grupos 1 y 2, más el helio), el <strong>bloque p</strong> (grupos 13 a 18), el <strong>bloque d</strong> (metales de transición) y el <strong>bloque f</strong> (lantánidos y actínidos, las dos filas de abajo). Esas dos filas se sacan aparte solo para que la tabla no sea demasiado ancha.</p>
<h2>Tendencias que puedes predecir</h2>
<ul>
<li><strong>Radio atómico:</strong> aumenta hacia abajo (más capas) y disminuye hacia la derecha (más protones que atraen a los electrones).</li>
<li><strong>Electronegatividad:</strong> aumenta hacia arriba y hacia la derecha. El flúor es el más electronegativo.</li>
<li><strong>Carácter metálico:</strong> los metales están a la izquierda y en el centro; los no metales, arriba a la derecha. Los metaloides forman una «escalera» entre ambos.</li>
</ul>
<p>Puedes verlo con tus propios ojos en la <a href="/#tabla">vista en relieve 3D de la tabla</a>: elige «Electronegatividad» o «Radio atómico» y observa cómo suben y bajan las columnas.</p>
<h2>Un truco para el examen</h2>
<p>Si te dan un elemento desconocido, busca su grupo y su período. Solo con eso sabrás cuántas capas tiene, cuántos electrones de valencia, si es metal o no metal y qué ion tiende a formar.</p>
''', fuentes=[IUPAC_TP, PUBCHEM_TP, RSC]))

G.append(dict(slug='configuracion-electronica-paso-a-paso', icono='🌀', min=8,
 titulo='Configuración electrónica paso a paso: diagrama de Moeller',
 desc='Cómo escribir la configuración electrónica de cualquier elemento: orden de llenado, notación abreviada, electrones de valencia y excepciones.',
 cuerpo='''
<p>La configuración electrónica indica cómo se reparten los electrones de un átomo en sus orbitales. Es la base para entender la tabla periódica, los enlaces y los iones.</p>
<h2>1. Niveles, subniveles y capacidad</h2>
<p>Los electrones ocupan <strong>niveles</strong> (1, 2, 3…) y, dentro de ellos, <strong>subniveles</strong> s, p, d y f. Cada subnivel admite un máximo de electrones:</p>
<table class="tabla"><thead><tr><th>Subnivel</th><th>Orbitales</th><th>Máximo de electrones</th></tr></thead><tbody>
<tr><td>s</td><td>1</td><td>2</td></tr><tr><td>p</td><td>3</td><td>6</td></tr><tr><td>d</td><td>5</td><td>10</td></tr><tr><td>f</td><td>7</td><td>14</td></tr></tbody></table>
<h2>2. El orden de llenado</h2>
<p>Los electrones ocupan primero los subniveles de menor energía. El orden no es 1, 2, 3 seguido, sino el que marca el <strong>diagrama de Moeller</strong> (las diagonales):</p>
<p style="font-size:1.15rem;font-weight:800">1s → 2s → 2p → 3s → 3p → 4s → 3d → 4p → 5s → 4d → 5p → 6s → 4f → 5d → 6p → 7s → 5f → 6d → 7p</p>
<p>Fíjate en que el 4s se llena <strong>antes</strong> que el 3d: es el error más típico en los exámenes.</p>
<h2>3. Ejemplo: el hierro (Z = 26)</h2>
<p>Repartimos 26 electrones siguiendo el orden: 1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>6</sup> 3s<sup>2</sup> 3p<sup>6</sup> 4s<sup>2</sup> 3d<sup>6</sup>. Suma: 2+2+6+2+6+2+6 = 26. ✓</p>
<p>En <strong>notación abreviada</strong> se sustituye la parte que coincide con el gas noble anterior (el argón, con 18 electrones) por su símbolo entre corchetes: <strong>[Ar] 4s<sup>2</sup> 3d<sup>6</sup></strong>.</p>
<h2>4. Electrones de valencia</h2>
<p>Son los del nivel más alto. Determinan cómo reacciona el elemento. El oxígeno (1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>4</sup>) tiene 6 electrones de valencia (2 + 4): le faltan 2 para completar el octeto, por eso forma el ion O<sup>2−</sup>.</p>
<h2>5. Las excepciones</h2>
<p>Algunos elementos no siguen el orden al pie de la letra porque los subniveles d semillenos (d<sup>5</sup>) o llenos (d<sup>10</sup>) son especialmente estables. Los dos clásicos:</p>
<ul><li><strong>Cromo (Z = 24):</strong> se esperaría [Ar] 4s<sup>2</sup> 3d<sup>4</sup>, pero es [Ar] 4s<sup>1</sup> 3d<sup>5</sup>.</li>
<li><strong>Cobre (Z = 29):</strong> se esperaría [Ar] 4s<sup>2</sup> 3d<sup>9</sup>, pero es [Ar] 4s<sup>1</sup> 3d<sup>10</sup>.</li></ul>
<p>Nuestra <a href="/herramientas/configuracion-electronica/">calculadora de configuración electrónica</a> muestra a la vez la configuración según el diagrama y la real, y te avisa cuando un elemento es una excepción.</p>
<h2>6. De la configuración a las capas</h2>
<p>Si sumas los electrones de cada nivel obtienes el reparto por capas que se dibuja en el modelo de Bohr. El hierro queda 2 · 8 · 14 · 2. Lo puedes ver girando en su <a href="/elementos/hierro/">ficha en 3D</a>.</p>
''', fuentes=[WIKI_CONF, PUBCHEM_TP, IUPAC_TP]))

G.append(dict(slug='geometria-molecular', icono='🔺', min=7,
 titulo='Geometría molecular (TRePEV): por qué el agua está doblada',
 desc='Cómo predecir la forma de una molécula contando pares de electrones: lineal, trigonal plana, tetraédrica, piramidal, angular y octaédrica, con modelos 3D.',
 cuerpo='''
<p>La forma de una molécula decide muchas de sus propiedades: si es polar, si se disuelve en agua o a qué temperatura hierve. La teoría de repulsión de pares electrónicos de la capa de valencia (<strong>TRePEV</strong>, o VSEPR en inglés) permite predecirla con una idea muy sencilla: <em>los pares de electrones se repelen y se separan todo lo posible</em>.</p>
<h2>Paso 1: cuenta las zonas de electrones del átomo central</h2>
<p>Cuenta cuántas «zonas» de electrones rodean al átomo central. Cada enlace cuenta como una zona, <strong>aunque sea doble o triple</strong>, y cada par de electrones libre cuenta también como una zona.</p>
<h2>Paso 2: colócalas lo más separadas posible</h2>
<table class="tabla"><thead><tr><th>Zonas</th><th>Disposición</th><th>Ángulo ideal</th><th>Ejemplo</th></tr></thead><tbody>
<tr><td>2</td><td>Lineal</td><td>180°</td><td><a href="/moleculas/dioxido-de-carbono/">CO₂</a></td></tr>
<tr><td>3</td><td>Trigonal plana</td><td>120°</td><td><a href="/moleculas/trifluoruro-de-boro/">BF₃</a></td></tr>
<tr><td>4</td><td>Tetraédrica</td><td>109,5°</td><td><a href="/moleculas/metano/">CH₄</a></td></tr>
<tr><td>6</td><td>Octaédrica</td><td>90°</td><td><a href="/moleculas/hexafluoruro-de-azufre/">SF₆</a></td></tr>
</tbody></table>
<h2>Paso 3: mira solo los átomos</h2>
<p>La forma de la molécula se describe por la posición de los <strong>átomos</strong>, no de los pares libres. Por eso, con cuatro zonas:</p>
<ul><li>4 enlaces, 0 pares libres → <strong>tetraédrica</strong> (metano).</li>
<li>3 enlaces, 1 par libre → <strong>piramidal trigonal</strong> (<a href="/moleculas/amoniaco/">amoníaco</a>, 107°).</li>
<li>2 enlaces, 2 pares libres → <strong>angular</strong> (<a href="/moleculas/agua/">agua</a>, 104,5°).</li></ul>
<p>Los pares libres ocupan más espacio que los enlaces y «aprietan» a los átomos: por eso los ángulos del amoníaco y del agua son menores que los 109,5° del tetraedro.</p>
<h2>Paso 4: decide si es polar</h2>
<p>Una molécula es polar si tiene enlaces polares <strong>y</strong> su forma no los compensa. El CO<sub>2</sub> tiene dos enlaces polares, pero al estar en línea se anulan: es apolar. El agua tiene dos enlaces polares en forma de V: no se anulan y es polar.</p>
<h2>Compruébalo en 3D</h2>
<p>En la sección de <a href="/moleculas/">moléculas 3D</a> puedes girar cada una y ver los ángulos reales. Ver la pirámide del amoníaco desde distintos lados ayuda mucho más que el dibujo plano del libro.</p>
''', fuentes=[WIKI_VSEPR, ('PubChem · agua (CID 962)', 'https://pubchem.ncbi.nlm.nih.gov/compound/962'), ('PubChem · amoníaco (CID 222)', 'https://pubchem.ncbi.nlm.nih.gov/compound/222')]))

G.append(dict(slug='como-ajustar-ecuaciones-quimicas', icono='⚖️', min=7,
 titulo='Cómo ajustar ecuaciones químicas: tanteo y método algebraico',
 desc='Aprende a ajustar reacciones químicas paso a paso por tanteo y por el método algebraico, con ejemplos resueltos de combustión y síntesis.',
 cuerpo='''
<p>Ajustar una ecuación química es poner delante de cada sustancia el número (coeficiente) que hace que haya <strong>los mismos átomos de cada elemento a ambos lados</strong>. Es la ley de conservación de la masa de Lavoisier: en una reacción los átomos no se crean ni se destruyen, solo se reorganizan.</p>
<h2>La regla de oro</h2>
<p>Solo puedes cambiar los <strong>coeficientes</strong>, nunca los subíndices. Cambiar H<sub>2</sub>O por H<sub>2</sub>O<sub>2</sub> no ajusta la ecuación: la convierte en otra sustancia (agua oxigenada).</p>
<h2>Método de tanteo, paso a paso</h2>
<p>Ejemplo: combustión del metano, CH<sub>4</sub> + O<sub>2</sub> → CO<sub>2</sub> + H<sub>2</sub>O</p>
<ol><li><strong>Empieza por el elemento que aparece en menos sustancias</strong> (aquí, el carbono): 1 C a cada lado, ya está ajustado.</li>
<li><strong>Sigue con el hidrógeno:</strong> hay 4 H a la izquierda y 2 a la derecha. Pon un 2 delante del agua: CH<sub>4</sub> + O<sub>2</sub> → CO<sub>2</sub> + <b>2</b> H<sub>2</sub>O.</li>
<li><strong>Deja el oxígeno para el final</strong>, porque aparece solo (O<sub>2</sub>): a la derecha hay 2 + 2 = 4 O, así que pon un 2 delante del O<sub>2</sub>.</li>
<li><strong>Resultado:</strong> CH<sub>4</sub> + <b>2</b> O<sub>2</sub> → CO<sub>2</sub> + <b>2</b> H<sub>2</sub>O. Comprueba: 1 C, 4 H y 4 O a cada lado. ✓</li></ol>
<h2>Método algebraico (el infalible)</h2>
<p>Cuando el tanteo se complica, pon una letra como coeficiente de cada sustancia y plantea una ecuación por elemento. Para <em>a</em> Fe + <em>b</em> O<sub>2</sub> → <em>c</em> Fe<sub>2</sub>O<sub>3</sub>:</p>
<ul><li>Hierro: a = 2c</li><li>Oxígeno: 2b = 3c</li></ul>
<p>Da a una incógnita un valor cómodo, por ejemplo c = 2. Entonces a = 4 y b = 3: <strong>4 Fe + 3 O<sub>2</sub> → 2 Fe<sub>2</sub>O<sub>3</sub></strong>. Este es exactamente el método que usa nuestro <a href="/herramientas/ajustar-ecuaciones/">ajustador de ecuaciones</a>, resolviendo el sistema con fracciones exactas.</p>
<h2>Errores típicos</h2>
<ul><li>Olvidar multiplicar el coeficiente por el subíndice: en 3 H<sub>2</sub>O hay 6 H y 3 O.</li>
<li>Dejar coeficientes que se pueden simplificar: 4 H<sub>2</sub> + 2 O<sub>2</sub> → 4 H<sub>2</sub>O se simplifica dividiendo entre 2.</li>
<li>Escribir mal una fórmula antes de ajustar: si la fórmula está mal, ningún ajuste será correcto.</li></ul>
''', fuentes=[WIKI_AJ, IUPAC_TP]))

G.append(dict(slug='masa-molar-y-mol', icono='🧮', min=6,
 titulo='Masa molar y mol: qué son y cómo se calculan',
 desc='Qué es un mol, qué es la masa molar, cómo calcularla a partir de la fórmula y cómo pasar de gramos a moles y a número de partículas, con ejemplos.',
 cuerpo='''
<p>Los átomos son tan pequeños que no podemos contarlos uno a uno. El <strong>mol</strong> es la unidad que usan los químicos para contarlos por paquetes, igual que una docena son 12 huevos.</p>
<h2>El mol</h2>
<p>Desde 2019, el Sistema Internacional define el mol como la cantidad de sustancia que contiene exactamente <strong>6,022 140 76 × 10<sup>23</sup></strong> entidades (átomos, moléculas, iones…). Ese número es la <strong>constante de Avogadro</strong>.</p>
<h2>La masa molar</h2>
<p>Es la masa de un mol de una sustancia, en gramos por mol (g/mol). Para un elemento coincide numéricamente con su masa atómica de la tabla periódica: un mol de carbono pesa unos 12,011 g.</p>
<p>Para un compuesto, se suman las masas atómicas de todos sus átomos. Ejemplo con el ácido sulfúrico, H<sub>2</sub>SO<sub>4</sub>:</p>
<table class="tabla"><thead><tr><th>Elemento</th><th>Átomos</th><th>Masa atómica</th><th>Aporta</th></tr></thead><tbody>
<tr><td>H</td><td>2</td><td>1,008</td><td>2,016</td></tr><tr><td>S</td><td>1</td><td>32,07</td><td>32,07</td></tr><tr><td>O</td><td>4</td><td>16,00</td><td>64,00</td></tr>
<tr><td colspan="3"><strong>Total</strong></td><td><strong>≈ 98,08 g/mol</strong></td></tr></tbody></table>
<p>Con paréntesis, el subíndice multiplica a todo lo que hay dentro: en Ca(OH)<sub>2</sub> hay 1 Ca, 2 O y 2 H. Puedes comprobar cualquier fórmula en nuestra <a href="/herramientas/masa-molar/">calculadora de masa molar</a>, que admite paréntesis e hidratos como CuSO<sub>4</sub>·5H<sub>2</sub>O.</p>
<h2>Las tres conversiones que caen en todos los exámenes</h2>
<ul><li><strong>Gramos → moles:</strong> n = m / M. 49 g de H<sub>2</sub>SO<sub>4</sub> son 49 / 98,08 ≈ 0,5 mol.</li>
<li><strong>Moles → gramos:</strong> m = n · M. 2 mol de agua (18,015 g/mol) son unos 36 g.</li>
<li><strong>Moles → partículas:</strong> N = n · N<sub>A</sub>. 0,5 mol contiene unas 3,01 × 10<sup>23</sup> moléculas.</li></ul>
<h2>Un truco para no equivocarte</h2>
<p>Escribe siempre las unidades y comprueba que se simplifican: g ÷ (g/mol) = mol. Si te queda una unidad rara, has dividido donde tocaba multiplicar.</p>
''', fuentes=[BIPM_MOL, PUBCHEM_TP, IUPAC_TP]))

# ---------- Tanda 1 del plan de contenido (diciembre de 2026) ----------
WIKI_ENLACE = ('Wikipedia · enlace químico', 'https://es.wikipedia.org/wiki/Enlace_qu%C3%ADmico')
IUPAC_GOLD_EN = ('Wikipedia · electronegatividad', 'https://es.wikipedia.org/wiki/Electronegatividad')
WIKI_PERIOD = ('Wikipedia · propiedades periódicas', 'https://es.wikipedia.org/wiki/Propiedades_peri%C3%B3dicas')
IUPAC_GOLD_IE = ('Wikipedia · energía de ionización', 'https://es.wikipedia.org/wiki/Energ%C3%ADa_de_ionizaci%C3%B3n')
IUPAC_GOLD_CONC = ('Wikipedia · concentración molar', 'https://es.wikipedia.org/wiki/Concentraci%C3%B3n_molar')
WIKI_CONC = ('Wikipedia · concentración', 'https://es.wikipedia.org/wiki/Concentraci%C3%B3n')

G.append(dict(slug='tipos-de-enlace-quimico', icono='🔗', min=8,
 titulo='Tipos de enlace químico: iónico, covalente y metálico',
 desc='Qué es un enlace químico, en qué se diferencian el enlace iónico, el covalente y el metálico, cómo saber cuál se forma con la electronegatividad y qué propiedades tiene cada sustancia.',
 cuerpo='''
<p>Los átomos se unen porque juntos son más estables que por separado. La forma en que comparten o se ceden los electrones de su última capa decide el tipo de enlace, y el tipo de enlace explica por qué la sal se disuelve en agua, por qué el cobre conduce la electricidad o por qué el agua es líquida a temperatura ambiente.</p>
<h2>La idea clave: los electrones de valencia</h2>
<p>Solo participan en los enlaces los electrones de la capa más externa, los <strong>electrones de valencia</strong>. Muchos átomos tienden a quedarse con ocho electrones en esa capa, como los gases nobles: es la <strong>regla del octeto</strong>. Es una regla orientativa con excepciones (el hidrógeno se queda con dos y el boro, en el BF<sub>3</sub>, con seis), pero sirve para la mayoría de los ejercicios.</p>
<h2>Enlace iónico: un átomo cede y otro acepta</h2>
<p>Se forma entre un <strong>metal</strong>, que pierde electrones con facilidad, y un <strong>no metal</strong>, que los gana. El sodio cede su único electrón de valencia y queda como Na<sup>+</sup>; el cloro lo acepta y queda como Cl<sup>−</sup>. Los iones de carga opuesta se atraen y se ordenan en una red cristalina, como la del <a href="/moleculas/cloruro-de-sodio/">cloruro de sodio</a>.</p>
<p>En un compuesto iónico no hay moléculas sueltas: la fórmula NaCl solo indica la proporción 1:1 entre iones.</p>
<h2>Enlace covalente: los átomos comparten</h2>
<p>Se forma entre <strong>no metales</strong>, que tienen una tendencia parecida a ganar electrones. En lugar de cederlos, comparten pares de electrones. En la <a href="/moleculas/agua/">molécula de agua</a>, el oxígeno comparte un par con cada hidrógeno.</p>
<ul><li><strong>Simple, doble o triple:</strong> según se compartan uno, dos o tres pares. El <a href="/moleculas/metano/">metano</a> tiene enlaces simples; el <a href="/moleculas/etileno/">etileno</a>, uno doble; el <a href="/moleculas/acetileno/">acetileno</a>, uno triple.</li>
<li><strong>Apolar o polar:</strong> si los dos átomos atraen los electrones igual, el par queda en el centro (enlace apolar, como en el O<sub>2</sub>). Si uno atrae más, el par se desplaza hacia él y aparecen cargas parciales (enlace polar, como el O–H del agua).</li></ul>
<h2>Enlace metálico: un mar de electrones</h2>
<p>Se da entre átomos de <strong>metales</strong>. Cada átomo suelta sus electrones de valencia, que quedan libres moviéndose entre todos los cationes. Ese «mar de electrones» mantiene unida la red y explica por qué los metales conducen la electricidad y el calor, tienen brillo y se pueden doblar sin romperse.</p>
<h2>Cómo saber qué enlace se forma: la electronegatividad</h2>
<p>La <strong>electronegatividad</strong> mide cuánto atrae un átomo los electrones de un enlace. En la escala de Pauling, el más electronegativo es el flúor (3,98) y de los menos, el cesio (0,79). La diferencia entre los dos átomos da una pista del tipo de enlace:</p>
<table class="tabla"><thead><tr><th>Diferencia de electronegatividad</th><th>Tipo de enlace (orientativo)</th><th>Ejemplo</th></tr></thead><tbody>
<tr><td>Menor de 0,4</td><td>Covalente apolar</td><td>H–H (0) · C–H (0,35)</td></tr>
<tr><td>Entre 0,4 y 1,7</td><td>Covalente polar</td><td>O–H (1,24) · H–Cl (0,96)</td></tr>
<tr><td>Mayor de 1,7</td><td>Iónico</td><td>Na–Cl (2,23) · Na–F (3,05)</td></tr>
</tbody></table>
<p>Los límites no son exactos: el paso de covalente a iónico es gradual. Si en el examen te piden razonarlo, basta con decir que cuanto mayor es la diferencia, más carácter iónico tiene el enlace. Los valores de cada elemento están en su ficha de la <a href="/">tabla periódica interactiva</a>.</p>
<h2>Propiedades según el tipo de enlace</h2>
<table class="tabla"><thead><tr><th></th><th>Iónicas</th><th>Covalentes moleculares</th><th>Metálicas</th></tr></thead><tbody>
<tr><td>Ejemplo</td><td>NaCl, CaO</td><td>H<sub>2</sub>O, CO<sub>2</sub>, CH<sub>4</sub></td><td>Fe, Cu, Al</td></tr>
<tr><td>Estado a 25 °C</td><td>Sólidos</td><td>Gases, líquidos o sólidos blandos</td><td>Sólidos (salvo el mercurio)</td></tr>
<tr><td>Puntos de fusión</td><td>Altos</td><td>Bajos</td><td>Variables, en general altos</td></tr>
<tr><td>Conductividad</td><td>Solo fundidos o disueltos</td><td>Casi nula</td><td>Buena en sólido</td></tr>
<tr><td>Solubilidad en agua</td><td>Muchas se disuelven</td><td>Las polares sí, las apolares no</td><td>No se disuelven</td></tr>
</tbody></table>
<p>Hay un cuarto grupo que conviene conocer: los <strong>sólidos covalentes</strong> como el diamante o el cuarzo, en los que todos los átomos están unidos por enlaces covalentes formando una red gigante. Son durísimos y tienen puntos de fusión altísimos.</p>
<h2>Errores típicos en los exámenes</h2>
<ul><li>Decir que el NaCl está formado por «moléculas». Es una red de iones.</li>
<li>Confundir un enlace polar con una molécula polar: el CO<sub>2</sub> tiene enlaces polares, pero es una <a href="/moleculas/dioxido-de-carbono/">molécula lineal</a> y los dos efectos se anulan. Lo explicamos en la guía de <a href="/guias/geometria-molecular/">geometría molecular</a>.</li>
<li>Pensar que todos los compuestos con metal son iónicos: hay excepciones con bastante carácter covalente, como el cloruro de berilio.</li></ul>
''', fuentes=[WIKI_ENLACE, IUPAC_GOLD_EN, PUBCHEM_TP]))

G.append(dict(slug='propiedades-periodicas', icono='📈', min=8,
 titulo='Propiedades periódicas: radio atómico, energía de ionización y electronegatividad',
 desc='Cómo cambian el radio atómico, la energía de ionización, la afinidad electrónica, la electronegatividad y el carácter metálico a lo largo de la tabla periódica, y por qué.',
 cuerpo='''
<p>Muchas propiedades de los elementos cambian de forma regular al recorrer la tabla periódica. No hace falta memorizarlas una a una: todas se explican con dos ideas sencillas.</p>
<h2>Las dos ideas que lo explican todo</h2>
<ol><li><strong>Al bajar en un grupo</strong>, cada período añade una capa de electrones nueva. Los electrones externos están cada vez más lejos del núcleo y más «tapados» por las capas interiores (efecto pantalla), así que el núcleo los atrae menos.</li>
<li><strong>Al avanzar en un período</strong> (hacia la derecha), el número de capas no cambia, pero el núcleo tiene cada vez más protones. La carga nuclear efectiva aumenta y los electrones externos están más sujetos.</li></ol>
<h2>Radio atómico</h2>
<p>Es, aproximadamente, la distancia entre el núcleo y los electrones más externos.</p>
<ul><li><strong>Aumenta al bajar en un grupo</strong>, porque hay más capas.</li>
<li><strong>Disminuye hacia la derecha en un período</strong>, porque el núcleo atrae con más fuerza a una nube que sigue teniendo las mismas capas.</li></ul>
<p>Por eso los átomos más grandes están abajo a la izquierda (cesio, francio) y los más pequeños arriba a la derecha (helio, flúor). Los iones siguen otra regla: un catión es más pequeño que su átomo (pierde electrones) y un anión es más grande (gana electrones).</p>
<h2>Energía de ionización</h2>
<p>Es la energía necesaria para arrancar el electrón más externo de un átomo en estado gaseoso. Cuanto más sujeto está el electrón, más energía hace falta.</p>
<ul><li><strong>Disminuye al bajar en un grupo</strong>: el electrón está más lejos.</li>
<li><strong>Aumenta hacia la derecha</strong>: el electrón está más sujeto.</li></ul>
<p>El helio tiene la mayor de todas (unos 2372 kJ/mol) y los metales alcalinos, las más bajas: por eso forman cationes con tanta facilidad. Hay pequeñas irregularidades que suelen caer en bachillerato, como que el oxígeno tenga una energía de ionización algo menor que el nitrógeno: en el oxígeno, el electrón que se arranca está emparejado en un orbital p y la repulsión entre los dos lo hace más fácil de quitar.</p>
<h2>Afinidad electrónica</h2>
<p>Es la energía que se intercambia cuando un átomo gaseoso gana un electrón. De forma general, los halógenos son los que más energía liberan al captar un electrón, porque así completan su octeto. La tendencia es menos regular que la de las demás propiedades, así que en los exámenes suele bastar con la idea general: aumenta (en valor absoluto) hacia la derecha y hacia arriba, con excepciones.</p>
<h2>Electronegatividad</h2>
<p>Mide cuánto atrae un átomo los electrones de un enlace. Sigue la misma tendencia que la energía de ionización:</p>
<ul><li><strong>Disminuye al bajar en un grupo.</strong></li>
<li><strong>Aumenta hacia la derecha en un período</strong> (sin contar los gases nobles, que casi no forman enlaces).</li></ul>
<p>El flúor es el elemento más electronegativo (3,98 en la escala de Pauling), seguido del oxígeno (3,44). La diferencia de electronegatividad entre dos átomos indica qué tipo de enlace forman, como explicamos en la guía de <a href="/guias/tipos-de-enlace-quimico/">tipos de enlace químico</a>.</p>
<h2>Carácter metálico</h2>
<p>Es la tendencia a perder electrones y formar cationes. Es la propiedad «contraria» a la electronegatividad: <strong>aumenta al bajar en un grupo y hacia la izquierda</strong>. Por eso los metales ocupan la mayor parte de la tabla, los no metales están arriba a la derecha y los semimetales (boro, silicio, germanio, arsénico…) forman la frontera diagonal entre ambos.</p>
<h2>Resumen en una tabla</h2>
<table class="tabla"><thead><tr><th>Propiedad</th><th>Al bajar en un grupo</th><th>Hacia la derecha en un período</th></tr></thead><tbody>
<tr><td>Radio atómico</td><td>Aumenta ↑</td><td>Disminuye ↓</td></tr>
<tr><td>Energía de ionización</td><td>Disminuye ↓</td><td>Aumenta ↑</td></tr>
<tr><td>Afinidad electrónica (en valor absoluto)</td><td>Disminuye ↓ (con excepciones)</td><td>Aumenta ↑ (con excepciones)</td></tr>
<tr><td>Electronegatividad</td><td>Disminuye ↓</td><td>Aumenta ↑</td></tr>
<tr><td>Carácter metálico</td><td>Aumenta ↑</td><td>Disminuye ↓</td></tr>
</tbody></table>
<h2>Ejemplo de examen</h2>
<p><strong>Ordena de menor a mayor radio: Na, Mg, K.</strong> El sodio y el magnesio están en el período 3; el magnesio está más a la derecha, así que es más pequeño. El potasio está debajo del sodio y tiene una capa más. Orden: <strong>Mg &lt; Na &lt; K</strong>.</p>
<p><strong>¿Quién tiene mayor energía de ionización, el flúor o el yodo?</strong> Los dos son halógenos, pero el flúor está arriba: su electrón externo está más cerca del núcleo y más sujeto. La tiene mayor el <strong>flúor</strong>.</p>
<p>Puedes comprobar los radios y las electronegatividades de cada elemento abriendo su ficha en la <a href="/">tabla periódica interactiva</a>, y repasar el origen de estas tendencias en la guía de <a href="/guias/como-leer-la-tabla-periodica/">cómo leer la tabla periódica</a>.</p>
''', fuentes=[WIKI_PERIOD, IUPAC_GOLD_IE, IUPAC_GOLD_EN, RSC]))

G.append(dict(slug='molaridad-y-concentracion', icono='🧪', min=7,
 titulo='Molaridad y concentración de disoluciones, con ejemplos resueltos',
 desc='Qué es la molaridad, cómo se calcula, cómo preparar una disolución y cómo hacer diluciones, además de otras formas de expresar la concentración: g/L, % en masa y molalidad.',
 cuerpo='''
<p>Una disolución es una mezcla homogénea de un <strong>soluto</strong> (lo que se disuelve, como la sal) en un <strong>disolvente</strong> (normalmente agua). La concentración dice cuánto soluto hay en una cantidad de disolución, y la forma más usada en química es la molaridad.</p>
<h2>Qué es la molaridad</h2>
<p>La <strong>molaridad (M)</strong> es el número de moles de soluto por cada litro de disolución:</p>
<p style="text-align:center;font-size:1.15em"><strong>M = n / V</strong> &nbsp;&nbsp;(n en moles, V en litros de disolución)</p>
<p>Su unidad es mol/L, que también se escribe «M». Una disolución 0,5 M de NaCl tiene 0,5 moles de NaCl en cada litro. Fíjate en que el volumen es el de la <strong>disolución</strong> completa, no el del agua que añades.</p>
<h2>Ejemplo 1: calcular la molaridad</h2>
<p><strong>Se disuelven 5,85 g de NaCl en agua hasta tener 250 mL de disolución. ¿Cuál es la molaridad?</strong></p>
<ol><li>Masa molar del NaCl: 22,99 + 35,45 = 58,44 g/mol (puedes comprobarla con la <a href="/herramientas/masa-molar/">calculadora de masa molar</a>).</li>
<li>Moles: n = 5,85 / 58,44 ≈ 0,100 mol.</li>
<li>Volumen en litros: 250 mL = 0,250 L.</li>
<li>Molaridad: M = 0,100 / 0,250 = <strong>0,40 M</strong>.</li></ol>
<h2>Ejemplo 2: preparar una disolución</h2>
<p><strong>¿Cuántos gramos de NaOH hacen falta para preparar 500 mL de disolución 0,1 M?</strong></p>
<ol><li>Moles necesarios: n = M · V = 0,1 · 0,500 = 0,050 mol.</li>
<li>Masa molar del NaOH: 22,99 + 16,00 + 1,008 ≈ 40,00 g/mol.</li>
<li>Masa: m = n · M = 0,050 · 40,00 = <strong>2,00 g</strong>.</li></ol>
<p>En el laboratorio se pesan los 2,00 g, se disuelven en un poco de agua, se pasan a un matraz aforado de 500 mL y se completa con agua hasta la marca.</p>
<h2>Diluciones: C<sub>1</sub>·V<sub>1</sub> = C<sub>2</sub>·V<sub>2</sub></h2>
<p>Al añadir agua, el número de moles de soluto no cambia; solo aumenta el volumen. Por eso se cumple que la concentración por el volumen antes es igual que después.</p>
<p><strong>Si tomas 50 mL de HCl 2 M y añades agua hasta 250 mL, ¿qué concentración queda?</strong> C<sub>2</sub> = (2 · 50) / 250 = <strong>0,4 M</strong>. Puedes usar los volúmenes en mL siempre que uses la misma unidad en los dos lados.</p>
<h2>Ejemplo 3: de % en masa y densidad a molaridad</h2>
<p><strong>El ácido clorhídrico comercial tiene un 37 % en masa de HCl y una densidad de 1,19 g/mL. ¿Cuál es su molaridad?</strong></p>
<ol><li>Tomamos 1 L de disolución: su masa es 1000 mL · 1,19 g/mL = 1190 g.</li>
<li>El 37 % es HCl: 1190 · 0,37 ≈ 440 g de HCl.</li>
<li>Moles: 440 / 36,46 ≈ 12,1 mol.</li>
<li>Como era 1 L, la molaridad es <strong>≈ 12,1 M</strong>.</li></ol>
<p>Este tipo de ejercicio cae mucho en bachillerato: el truco es suponer siempre <strong>1 litro</strong> de disolución.</p>
<h2>Otras formas de expresar la concentración</h2>
<table class="tabla"><thead><tr><th>Forma</th><th>Fórmula</th><th>Cuándo se usa</th></tr></thead><tbody>
<tr><td>Gramos por litro (g/L)</td><td>masa de soluto (g) / volumen de disolución (L)</td><td>Etiquetas, análisis de aguas</td></tr>
<tr><td>% en masa</td><td>(masa de soluto / masa de disolución) · 100</td><td>Reactivos comerciales</td></tr>
<tr><td>% en volumen</td><td>(volumen de soluto / volumen de disolución) · 100</td><td>Grado alcohólico de las bebidas</td></tr>
<tr><td>Molaridad (M)</td><td>moles de soluto / litros de disolución</td><td>Laboratorio y reacciones</td></tr>
<tr><td>Molalidad (m)</td><td>moles de soluto / kg de disolvente</td><td>Cuando cambia la temperatura, porque no depende del volumen</td></tr>
<tr><td>Fracción molar (χ)</td><td>moles de un componente / moles totales</td><td>Mezclas de gases y presiones de vapor</td></tr>
</tbody></table>
<h2>Errores típicos</h2>
<ul><li>Usar los mL directamente en M = n/V: el volumen va en <strong>litros</strong>.</li>
<li>Usar el volumen de agua en lugar del volumen total de disolución.</li>
<li>Confundir molaridad (por litro de disolución) con molalidad (por kilo de disolvente).</li></ul>
<p>Si necesitas repasar cómo pasar de gramos a moles, lo tienes en la guía de <a href="/guias/masa-molar-y-mol/">masa molar y mol</a>.</p>
''', fuentes=[IUPAC_GOLD_CONC, WIKI_CONC, BIPM_MOL]))

# ---------- Tanda 2 del plan de contenido (diciembre de 2026) ----------
IUPAC_RED = ('IUPAC · Nomenclatura de química inorgánica (Recomendaciones de 2005, «Libro Rojo»)', 'https://iupac.org/what-we-do/books/redbook/')
WIKI_NOMEN = ('Wikipedia · nomenclatura química de los compuestos inorgánicos', 'https://es.wikipedia.org/wiki/Nomenclatura_qu%C3%ADmica_de_los_compuestos_inorg%C3%A1nicos')
WIKI_OXOAC = ('Wikipedia · oxoácido', 'https://es.wikipedia.org/wiki/Ox%C3%A1cido')

G.append(dict(slug='formulacion-inorganica-compuestos-binarios', icono='✏️', min=9,
 titulo='Formulación inorgánica: óxidos, peróxidos, hidruros y sales binarias',
 desc='Cómo formular y nombrar los compuestos binarios según la IUPAC de 2005: óxidos, peróxidos, hidruros, hidrácidos y sales binarias, con la nomenclatura de composición y la de números de oxidación.',
 cuerpo='''
<p>Los compuestos binarios están formados por <strong>dos elementos</strong>. Son los primeros que se aprenden a formular y la base de todo lo demás. Aquí seguimos las recomendaciones de la IUPAC de 2005, que son las que se usan en ESO y bachillerato.</p>
<h2>Paso 1: los números de oxidación</h2>
<p>Para formular hay que saber con qué número de oxidación actúa cada elemento. Los más usados:</p>
<table class="tabla"><thead><tr><th>Elementos</th><th>Números de oxidación habituales</th></tr></thead><tbody>
<tr><td>Grupo 1 (Li, Na, K…) y plata</td><td>+1</td></tr>
<tr><td>Grupo 2 (Be, Mg, Ca, Sr, Ba) y zinc</td><td>+2</td></tr>
<tr><td>Aluminio</td><td>+3</td></tr>
<tr><td>Hierro, cobalto, níquel</td><td>+2, +3</td></tr>
<tr><td>Cobre</td><td>+1, +2</td></tr>
<tr><td>Hidrógeno</td><td>+1 (con no metales), −1 (con metales)</td></tr>
<tr><td>Oxígeno</td><td>−2 (−1 en los peróxidos)</td></tr>
<tr><td>Halógenos (F, Cl, Br, I)</td><td>−1 en los compuestos binarios con metales e hidrógeno</td></tr>
<tr><td>S, Se, Te</td><td>−2 con metales e hidrógeno</td></tr>
</tbody></table>
<p>La regla de oro: <strong>la suma de los números de oxidación de un compuesto neutro es cero</strong>. Por eso en el Fe<sub>2</sub>O<sub>3</sub> el hierro actúa con +3: 2·(+3) + 3·(−2) = 0.</p>
<h2>Paso 2: el orden de los elementos</h2>
<p>Se escribe primero el elemento menos electronegativo (normalmente el metal) y a la derecha el más electronegativo. Pero <strong>se nombra al revés</strong>: primero el de la derecha, terminado en <em>-uro</em> (salvo el oxígeno, que da «óxido»), y luego el de la izquierda. NaCl es cloruro de sodio.</p>
<p>Entre dos no metales, la IUPAC establece este orden: <strong>B, Si, C, Sb, As, P, N, H, Te, Se, S, O, I, Br, Cl, F</strong>. Se escribe primero el que aparece antes en la lista. Fíjate en que el oxígeno va <strong>antes</strong> que los halógenos: por eso los compuestos de oxígeno y cloro se escriben OCl<sub>2</sub> y se llaman «dicloruro de oxígeno», no «óxido de dicloro», como en la nomenclatura antigua.</p>
<h2>Las dos nomenclaturas que debes saber</h2>
<ul><li><strong>De composición (con prefijos):</strong> indica cuántos átomos hay de cada elemento con mono-, di-, tri-, tetra-, penta-, hexa-, hepta-… El prefijo mono- solo se usa cuando hace falta para no confundir (monóxido de carbono). Ejemplo: Fe<sub>2</sub>O<sub>3</sub>, trióxido de dihierro.</li>
<li><strong>Con números de oxidación:</strong> se indica el número de oxidación del metal en números romanos entre paréntesis, sin espacio. Si el metal solo tiene uno, no se pone. Ejemplo: Fe<sub>2</sub>O<sub>3</sub>, óxido de hierro(III); Na<sub>2</sub>O, óxido de sodio.</li></ul>
<h2>Óxidos: elemento + oxígeno (−2)</h2>
<p>Se intercambian los números de oxidación como subíndices y se simplifica si se puede.</p>
<table class="tabla"><thead><tr><th>Fórmula</th><th>Composición</th><th>Números de oxidación</th></tr></thead><tbody>
<tr><td>Na<sub>2</sub>O</td><td>óxido de disodio</td><td>óxido de sodio</td></tr>
<tr><td>CaO</td><td>óxido de calcio</td><td>óxido de calcio</td></tr>
<tr><td>FeO</td><td>monóxido de hierro</td><td>óxido de hierro(II)</td></tr>
<tr><td>Fe<sub>2</sub>O<sub>3</sub></td><td>trióxido de dihierro</td><td>óxido de hierro(III)</td></tr>
<tr><td>Al<sub>2</sub>O<sub>3</sub></td><td>trióxido de dialuminio</td><td>óxido de aluminio</td></tr>
<tr><td>CO<sub>2</sub></td><td>dióxido de carbono</td><td>óxido de carbono(IV)</td></tr>
<tr><td>SO<sub>3</sub></td><td>trióxido de azufre</td><td>óxido de azufre(VI)</td></tr>
<tr><td>N<sub>2</sub>O<sub>5</sub></td><td>pentaóxido de dinitrógeno</td><td>óxido de nitrógeno(V)</td></tr>
</tbody></table>
<p>Con los no metales se usa casi siempre la nomenclatura de composición: «dióxido de carbono» es como lo llama todo el mundo. Puedes ver el <a href="/moleculas/dioxido-de-carbono/">CO<sub>2</sub> en 3D</a>.</p>
<h2>Peróxidos: el ion O<sub>2</sub><sup>2−</sup></h2>
<p>Tienen dos oxígenos unidos entre sí, cada uno con número de oxidación −1. Como O<sub>2</sub><sup>2−</sup> es un grupo, <strong>el subíndice 2 del oxígeno no se simplifica</strong>.</p>
<ul><li>H<sub>2</sub>O<sub>2</sub>: peróxido de hidrógeno o dióxido de dihidrógeno (el agua oxigenada).</li>
<li>Na<sub>2</sub>O<sub>2</sub>: peróxido de sodio o dióxido de disodio.</li>
<li>BaO<sub>2</sub>: peróxido de bario o dióxido de bario.</li></ul>
<h2>Hidruros metálicos: metal + hidrógeno (−1)</h2>
<ul><li>NaH: hidruro de sodio.</li><li>CaH<sub>2</sub>: dihidruro de calcio o hidruro de calcio.</li><li>AlH<sub>3</sub>: trihidruro de aluminio o hidruro de aluminio.</li></ul>
<h2>Hidruros de los grupos 13, 14 y 15: nombres propios</h2>
<p>Estos compuestos de hidrógeno con no metales tienen nombres especiales aceptados por la IUPAC:</p>
<table class="tabla"><thead><tr><th>Fórmula</th><th>Nombre</th></tr></thead><tbody>
<tr><td>BH<sub>3</sub></td><td>borano</td></tr><tr><td>CH<sub>4</sub></td><td><a href="/moleculas/metano/">metano</a></td></tr>
<tr><td>SiH<sub>4</sub></td><td>silano</td></tr><tr><td>NH<sub>3</sub></td><td>azano, aunque se acepta y se usa <a href="/moleculas/amoniaco/">amoníaco</a></td></tr>
<tr><td>PH<sub>3</sub></td><td>fosfano</td></tr><tr><td>AsH<sub>3</sub></td><td>arsano</td></tr>
</tbody></table>
<h2>Hidrácidos: hidrógeno + halógeno o grupo 16</h2>
<p>El hidrógeno se escribe delante. Como sustancias puras se nombran con <em>-uro de hidrógeno</em>; disueltas en agua se comportan como ácidos y se nombran como <em>ácido …hídrico</em>:</p>
<table class="tabla"><thead><tr><th>Fórmula</th><th>Sustancia pura</th><th>En disolución acuosa</th></tr></thead><tbody>
<tr><td>HF</td><td>fluoruro de hidrógeno</td><td>ácido fluorhídrico</td></tr>
<tr><td>HCl</td><td><a href="/moleculas/cloruro-de-hidrogeno/">cloruro de hidrógeno</a></td><td>ácido clorhídrico</td></tr>
<tr><td>HBr</td><td>bromuro de hidrógeno</td><td>ácido bromhídrico</td></tr>
<tr><td>H<sub>2</sub>S</td><td>sulfuro de dihidrógeno</td><td>ácido sulfhídrico</td></tr>
</tbody></table>
<h2>Sales binarias</h2>
<p><strong>Metal + no metal:</strong> el no metal termina en <em>-uro</em>.</p>
<ul><li>NaCl: cloruro de sodio. <a href="/moleculas/cloruro-de-sodio/">Ver su red cristalina en 3D</a>.</li>
<li>CaF<sub>2</sub>: difluoruro de calcio o fluoruro de calcio.</li>
<li>FeCl<sub>3</sub>: tricloruro de hierro o cloruro de hierro(III).</li>
<li>Ag<sub>2</sub>S: sulfuro de diplata o sulfuro de plata.</li></ul>
<p><strong>No metal + no metal:</strong> se usa la nomenclatura de composición.</p>
<ul><li>BF<sub>3</sub>: <a href="/moleculas/trifluoruro-de-boro/">trifluoruro de boro</a>.</li>
<li>SF<sub>6</sub>: <a href="/moleculas/hexafluoruro-de-azufre/">hexafluoruro de azufre</a>.</li>
<li>PCl<sub>5</sub>: pentacloruro de fósforo.</li>
<li>CS<sub>2</sub>: disulfuro de carbono.</li></ul>
<h2>Errores típicos</h2>
<ul><li>Simplificar los peróxidos: Na<sub>2</sub>O<sub>2</sub> no es «NaO».</li>
<li>Poner espacio entre el elemento y el número romano: se escribe «hierro(III)», junto.</li>
<li>Usar «óxido de dicloro» para el Cl<sub>2</sub>O: con la IUPAC de 2005 es OCl<sub>2</sub>, dicloruro de oxígeno.</li>
<li>Olvidar que la masa de un compuesto se calcula con la fórmula completa: puedes comprobarla en la <a href="/herramientas/masa-molar/">calculadora de masa molar</a>.</li></ul>
<p>Cuando domines estos, el siguiente paso son los compuestos ternarios: lo explicamos en la guía de <a href="/guias/formulacion-hidroxidos-oxoacidos-oxisales/">hidróxidos, oxoácidos y oxisales</a>.</p>
''', fuentes=[IUPAC_RED, WIKI_NOMEN, IUPAC_TP]))

G.append(dict(slug='formulacion-hidroxidos-oxoacidos-oxisales', icono='🧾', min=9,
 titulo='Formulación inorgánica: hidróxidos, oxoácidos y oxisales',
 desc='Cómo formular y nombrar hidróxidos, oxoácidos y oxisales (incluidas las sales ácidas), con el método para sacar la fórmula de cualquier oxoácido y tablas de los más usados.',
 cuerpo='''
<p>Los compuestos ternarios tienen <strong>tres elementos</strong>. Parecen difíciles, pero casi todos se forman con unas pocas reglas. Antes de empezar conviene dominar los <a href="/guias/formulacion-inorganica-compuestos-binarios/">compuestos binarios</a> y los números de oxidación.</p>
<h2>Hidróxidos: metal + grupo OH<sup>−</sup></h2>
<p>El ion hidróxido, OH<sup>−</sup>, tiene carga −1. Se pone tantas veces como indique el número de oxidación del metal; si son dos o más, va entre paréntesis.</p>
<table class="tabla"><thead><tr><th>Fórmula</th><th>Composición</th><th>Números de oxidación</th></tr></thead><tbody>
<tr><td>NaOH</td><td>hidróxido de sodio</td><td>hidróxido de sodio</td></tr>
<tr><td>Ca(OH)<sub>2</sub></td><td>dihidróxido de calcio</td><td>hidróxido de calcio</td></tr>
<tr><td>Fe(OH)<sub>3</sub></td><td>trihidróxido de hierro</td><td>hidróxido de hierro(III)</td></tr>
<tr><td>Al(OH)<sub>3</sub></td><td>trihidróxido de aluminio</td><td>hidróxido de aluminio</td></tr>
</tbody></table>
<h2>Oxoácidos: hidrógeno + no metal + oxígeno</h2>
<p>Tienen la forma H<sub>a</sub>X<sub>b</sub>O<sub>c</sub>. La IUPAC acepta sus <strong>nombres tradicionales</strong>, que son los que se usan en clase, y propone también una nomenclatura de hidrógeno (por ejemplo, el H<sub>2</sub>SO<sub>4</sub> es «dihidrogeno(tetraoxidosulfato)»). Lo importante es saber los tradicionales.</p>
<h3>Los prefijos y sufijos</h3>
<p>El sufijo indica el número de oxidación del no metal: <em>-oso</em> para el menor e <em>-ico</em> para el mayor. Cuando hay cuatro posibilidades, como con los halógenos, se añaden <em>hipo-…-oso</em> (el más bajo) y <em>per-…-ico</em> (el más alto).</p>
<table class="tabla"><thead><tr><th>Número de oxidación del cloro</th><th>Fórmula</th><th>Nombre</th></tr></thead><tbody>
<tr><td>+1</td><td>HClO</td><td>ácido hipocloroso</td></tr>
<tr><td>+3</td><td>HClO<sub>2</sub></td><td>ácido cloroso</td></tr>
<tr><td>+5</td><td>HClO<sub>3</sub></td><td>ácido clórico</td></tr>
<tr><td>+7</td><td>HClO<sub>4</sub></td><td>ácido perclórico</td></tr>
</tbody></table>
<h3>Método para sacar la fórmula de cualquier oxoácido</h3>
<p>Un oxoácido se puede ver como un óxido del no metal más agua. Ejemplo con el <strong>ácido nítrico</strong> (nitrógeno +5):</p>
<ol><li>Óxido del nitrógeno con +5: N<sub>2</sub>O<sub>5</sub>.</li>
<li>Se le suma una molécula de agua: N<sub>2</sub>O<sub>5</sub> + H<sub>2</sub>O → H<sub>2</sub>N<sub>2</sub>O<sub>6</sub>.</li>
<li>Se simplifica: <strong>HNO<sub>3</sub></strong>.</li></ol>
<p>Y al revés, para saber el número de oxidación del no metal en un oxoácido, se usa que la suma es cero: en el H<sub>2</sub>SO<sub>4</sub>, 2·(+1) + x + 4·(−2) = 0, así que el azufre actúa con <strong>+6</strong>.</p>
<h3>Los oxoácidos más usados</h3>
<table class="tabla"><thead><tr><th>Fórmula</th><th>Nombre</th><th>No metal</th></tr></thead><tbody>
<tr><td>H<sub>2</sub>CO<sub>3</sub></td><td>ácido carbónico</td><td>C +4</td></tr>
<tr><td>HNO<sub>2</sub></td><td>ácido nitroso</td><td>N +3</td></tr>
<tr><td>HNO<sub>3</sub></td><td>ácido nítrico</td><td>N +5</td></tr>
<tr><td>H<sub>2</sub>SO<sub>3</sub></td><td>ácido sulfuroso</td><td>S +4</td></tr>
<tr><td>H<sub>2</sub>SO<sub>4</sub></td><td>ácido sulfúrico</td><td>S +6</td></tr>
<tr><td>H<sub>3</sub>PO<sub>4</sub></td><td>ácido fosfórico</td><td>P +5</td></tr>
<tr><td>HClO<sub>4</sub></td><td>ácido perclórico</td><td>Cl +7</td></tr>
</tbody></table>
<p>El fosfórico es especial: se forma con tres moléculas de agua. P<sub>2</sub>O<sub>5</sub> + 3 H<sub>2</sub>O → H<sub>6</sub>P<sub>2</sub>O<sub>8</sub>, que se simplifica a H<sub>3</sub>PO<sub>4</sub>.</p>
<h2>Oxisales: un metal sustituye a los hidrógenos</h2>
<p>Al quitar los hidrógenos a un oxoácido queda un anión. Su nombre cambia la terminación del ácido:</p>
<p style="text-align:center"><strong>-oso → -ito</strong> &nbsp;&nbsp;·&nbsp;&nbsp; <strong>-ico → -ato</strong></p>
<p>La carga del anión es igual al número de hidrógenos que se han quitado. Luego se combina con el metal como en cualquier compuesto iónico, con paréntesis si el anión se repite.</p>
<table class="tabla"><thead><tr><th>Ácido</th><th>Anión</th><th>Ejemplo de sal</th></tr></thead><tbody>
<tr><td>HClO, ácido hipocloroso</td><td>ClO<sup>−</sup>, hipoclorito</td><td>NaClO, hipoclorito de sodio (la lejía)</td></tr>
<tr><td>HNO<sub>2</sub>, ácido nitroso</td><td>NO<sub>2</sub><sup>−</sup>, nitrito</td><td>NaNO<sub>2</sub>, nitrito de sodio</td></tr>
<tr><td>HNO<sub>3</sub>, ácido nítrico</td><td>NO<sub>3</sub><sup>−</sup>, nitrato</td><td>KNO<sub>3</sub>, nitrato de potasio</td></tr>
<tr><td>H<sub>2</sub>CO<sub>3</sub>, ácido carbónico</td><td>CO<sub>3</sub><sup>2−</sup>, carbonato</td><td>CaCO<sub>3</sub>, carbonato de calcio (la caliza)</td></tr>
<tr><td>H<sub>2</sub>SO<sub>4</sub>, ácido sulfúrico</td><td>SO<sub>4</sub><sup>2−</sup>, sulfato</td><td>CuSO<sub>4</sub>, sulfato de cobre(II)</td></tr>
<tr><td>H<sub>2</sub>SO<sub>4</sub>, ácido sulfúrico</td><td>SO<sub>4</sub><sup>2−</sup>, sulfato</td><td>Fe<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>, sulfato de hierro(III)</td></tr>
<tr><td>H<sub>3</sub>PO<sub>4</sub>, ácido fosfórico</td><td>PO<sub>4</sub><sup>3−</sup>, fosfato</td><td>Ca<sub>3</sub>(PO<sub>4</sub>)<sub>2</sub>, fosfato de calcio</td></tr>
<tr><td>HMnO<sub>4</sub>, ácido permangánico</td><td>MnO<sub>4</sub><sup>−</sup>, permanganato</td><td>KMnO<sub>4</sub>, permanganato de potasio</td></tr>
</tbody></table>
<h2>Sales ácidas: quedan hidrógenos</h2>
<p>Si el ácido tiene varios hidrógenos y solo se sustituyen algunos, la sal conserva el resto. Se nombran con el prefijo <em>hidrogeno-</em> (o dihidrogeno-):</p>
<ul><li>NaHCO<sub>3</sub>: hidrogenocarbonato de sodio, el bicarbonato de la cocina.</li>
<li>KHSO<sub>4</sub>: hidrogenosulfato de potasio.</li>
<li>NaH<sub>2</sub>PO<sub>4</sub>: dihidrogenofosfato de sodio.</li></ul>
<h2>Errores típicos</h2>
<ul><li>Escribir Ca(OH) en lugar de Ca(OH)<sub>2</sub>: el calcio es +2, así que necesita dos hidróxidos.</li>
<li>Olvidar el paréntesis cuando el anión se repite: Fe<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>, no Fe<sub>2</sub>SO<sub>43</sub>.</li>
<li>Confundir nitrito y nitrato, o sulfito y sulfato: recuerda que <em>-ito</em> viene de <em>-oso</em> (menor número de oxidación).</li>
<li>Simplificar una oxisal como si fuera binaria: el anión es un bloque y no se toca.</li></ul>
<p>Para practicar, calcula la masa molar de cualquiera de estas sales en la <a href="/herramientas/masa-molar/">calculadora</a>, que admite paréntesis, y ajusta sus reacciones con el <a href="/herramientas/ajustar-ecuaciones/">ajustador de ecuaciones</a>.</p>
''', fuentes=[IUPAC_RED, WIKI_OXOAC, WIKI_NOMEN]))

# ---------- Tanda 3 del plan de contenido (diciembre de 2026) ----------
WIKI_MODELOS = ('Wikipedia · modelo atómico', 'https://es.wikipedia.org/wiki/Modelo_at%C3%B3mico')
WIKI_RUTH = ('Wikipedia · experimento de Rutherford (de la lámina de oro)', 'https://es.wikipedia.org/wiki/Experimento_de_Rutherford')
WIKI_BOHR = ('Wikipedia · modelo atómico de Bohr', 'https://es.wikipedia.org/wiki/Modelo_at%C3%B3mico_de_Bohr')
WIKI_NQ = ('Wikipedia · número cuántico', 'https://es.wikipedia.org/wiki/N%C3%BAmero_cu%C3%A1ntico')
WIKI_PAULI = ('Wikipedia · principio de exclusión de Pauli', 'https://es.wikipedia.org/wiki/Principio_de_exclusi%C3%B3n_de_Pauli')

G.append(dict(slug='modelos-atomicos', icono='⚛️', min=8,
 titulo='Modelos atómicos: de Dalton a Schrödinger, explicados',
 desc='Cómo cambió la idea del átomo con los modelos de Dalton, Thomson, Rutherford, Bohr y el modelo cuántico: qué experimento llevó a cada uno, qué explicaba y en qué fallaba.',
 cuerpo='''
<p>Nadie ha «visto» un átomo como vemos una pelota. Lo que conocemos de él se ha deducido con experimentos, y cada vez que un experimento no encajaba con la idea anterior, hubo que cambiar de modelo. Entender por qué se pasó de uno a otro es lo que más se pregunta en los exámenes.</p>
<h2>1. Dalton (1808): el átomo como esfera indivisible</h2>
<p>John Dalton recuperó la idea griega de átomo para explicar las leyes de las proporciones en las reacciones químicas. Sus ideas principales:</p>
<ul><li>La materia está formada por átomos indivisibles.</li>
<li>Los átomos de un mismo elemento son iguales entre sí y distintos de los de otros elementos.</li>
<li>Los compuestos se forman al unirse átomos en proporciones de números enteros sencillos.</li></ul>
<p><strong>Qué falló:</strong> el átomo sí se puede dividir. Además, hoy sabemos que hay átomos de un mismo elemento con distinta masa (los isótopos).</p>
<h2>2. Thomson (1904): el «pudin de pasas»</h2>
<p>En 1897 J. J. Thomson descubrió el <strong>electrón</strong> estudiando los rayos catódicos: partículas con carga negativa mucho más ligeras que cualquier átomo. Si el átomo es neutro, tenía que haber también carga positiva. Thomson lo imaginó como una esfera de carga positiva con los electrones incrustados, como las pasas en un bizcocho.</p>
<p><strong>Qué falló:</strong> no superó el experimento de Rutherford.</p>
<h2>3. Rutherford (1911): el núcleo</h2>
<p>Hans Geiger y Ernest Marsden, bajo la dirección de Ernest Rutherford, lanzaron partículas alfa (positivas) contra una lámina de oro finísima. Casi todas la atravesaban sin desviarse, pero alrededor de una de cada ocho mil rebotaba hacia atrás. Rutherford dijo que era como disparar un proyectil contra un papel de seda y que volviera.</p>
<p>La conclusión: casi toda la masa y toda la carga positiva están concentradas en un <strong>núcleo</strong> diminuto, y los electrones giran a su alrededor en un espacio enorme y casi vacío. Si el átomo fuera un estadio de fútbol, el núcleo sería del tamaño de una canica en el centro.</p>
<p><strong>Qué falló:</strong> según la física clásica, un electrón que gira alrededor del núcleo debería perder energía emitiendo radiación y caer en espiral sobre él. Los átomos serían inestables, y no lo son. Tampoco explicaba los espectros de los elementos.</p>
<h2>4. Bohr (1913): las órbitas permitidas</h2>
<p>Niels Bohr propuso que el electrón solo puede moverse en ciertas <strong>órbitas permitidas</strong>, cada una con una energía fija. Mientras está en una de ellas no pierde energía. Solo absorbe o emite energía al saltar de una órbita a otra, y lo hace en forma de un fotón con una energía exacta: la diferencia entre las dos órbitas.</p>
<p>Así explicó por qué el hidrógeno solo emite luz de unos colores concretos (su espectro de líneas) y calculó esos colores con gran precisión. Es el modelo que usamos en los <a href="/elementos/">átomos en 3D de Elementa</a>, porque permite ver de un vistazo cuántos electrones hay en cada capa.</p>
<p><strong>Qué falló:</strong> solo funcionaba bien con el hidrógeno y con iones de un solo electrón. Con átomos de varios electrones sus predicciones no coincidían con los espectros.</p>
<h2>5. El modelo cuántico (1926): orbitales, no órbitas</h2>
<p>Varias ideas nuevas cambiaron por completo la imagen del átomo:</p>
<ul><li><strong>Louis de Broglie (1924):</strong> los electrones también se comportan como ondas.</li>
<li><strong>Erwin Schrödinger (1926):</strong> escribió la ecuación que describe esas ondas. Sus soluciones son los <strong>orbitales</strong>.</li>
<li><strong>Werner Heisenberg (1927):</strong> principio de incertidumbre. No se puede conocer a la vez con exactitud la posición y la velocidad de un electrón.</li></ul>
<p>Por eso ya no se habla de órbitas con una trayectoria fija, sino de <strong>orbitales</strong>: regiones del espacio donde la probabilidad de encontrar al electrón es alta. Cada orbital se describe con unos <a href="/guias/numeros-cuanticos/">números cuánticos</a> y se van llenando según la <a href="/guias/configuracion-electronica-paso-a-paso/">configuración electrónica</a>.</p>
<p>En 1932 James Chadwick descubrió el <strong>neutrón</strong>, la partícula sin carga del núcleo, lo que completó la imagen que se estudia en el instituto.</p>
<h2>Resumen</h2>
<table class="tabla"><thead><tr><th>Modelo</th><th>Año</th><th>Idea clave</th><th>Experimento o motivo</th></tr></thead><tbody>
<tr><td>Dalton</td><td>1808</td><td>Átomos indivisibles</td><td>Leyes de las proporciones</td></tr>
<tr><td>Thomson</td><td>1904</td><td>Esfera positiva con electrones</td><td>Descubrimiento del electrón (1897)</td></tr>
<tr><td>Rutherford</td><td>1911</td><td>Núcleo pequeño y denso</td><td>Lámina de oro</td></tr>
<tr><td>Bohr</td><td>1913</td><td>Órbitas con energía fija</td><td>Espectro del hidrógeno</td></tr>
<tr><td>Cuántico</td><td>1926</td><td>Orbitales de probabilidad</td><td>Comportamiento ondulatorio del electrón</td></tr>
</tbody></table>
<h2>Pregunta típica de examen</h2>
<p><strong>¿Por qué el experimento de Rutherford descartó el modelo de Thomson?</strong> Si la carga positiva estuviera repartida por todo el átomo, ninguna partícula alfa podría rebotar hacia atrás: la repulsión sería demasiado débil. Que algunas rebotaran demuestra que la carga positiva está concentrada en un núcleo muy pequeño.</p>
''', fuentes=[WIKI_MODELOS, WIKI_RUTH, WIKI_BOHR]))

G.append(dict(slug='numeros-cuanticos', icono='🔢', min=7,
 titulo='Números cuánticos: n, l, m y s explicados con ejemplos',
 desc='Qué significan los cuatro números cuánticos, qué valores pueden tomar, cómo se relacionan con los orbitales s, p, d y f y cómo saber si un conjunto de números cuánticos es posible.',
 cuerpo='''
<p>En el <a href="/guias/modelos-atomicos/">modelo cuántico</a>, cada electrón de un átomo se describe con cuatro números. Los tres primeros indican en qué orbital está y el cuarto, su espín. Funcionan como una dirección postal: nivel, subnivel, orbital y «sentido de giro».</p>
<h2>1. Número cuántico principal: n</h2>
<ul><li><strong>Valores:</strong> 1, 2, 3, 4…</li>
<li><strong>Qué indica:</strong> el nivel de energía y el tamaño del orbital. Cuanto mayor es n, más lejos del núcleo está el electrón y más energía tiene.</li></ul>
<p>Coincide con el número de la capa y con el período de la tabla periódica en el que empieza a llenarse.</p>
<h2>2. Número cuántico secundario o azimutal: l</h2>
<ul><li><strong>Valores:</strong> desde 0 hasta n − 1.</li>
<li><strong>Qué indica:</strong> el subnivel y la <strong>forma</strong> del orbital.</li></ul>
<table class="tabla"><thead><tr><th>l</th><th>Letra</th><th>Forma</th></tr></thead><tbody>
<tr><td>0</td><td>s</td><td>Esférica</td></tr><tr><td>1</td><td>p</td><td>Dos lóbulos (forma de pesa)</td></tr>
<tr><td>2</td><td>d</td><td>Cuatro lóbulos, en la mayoría</td></tr><tr><td>3</td><td>f</td><td>Formas más complejas</td></tr>
</tbody></table>
<p>Así, en el nivel n = 1 solo hay l = 0 (orbital 1s); en n = 2 hay l = 0 y 1 (2s y 2p); en n = 3, l = 0, 1 y 2 (3s, 3p y 3d).</p>
<h2>3. Número cuántico magnético: m<sub>l</sub></h2>
<ul><li><strong>Valores:</strong> los números enteros desde −l hasta +l, incluido el 0.</li>
<li><strong>Qué indica:</strong> la <strong>orientación</strong> del orbital en el espacio. El número de valores posibles es el número de orbitales del subnivel.</li></ul>
<table class="tabla"><thead><tr><th>Subnivel</th><th>l</th><th>Valores de m<sub>l</sub></th><th>Orbitales</th><th>Electrones máximos</th></tr></thead><tbody>
<tr><td>s</td><td>0</td><td>0</td><td>1</td><td>2</td></tr>
<tr><td>p</td><td>1</td><td>−1, 0, +1</td><td>3</td><td>6</td></tr>
<tr><td>d</td><td>2</td><td>−2, −1, 0, +1, +2</td><td>5</td><td>10</td></tr>
<tr><td>f</td><td>3</td><td>de −3 a +3</td><td>7</td><td>14</td></tr>
</tbody></table>
<h2>4. Número cuántico de espín: m<sub>s</sub></h2>
<ul><li><strong>Valores:</strong> +½ o −½.</li>
<li><strong>Qué indica:</strong> una propiedad del propio electrón, el espín, que se suele representar con una flecha hacia arriba o hacia abajo.</li></ul>
<h2>El principio de exclusión de Pauli</h2>
<p>En un mismo átomo <strong>no puede haber dos electrones con los cuatro números cuánticos iguales</strong>. Como un orbital queda definido por n, l y m<sub>l</sub>, en cada orbital caben como máximo dos electrones, y con espines opuestos.</p>
<p>De ahí salen dos fórmulas útiles: en el nivel n hay <strong>n²</strong> orbitales y caben como máximo <strong>2n²</strong> electrones. El nivel 3, por ejemplo, tiene 9 orbitales (uno 3s, tres 3p y cinco 3d) y admite hasta 18 electrones.</p>
<h2>Regla de Hund</h2>
<p>Cuando varios orbitales de un subnivel tienen la misma energía, los electrones se colocan primero uno en cada orbital, con el mismo espín, y solo después se emparejan. Por eso el nitrógeno (2p<sup>3</sup>) tiene tres electrones desapareados, uno en cada orbital 2p.</p>
<h2>¿Es posible este conjunto? Ejemplos resueltos</h2>
<table class="tabla"><thead><tr><th>(n, l, m<sub>l</sub>, m<sub>s</sub>)</th><th>¿Posible?</th><th>Por qué</th></tr></thead><tbody>
<tr><td>(2, 1, 0, +½)</td><td>Sí</td><td>Es un electrón de un orbital 2p</td></tr>
<tr><td>(2, 2, 0, +½)</td><td>No</td><td>l debe ser menor que n: con n = 2, l solo puede ser 0 o 1</td></tr>
<tr><td>(3, 1, −2, −½)</td><td>No</td><td>Con l = 1, m<sub>l</sub> solo puede ser −1, 0 o +1</td></tr>
<tr><td>(4, 0, 0, −½)</td><td>Sí</td><td>Es un electrón de un orbital 4s</td></tr>
<tr><td>(3, 2, +2, 0)</td><td>No</td><td>m<sub>s</sub> solo puede valer +½ o −½</td></tr>
</tbody></table>
<h2>Los números cuánticos del último electrón</h2>
<p><strong>Ejemplo con el sodio (Z = 11):</strong> su configuración es 1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>6</sup> 3s<sup>1</sup>. El último electrón está en el orbital 3s, así que n = 3, l = 0, m<sub>l</sub> = 0, y como está solo en el orbital, por convenio m<sub>s</sub> = +½: <strong>(3, 0, 0, +½)</strong>.</p>
<p><strong>Ejemplo con el oxígeno (Z = 8):</strong> 1s<sup>2</sup> 2s<sup>2</sup> 2p<sup>4</sup>. Los tres primeros electrones 2p ocupan un orbital cada uno (regla de Hund) y el cuarto se empareja en el primero, con espín contrario: <strong>(2, 1, −1, −½)</strong>, si se empieza a llenar por m<sub>l</sub> = −1. Algunos libros empiezan por +1; lo importante es explicar el convenio que usas.</p>
<p>Puedes obtener la configuración de cualquier elemento con la <a href="/herramientas/configuracion-electronica/">calculadora de configuración electrónica</a> y repasar el orden de llenado en la guía de <a href="/guias/configuracion-electronica-paso-a-paso/">configuración electrónica paso a paso</a>.</p>
''', fuentes=[WIKI_NQ, WIKI_PAULI, IUPAC_TP]))

# ---------- Tanda 4 del plan de contenido (diciembre de 2026) ----------
WIKI_ESTEQ = ('Wikipedia · estequiometría', 'https://es.wikipedia.org/wiki/Estequiometr%C3%ADa')
WIKI_LIMIT = ('Wikipedia · reactivo limitante', 'https://es.wikipedia.org/wiki/Reactivo_limitante')
WIKI_PH = ('Wikipedia · pH', 'https://es.wikipedia.org/wiki/PH')
WIKI_BRONSTED = ('Wikipedia · teoría ácido-base de Brønsted-Lowry', 'https://es.wikipedia.org/wiki/Teor%C3%ADa_%C3%A1cido-base_de_Br%C3%B8nsted-Lowry')
WIKI_REDOX = ('Wikipedia · reducción-oxidación', 'https://es.wikipedia.org/wiki/Reducci%C3%B3n-oxidaci%C3%B3n')
WIKI_PILA = ('Wikipedia · pila Daniell', 'https://es.wikipedia.org/wiki/Pila_Daniell')

G.append(dict(slug='estequiometria-reactivo-limitante', icono='⚗️', min=9,
 titulo='Estequiometría y reactivo limitante: cálculos paso a paso',
 desc='Cómo hacer cálculos estequiométricos con moles, masas y volúmenes de gases, cómo encontrar el reactivo limitante y en exceso y cómo calcular el rendimiento y la pureza, con ejemplos resueltos.',
 cuerpo='''
<p>La estequiometría permite responder a preguntas como «¿cuánto producto obtengo?» o «¿cuánto reactivo necesito?». Todo se basa en una idea: <strong>los coeficientes de una ecuación ajustada indican la proporción en moles</strong> en la que reaccionan y se forman las sustancias.</p>
<h2>El método en cuatro pasos</h2>
<ol><li><strong>Ajusta la ecuación.</strong> Sin ecuación ajustada, nada de lo demás sirve. Puedes comprobarla con el <a href="/herramientas/ajustar-ecuaciones/">ajustador de ecuaciones</a>.</li>
<li><strong>Pasa los datos a moles</strong>: los gramos con la masa molar (n = m / M), los volúmenes de disolución con la molaridad (n = M · V) y los gases con su volumen molar o con PV = nRT.</li>
<li><strong>Usa la proporción de los coeficientes</strong> para pasar de los moles de una sustancia a los de otra.</li>
<li><strong>Pasa el resultado a la unidad que te piden</strong>: gramos, litros, moléculas…</li></ol>
<h2>Ejemplo 1: cálculo directo</h2>
<p><strong>¿Cuántos gramos de amoníaco se obtienen con 28 g de nitrógeno, si hay hidrógeno de sobra?</strong></p>
<p style="text-align:center">N<sub>2</sub> + 3 H<sub>2</sub> → 2 NH<sub>3</sub></p>
<ol><li>Moles de N<sub>2</sub>: 28 g / 28,02 g/mol ≈ 1,00 mol.</li>
<li>Proporción: 1 mol de N<sub>2</sub> da 2 mol de NH<sub>3</sub>, así que se forman 2,00 mol de NH<sub>3</sub>.</li>
<li>Masa: 2,00 mol · 17,03 g/mol ≈ <strong>34,1 g de NH<sub>3</sub></strong>.</li></ol>
<h2>Reactivo limitante y reactivo en exceso</h2>
<p>Cuando te dan cantidades de dos reactivos, casi nunca están en la proporción exacta. El que se acaba primero es el <strong>reactivo limitante</strong>: decide cuánto producto se forma. Del otro, el <strong>reactivo en exceso</strong>, sobra una parte.</p>
<p>Es como hacer bocadillos con 10 panes y 4 lonchas de queso: aunque tengas muchos panes, solo puedes hacer 4 bocadillos. El queso es el limitante.</p>
<h2>Ejemplo 2: encontrar el limitante</h2>
<p><strong>Se hacen reaccionar 10 g de hidrógeno con 64 g de oxígeno. ¿Qué masa de agua se forma y cuánto sobra del reactivo en exceso?</strong></p>
<p style="text-align:center">2 H<sub>2</sub> + O<sub>2</sub> → 2 H<sub>2</sub>O</p>
<ol><li>Moles: H<sub>2</sub> = 10 / 2,016 ≈ 4,96 mol; O<sub>2</sub> = 64 / 32,00 = 2,00 mol.</li>
<li>¿Cuánto O<sub>2</sub> necesitaría todo el H<sub>2</sub>? La mitad de sus moles: 2,48 mol. Solo hay 2,00, así que <strong>el oxígeno es el limitante</strong>.</li>
<li>Agua formada a partir del limitante: 2,00 mol de O<sub>2</sub> dan 4,00 mol de H<sub>2</sub>O · 18,02 g/mol ≈ <strong>72,1 g de agua</strong>.</li>
<li>H<sub>2</sub> gastado: 4,00 mol. Sobran 4,96 − 4,00 = 0,96 mol · 2,016 ≈ <strong>1,9 g de H<sub>2</sub></strong>.</li></ol>
<p>Un truco rápido: divide los moles de cada reactivo entre su coeficiente. El que da el número más pequeño es el limitante. Aquí: H<sub>2</sub> → 4,96 / 2 = 2,48; O<sub>2</sub> → 2,00 / 1 = 2,00. Limitante: O<sub>2</sub>.</p>
<h2>Rendimiento de una reacción</h2>
<p>En la realidad casi nunca se obtiene todo el producto calculado. El <strong>rendimiento</strong> compara lo que se obtiene con lo que se debería obtener:</p>
<p style="text-align:center"><strong>rendimiento (%) = (cantidad real / cantidad teórica) · 100</strong></p>
<p>En el ejemplo 1, si en el laboratorio se obtienen 25 g de NH<sub>3</sub> en lugar de 34,1 g, el rendimiento es 25 / 34,1 · 100 ≈ <strong>73 %</strong>.</p>
<h2>Reactivos impuros</h2>
<p>Si un reactivo no es puro, solo reacciona la parte pura. <strong>Ejemplo: se calientan 200 g de caliza con un 80 % de carbonato de calcio. ¿Cuánto óxido de calcio se obtiene?</strong></p>
<p style="text-align:center">CaCO<sub>3</sub> → CaO + CO<sub>2</sub></p>
<ol><li>CaCO<sub>3</sub> puro: 200 · 0,80 = 160 g → 160 / 100,09 ≈ 1,60 mol.</li>
<li>La proporción es 1:1, así que se forman 1,60 mol de CaO · 56,08 g/mol ≈ <strong>89,6 g de CaO</strong>.</li>
<li>Y también 1,60 mol de CO<sub>2</sub>, que en condiciones normales (0 °C y 1 atm, 22,4 L/mol) ocupan unos <strong>35,8 L</strong>.</li></ol>
<h2>Errores típicos</h2>
<ul><li>Hacer la proporción con gramos en lugar de con moles: los coeficientes se refieren a moles.</li>
<li>Calcular el producto a partir del reactivo en exceso: siempre se usa el limitante.</li>
<li>Usar 22,4 L/mol fuera de las condiciones normales: en otras condiciones hay que usar PV = nRT.</li></ul>
<p>Si necesitas repasar las conversiones entre gramos y moles, consulta la guía de <a href="/guias/masa-molar-y-mol/">masa molar y mol</a>, y calcula las masas molares con la <a href="/herramientas/masa-molar/">calculadora</a>.</p>
''', fuentes=[WIKI_ESTEQ, WIKI_LIMIT, IUPAC_TP]))

G.append(dict(slug='acidos-y-bases-ph', icono='🍋', min=8,
 titulo='Ácidos y bases: qué es el pH y cómo se calcula',
 desc='Qué son los ácidos y las bases según Arrhenius y Brønsted-Lowry, qué mide el pH, cómo calcular el pH y el pOH de ácidos y bases fuertes y débiles, y el pH de sustancias cotidianas.',
 cuerpo='''
<p>El limón, el vinagre y el zumo gástrico son ácidos; la lejía, el bicarbonato y el jabón son básicos. El pH es la escala que mide cuánto de ácida o de básica es una disolución.</p>
<h2>Qué es un ácido y qué es una base</h2>
<ul><li><strong>Según Arrhenius:</strong> un ácido libera iones H<sup>+</sup> en agua (HCl → H<sup>+</sup> + Cl<sup>−</sup>) y una base libera iones OH<sup>−</sup> (NaOH → Na<sup>+</sup> + OH<sup>−</sup>).</li>
<li><strong>Según Brønsted-Lowry</strong>, más general: un ácido <strong>cede</strong> un protón (H<sup>+</sup>) y una base lo <strong>acepta</strong>. Así se explica que el <a href="/moleculas/amoniaco/">amoníaco</a>, que no tiene OH, sea una base: NH<sub>3</sub> + H<sub>2</sub>O ⇄ NH<sub>4</sub><sup>+</sup> + OH<sup>−</sup>.</li></ul>
<p>En agua, el H<sup>+</sup> no está suelto: se une a una molécula de agua y forma el ion hidronio, H<sub>3</sub>O<sup>+</sup>. En los cálculos, [H<sup>+</sup>] y [H<sub>3</sub>O<sup>+</sup>] significan lo mismo.</p>
<h2>La escala de pH</h2>
<p style="text-align:center;font-size:1.15em"><strong>pH = −log [H<sub>3</sub>O<sup>+</sup>]</strong></p>
<p>Es un logaritmo, así que cada unidad de pH significa <strong>diez veces</strong> más o menos acidez. Una disolución de pH 3 es diez veces más ácida que una de pH 4, y cien veces más que una de pH 5.</p>
<ul><li>pH &lt; 7: ácida.</li><li>pH = 7: neutra (a 25 °C).</li><li>pH &gt; 7: básica.</li></ul>
<h2>pOH y la relación con el agua</h2>
<p>El agua pura se ioniza muy poco: [H<sub>3</sub>O<sup>+</sup>] · [OH<sup>−</sup>] = 1,0 · 10<sup>−14</sup> a 25 °C. Por eso, si se define pOH = −log [OH<sup>−</sup>], se cumple siempre que:</p>
<p style="text-align:center;font-size:1.15em"><strong>pH + pOH = 14</strong> &nbsp;(a 25 °C)</p>
<h2>Ácidos y bases fuertes</h2>
<p>Se disocian por completo, así que la concentración de H<sub>3</sub>O<sup>+</sup> (o de OH<sup>−</sup>) es la misma que la del ácido (o la base).</p>
<ul><li><strong>HCl 0,01 M:</strong> [H<sub>3</sub>O<sup>+</sup>] = 0,01 = 10<sup>−2</sup> → <strong>pH = 2</strong>.</li>
<li><strong>NaOH 0,001 M:</strong> [OH<sup>−</sup>] = 10<sup>−3</sup> → pOH = 3 → <strong>pH = 11</strong>.</li>
<li><strong>Ba(OH)<sub>2</sub> 0,005 M:</strong> cada unidad libera dos OH<sup>−</sup>, así que [OH<sup>−</sup>] = 0,01 → pOH = 2 → <strong>pH = 12</strong>.</li></ul>
<p>Ácidos fuertes habituales: HCl, HBr, HI, HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub> (su primer protón) y HClO<sub>4</sub>. Bases fuertes: los hidróxidos de los grupos 1 y 2 que se disuelven, como NaOH, KOH o Ba(OH)<sub>2</sub>.</p>
<h2>Ácidos débiles</h2>
<p>Solo se disocian en parte. Su fuerza la mide la constante de acidez, K<sub>a</sub>: cuanto menor, más débil. <strong>Ejemplo: pH de un ácido acético 0,1 M (K<sub>a</sub> = 1,8 · 10<sup>−5</sup>).</strong></p>
<ol><li>CH<sub>3</sub>COOH + H<sub>2</sub>O ⇄ CH<sub>3</sub>COO<sup>−</sup> + H<sub>3</sub>O<sup>+</sup>. Si se disocian x mol/L: K<sub>a</sub> = x² / (0,1 − x).</li>
<li>Como el ácido es débil, x es muy pequeño frente a 0,1: x² ≈ 1,8 · 10<sup>−5</sup> · 0,1 = 1,8 · 10<sup>−6</sup> → x ≈ 1,34 · 10<sup>−3</sup> M.</li>
<li>pH = −log (1,34 · 10<sup>−3</sup>) ≈ <strong>2,87</strong>.</li></ol>
<p>Fíjate: un ácido fuerte 0,1 M tendría pH 1. El ácido acético, a la misma concentración, es unas 75 veces menos ácido.</p>
<h2>El pH de sustancias cotidianas (valores aproximados)</h2>
<table class="tabla"><thead><tr><th>Sustancia</th><th>pH aproximado</th></tr></thead><tbody>
<tr><td>Jugo gástrico</td><td>1,5–3,5</td></tr><tr><td>Zumo de limón</td><td>2–2,5</td></tr><tr><td>Vinagre</td><td>2,5–3</td></tr>
<tr><td>Café</td><td>≈ 5</td></tr><tr><td>Lluvia no contaminada</td><td>≈ 5,6</td></tr><tr><td>Agua pura (25 °C)</td><td>7</td></tr>
<tr><td>Sangre</td><td>7,35–7,45</td></tr><tr><td>Agua de mar</td><td>≈ 8,1</td></tr><tr><td>Bicarbonato disuelto</td><td>≈ 8,3</td></tr>
<tr><td>Amoníaco doméstico</td><td>11–12</td></tr><tr><td>Lejía</td><td>12–13</td></tr>
</tbody></table>
<p>La lluvia normal es algo ácida porque el <a href="/moleculas/dioxido-de-carbono/">dióxido de carbono</a> del aire se disuelve en ella y forma ácido carbónico.</p>
<h2>Neutralización e indicadores</h2>
<p>Un ácido y una base reaccionan entre sí formando una sal y agua: HCl + NaOH → NaCl + H<sub>2</sub>O. Para saber cuándo se ha neutralizado se usan <strong>indicadores</strong>, sustancias que cambian de color según el pH. La fenolftaleína es incolora en medio ácido y rosa a partir de pH ≈ 8,2; el papel de tornasol se pone rojo con los ácidos y azul con las bases. En casa, el zumo de col lombarda funciona como indicador: rojo con ácidos, morado en neutro y verde o amarillo con bases.</p>
<h2>Errores típicos</h2>
<ul><li>Olvidar el signo menos del logaritmo: el pH de una disolución ácida es positivo.</li>
<li>Usar pH = −log [OH<sup>−</sup>] en las bases: eso es el pOH. Después hay que restar de 14.</li>
<li>No multiplicar por el número de OH<sup>−</sup> en bases como el Ba(OH)<sub>2</sub> o el Ca(OH)<sub>2</sub>.</li></ul>
<p>Para preparar estas disoluciones necesitas la molaridad: la explicamos en la guía de <a href="/guias/molaridad-y-concentracion/">molaridad y concentración</a>.</p>
''', fuentes=[WIKI_PH, WIKI_BRONSTED, IUPAC_TP]))

G.append(dict(slug='reacciones-redox', icono='🔋', min=9,
 titulo='Reacciones redox: oxidación, reducción y ajuste por el método del ion-electrón',
 desc='Qué son la oxidación y la reducción, cómo se calculan los números de oxidación, qué son el oxidante y el reductor, cómo se ajusta una reacción redox en medio ácido y cómo funciona una pila.',
 cuerpo='''
<p>En una reacción redox, unos átomos <strong>pierden electrones</strong> y otros los <strong>ganan</strong>. Son las reacciones de las pilas y baterías, de la corrosión del hierro, de la combustión y de la respiración de las células.</p>
<h2>Oxidación y reducción</h2>
<ul><li><strong>Oxidación:</strong> pérdida de electrones. El número de oxidación <strong>aumenta</strong>.</li>
<li><strong>Reducción:</strong> ganancia de electrones. El número de oxidación <strong>disminuye</strong>.</li></ul>
<p>Siempre ocurren a la vez: los electrones que pierde una sustancia los gana otra. Una regla para recordarlo: «el que se oxida, pierde; el que se reduce, gana».</p>
<h2>Oxidante y reductor</h2>
<ul><li>El <strong>oxidante</strong> es la sustancia que provoca la oxidación de otra. Para ello gana electrones: <strong>el oxidante se reduce</strong>.</li>
<li>El <strong>reductor</strong> provoca la reducción de otra cediéndole electrones: <strong>el reductor se oxida</strong>.</li></ul>
<p>Ejemplo: al meter una lámina de zinc en una disolución de sulfato de cobre(II), el zinc se cubre de cobre:</p>
<p style="text-align:center">Zn + Cu<sup>2+</sup> → Zn<sup>2+</sup> + Cu</p>
<p>El zinc pasa de 0 a +2: se oxida y es el reductor. El ion cobre pasa de +2 a 0: se reduce y es el oxidante.</p>
<h2>Cómo calcular los números de oxidación</h2>
<ol><li>Los elementos sin combinar valen 0 (Zn, O<sub>2</sub>, Cl<sub>2</sub>).</li>
<li>En un ion monoatómico, el número de oxidación es su carga (Cu<sup>2+</sup> → +2).</li>
<li>El oxígeno suele valer −2 (−1 en los peróxidos) y el hidrógeno +1 (−1 en los hidruros metálicos).</li>
<li>La suma de todos es 0 en una molécula neutra o la carga total en un ion.</li></ol>
<p>En el ion permanganato, MnO<sub>4</sub><sup>−</sup>: x + 4·(−2) = −1, así que el manganeso actúa con <strong>+7</strong>. Lo explicamos con más detalle en la guía de <a href="/guias/formulacion-inorganica-compuestos-binarios/">formulación de compuestos binarios</a>.</p>
<h2>Ajuste por el método del ion-electrón (medio ácido)</h2>
<p>Las reacciones redox no se suelen poder ajustar a ojo. El método del ion-electrón las divide en dos semirreacciones. <strong>Ejemplo: el permanganato oxida al hierro(II) en medio ácido.</strong></p>
<p style="text-align:center">MnO<sub>4</sub><sup>−</sup> + Fe<sup>2+</sup> → Mn<sup>2+</sup> + Fe<sup>3+</sup></p>
<ol><li><strong>Separa las semirreacciones:</strong> reducción MnO<sub>4</sub><sup>−</sup> → Mn<sup>2+</sup>; oxidación Fe<sup>2+</sup> → Fe<sup>3+</sup>.</li>
<li><strong>Ajusta los oxígenos con agua</strong> en el lado que falten: MnO<sub>4</sub><sup>−</sup> → Mn<sup>2+</sup> + 4 H<sub>2</sub>O.</li>
<li><strong>Ajusta los hidrógenos con H<sup>+</sup>:</strong> MnO<sub>4</sub><sup>−</sup> + 8 H<sup>+</sup> → Mn<sup>2+</sup> + 4 H<sub>2</sub>O.</li>
<li><strong>Ajusta las cargas con electrones:</strong> a la izquierda hay −1 + 8 = +7 y a la derecha +2, así que se añaden 5 e<sup>−</sup> a la izquierda: MnO<sub>4</sub><sup>−</sup> + 8 H<sup>+</sup> + 5 e<sup>−</sup> → Mn<sup>2+</sup> + 4 H<sub>2</sub>O. En la otra: Fe<sup>2+</sup> → Fe<sup>3+</sup> + e<sup>−</sup>.</li>
<li><strong>Iguala los electrones</strong> multiplicando la del hierro por 5 y suma: <br><strong>MnO<sub>4</sub><sup>−</sup> + 8 H<sup>+</sup> + 5 Fe<sup>2+</sup> → Mn<sup>2+</sup> + 5 Fe<sup>3+</sup> + 4 H<sub>2</sub>O</strong></li></ol>
<p>Comprobación: cargas a la izquierda, −1 + 8 + 10 = +17; a la derecha, +2 + 15 = +17. Átomos iguales a ambos lados. Puedes comprobar la reacción molecular con el <a href="/herramientas/ajustar-ecuaciones/">ajustador de ecuaciones</a>.</p>
<p>En <strong>medio básico</strong> se ajusta igual y al final se añaden tantos OH<sup>−</sup> a cada lado como H<sup>+</sup> haya, que se combinan para formar agua.</p>
<h2>Las pilas: energía eléctrica a partir de una reacción redox</h2>
<p>Si se separa la oxidación de la reducción y los electrones se obligan a pasar por un cable, se obtiene corriente eléctrica. En la <strong>pila Daniell</strong>:</p>
<ul><li><strong>Ánodo (−):</strong> una lámina de zinc que se oxida, Zn → Zn<sup>2+</sup> + 2 e<sup>−</sup>.</li>
<li><strong>Cátodo (+):</strong> una lámina de cobre donde se reducen los iones, Cu<sup>2+</sup> + 2 e<sup>−</sup> → Cu.</li>
<li>Un <strong>puente salino</strong> une las dos disoluciones y mantiene neutras las cargas.</li></ul>
<p>Su fuerza electromotriz estándar se calcula con los potenciales de reducción: E° = E°(cátodo) − E°(ánodo) = 0,34 − (−0,76) = <strong>1,10 V</strong>.</p>
<p>Una regla para no confundirlos: en el <strong>á</strong>nodo hay <strong>o</strong>xidación (las dos empiezan por vocal) y en el <strong>c</strong>átodo, reducción (las dos por consonante).</p>
<h2>Redox en la vida diaria</h2>
<ul><li>La <strong>corrosión</strong>: el <a href="/elementos/hierro/">hierro</a> se oxida con el oxígeno y el agua y forma herrumbre.</li>
<li>La <strong>combustión</strong>: el <a href="/moleculas/metano/">metano</a> del gas natural se oxida con el oxígeno.</li>
<li>Las <strong>baterías</strong> de los móviles: los iones de <a href="/elementos/litio/">litio</a> van y vienen entre electrodos en un proceso redox reversible.</li>
<li>La <strong>lejía</strong> blanquea porque el hipoclorito es un oxidante fuerte.</li></ul>
''', fuentes=[WIKI_REDOX, WIKI_PILA, IUPAC_TP]))
