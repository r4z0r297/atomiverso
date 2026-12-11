# Páginas legales (LSSI-CE, RGPD/LOPDGDD, guía de cookies de la AEPD).
# Comunes a toda la red: el texto se adapta solo a lo que esté activado en config.py
# (AdSense).

GOOGLE_ADS = 'https://policies.google.com/technologies/ads?hl=es'
GOOGLE_PRIV = 'https://policies.google.com/privacy?hl=es'

def paginas_legales(S, E, fuentes_todas=''):
    N, mail = E(S['name']), E(S['email'])
    ads = bool(S.get('adsense'))
    # Con anuncios (actividad económica) la LSSI exige todos los datos: si faltan, se marcan [PENDIENTE] y calidad.py bloquea la publicación.
    # Sin anuncios, se muestran solo los datos rellenados.
    def dato(k, etq): return E(S.get(k) or '') or (f'[PENDIENTE: {etq}]' if ads else '')
    tit, nif, dom = dato('titular', 'titular'), dato('nif', 'NIF'), dato('domicilio', 'domicilio')
    act = f"<p class=\"sub\">Última actualización: {S['updated']}.</p>"
    gestionar = ('<p><button class="btn" type="button" onclick="window.googlefc&&googlefc.callbackQueue.push(googlefc.showRevocationMessage)">Cambiar mis preferencias de cookies</button></p>' if ads else '')

    # ---------- Aviso legal ----------
    sec = []
    sec.append(f'''<h2>Datos del titular</h2><p>En cumplimiento del artículo 10 de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa de los datos del titular de esta web:</p>
<ul>{f'<li><strong>Titular:</strong> {tit}</li>' if tit else ''}{f'<li><strong>NIF:</strong> {nif}</li>' if nif else ''}{f'<li><strong>Domicilio a efectos de notificaciones:</strong> {dom}</li>' if dom else ''}<li><strong>Correo electrónico:</strong> <a href="mailto:{mail}">{mail}</a></li><li><strong>Sitio web:</strong> {E(S['domain'])}</li></ul>''')
    sec.append(f'<h2>Objeto y condiciones de uso</h2><p>{E(S.get("objeto", "Esta web ofrece información divulgativa."))} El usuario se compromete a hacer un uso adecuado de los contenidos y a no emplearlos para actividades ilícitas.</p>')
    sec.append('<h2>Exactitud de la información</h2><p>Los datos proceden de fuentes públicas que se citan en cada página y se revisan periódicamente. Aun así, la información tiene carácter divulgativo y orientativo: para usos profesionales, académicos oficiales o de seguridad, consulta siempre la fuente original. El titular no se hace responsable de los daños derivados de un uso indebido de la información.</p>')
    sec.append('<h2>Enlaces externos</h2><p>Esta web contiene enlaces a sitios de terceros. El titular no controla ni es responsable de sus contenidos ni de sus políticas de privacidad.</p>')
    sec.append('<h2>Propiedad intelectual</h2><p>Los textos, el diseño y el código de esta web son originales y pertenecen al titular, salvo la biblioteca Three.js (licencia MIT), las tipografías Inter y Space Grotesk (licencia SIL OFL) y las imágenes de Wikimedia Commons, cada una con su autor y licencia indicados junto a ella. Los datos de PubChem son de dominio público (NIH, EE. UU.).</p>')
    if ads: sec.append(f'<h2>Publicidad</h2><p>Esta web se financia en parte con anuncios de Google AdSense. Los anuncios se identifican con la etiqueta «Publicidad» y su contenido es responsabilidad del anunciante. Consulta cómo usa Google los datos en su <a href="{GOOGLE_ADS}" target="_blank" rel="noopener">política de publicidad</a>.</p>')
    sec.append('<h2>Legislación aplicable</h2><p>Estas condiciones se rigen por la legislación española.</p>')
    aviso = act + '\n'.join(f'<h2>{i}. ' + x[4:] if x.startswith('<h2>') else x for i, x in enumerate(sec, 1))

    # ---------- Privacidad ----------
    datos = ['<li><strong>Correos que nos envíes:</strong> tu dirección y el contenido del mensaje, para responderte. Base legal: tu consentimiento al escribirnos (art. 6.1.a RGPD). Se conservan el tiempo necesario para atender la consulta.</li>',
             '<li><strong>Registros técnicos del alojamiento:</strong> la web se aloja en GitHub Pages (GitHub, Inc.), que puede registrar la dirección IP de los visitantes por motivos de seguridad y funcionamiento del servicio. Base legal: interés legítimo en mantener la web segura y disponible (art. 6.1.f RGPD). GitHub está adherida al Marco de Privacidad de Datos UE-EE. UU.</li>']
    if ads: datos.append(f'<li><strong>Publicidad de Google AdSense:</strong> Google, como responsable independiente, puede usar cookies e identificadores del dispositivo para mostrar anuncios, medir su rendimiento y, si lo aceptas, personalizarlos. Base legal: tu consentimiento, que se pide mediante la plataforma de consentimiento certificada de Google antes de instalar cookies publicitarias (art. 6.1.a RGPD). Puedes retirarlo en cualquier momento desde la <a href="/cookies/">política de cookies</a>. El uso de Google implica una <strong>transferencia internacional de datos a EE. UU.</strong>, amparada en el Marco de Privacidad de Datos UE-EE. UU., al que Google está adherida (decisión de adecuación de la Comisión Europea de 10 de julio de 2023). Más información en la <a href="{GOOGLE_PRIV}" target="_blank" rel="noopener">política de privacidad de Google</a>.</li>')
    resumen = ('no tiene formularios, registro de usuarios, comentarios ni herramientas de analítica' + ('' if ads else ', y no instala cookies'))
    priv = f'''{act}
<h2>1. Responsable del tratamiento</h2><p>{' · '.join(x for x in [tit or f'El titular de {N}', f'NIF {nif}' if nif else '', dom] if x)} · <a href="mailto:{mail}">{mail}</a>.</p>
<h2>2. Qué datos tratamos</h2><p>{N} <strong>{resumen}</strong>. Solo tratamos datos en estos casos:</p><ul>{''.join(datos)}</ul>
<h2>3. Destinatarios</h2><p>No cedemos datos a terceros salvo obligación legal. El proveedor de alojamiento{', Google (publicidad)' if ads else ''} actúan según lo indicado en el apartado anterior.</p>
<h2>4. Enlaces externos</h2><p>Al pulsar un enlace a otra web sales de este sitio y se aplican la política de privacidad y de cookies de esa web.</p>
<h2>5. Tus derechos</h2><p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad escribiendo a <a href="mailto:{mail}">{mail}</a>. Si consideras que no se han atendido correctamente, puedes presentar una reclamación ante la <a href="https://www.aepd.es/" target="_blank" rel="noopener">Agencia Española de Protección de Datos</a>.</p>'''

    # ---------- Cookies ----------
    if ads:
        cookies = f'''{act}
<h2>¿Usa cookies esta web?</h2><p>{N} no instala cookies propias. Para financiarse muestra anuncios de <strong>Google AdSense</strong>, que puede usar cookies de terceros. <strong>Antes de instalar cualquier cookie publicitaria te pedimos el consentimiento</strong> con la plataforma de gestión del consentimiento de Google, certificada según el marco TCF de IAB Europe, que ofrece aceptar, rechazar y configurar al mismo nivel. Si rechazas, Google puede mostrar anuncios no personalizados con cookies limitadas a fines técnicos y de prevención del fraude.</p>
<div class="tabla-scroll"><table class="tabla"><thead><tr><th>Cookie</th><th>Titular</th><th>Finalidad</th><th>Duración</th></tr></thead><tbody>
<tr><td>FCCDCF, FCNEC</td><td>Google (plataforma de consentimiento)</td><td>Guardar tus preferencias de cookies</td><td>Hasta 13 meses</td></tr>
<tr><td>__gads, __gpi, __eoi</td><td>Google AdSense</td><td>Mostrar anuncios, limitar su frecuencia y medir su rendimiento</td><td>Hasta 13 meses</td></tr>
<tr><td>IDE, DSID</td><td>Google (doubleclick.net)</td><td>Publicidad personalizada, solo si la aceptas</td><td>Hasta 13 meses</td></tr></tbody></table></div>
<p>La lista exacta puede cambiar: Google la mantiene actualizada en su <a href="{GOOGLE_ADS}" target="_blank" rel="noopener">información sobre publicidad</a>.</p>
<h2>Cambiar o retirar tu consentimiento</h2><p>Puedes cambiar tu elección en cualquier momento:</p>{gestionar}
<h2>Webs enlazadas</h2><p>Si pulsas un enlace a otra web, esa web puede instalar sus propias cookies en su dominio. Puedes consultarlas en su política de cookies.</p>
<h2>Cómo borrar cookies</h2><p>También puedes borrar o bloquear las cookies desde la configuración de tu navegador (Chrome, Firefox, Safari o Edge, en el apartado de privacidad).</p>'''
    else:
        cookies = f'''{act}
<h2>¿Usa cookies esta web?</h2><p><strong>No.</strong> {N} no instala cookies propias ni de terceros, no usa herramientas de analítica y no guarda datos en tu navegador. Todos los recursos (estilos, código, datos y el motor 3D) se sirven desde nuestro propio dominio, sin conectar con servidores de terceros. Por eso no te mostramos un banner de consentimiento: según la guía de cookies de la AEPD, solo es obligatorio cuando se usan cookies no exentas.</p>
<div class="tabla-scroll"><table class="tabla"><thead><tr><th>Cookie</th><th>Titular</th><th>Finalidad</th><th>Duración</th></tr></thead><tbody>
<tr><td colspan="4">Ninguna. Esta web no instala cookies.</td></tr></tbody></table></div>
<h2>Webs enlazadas</h2><p>Si pulsas un enlace a otra web, esa web puede instalar sus propias cookies en su dominio. Puedes consultarlas en su política de cookies.</p>
<h2>Cómo borrar cookies</h2><p>Puedes borrar o bloquear las cookies desde la configuración de tu navegador (Chrome, Firefox, Safari o Edge, en el apartado de privacidad).</p>'''

    d_cookies = (f'Política de cookies de {S["name"]}: qué cookies usa Google AdSense, cómo se pide tu consentimiento y cómo cambiarlo.' if ads
                 else f'Política de cookies de {S["name"]}: esta web no instala cookies propias ni de analítica. Qué ocurre con las webs enlazadas.')
    return {
     '/aviso-legal/': ('Aviso legal', f'Aviso legal de {S["name"]}: datos del titular (LSSI), condiciones de uso, propiedad intelectual{", publicidad" if ads else ""}.', aviso),
     '/privacidad/': ('Política de privacidad', f'Política de privacidad de {S["name"]} conforme al RGPD y la LOPDGDD: qué datos se tratan, finalidad, base legal y tus derechos.', priv),
     '/cookies/': ('Política de cookies', d_cookies, cookies),
    }
