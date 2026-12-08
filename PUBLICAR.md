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

## 8. Activar la monetización (solo AdSense)

Elementa es una web **informativa**: se financia solo con anuncios de AdSense. No tiene tienda, ni enlaces de afiliado, ni donaciones. El control de calidad bloquea la publicación si aparece algún enlace de compra.

Cuando Google haya indexado la web (unas 2–4 semanas):
1. En AdSense, añade el sitio con tu cuenta de siempre.
2. Activa **Privacidad y mensajes → Mensaje del RGPD**: es el aviso de consentimiento certificado que exige la ley en Europa. Sin él, no actives los anuncios.
3. Pon tu ID en `adsense='ca-pub-…'` en `_build/config.py`. Se añaden solos el script, el archivo `ads.txt`, los textos legales y el botón para cambiar las preferencias de cookies.
4. Opcional: crea en AdSense dos **bloques de anuncios** («display», adaptables) y pon sus ID en `adsense_bloques`. Si los dejas vacíos, activa los **anuncios automáticos** en AdSense.
5. `py _build/build.py`, `py _build/calidad.py --externos --publicar` y súbelo con GitHub Desktop.

### Hacienda
Los ingresos de AdSense se declaran en la renta; si son habituales, Hacienda puede exigir darse de alta como autónomo. Consúltalo con una gestoría antes de empezar a vender.

## Para actualizar la web más adelante

1. Edita los textos en `_build/` (historias, elementos, moléculas, guías…).
2. `py _build/build.py`, y después `py _build/calidad.py --externos --publicar`.
3. Haz commit y push desde GitHub Desktop. GitHub Pages la actualiza en uno o dos minutos.
