# Fichas escritas a mano de los elementos más buscados. Los datos numéricos (masa, puntos de fusión…)
# los pone el generador desde PubChem; aquí va la explicación propia.
T = {}
def el(s, intro, parrafos, usos, curiosidad): T[s] = dict(intro=intro, parrafos=parrafos, usos=usos, curiosidad=curiosidad)

el('H', 'El elemento más ligero y el más abundante del universo: alrededor del 75 % de la masa de la materia ordinaria es hidrógeno.',
 ['Su átomo es el más sencillo posible: un protón y un electrón. Por eso es el punto de partida para estudiar la estructura atómica y el único átomo cuya ecuación de Schrödinger tiene solución exacta.',
  'Ocupa el grupo 1 porque tiene un solo electrón de valencia, pero no es un metal alcalino: en condiciones normales es un gas formado por moléculas H<sub>2</sub>. Puede ceder su electrón (H<sup>+</sup>) o ganar uno (ion hidruro, H<sup>−</sup>), y por eso aparece con los estados de oxidación +1 y −1.',
  'En las estrellas, la fusión de núcleos de hidrógeno para formar helio es la fuente de energía que hace brillar al Sol.'],
 ['Producción de amoníaco para fertilizantes (proceso Haber-Bosch)', 'Refino de petróleo', 'Pilas de combustible y vehículos de hidrógeno', 'Combustible de cohetes (hidrógeno líquido)'],
 'Henry Cavendish lo identificó en 1766 como «aire inflamable». Lavoisier le dio el nombre: «generador de agua».')
el('He', 'Un gas noble tan ligero que escapa de la atmósfera terrestre: casi todo el helio que usamos se extrae de yacimientos de gas natural.',
 ['Tiene dos protones, dos neutrones y su única capa electrónica completa con dos electrones. Esa capa llena lo hace prácticamente inerte: no forma compuestos estables en condiciones normales.',
  'Es el elemento con el punto de ebullición más bajo, a solo unos 4 K (−269 °C). A presión atmosférica no llega a solidificar ni enfriándolo cerca del cero absoluto.',
  'Fue descubierto en el Sol antes que en la Tierra: en 1868 se observó una línea amarilla desconocida en el espectro solar durante un eclipse. Por eso su nombre viene de <em>helios</em>, «sol» en griego.'],
 ['Refrigeración de los imanes superconductores de las resonancias magnéticas', 'Globos y dirigibles', 'Mezclas respirables para buceo profundo', 'Atmósfera protectora en soldadura'],
 'Al respirarlo, la voz suena aguda porque el sonido viaja más rápido en helio que en aire, no porque cambien las cuerdas vocales.')
el('Li', 'El metal más ligero de todos: flota en agua y es la pieza clave de las baterías de móviles y coches eléctricos.',
 ['Es el primer metal alcalino. Tiene un solo electrón en su última capa, que cede con mucha facilidad para formar el ion Li<sup>+</sup>. Por eso es muy reactivo y en la naturaleza nunca aparece puro.',
  'Su baja masa y su facilidad para ceder electrones lo hacen ideal para almacenar energía: en una batería de iones de litio, los iones Li<sup>+</sup> viajan de un electrodo a otro al cargar y descargar.',
  'Reacciona con el agua desprendiendo hidrógeno, aunque de forma más tranquila que el sodio o el potasio.'],
 ['Baterías recargables de iones de litio', 'Medicamentos estabilizadores del ánimo (sales de litio)', 'Cerámicas y vidrios resistentes al calor', 'Grasas lubricantes'],
 'Su llama tiene un color rojo carmín intenso, que se usa en pirotecnia.')
el('C', 'La base de la química de la vida: hay millones de compuestos de carbono, más que de todos los demás elementos juntos.',
 ['Con cuatro electrones de valencia, el carbono forma cuatro enlaces y puede unirse a sí mismo en cadenas y anillos casi ilimitados. Esa capacidad es la que estudia la química orgánica.',
  'Sus átomos pueden ordenarse de formas muy distintas (alótropos): en el <strong>diamante</strong> cada carbono forma una red tetraédrica rígida, el material natural más duro; en el <strong>grafito</strong> forma láminas que se deslizan, por eso mancha el papel; y en el <strong>grafeno</strong> es una sola de esas láminas, de un átomo de grosor.',
  'El isótopo carbono-14, radiactivo, permite datar restos orgánicos de hasta unos 50.000 años.'],
 ['Combustibles fósiles', 'Acero (aleación de hierro con carbono)', 'Fibra de carbono para bicicletas y aviones', 'Lápices (grafito) y herramientas de corte (diamante)'],
 'Una mina de lápiz no contiene plomo: es una mezcla de grafito y arcilla.')
