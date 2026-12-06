# Cómo publicar Elementa

La web ya está generada y con su primer commit. Estos son los pasos que faltan, en orden.

## 1. Decide el nombre y compra el dominio

1. Comprueba que el dominio esté libre (por ejemplo, en dondominio.com, ionos.es o namecheap.com).
2. Cómpralo. Un `.es` o `.com` cuesta unos 10 € al año.
3. Si cambias el nombre, edita `_build/config.py`:
   - `name='Elementa'` → el nombre nuevo.
   - `domain='https://elementa.es'` → tu dominio.
   - `email='contacto@elementa.es'` → un correo que revises de verdad.

> Importante: la web usa rutas absolutas (`/assets/...`), así que **necesita un dominio propio**. Si se publica en `usuario.github.io/elementa/`, no cargarían los estilos.

## 2. Rellena tus datos legales

En `_build/config.py`, rellena `titular`, `nif` y `domicilio`. Son obligatorios por la LSSI porque la web tendrá ingresos, y aparecerán en el aviso legal y en la política de privacidad.

## 3. Regenera y comprueba

En una terminal, dentro de la carpeta `quimica3d`:

```
py _build/build.py
py _build/calidad.py --externos --publicar
```

El control de calidad debe terminar en **TODO CORRECTO ✓**. Mientras falte algún dato legal, no te dejará publicar.

## 4. Súbela a GitHub con GitHub Desktop

1. GitHub Desktop → **File → Add local repository** → elige la carpeta `quimica3d`.
2. Si has cambiado algo, haz **Commit to main**.
3. Pulsa **Publish repository**. Puede ser público: no contiene contraseñas, y tus datos legales ya aparecen en la propia web.

## 5. Activa GitHub Pages

1. En github.com, abre el repositorio → **Settings → Pages**.
2. En *Build and deployment*, elige **Deploy from a branch**, rama `main` y carpeta `/ (root)`. Guarda.
3. En *Custom domain*, escribe tu dominio. El archivo `CNAME` ya lo incluye y se genera solo desde `config.py`.

## 6. Configura el DNS del dominio

En el panel de la empresa donde compraste el dominio, crea estos registros:

| Tipo  | Nombre | Valor |
|-------|--------|-------|
| A     | @      | 185.199.108.153 |
| A     | @      | 185.199.109.153 |
| A     | @      | 185.199.110.153 |
| A     | @      | 185.199.111.153 |
| CNAME | www    | tu-usuario.github.io |

Tarda entre unos minutos y 24 horas. Cuando funcione, vuelve a **Settings → Pages** y marca **Enforce HTTPS**.

## 7. Date de alta en Google Search Console

1. Entra en search.google.com/search-console y añade tu dominio.
2. Verifícalo con el registro TXT que te indique.
3. En **Sitemaps**, envía `https://tu-dominio/sitemap.xml`.

## 8. Activar la monetización

La web ya está preparada para cuatro fuentes de ingresos. Cada una se activa **solo con rellenar su dato** en `_build/config.py`. Los textos legales (aviso legal, privacidad y cookies) se actualizan solos según lo que actives. Después de cada cambio: `py _build/build.py`, `py _build/calidad.py --externos --publicar`, y subir con GitHub Desktop.

### 8.1 Tienda de productos digitales (la primera que conviene activar)

Los PDF ya están hechos y revisados, en `C:\Users\alber\Claude\elementa-tienda\` (fuera del repositorio, para que nadie los descargue gratis):
- `elementa-tabla-periodica-A3.pdf` y `-A2.pdf`: el póster.
- `elementa-fichas-de-ejercicios.pdf`: 60 ejercicios con soluciones comprobadas.

Si cambias el nombre de la web, regenéralos con `py _build/productos_pdf.py`.

1. Crea una cuenta en **Lemon Squeezy** (lemonsqueezy.com) o **Gumroad** (gumroad.com). Las dos actúan como vendedor: cobran, emiten la factura y gestionan el IVA europeo por ti.
2. Crea dos productos y sube los PDF (el póster con sus dos tamaños en el mismo producto).
3. Copia el **enlace de compra** de cada uno en `tienda={'poster': '…', 'fichas': '…'}`.
4. Si quieres, cambia los precios en `precios=…`.

Al poner el primer enlace aparecen la página `/tienda/` y su enlace en el pie.

### 8.2 Ko-fi (donaciones)
1. Crea una cuenta en ko-fi.com.
2. Pon tu usuario en `kofi='…'`. Aparece un botón discreto al final de los artículos y en el pie.

### 8.3 Amazon Afiliados
1. Con la web ya publicada, date de alta en **afiliado-programa.amazon.es**. Te piden la URL de la web, y para que no te den de baja debes conseguir 3 ventas en 180 días.
2. Pon tu ID en `amazon_tag='…-21'`. Aparecen recomendaciones útiles en las fichas, moléculas, herramientas y guías, con la frase legal obligatoria de Amazon.

### 8.4 AdSense (cuando Google haya indexado la web, unas 2–4 semanas)
1. En AdSense, añade el sitio con tu cuenta de siempre.
2. Activa **Privacidad y mensajes → Mensaje del RGPD**: es el aviso de consentimiento certificado que exige la ley en Europa. Sin él, no actives los anuncios.
3. Pon tu ID en `adsense='ca-pub-…'`. Se añaden solos el script, el archivo `ads.txt`, los textos legales y el botón para cambiar las preferencias de cookies.
4. Opcional: crea en AdSense dos **bloques de anuncios** («display», adaptables) y pon sus ID en `adsense_bloques`. Si los dejas vacíos, activa los **anuncios automáticos** en AdSense.

### Hacienda
Si los ingresos son habituales, Hacienda puede exigir darse de alta como autónomo y declarar las ventas y comisiones. Consúltalo con una gestoría antes de empezar a vender.

## Para actualizar la web más adelante

1. Edita los textos en `_build/` (historias, elementos, moléculas, guías…).
2. `py _build/build.py`, y después `py _build/calidad.py --externos --publicar`.
3. Haz commit y push desde GitHub Desktop. GitHub Pages la actualiza en uno o dos minutos.
