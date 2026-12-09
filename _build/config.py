# Configuración general de la web
SITE = dict(
    name='Atomiverso',
    logo_resaltado=5,                        # letras finales del nombre que van en color en el logo («verso»)
    domain='https://atomiverso.com',
    tagline='La química, explicada y en 3D',
    email='contactoatomiverso@gmail.com',            # pon un correo real que revises

    # --- Datos legales obligatorios (LSSI art. 10 y RGPD) ---
    titular='',                              # nombre y apellidos (o razón social)
    nif='',                                  # NIF/DNI
    domicilio='',                            # domicilio a efectos de notificaciones (puede ser un domicilio virtual)

    # ================= MONETIZACIÓN =================
    # Web informativa: solo AdSense, sin tienda ni afiliados. Se activa al rellenarlo; después: py _build/build.py
    # Los pasos para conseguir cada dato están en PUBLICAR.md.

    # 1) Google AdSense. Primero activa en AdSense «Privacidad y mensajes → RGPD» (aviso de consentimiento).
    adsense='',                              # p. ej. 'ca-pub-1234567890123456'
    adsense_bloques={                        # opcional: ID de cada bloque de anuncio creado en AdSense
        'articulo': '',                      # dentro de fichas, guías y moléculas
        'lateral': '',                       # en la columna lateral
    },                                       # si los dejas vacíos, se usan los «anuncios automáticos»


    # Google Search Console (opcional): el código de la etiqueta «google-site-verification» si verificas con etiqueta HTML.
    search_console='',

    updated='diciembre de 2026',
    updated_iso='2026-12-06',
)