el('N', 'Forma el 78 % del aire que respiramos, pero en forma de N₂ es tan estable que casi nada lo aprovecha directamente.',
 ['Tiene cinco electrones de valencia. Dos átomos de nitrógeno se unen con un triple enlace, uno de los más fuertes de la química, y eso hace que el N<sub>2</sub> sea muy poco reactivo.',
  'Es imprescindible para la vida: forma parte de los aminoácidos de las proteínas y de las bases del ADN. Los seres vivos lo obtienen gracias a bacterias capaces de romper el triple enlace, o de los fertilizantes.',
  'Sus estados de oxidación van de −3 (en el amoníaco) a +5 (en el ácido nítrico), lo que da lugar a una química muy variada.'],
 ['Fertilizantes (amoníaco, nitratos)', 'Nitrógeno líquido para congelación', 'Atmósfera protectora en envases de alimentos', 'Explosivos'],
 'Las bolsas de patatas fritas se rellenan de nitrógeno para que no se oxiden y no se rompan.')
el('O', 'El elemento más abundante de la corteza terrestre y el gas que hace posible la respiración.',
 ['Con seis electrones de valencia, le faltan dos para completar su capa, así que tiende a ganar electrones: es el segundo elemento más electronegativo, solo por detrás del flúor.',
  'En el aire está como O<sub>2</sub> (21 %). En las capas altas de la atmósfera forma también ozono (O<sub>3</sub>), que absorbe gran parte de la radiación ultravioleta del Sol.',
  'Se combina con casi todos los elementos formando óxidos. La combustión y la oxidación del hierro son reacciones con oxígeno.'],
 ['Medicina (oxigenoterapia)', 'Fabricación de acero', 'Soldadura y corte de metales', 'Tratamiento de aguas'],
 'Lo descubrieron casi a la vez Carl Scheele y Joseph Priestley en la década de 1770; Lavoisier explicó su papel en la combustión.')
el('F', 'El elemento más electronegativo y uno de los más reactivos: reacciona con casi todo, incluso con algunos gases nobles.',
 ['Es el primer halógeno. Le falta un solo electrón para completar su capa, y lo atrae con más fuerza que ningún otro elemento: tiene la electronegatividad más alta de la tabla (3,98 en la escala de Pauling).',
  'Como gas (F<sub>2</sub>) es amarillo pálido, muy tóxico y corrosivo. Sus compuestos, en cambio, pueden ser muy estables, como el teflón.',
  'Aislarlo fue tan peligroso que varios químicos resultaron heridos en el intento; Henri Moissan lo consiguió en 1886 y recibió el Nobel de Química en 1906.'],
 ['Pasta de dientes (fluoruros)', 'Teflón de las sartenes antiadherentes', 'Enriquecimiento de uranio', 'Refrigerantes'],
 'El fluoruro de las pastas dentales se incorpora al esmalte y lo hace más resistente a los ácidos.')
el('Na', 'Un metal blando que se corta con un cuchillo y reacciona violentamente con el agua; unido al cloro forma la sal de mesa.',
 ['Es un metal alcalino con un único electrón de valencia, que pierde con mucha facilidad para formar el ion Na<sup>+</sup>. Por eso se guarda bajo aceite: con el aire y el agua reacciona enseguida.',
  'En el cuerpo humano, los iones sodio son esenciales para la transmisión de los impulsos nerviosos y el equilibrio de líquidos.',
  'Su símbolo viene del latín <em>natrium</em>. Lo aisló Humphry Davy en 1807 mediante electrólisis.'],
 ['Sal común (cloruro de sodio)', 'Bicarbonato de sodio', 'Farolas de vapor de sodio (luz amarilla)', 'Fabricación de jabones y vidrio'],
 'El típico color amarillo-naranja de las antiguas farolas de carretera es la luz que emite el sodio excitado.')
el('Mg', 'Un metal ligero que arde con una luz blanca cegadora y es imprescindible para la fotosíntesis.',
 ['Es un metal alcalinotérreo con dos electrones de valencia, que cede para formar el ion Mg<sup>2+</sup>. Es unas dos terceras partes de denso que el aluminio.',
  'Ocupa el centro de la molécula de clorofila, así que sin magnesio las plantas no podrían hacer la fotosíntesis.',
  'Al arder alcanza temperaturas muy altas y emite luz blanca intensa; el agua no apaga un fuego de magnesio, sino que lo aviva.'],
 ['Aleaciones ligeras para coches, aviones y portátiles', 'Bengalas y fuegos artificiales', 'Antiácidos y laxantes', 'Suplementos nutricionales'],
 'Los primeros flashes de fotografía quemaban polvo de magnesio.')
