# Genera la imagen para compartir en redes (1200×630) y los iconos PNG para móvil, con el nombre de config.py.
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FUENTES = ['C:/Windows/Fonts/segoeuib.ttf', 'C:/Windows/Fonts/arialbd.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
FUENTES_N = ['C:/Windows/Fonts/segoeui.ttf', 'C:/Windows/Fonts/arial.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']
def fuente(lista, t):
    for f in lista:
        if os.path.exists(f): return ImageFont.truetype(f, t)
    return ImageFont.load_default()

AZUL, AZUL2, TURQ = (10, 63, 99), (14, 110, 163), (16, 181, 174)
def degradado(w, h):
    im = Image.new('RGB', (w, h)); px = im.load()
    for y in range(h):
        for x in range(w):
            t = (x / w * .65 + y / h * .35)
            c = [int(AZUL[i] + (TURQ[i] - AZUL[i]) * t) for i in range(3)]
            px[x, y] = tuple(c)
    return im

def atomo(d, cx, cy, r, ancho=4, alfa=255):
    for ang in (0, 60, 120):
        caja = Image.new('RGBA', (r * 2 + 20, r * 2 + 20), (0, 0, 0, 0)); g = ImageDraw.Draw(caja)
        g.ellipse((10, r + 10 - r * .36, r * 2 + 10, r + 10 + r * .36), outline=(255, 255, 255, alfa), width=ancho)
        caja = caja.rotate(ang, resample=Image.BICUBIC)
        d.alpha_composite(caja, (cx - r - 10, cy - r - 10))
    g = ImageDraw.Draw(d); n = r * .17
    g.ellipse((cx - n, cy - n, cx + n, cy + n), fill=(159, 247, 238, 255))

def social(nombre, lema, salida):
    W, H = 1200, 630
    base = degradado(W // 4, H // 4).resize((W, H), Image.BICUBIC).convert('RGBA')
    brillo = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(brillo)
    g.ellipse((760, -120, 1320, 440), fill=(16, 181, 174, 120)); brillo = brillo.filter(ImageFilter.GaussianBlur(90))
    base.alpha_composite(brillo)
    # Casillas de elementos decorativas
    fz, fs = fuente(FUENTES_N, 18), fuente(FUENTES, 44)
    casillas = [('H', 1, 790, 60), ('O', 8, 1060, 90), ('Fe', 26, 1070, 440), ('Au', 79, 780, 450)]
    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gc = ImageDraw.Draw(capa)
    for (_, _, x, y) in casillas:
        gc.rounded_rectangle((x, y, x + 96, y + 106), 18, fill=(255, 255, 255, 38), outline=(255, 255, 255, 120), width=2)
    gc.rounded_rectangle((84, 520, 560, 572), 26, fill=(255, 255, 255, 38), outline=(255, 255, 255, 130), width=2)
    base.alpha_composite(capa)
    atomo(base, 950, 315, 160, 4, 170)
    g = ImageDraw.Draw(base)
    for (s, z, x, y) in casillas:
        g.text((x + 12, y + 8), str(z), font=fz, fill=(255, 255, 255, 230))
        g.text((x + 48, y + 62), s, font=fs, fill=(255, 255, 255, 255), anchor='mm')
    g.text((80, 200), nombre, font=fuente(FUENTES, 118), fill=(255, 255, 255, 255))
    y = 360
    for linea in lema:
        g.text((84, y), linea, font=fuente(FUENTES_N, 40), fill=(216, 241, 246, 255)); y += 54
    g.text((322, 546), 'Tabla periódica · átomos 3D · herramientas', font=fuente(FUENTES_N, 22), fill=(255, 255, 255, 255), anchor='mm')
    base.convert('RGB').save(salida, 'JPEG', quality=86, optimize=True, progressive=True)

def icono(tam, salida):
    im = degradado(tam, tam).convert('RGBA')
    masc = Image.new('L', (tam, tam), 0); ImageDraw.Draw(masc).rounded_rectangle((0, 0, tam - 1, tam - 1), int(tam * .22), fill=255)
    lienzo = Image.new('RGBA', (tam, tam), (0, 0, 0, 0)); lienzo.paste(im, (0, 0), masc)
    atomo(lienzo, tam // 2, tam // 2, int(tam * .34), max(2, tam // 40))
    lienzo.save(salida, 'PNG', optimize=True)

def generar(SITE):
    os.makedirs('assets/social', exist_ok=True)
    social(SITE['name'], ['La química, explicada y en 3D:', 'los 118 elementos con su historia.'], 'assets/social/compartir.jpg')
    icono(180, 'assets/social/apple-touch-icon.png'); icono(192, 'assets/social/icono-192.png'); icono(512, 'assets/social/icono-512.png')
