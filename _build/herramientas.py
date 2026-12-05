# Herramientas: cada una con su explicación propia (las páginas de herramienta sin texto son «contenido de poco valor»).
from guias import PUBCHEM_TP, BIPM_MOL, WIKI_AJ, WIKI_CONF, IUPAC_TP

TOOLS = [
 dict(id='mm', icono='🧮', nombre='Calculadora de masa molar', url='/herramientas/masa-molar/', guia='masa-molar-y-mol',
  h1='Calculadora de masa molar con desglose por elemento',
  lead='Escribe una fórmula química y obtén su masa molar en g/mol, con la aportación de cada elemento y su porcentaje en masa. Admite paréntesis, corchetes e hidratos.',
  desc='Calcula la masa molar de cualquier fórmula química (H2SO4, Ca(OH)2, CuSO4·5H2O) con el desglose por elemento y la composición centesimal.',
  label='Fórmula química', boton='Calcular', ejemplos=['H2SO4', 'Ca(OH)2', 'CuSO4·5H2O', 'C6H12O6', 'Al2(SO4)3'],
  cuerpo='''<h2>Cómo escribir la fórmula</h2>
<ul><li>Respeta mayúsculas y minúsculas: <strong>Co</strong> es cobalto, pero <strong>CO</strong> es monóxido de carbono.</li>
<li>Los números van detrás del símbolo, sin subíndices: H2O, Fe2O3.</li>
<li>Usa paréntesis para los grupos: Ca(OH)2, Al2(SO4)3.</li>
<li>Para los hidratos, separa con un punto o un asterisco: CuSO4·5H2O o CuSO4*5H2O.</li></ul>
<h2>Qué calcula</h2><p>Multiplica el número de átomos de cada elemento por su masa atómica (datos de PubChem) y suma los resultados. Además muestra la <strong>composición centesimal</strong>, es decir, qué porcentaje de la masa total aporta cada elemento, que es justo lo que piden muchos ejercicios de fórmula empírica.</p>
<h2>Ejemplo resuelto</h2><p>En el sulfato de aluminio, Al<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub>, el 3 multiplica todo el paréntesis: hay 2 Al, 3 S y 12 O. Su masa molar es 2 × 26,98 + 3 × 32,07 + 12 × 16,00 ≈ 342,2 g/mol.</p>
<h2>Para qué sirve la composición centesimal</h2><p>El porcentaje en masa de cada elemento permite comparar compuestos (por ejemplo, qué fertilizante aporta más nitrógeno) y es el punto de partida del problema inverso: obtener la <strong>fórmula empírica</strong> de un compuesto a partir de su análisis químico.</p>
<p>Si quieres repasar qué es un mol y cómo pasar de gramos a moles, tienes la guía completa enlazada a la derecha.</p>''',
  fuentes=[PUBCHEM_TP, BIPM_MOL]),
 dict(id='aj', icono='⚖️', nombre='Ajustador de ecuaciones químicas', url='/herramientas/ajustar-ecuaciones/', guia='como-ajustar-ecuaciones-quimicas',
  h1='Ajustador de ecuaciones químicas con comprobación',
  lead='Escribe una reacción y obtén los coeficientes que la ajustan, con la tabla de comprobación de átomos a cada lado. Usa el método algebraico con fracciones exactas, así que el resultado siempre es el mínimo entero.',
  desc='Ajusta ecuaciones químicas automáticamente (método algebraico) y comprueba átomo a átomo que la reacción queda ajustada. Ejemplos de combustión y síntesis.',
  label='Ecuación química', boton='Ajustar', ejemplos=['CH4 + O2 -> CO2 + H2O', 'Fe + O2 -> Fe2O3', 'C3H8 + O2 -> CO2 + H2O', 'Al + HCl -> AlCl3 + H2', 'KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2'],
  cuerpo='''<h2>Cómo escribir la reacción</h2>
<ul><li>Separa reactivos y productos con <strong>-&gt;</strong> o <strong>=</strong>.</li>
<li>Separa las sustancias con <strong>+</strong>.</li>
<li>Escribe las fórmulas sin coeficientes: la herramienta los calcula.</li></ul>
<h2>Cómo funciona</h2><p>Asigna una incógnita a cada sustancia y plantea una ecuación por cada elemento: los átomos de ese elemento en los reactivos deben ser iguales a los de los productos. Resuelve el sistema con fracciones exactas (sin decimales) y lo convierte en los menores números enteros posibles.</p>
<p>Si el sistema no tiene solución, normalmente hay una fórmula mal escrita o falta un producto. Si tiene varias soluciones independientes, suele tratarse de dos reacciones distintas escritas como una sola, y la herramienta te lo indica.</p>
<h2>Ejemplo resuelto</h2><p>La combustión del propano, C<sub>3</sub>H<sub>8</sub> + O<sub>2</sub> → CO<sub>2</sub> + H<sub>2</sub>O, queda: <strong>C<sub>3</sub>H<sub>8</sub> + 5 O<sub>2</sub> → 3 CO<sub>2</sub> + 4 H<sub>2</sub>O</strong>. Comprobación: 3 C, 8 H y 10 O a cada lado.</p>
<p>No admite todavía reacciones iónicas con cargas: para esas, ajusta primero la semirreacción por el método del ion-electrón.</p>''',
  fuentes=[WIKI_AJ, PUBCHEM_TP]),
 dict(id='ce', icono='🌀', nombre='Configuración electrónica', url='/herramientas/configuracion-electronica/', guia='configuracion-electronica-paso-a-paso',
  h1='Calculadora de configuración electrónica',
  lead='Escribe un número atómico, un símbolo o un nombre y obtén su configuración electrónica según el diagrama de Moeller, la configuración real abreviada y los electrones por capa. Te avisa si el elemento es una excepción.',
  desc='Configuración electrónica de los 118 elementos: diagrama de Moeller, notación abreviada real, electrones por capa y excepciones como el cromo y el cobre.',
  label='Elemento (número, símbolo o nombre)', boton='Calcular', ejemplos=['26', 'Cu', 'oxígeno', 'Cr', 'Au'],
  cuerpo='''<h2>Qué muestra</h2>
<ul><li><strong>Configuración según el diagrama de Moeller:</strong> los electrones colocados en el orden teórico de llenado (1s, 2s, 2p, 3s, 3p, 4s, 3d…). Es la que se pide en la mayoría de ejercicios.</li>
<li><strong>Configuración real abreviada:</strong> la determinada experimentalmente, tal como la recoge PubChem, con el gas noble anterior entre corchetes.</li>
<li><strong>Electrones por capa:</strong> el reparto que se dibuja en el modelo de Bohr, y que puedes ver girando en 3D.</li></ul>
<h2>Las excepciones</h2><p>Cuando la configuración real no coincide con la del diagrama, la herramienta lo marca. Ocurre en elementos como el cromo, el cobre, la plata o el oro, porque los subniveles d semillenos o llenos son especialmente estables. En los exámenes suelen preguntar por el cromo y el cobre.</p>
<h2>Ejemplo</h2><p>Para el cobre (Z = 29), el diagrama da [Ar] 4s<sup>2</sup> 3d<sup>9</sup>, pero la configuración real es <strong>[Ar] 3d<sup>10</sup> 4s<sup>1</sup></strong>: uno de los electrones del 4s pasa al 3d para completarlo.</p>
<h2>De la configuración a los iones</h2><p>Al formar un catión, los átomos de transición pierden primero los electrones del nivel más externo (el 4s), no los últimos que se colocaron. Por eso el Fe<sup>2+</sup> es [Ar] 3d<sup>6</sup> y no [Ar] 4s<sup>2</sup> 3d<sup>4</sup>, un detalle que suele caer en los exámenes de bachillerato.</p>''',
  fuentes=[WIKI_CONF, PUBCHEM_TP, IUPAC_TP]),
]
