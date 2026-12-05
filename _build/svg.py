# Ilustraciones SVG ligeras (sin WebGL): átomos de Bohr, moléculas proyectadas, logo y átomo de portada.
from math import cos, sin, radians, pi
from html import escape

CPK = {'H': '#f4f6fa', 'C': '#3d4654', 'N': '#2f5fe0', 'O': '#e5352b', 'F': '#7ccf3c', 'Cl': '#22b14c', 'S': '#f2c80f', 'B': '#f0a08c', 'Na': '#8e5bd8', 'P': '#ff8000'}
RAD = {'H': .22, 'C': .34, 'N': .33, 'O': .32, 'F': .3, 'Cl': .42, 'S': .42, 'B': .3, 'Na': .5, 'P': .4}
_n = [0]
def uid(p): _n[0] += 1; return f'{p}{_n[0]}'

def bohr(capas, simbolo, tinta='#0b4f7c', tam=200, anim=False):
    c = tam / 2; n = len(capas); out = []
    gid = uid('n')
    out.append(f'<svg viewBox="0 0 {tam} {tam}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Modelo de Bohr: {" · ".join(map(str, capas))} electrones por capa">')
    out.append(f'<defs><radialGradient id="{gid}" cx="35%" cy="35%"><stop offset="0" stop-color="#ffb3a8"/><stop offset="1" stop-color="#ff6b5b"/></radialGradient></defs>')
    rmin, rmax = tam * .17, tam * .47
    for k, ne in enumerate(capas):
        r = rmin + (rmax - rmin) * (k / (n - 1) if n > 1 else .55)
        col = '#10b5ae' if k % 2 else tinta
        cls = f' class="orb{" b" if k % 2 else ""}" style="transform-origin:{c}px {c}px;animation-duration:{10 + k * 4}s"' if anim else ''
        out.append(f'<g{cls}><circle cx="{c}" cy="{c}" r="{r:.1f}" fill="none" stroke="{col}" stroke-opacity=".45" stroke-width="{tam * .006:.2f}"/>')
        for e in range(ne):
            a = 2 * pi * e / ne + k * .7
            out.append(f'<circle cx="{c + r * cos(a):.1f}" cy="{c + r * sin(a):.1f}" r="{tam * (.022 if n < 5 else .017):.1f}" fill="{col}"/>')
        out.append('</g>')
    out.append(f'<circle cx="{c}" cy="{c}" r="{tam * .12:.1f}" fill="url(#{gid})"/>')
    out.append(f'<text x="{c}" y="{c + tam * .045:.1f}" text-anchor="middle" font-family="Space Grotesk,Inter,sans-serif" font-weight="700" font-size="{tam * .12:.1f}" fill="#fff">{escape(simbolo)}</text></svg>')
    return ''.join(out)

def molecula(m, tam=220, rx=22, ry=28):
    P = [a['p'] for a in m['atomos']]
    cx, cy, cz = (sum(p[i] for p in P) / len(P) for i in range(3))
    def rot(p):
        x, y, z = p[0] - cx, p[1] - cy, p[2] - cz
        a, b = radians(ry), radians(rx)
        x, z = x * cos(a) + z * sin(a), -x * sin(a) + z * cos(a)
        y, z = y * cos(b) - z * sin(b), y * sin(b) + z * cos(b)
        return x, y, z
    Q = [rot(p) for p in P]
    ext = max(max(abs(x), abs(y)) + .55 for x, y, z in Q); k = tam * .42 / ext; c = tam / 2
    gid = uid('m'); out = [f'<svg viewBox="0 0 {tam} {tam}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Modelo de {escape(m["nombre"])}"><defs>']
    for e in {a['e'] for a in m['atomos']}:
        out.append(f'<radialGradient id="{gid}{e}" cx="35%" cy="30%"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="{CPK.get(e, "#f6c")}"/><stop offset="1" stop-color="{CPK.get(e, "#f6c")}" stop-opacity=".85"/></radialGradient>')
    out.append('</defs>')
    for i, j, o in m['enlaces']:
        (x1, y1, _), (x2, y2, _) = Q[i], Q[j]
        if o == 0:
            out.append(f'<line x1="{c + x1 * k:.1f}" y1="{c - y1 * k:.1f}" x2="{c + x2 * k:.1f}" y2="{c - y2 * k:.1f}" stroke="#8aa3b5" stroke-width="1.5" stroke-dasharray="3 3"/>'); continue
        dx, dy = x2 - x1, y2 - y1; L = (dx * dx + dy * dy) ** .5 or 1; px, py = -dy / L, dx / L
        for t in range(o):
            off = (t - (o - 1) / 2) * 5
            out.append(f'<line x1="{c + x1 * k + px * off:.1f}" y1="{c - y1 * k - py * off:.1f}" x2="{c + x2 * k + px * off:.1f}" y2="{c - y2 * k - py * off:.1f}" stroke="#9fb4c4" stroke-width="{4 if o == 1 else 3}" stroke-linecap="round"/>')
    for idx in sorted(range(len(Q)), key=lambda i: Q[i][2]):
        x, y, z = Q[idx]; e = m['atomos'][idx]['e']
        r = RAD.get(e, .38) * k * (0.8 if len(Q) > 20 else 1) * (1 + z * .04)
        out.append(f'<circle cx="{c + x * k:.1f}" cy="{c - y * k:.1f}" r="{r:.1f}" fill="url(#{gid}{e})" stroke="rgba(11,42,60,.25)" stroke-width="1"/>')
    out.append('</svg>'); return ''.join(out)

LOGO = ('<svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0e6ea3"/><stop offset="1" stop-color="#10b5ae"/></linearGradient></defs>'
        '<rect width="40" height="40" rx="11" fill="url(#lg)"/><g class="o" fill="none" stroke="#fff" stroke-width="1.6" stroke-opacity=".9"><ellipse cx="20" cy="20" rx="13" ry="5"/><ellipse cx="20" cy="20" rx="13" ry="5" transform="rotate(60 20 20)"/><ellipse cx="20" cy="20" rx="13" ry="5" transform="rotate(120 20 20)"/></g><circle cx="20" cy="20" r="3.4" fill="#fff"/></svg>')

HERO = ('<svg class="hero-atom" viewBox="0 0 400 400" aria-hidden="true"><defs>'
        '<radialGradient id="hn" cx="35%" cy="35%"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="#9ff7ee"/><stop offset="1" stop-color="#10b5ae"/></radialGradient>'
        '<radialGradient id="hg"><stop offset="0" stop-color="#9ff7ee" stop-opacity=".55"/><stop offset="1" stop-color="#9ff7ee" stop-opacity="0"/></radialGradient></defs>'
        '<circle cx="200" cy="200" r="120" fill="url(#hg)"/>'
        + ''.join(f'<g class="orb {c}"><g transform="rotate({rot} 200 200)"><ellipse cx="200" cy="200" rx="175" ry="62" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/>'
                  f'<circle cx="375" cy="200" r="9" fill="#fff"/><circle cx="25" cy="200" r="6" fill="#9ff7ee"/></g></g>' for c, rot in (('a', 0), ('b', 60), ('c', 120)))
        + '<g class="nucleo"><circle cx="200" cy="200" r="34" fill="url(#hn)"/><circle cx="188" cy="190" r="10" fill="#fff" opacity=".55"/></g></svg>')
