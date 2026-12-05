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
