# Páginas institucionales y legales (LSSI-CE, RGPD/LOPDGDD, guía de cookies de la AEPD).
# Son comunes a toda la red: solo dependen de config.py.

def paginas_legales(S, E, fuentes_todas=''):
    N, mail = E(S['name']), E(S['email'])
    tit, nif, dom = E(S['titular'] or '[PENDIENTE: titular]'), E(S['nif'] or '[PENDIENTE: NIF]'), E(S['domicilio'] or '[PENDIENTE: domicilio]')
    act = f"<p class=\"sub\">Última actualización: {S['updated']}.</p>"
    afiliados = (f'''<h2>6. Programa de afiliados</h2><p>{N} participa en el Programa de Afiliados de Amazon EU, un programa de publicidad para afiliados diseñado para ofrecer a sitios web un modo de obtener comisiones por publicidad, publicitando e incluyendo enlaces a Amazon.es. En calidad de Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables. Los enlaces de afiliado están marcados y no suponen ningún coste adicional para el usuario.</p>
''' if S.get('amazon_tag') else '')
    n_ley = 7 if afiliados else 6
    return {
     '/aviso-legal/': ('Aviso legal', f'Aviso legal de {S["name"]}: datos del titular (LSSI), condiciones de uso, propiedad intelectual y programa de afiliados de Amazon.', f'''{act}
<h2>1. Datos del titular</h2><p>En cumplimiento del artículo 10 de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa de los datos del titular de esta web:</p>
<ul><li><strong>Titular:</strong> {tit}</li><li><strong>NIF:</strong> {nif}</li><li><strong>Domicilio:</strong> {dom}</li><li><strong>Correo electrónico:</strong> <a href="mailto:{mail}">{mail}</a></li><li><strong>Sitio web:</strong> {E(S['domain'])}</li></ul>
<h2>2. Objeto y condiciones de uso</h2><p>{E(S.get('objeto', 'Esta web ofrece información divulgativa.'))} El acceso es gratuito y no requiere registro. El usuario se compromete a hacer un uso adecuado de los contenidos y a no emplearlos para actividades ilícitas.</p>
<h2>3. Exactitud de la información</h2><p>Los datos proceden de fuentes públicas que se citan en cada página y se revisan periódicamente. Aun así, la información tiene carácter divulgativo y orientativo: para usos profesionales, académicos oficiales o de seguridad, consulta siempre la fuente original. El titular no se hace responsable de los daños derivados de un uso indebido de la información.</p>
<h2>4. Enlaces externos</h2><p>Esta web contiene enlaces a sitios de terceros. El titular no controla ni es responsable de sus contenidos ni de sus políticas de privacidad.</p>
<h2>5. Propiedad intelectual</h2><p>Los textos, el diseño y el código de esta web son originales y pertenecen al titular, salvo la biblioteca Three.js (licencia MIT). Las marcas y nombres de terceros pertenecen a sus propietarios y se citan solo con fines informativos. Los datos de PubChem son de dominio público (NIH, EE. UU.).</p>
{afiliados}<h2>{n_ley}. Legislación aplicable</h2><p>Estas condiciones se rigen por la legislación española.</p>'''),
     '/privacidad/': ('Política de privacidad', f'Política de privacidad de {S["name"]} conforme al RGPD y la LOPDGDD: qué datos se tratan, finalidad, base legal y tus derechos.', f'''{act}
<h2>1. Responsable del tratamiento</h2><p>{tit} · NIF {nif} · {dom} · <a href="mailto:{mail}">{mail}</a>.</p>
<h2>2. Qué datos tratamos</h2><p>{N} <strong>no tiene formularios, registro de usuarios, comentarios ni herramientas de analítica</strong>, y no instala cookies. Solo tratamos datos en estos casos:</p>
<ul><li><strong>Correos que nos envíes:</strong> tu dirección y el contenido del mensaje, para responderte. Base legal: tu consentimiento al escribirnos (art. 6.1.a RGPD). Se conservan el tiempo necesario para atender la consulta.</li>
<li><strong>Registros técnicos del alojamiento:</strong> la web se aloja en GitHub Pages (GitHub, Inc.), que puede registrar la dirección IP de los visitantes por motivos de seguridad y funcionamiento del servicio. Base legal: interés legítimo en mantener la web segura y disponible (art. 6.1.f RGPD). GitHub está adherida al Marco de Privacidad de Datos UE-EE. UU.</li></ul>
<h2>3. Destinatarios</h2><p>No cedemos datos a terceros salvo obligación legal. El proveedor de alojamiento actúa como prestador de servicios.</p>
<h2>4. Enlaces externos</h2><p>Al pulsar un enlace a otra web sales de este sitio y se aplican la política de privacidad y de cookies de esa web.</p>
<h2>5. Publicidad</h2><p>Actualmente esta web no muestra anuncios. Si en el futuro se activa Google AdSense, se actualizará esta política y se pedirá tu consentimiento previo mediante una plataforma de gestión del consentimiento certificada por Google antes de usar cookies publicitarias.</p>
<h2>6. Tus derechos</h2><p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad escribiendo a <a href="mailto:{mail}">{mail}</a>. Si consideras que no se han atendido correctamente, puedes presentar una reclamación ante la <a href="https://www.aepd.es/" target="_blank" rel="noopener">Agencia Española de Protección de Datos</a>.</p>'''),
     '/cookies/': ('Política de cookies', f'Política de cookies de {S["name"]}: esta web no instala cookies propias ni de analítica. Qué ocurre con las tiendas enlazadas y la publicidad.', f'''{act}
<h2>¿Usa cookies esta web?</h2><p><strong>No.</strong> {N} no instala cookies propias ni de terceros, no usa herramientas de analítica y no guarda datos en tu navegador. Todos los recursos (estilos, código, datos y el motor 3D) se sirven desde nuestro propio dominio, sin conectar con servidores de terceros. Por eso no te mostramos un banner de consentimiento: según la guía de cookies de la AEPD, solo es obligatorio cuando se usan cookies no exentas.</p>
<div class="tabla-scroll"><table class="tabla"><thead><tr><th>Cookie</th><th>Titular</th><th>Finalidad</th><th>Duración</th></tr></thead><tbody>
<tr><td colspan="4">Ninguna. Esta web no instala cookies.</td></tr></tbody></table></div>
<h2>Webs enlazadas</h2><p>Si pulsas un enlace a otra web, esa web puede instalar sus propias cookies en su dominio. Puedes consultarlas en su política de cookies.</p>
<h2>Si activamos publicidad</h2><p>Si en el futuro mostramos anuncios de Google AdSense, usaremos la plataforma de gestión del consentimiento de Google, certificada según el marco TCF de IAB Europe. Se mostrará un aviso con las opciones de aceptar, rechazar y configurar al mismo nivel, y no se instalará ninguna cookie publicitaria hasta que des tu consentimiento. Actualizaremos esta página con la lista de cookies.</p>
<h2>Cómo borrar cookies</h2><p>Puedes borrar o bloquear las cookies desde la configuración de tu navegador (Chrome, Firefox, Safari o Edge, en el apartado de privacidad).</p>'''),
    }