el('Al', 'El metal más abundante de la corteza terrestre: ligero, resistente a la corrosión y fácil de reciclar.',
 ['Tiene tres electrones de valencia y forma el ion Al<sup>3+</sup>. Aunque es reactivo, se cubre de una capa finísima de óxido que lo protege de seguir oxidándose.',
  'Es muy abundante pero difícil de extraer del mineral (bauxita). Hasta finales del siglo XIX era más caro que el oro; el proceso Hall-Héroult de electrólisis, de 1886, lo abarató.',
  'Reciclarlo ahorra alrededor del 95 % de la energía que cuesta producirlo desde el mineral.'],
 ['Latas, envases y papel de aluminio', 'Aviones y carrocerías', 'Cables eléctricos de alta tensión', 'Ventanas y estructuras'],
 'Napoleón III reservaba los cubiertos de aluminio para sus invitados más importantes, cuando aún era un metal de lujo.')
el('Si', 'El elemento de los chips: un semiconductor que es la base de toda la electrónica actual.',
 ['Es un metaloide con cuatro electrones de valencia, como el carbono. Forma cristales con estructura parecida a la del diamante.',
  'Su propiedad clave es ser <strong>semiconductor</strong>: conduce la electricidad mejor que un aislante pero peor que un metal, y su conductividad se controla añadiendo pequeñas cantidades de otros elementos (dopado).',
  'Unido al oxígeno forma la sílice (SiO<sub>2</sub>), el componente principal de la arena y del cuarzo. Es el segundo elemento más abundante de la corteza, tras el oxígeno.'],
 ['Microchips y procesadores', 'Placas solares fotovoltaicas', 'Vidrio y cemento', 'Siliconas (selladores, utensilios de cocina)'],
 'No confundas silicio con silicona: la silicona es un polímero que contiene silicio, oxígeno y carbono.')
el('P', 'Esencial para la vida —está en el ADN y en los huesos— y protagonista de las cerillas.',
 ['Tiene cinco electrones de valencia. Existe en varias formas: el <strong>fósforo blanco</strong>, muy reactivo y tóxico, que brilla en la oscuridad al oxidarse, y el <strong>fósforo rojo</strong>, mucho más estable.',
  'Los grupos fosfato forman el esqueleto del ADN y del ARN, y el ATP, la molécula con la que las células almacenan energía, contiene tres fosfatos.',
  'Lo descubrió el alquimista Hennig Brand en 1669, buscando la piedra filosofal en la orina: es el primer elemento con descubridor conocido.'],
 ['Fertilizantes (fosfatos)', 'Cerillas (fósforo rojo en el rascador)', 'Detergentes', 'Aditivos alimentarios'],
 'Su nombre significa «portador de luz» en griego, por el brillo del fósforo blanco.')
el('S', 'Un sólido amarillo conocido desde la Antigüedad, ligado a los volcanes y al olor a huevo podrido.',
 ['Tiene seis electrones de valencia, como el oxígeno, y sus estados de oxidación van de −2 a +6. Forma anillos de ocho átomos (S<sub>8</sub>) en su forma más común.',
  'El olor a huevo podrido no es del azufre puro, que casi no huele, sino del sulfuro de hidrógeno (H<sub>2</sub>S).',
  'El ácido sulfúrico es el producto químico que más se fabrica en el mundo, hasta el punto de que su producción se ha usado como indicador del desarrollo industrial.'],
 ['Ácido sulfúrico', 'Vulcanización del caucho de los neumáticos', 'Fungicidas agrícolas', 'Pólvora'],
 'En la Biblia y en textos antiguos se le llama «piedra de azufre».')
el('Cl', 'Un gas verde amarillento tóxico que, sin embargo, es clave para potabilizar el agua y forma parte de la sal.',
 ['Es un halógeno: le falta un electrón para completar su capa y lo gana con facilidad, formando el ion cloruro (Cl<sup>−</sup>).',
  'Como gas (Cl<sub>2</sub>) es muy tóxico. En forma de cloruro está presente en la sal común y en el agua de mar.',
  'La cloración del agua potable, extendida desde principios del siglo XX, es uno de los avances que más vidas ha salvado al frenar enfermedades como el cólera.'],
 ['Potabilización del agua y piscinas', 'Lejía (hipoclorito de sodio)', 'Plástico PVC', 'Fabricación de medicamentos'],
 'Nunca mezcles lejía con amoníaco o con ácidos: se liberan gases tóxicos.')
