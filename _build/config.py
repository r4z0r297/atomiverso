# Configuración general de la web
SITE = dict(
    name='Elementa',                         # nombre provisional
    domain='https://elementa.es',            # cámbialo por tu dominio real
    tagline='La química, explicada y en 3D',
    email='contacto@elementa.es',            # pon un correo real que revises

    # --- Datos legales obligatorios (LSSI art. 10 y RGPD) ---
    titular='',                              # nombre y apellidos (o razón social)
    nif='',                                  # NIF/DNI
    domicilio='',                            # domicilio (calle, CP, ciudad)

    # ================= MONETIZACIÓN =================
    # Todo empieza desactivado. Cada opción se activa sola al rellenarla; después: py _build/build.py
    # Los pasos para conseguir cada dato están en PUBLICAR.md.

    # 1) Google AdSense. Primero activa en AdSense «Privacidad y mensajes → RGPD» (aviso de consentimiento).
    adsense='',                              # p. ej. 'ca-pub-1234567890123456'
    adsense_bloques={                        # opcional: ID de cada bloque de anuncio creado en AdSense
        'articulo': '',                      # dentro de fichas, guías y moléculas
        'lateral': '',                       # en la columna lateral
    },                                       # si los dejas vacíos, se usan los «anuncios automáticos»

    # 2) Amazon Afiliados (afiliado-programa.amazon.es)
    amazon_tag='',                           # p. ej. 'elementa-21'

    # 3) Tienda de productos digitales (Lemon Squeezy, Gumroad o Ko-fi Shop)
    tienda={                                 # enlace de compra de cada producto; vacío = «próximamente»
        'poster': '',
        'fichas': '',
    },
    precios={'poster': '3,99 €', 'fichas': '4,99 €'},
    carpeta_productos='C:/Users/alber/Claude/elementa-tienda',   # FUERA del repositorio: aquí se generan los PDF de pago

    # 4) Donaciones
    kofi='',                                 # tu usuario de ko-fi.com, p. ej. 'elementa'

    updated='diciembre de 2026',
    updated_iso='2026-12-06',
)
