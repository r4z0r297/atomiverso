# Monetización: anuncios de AdSense, recomendaciones de Amazon Afiliados, tienda de productos digitales y Ko-fi.
# Cada pieza devuelve '' mientras su dato no esté en config.py, así la web sigue limpia hasta activarla.
from html import escape as E
from urllib.parse import quote_plus

# Recomendaciones por sección: (título, para qué sirve, búsqueda en Amazon)
AFILIADOS = {
 'elemento': [
  ('Póster de la tabla periódica', 'Para tenerla siempre a la vista mientras estudias.', 'poster tabla periodica elementos'),
  ('Colección de muestras de elementos', 'Muestras reales de metales y minerales para ver y tocar la química.', 'coleccion muestras elementos quimicos'),
 ],
 'molecula': [
  ('Kit de modelos moleculares', 'Bolas y varillas para construir moléculas como las de esta web con tus manos.', 'kit modelos moleculares quimica'),
  ('Libro de química orgánica', 'Para profundizar en enlaces, geometría e hibridación.', 'libro quimica organica'),
 ],
 'herramienta': [
  ('Calculadora científica Casio fx-991SP CW', 'La calculadora más habitual en bachillerato y en la EBAU.', 'casio fx-991sp cw'),
  ('Calculadora científica Casio fx-82SP CW', 'Una opción más económica para ESO y bachillerato.', 'casio fx-82sp cw'),
 ],
 'guia': [
  ('Libro de Química de 2.º de Bachillerato', 'Teoría y ejercicios resueltos para la EBAU.', 'libro quimica 2 bachillerato'),
  ('Cuaderno de formulación inorgánica', 'Para practicar nomenclatura con muchos ejercicios.', 'cuaderno formulacion quimica inorganica'),
 ],
}

def amazon(seccion, S):
    tag = S.get('amazon_tag')
    if not tag or seccion not in AFILIADOS: return ''
    items = ''.join(
        f'<li><a href="https://www.amazon.es/s?k={quote_plus(q)}&amp;tag={quote_plus(tag)}" target="_blank" rel="sponsored nofollow noopener"><strong>{E(t)}</strong></a><span>{E(d)}</span></li>'
        for t, d, q in AFILIADOS[seccion])
    return (f'<div class="box recomendado"><h3>Recomendado para estudiar</h3><ul>{items}</ul>'
            f'<p class="nota-afi">Enlaces de afiliado de Amazon: si compras, recibimos una pequeña comisión sin coste para ti.</p></div>')

def anuncio(bloque, S):
    cli, slot = S.get('adsense'), (S.get('adsense_bloques') or {}).get(bloque)
    if not cli or not slot: return ''
    return (f'<aside class="anuncio" aria-label="Publicidad"><span class="anuncio-etq">Publicidad</span>'
            f'<ins class="adsbygoogle" style="display:block" data-ad-client="{E(cli)}" data-ad-slot="{E(slot)}" data-ad-format="auto" data-full-width-responsive="true"></ins>'
            f'<script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></aside>')

def kofi(S, grande=False):
    u = S.get('kofi')
    if not u: return ''
    return (f'<a class="btn kofi{" kofi-grande" if grande else ""}" href="https://ko-fi.com/{E(u)}" target="_blank" rel="noopener">☕ ¿Te ha ayudado? Invítanos a un café</a>')

PRODUCTOS = [
 dict(id='poster', titulo='Póster de la tabla periódica (A3 y A2)', img='/assets/tienda/poster-vista.jpg',
      resumen='La tabla periódica completa con el diseño de Elementa, lista para imprimir en A3 o A2 en cualquier copistería.',
      incluye=['PDF vectorial en A3 y A2: se imprime nítido a cualquier tamaño', 'Los 118 elementos con número atómico, símbolo, nombre, masa atómica y configuración electrónica',
               'Colores por familia química con leyenda', 'Datos oficiales de PubChem (NIH)']),
 dict(id='fichas', titulo='Fichas de ejercicios de química con soluciones', img='/assets/tienda/fichas-vista.jpg',
      resumen='Ejercicios para practicar lo que más cae en los exámenes de ESO, bachillerato y FP, con las soluciones paso a paso al final.',
      incluye=['Configuración electrónica: 20 ejercicios', 'Masa molar y composición centesimal: 20 ejercicios', 'Ajuste de ecuaciones químicas: 20 ejercicios',
               'Soluciones completas, calculadas y comprobadas automáticamente', 'PDF en A4 listo para imprimir'])]

def tienda_activa(S): return any((S.get('tienda') or {}).values())

def pagina_tienda(S):
    t, pr = S.get('tienda') or {}, S.get('precios') or {}
    cards = ''
    for p in PRODUCTOS:
        url = t.get(p['id'])
        boton = (f'<a class="btn btn-p" href="{E(url)}" target="_blank" rel="noopener">Comprar · {E(pr.get(p["id"], ""))}</a>' if url
                 else '<span class="btn" aria-disabled="true">Próximamente</span>')
        cards += (f'<article class="producto"><img src="{p["img"]}" alt="Vista previa: {E(p["titulo"])}" loading="lazy" width="700" height="495">'
                  f'<div class="cuerpo"><h2>{E(p["titulo"])}</h2><p>{E(p["resumen"])}</p><ul>' + ''.join(f'<li>{E(i)}</li>' for i in p['incluye']) +
                  f'</ul><p class="precio">{E(pr.get(p["id"], ""))}</p>{boton}</div></article>')
    return f'''<p class="lead">Material imprimible hecho con el mismo cuidado que la web. Con cada compra ayudas a mantener {E(S["name"])} gratis para todo el mundo.</p>
<div class="tienda">{cards}</div>
<div class="art solo" style="margin-top:28px"><main class="prose"><h2>Cómo funciona la compra</h2>
<p>El pago se hace en una plataforma especializada en productos digitales, que actúa como vendedor: gestiona el cobro, el IVA y la factura. Al terminar recibes el enlace de descarga por correo.</p>
<p>Los archivos son para <strong>uso personal y en el aula</strong>: puedes imprimirlos tantas veces como quieras y repartirlos a tus alumnos, pero no revenderlos ni publicarlos en otras webs.</p>
<p>Al tratarse de contenido digital que se descarga en el momento, al comprar aceptas que la descarga empiece de inmediato, y por eso no se aplica el derecho de desistimiento de 14 días (art. 103.m de la Ley General para la Defensa de los Consumidores y Usuarios). Si el archivo tiene algún problema, escríbenos a <a href="mailto:{E(S["email"])}">{E(S["email"])}</a> y lo solucionamos.</p>
</main></div>'''
