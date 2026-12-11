# Cómo publicar Atomiverso

La web ya está generada y con su primer commit. Estos son los pasos que faltan, en orden.

## 1. Decide el nombre y compra el dominio

1. Comprueba que el dominio esté libre (por ejemplo, en dondominio.com, ionos.es o namecheap.com).
2. Cómpralo. Un `.es` o `.com` cuesta unos 10 € al año.
3. Si cambias el nombre, edita `_build/config.py`:
   - Ya está puesto: `name='Atomiverso'` y `domain='https://atomiverso.com'` (comprado en Namecheap el 9/12/2026).
   - `email=` → el correo que revises de verdad (un Gmail vale).

> Importante: la web usa rutas absolutas (`/assets/...`), así que **necesita un dominio propio**. Si se publica en `usuario.github.io/atomiverso/`, no cargarían los estilos.

## 2. Rellena tus datos legales

En `_build/config.py`, rellena `titular`, `nif`, `domicilio` y tu `email`. Son obligatorios por la LSSI porque la web tendrá ingresos, y aparecerán en el aviso legal y en la política de privacidad.

El domicilio se muestra como «domicilio a efectos de notificaciones». Si no quieres publicar el de tu casa, puedes contratar un **domicilio virtual** (unos 30–60 €/mes; el más barato encontrado, unos 30 € con IVA) o usar el de tu gestoría.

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
2. Verifícalo con el registro TXT que te indique (en el panel del dominio). También puedes usar la etiqueta HTML: copia su código en `search_console='…'` en `config.py`, regenera y sube.
3. En **Sitemaps**, envía `https://tu-dominio/sitemap.xml`.
4. En **Inspección de URLs**, pide la indexación de la portada, `/elementos/`, `/guias/` y de 5 o 6 guías.

## 8. AdSense: cómo pasar la revisión a la primera

Atomiverso es una web **informativa**: se financia solo con anuncios de AdSense. No tiene tienda, ni afiliados, ni donaciones (el control de calidad lo impide).

### Lo que ya está hecho
- **Contenido propio y abundante:** más de 100 páginas de contenido (72 fichas, 15 guías, 13 moléculas y 3 herramientas), cada una con más de 300 palabras útiles y fuentes citadas.
- **Páginas de confianza:** quiénes somos, contacto, fuentes y método, aviso legal, privacidad y cookies, todas enlazadas en el pie.
- **Autoría:** al rellenar `titular`, las fichas y guías muestran «Escrito y revisado por…» y lo indican en los datos estructurados.
- **Técnica:** sitemap, robots.txt abierto, web adaptada al móvil, rápida y sin enlaces rotos (lo comprueba `calidad.py`).
- **Al poner tu ID de AdSense:** se añaden solos el código de AdSense, la etiqueta de verificación del sitio, el `ads.txt` y los textos legales de la publicidad.

### Lo que tienes que hacer tú, en este orden
1. **Datos reales en `config.py`:** `titular`, `nif`, `domicilio` (puede ser virtual) y un `email` que revises de verdad (mejor uno del propio dominio).
2. **Publicar y esperar a que Google la indexe.** No pidas AdSense nada más publicar: es lo que provocó el rechazo de AppQuickUtils. Espera hasta que Search Console → **Páginas** muestre la mayoría como indexadas (normalmente 2–4 semanas).
3. **Pedir la revisión:** en AdSense → **Sitios → Añadir sitio**, escribe tu dominio. Te dará tu ID `ca-pub-…`.
4. **Pon el ID** en `adsense='ca-pub-…'`, ejecuta `py _build/build.py` y `py _build/calidad.py --externos --publicar` (debe terminar en TODO CORRECTO ✓) y sube los cambios con GitHub Desktop.
5. **En AdSense, marca la verificación** con el fragmento de código o la etiqueta meta (las dos ya están puestas) y pulsa **Solicitar revisión**.
6. **Activa el mensaje del RGPD:** AdSense → **Privacidad y mensajes → Europa** → crea y publica el mensaje de consentimiento. Es obligatorio en Europa.
7. **Espera sin tocar la web a lo loco.** La revisión suele tardar entre unos días y 2–4 semanas. Puedes seguir añadiendo contenido, pero no cambies el dominio ni quites páginas.

### Cuando la aprueben
- Activa los **anuncios automáticos** en AdSense o crea dos bloques adaptables y pon sus ID en `adsense_bloques`.
- **Nunca** pinches en tus propios anuncios ni pidas a nadie que lo haga, y no pongas textos del tipo «haz clic en los anuncios»: es motivo de baja de la cuenta.
- Vigila en Search Console los errores y el rendimiento, y sigue publicando según `_build/PLAN_CONTENIDO.md`.

### Si la rechazan
Lee el motivo exacto, corrígelo, espera unas semanas a que Google vuelva a rastrear la web y solo entonces vuelve a solicitarla.

### Hacienda
Los ingresos de AdSense se declaran en la renta; si son habituales, Hacienda puede exigir darse de alta como autónomo. Consúltalo con una gestoría antes de empezar a vender.

## Para actualizar la web más adelante

1. Edita los textos en `_build/` (historias, elementos, moléculas, guías…).
2. `py _build/build.py`, y después `py _build/calidad.py --externos --publicar`.
3. Haz commit y push desde GitHub Desktop. GitHub Pages la actualiza en uno o dos minutos.