el('K', 'Un metal alcalino tan reactivo que arde en contacto con el agua con llama violeta, y un nutriente esencial.',
 ['Tiene un solo electrón en su capa externa, más alejado del núcleo que el del sodio, así que lo pierde aún con más facilidad: es más reactivo que el sodio.',
  'En el cuerpo, los iones K<sup>+</sup> trabajan junto a los Na<sup>+</sup> para que funcionen los nervios y el corazón. Alimentos como el plátano, las legumbres o las patatas son ricos en potasio.',
  'Su símbolo viene de <em>kalium</em>, del árabe <em>al-qalī</em> (ceniza de plantas), de donde se obtenía la potasa.'],
 ['Fertilizantes (potasa)', 'Sustituto de la sal (cloruro de potasio)', 'Jabones blandos', 'Fuegos artificiales'],
 'Los plátanos son ligeramente radiactivos porque contienen el isótopo natural potasio-40, aunque en una cantidad inofensiva.')
el('Ca', 'El metal de los huesos, los dientes, las conchas y el mármol.',
 ['Es un metal alcalinotérreo con dos electrones de valencia, que cede para formar el ion Ca<sup>2+</sup>.',
  'El fosfato de calcio forma la parte mineral de huesos y dientes, y el carbonato de calcio forma las conchas, la caliza y el mármol. Es el metal más abundante en el cuerpo humano.',
  'Además de estructural, el calcio controla la contracción muscular, la coagulación de la sangre y la transmisión de señales entre células.'],
 ['Cemento y cal para construcción', 'Tiza y yeso', 'Suplementos y alimentos enriquecidos', 'Fabricación de acero'],
 'Las estalactitas se forman gota a gota cuando el agua deposita carbonato de calcio disuelto.')
el('Fe', 'El metal más usado por la humanidad y el que da nombre a toda una época de la historia.',
 ['Es un metal de transición con estados de oxidación +2 y +3 habituales. Forma la mayor parte del núcleo de la Tierra, y su movimiento genera el campo magnético terrestre.',
  'Puro es relativamente blando; mezclado con un poco de carbono se convierte en <strong>acero</strong>, mucho más duro y resistente. Su gran problema es la corrosión: con oxígeno y agua forma óxido de hierro, el herrumbre.',
  'En la sangre, el hierro de la hemoglobina es el que transporta el oxígeno: por eso la sangre es roja y la falta de hierro produce anemia.'],
 ['Acero para construcción, coches y herramientas', 'Imanes y motores', 'Hemoglobina y suplementos de hierro', 'Catalizador en la síntesis de amoníaco'],
 'Su símbolo viene del latín <em>ferrum</em>. El hierro de los meteoritos fue el primero que trabajó la humanidad.')
el('Cu', 'El metal rojizo de los cables: uno de los mejores conductores de la electricidad y del calor.',
 ['Es un metal de transición muy dúctil (se estira en hilos finos) y maleable. Solo la plata conduce mejor la electricidad, pero el cobre es mucho más barato.',
  'Con el tiempo se cubre de una capa verde (pátina) de carbonatos y sulfatos de cobre que lo protege, como en la Estatua de la Libertad.',
  'Mezclado con estaño forma el <strong>bronce</strong>, que dio nombre a la Edad del Bronce; con zinc forma el <strong>latón</strong>.'],
 ['Cables eléctricos y bobinados de motores', 'Tuberías de agua', 'Monedas (aleaciones)', 'Electrónica y placas de circuito'],
 'Su símbolo viene de <em>cuprum</em>, porque los romanos lo obtenían en Chipre (<em>Cyprus</em>).')
el('Zn', 'El metal que protege al hierro de la corrosión y un nutriente esencial para el sistema inmunitario.',
 ['Es un metal de transición que casi siempre actúa con estado de oxidación +2.',
  'Su uso más importante es el <strong>galvanizado</strong>: recubrir el acero con zinc. El zinc se oxida antes que el hierro y lo protege aunque la capa se raye.',
  'En el cuerpo, más de 300 enzimas necesitan zinc para funcionar.'],
 ['Galvanizado del acero', 'Pilas alcalinas', 'Latón (con cobre)', 'Cremas solares (óxido de zinc)'],
 'El protector solar blanco que se usa en la nariz suele ser óxido de zinc.')
