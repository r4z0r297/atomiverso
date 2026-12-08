# Monetización: solo anuncios de Google AdSense (web informativa: sin tienda, afiliados ni donaciones).
# Devuelve '' mientras el dato no esté en config.py, así la web sigue limpia hasta activarla.
from html import escape as E

def anuncio(bloque, S):
    cli, slot = S.get('adsense'), (S.get('adsense_bloques') or {}).get(bloque)
    if not cli or not slot: return ''
    return (f'<aside class="anuncio" aria-label="Publicidad"><span class="anuncio-etq">Publicidad</span>'
            f'<ins class="adsbygoogle" style="display:block" data-ad-client="{E(cli)}" data-ad-slot="{E(slot)}" data-ad-format="auto" data-full-width-responsive="true"></ins>'
            f'<script>(adsbygoogle=window.adsbygoogle||[]).push({{}});</script></aside>')
