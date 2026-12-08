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