el('Ag', 'El mejor conductor eléctrico y térmico de todos los elementos, y un metal precioso desde la Antigüedad.',
 ['Es un metal de transición blando, brillante y muy reflectante. Con el aire se oscurece por la formación de sulfuro de plata, no por oxidación.',
  'Sus compuestos sensibles a la luz, como el bromuro de plata, fueron la base de la fotografía química durante más de un siglo.',
  'Los iones de plata tienen efecto antibacteriano, y por eso se usa en algunos apósitos y recubrimientos médicos.'],
 ['Joyería y monedas', 'Contactos eléctricos y electrónica', 'Espejos', 'Apósitos antibacterianos'],
 'Su símbolo viene del latín <em>argentum</em>, que también dio nombre a Argentina.')
el('Au', 'El metal precioso por excelencia: no se oxida, no se empaña y se puede estirar en láminas finísimas.',
 ['Es un metal de transición muy poco reactivo: no reacciona con el aire ni con la mayoría de los ácidos. Solo se disuelve en mezclas especiales como el agua regia (ácido nítrico y clorhídrico).',
  'Es el metal más maleable: con un gramo de oro se puede hacer una lámina de casi un metro cuadrado. Su color amarillo se debe a efectos relativistas en sus electrones.',
  'Además de en joyería y como reserva de valor, se usa en electrónica porque sus contactos nunca se corroen.'],
 ['Joyería y reservas de los bancos centrales', 'Contactos de conectores y chips', 'Odontología', 'Recubrimiento de visores de astronautas'],
 'Su símbolo viene del latín <em>aurum</em>, «amanecer brillante».')
el('Hg', 'El único metal líquido a temperatura ambiente, y un elemento muy tóxico.',
 ['Es un metal de transición que se funde a −38,8 °C, así que a temperatura ambiente es un líquido plateado y denso.',
  'Sus vapores y muchos de sus compuestos son tóxicos y se acumulan en los seres vivos, especialmente en peces grandes como el atún o el pez espada. Por eso la Unión Europea ha prohibido la mayoría de sus usos, como los termómetros.',
  'España tuvo en Almadén (Ciudad Real) la mina de mercurio más importante del mundo durante siglos; hoy es Patrimonio de la Humanidad.'],
 ['Antiguamente: termómetros, barómetros y amalgamas dentales', 'Algunas lámparas fluorescentes', 'Investigación', 'Industria química (cada vez menos)'],
 'Su símbolo Hg viene de <em>hydrargyrum</em>, «plata líquida» en griego.')
el('Pb', 'Un metal denso y blando, muy usado en la historia pero hoy muy restringido por su toxicidad.',
 ['Es un metal del bloque p, gris azulado, blando y muy denso. Funde a unos 327 °C, por eso se trabajaba con facilidad desde la Antigüedad.',
  'Es tóxico y se acumula en el organismo, afectando sobre todo al sistema nervioso. Se retiró de la gasolina, las pinturas y las tuberías por este motivo.',
  'Su gran densidad lo hace útil como blindaje frente a la radiación: los delantales de las salas de rayos X llevan plomo.'],
 ['Baterías de coche (plomo-ácido)', 'Blindaje contra rayos X', 'Lastres y pesos', 'Soldaduras antiguas'],
 'Su símbolo viene del latín <em>plumbum</em>, de donde viene también «fontanero» en inglés (<em>plumber</em>).')
el('U', 'El elemento natural más pesado en cantidades apreciables y el combustible de las centrales nucleares.',
 ['Es un actínido radiactivo. Sus isótopos naturales son el uranio-238, el más abundante, y el uranio-235, alrededor del 0,7 % del total.',
  'El uranio-235 puede fisionarse: al absorber un neutrón, su núcleo se parte liberando mucha energía y más neutrones, que provocan una reacción en cadena. En una central nuclear esa reacción se controla para producir calor y electricidad.',
  'Lo identificó Martin Heinrich Klaproth en 1789 y lo nombró en honor al planeta Urano, descubierto pocos años antes.'],
 ['Combustible nuclear', 'Datación de rocas', 'Antiguamente, esmaltes y vidrios de color', 'Investigación'],
 'Henri Becquerel descubrió la radiactividad en 1896 al ver que unas sales de uranio velaban placas fotográficas guardadas en un cajón.')
