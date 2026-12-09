// Atomiverso: tabla periódica interactiva, ficha con historia y átomo 3D (bajo demanda) y herramientas.
(function () {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reducir = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ELS = window.ELS || [], BY = Object.fromEntries(ELS.map(e => [e.s, e])), HIST = window.HIST || {};
  const fmt = (n, d = 2) => n == null ? '—' : Number(n).toLocaleString('es-ES', { maximumFractionDigits: d });
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  /* ---------- Generales ---------- */
  const mb = $('.menu-btn'), nav = $('.nav');
  if (mb && nav) mb.addEventListener('click', () => { const o = nav.classList.toggle('open'); mb.setAttribute('aria-expanded', o); });
  const rv = $$('.rv');
  if (reducir || !('IntersectionObserver' in window)) rv.forEach(e => e.classList.add('in'));
  else { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -6% 0px' }); rv.forEach(e => io.observe(e)); }

  // Modelo de Bohr en SVG (ligero) para el panel de la tabla
  function bohrSVG(e, tam = 140) {
    const c = tam / 2, n = e.capas.length, rmin = tam * .17, rmax = tam * .47; let s = `<svg viewBox="0 0 ${tam} ${tam}" aria-hidden="true">`;
    e.capas.forEach((ne, k) => {
      const r = rmin + (rmax - rmin) * (n > 1 ? k / (n - 1) : .55), col = k % 2 ? '#10b5ae' : '#0b4f7c';
      s += `<g class="orb${k % 2 ? ' b' : ''}" style="transform-origin:${c}px ${c}px;animation-duration:${10 + k * 4}s"><circle cx="${c}" cy="${c}" r="${r}" fill="none" stroke="${col}" stroke-opacity=".45" stroke-width="${tam * .006}"/>`;
      for (let i = 0; i < ne; i++) { const a = 2 * Math.PI * i / ne + k * .7; s += `<circle cx="${(c + r * Math.cos(a)).toFixed(1)}" cy="${(c + r * Math.sin(a)).toFixed(1)}" r="${tam * (n < 5 ? .022 : .017)}" fill="${col}"/>`; }
      s += '</g>';
    });
    return s + `<circle cx="${c}" cy="${c}" r="${tam * .12}" fill="#ff7a6b"/><text x="${c}" y="${c + tam * .045}" text-anchor="middle" font-family="Space Grotesk,Inter,sans-serif" font-weight="700" font-size="${tam * .12}" fill="#fff">${e.s}</text></svg>`;
  }

  /* ---------- Ficha emergente ---------- */
  const ov = $('.ficha-ov');
  let actual = null, ultimoFoco = null, visorCargado = false;
  function cargarVisor() {
    if (visorCargado) return; visorCargado = true;
    import(document.querySelector('meta[name=visor]')?.content || '/assets/visor3d.js').then(m => m.activar(ov)).catch(() => {});
  }
  function pestaña(cual) {
    $$('.ficha-tabs button', ov).forEach(b => b.setAttribute('aria-pressed', b.dataset.tab === cual));
    $('.hist-panel', ov).hidden = cual !== 'hist'; $('.atom-panel', ov).hidden = cual !== '3d';
    if (cual === '3d') cargarVisor();
  }
  function historiaHTML(e) {
    const h = HIST[e.s];
    if (!h) return `<div class="hist-vacia"><div class="hist-bohr">${bohrSVG(e, 160)}</div><p class="anio">Descubierto en ${esc(e.anio || '—')}</p>
      <p>Todavía no hemos escrito la historia del descubrimiento de este elemento. Mientras tanto puedes ver su átomo en 3D o consultar sus datos.</p></div>`;
    const conImg = h.quien.filter(q => q.img), nombres = h.quien.map(q => esc(q.nombre)).join(' y ');
    if (!conImg.length && h.foto) {
      const f = h.foto, pie = esc(f.pie || f.nombre);
      return `<div class="caras"><figure class="foto-el"><img src="${f.img}" alt="${pie}" decoding="async" width="320" height="220"><figcaption>${pie}</figcaption></figure></div>
        ${nombres ? `<p class="quien">Descubierto por <strong>${nombres}</strong></p>` : ''}<p class="anio">${/^\d/.test(h.anio) ? 'Descubierto en ' : ''}${esc(h.anio)}</p><p class="relato">${h.texto}</p>
        <p class="credito">Imagen: ${esc(f.autor)} · <a href="${f.fuente}" target="_blank" rel="noopener">${esc(f.licencia)}</a>, vía Wikimedia Commons.</p>`;
    }
    const caras = h.quien.length ? `<div class="caras">${h.quien.map(q => q.img
      ? `<figure><img src="${q.img}" alt="Retrato de ${esc(q.nombre)}" decoding="async" width="160" height="200"><figcaption>${esc(q.nombre)}</figcaption></figure>`
      : `<figure><span class="ini" aria-hidden="true">${esc(q.nombre.split(' ').filter(w => /^[A-ZÁÉÍÓÚÖØ]/.test(w)).map(w => w[0]).slice(0, 2).join(''))}</span><figcaption>${esc(q.nombre)}</figcaption></figure>`).join('')}</div>`
      : `<div class="caras"><figure><span class="ini antiguo" aria-hidden="true">🏺</span><figcaption>Sin descubridor conocido</figcaption></figure></div>`;
    const cred = h.quien.filter(q => q.img).map(q => `${q.pie ? esc(q.pie) + ' · ' : ''}${esc(q.nombre)}: ${esc(q.autor)} · <a href="${q.fuente}" target="_blank" rel="noopener">${esc(q.licencia)}</a>`).join('<br>');
    return `${caras}<p class="anio">${/^\d/.test(h.anio) ? 'Descubierto en ' : ''}${esc(h.anio)}</p><p class="relato">${h.texto}</p>${cred ? `<p class="credito">Imágenes: ${cred}, vía Wikimedia Commons.</p>` : ''}`;
  }
  function abrir(e, pest) {
    if (!e) return;
    if (!ov) { location.href = e.url || '/#' + e.s; return; }
    if (ov.hidden) ultimoFoco = document.activeElement;
    actual = e;
    const c = v => v == null ? '—' : fmt(v - 273.15, 1) + ' °C';
    ov.className = 'ficha-ov cat-' + e.catid;
    $('.big-s', ov).textContent = e.s; $('#f-nombre', ov).textContent = e.n; $('#f-cat', ov).textContent = e.cat;
    $('#f-z', ov).textContent = 'Número atómico ' + e.z;
    const v = $('.atom-panel .visor', ov); v.dataset.color = '#' + e.color; v.dataset.capas = e.capas.join(','); $('.fb', v).innerHTML = bohrSVG(e, 220);
    $('.hist-panel', ov).innerHTML = historiaHTML(e);
    $('.datos', ov).innerHTML = [
      ['Masa atómica', fmt(e.masa, 4) + ' u'], ['Configuración', esc(e.conf)], ['Electrones por capa', e.capas.join(' · ')], ['Grupo · período', (e.grupo ?? 'bloque f') + ' · ' + e.periodo],
      ['Estado (25 °C)', e.estado], ['Electronegatividad', fmt(e.eneg)], ['Radio atómico', e.radio ? e.radio + ' pm' : '—'], ['1.ª ionización', e.ion ? fmt(e.ion, 3) + ' eV' : '—'],
      ['Fusión', c(e.fus)], ['Ebullición', c(e.ebu)], ['Densidad', e.dens != null ? fmt(e.dens, 4) + (e.estado.startsWith('Gas') ? ' g/L' : ' g/cm³') : '—'], ['Estados de oxidación', esc(e.ox || '—')]
    ].map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join('');
    $('#f-links', ov).innerHTML = (e.url ? `<a class="btn btn-p" href="${e.url}">Leer la ficha completa</a> ` : '') + `<a class="btn" href="https://pubchem.ncbi.nlm.nih.gov/element/${e.z}" target="_blank" rel="noopener">PubChem ↗</a>`;
    pestaña(pest || 'hist');
    if (ov.hidden) { ov.hidden = false; document.body.style.overflow = 'hidden'; $('.cerrar', ov).focus(); }
    history.replaceState(null, '', '#' + e.s);
  }
  function cerrar() {
    if (!ov || ov.hidden) return;
    ov.hidden = true; document.body.style.overflow = ''; history.replaceState(null, '', location.pathname + location.search); ultimoFoco?.focus();
  }
  const mover = d => { if (actual) abrir(ELS[(actual.z - 1 + d + ELS.length) % ELS.length], $('.atom-panel', ov).hidden ? 'hist' : '3d'); };
  if (ov) {
    $('.cerrar', ov).addEventListener('click', cerrar);
    ov.addEventListener('click', e => { if (e.target === ov) cerrar(); });
    $$('[data-ir]', ov).forEach(b => b.addEventListener('click', () => mover(+b.dataset.ir)));
    $$('.ficha-tabs button', ov).forEach(b => b.addEventListener('click', () => pestaña(b.dataset.tab)));
    addEventListener('keydown', e => {
      if (ov.hidden) return;
      if (e.key === 'Escape') cerrar(); else if (e.key === 'ArrowRight') mover(1); else if (e.key === 'ArrowLeft') mover(-1);
    });
  }
  document.addEventListener('click', e => { const b = e.target.closest('[data-abrir]'); if (b) { e.preventDefault(); abrir(BY[b.dataset.abrir]); } });

  /* ---------- Tabla periódica ---------- */
  const tp = $('#tp');
  if (tp) {
    const info = $('#tp-info');
    function mostrar(e) {
      if (!info || !e) return;
      info.className = 'tp-info cat-' + e.catid;
      $('.gran', info).innerHTML = `<span class="z">${e.z}</span><span class="s">${e.s}</span><span class="m">${fmt(e.masa, 3)}</span>`;
      $('h3', info).textContent = e.n; $('.cat', info).textContent = e.cat;
      $('p', info).textContent = `${e.estado} · configuración ${e.conf} · ${HIST[e.s] ? 'descubierto en ' + HIST[e.s].anio.toLowerCase() : 'descubierto en ' + (e.anio || '—').toString().toLowerCase()}`;
      $('.btn', info).dataset.abrir = e.s; $('.bohr', info).innerHTML = bohrSVG(e);
      $$('.el.act', tp).forEach(x => x.classList.remove('act')); tp.querySelector(`.el[data-s="${e.s}"]`)?.classList.add('act');
    }
    tp.addEventListener('click', ev => { const b = ev.target.closest('.el'); if (b) { mostrar(BY[b.dataset.s]); abrir(BY[b.dataset.s]); } });
    tp.addEventListener('pointerover', ev => { const b = ev.target.closest('.el'); if (b && ev.pointerType === 'mouse') mostrar(BY[b.dataset.s]); });
    tp.addEventListener('focusin', ev => { const b = ev.target.closest('.el'); if (b) mostrar(BY[b.dataset.s]); });
    const filtro = { cat: '', q: '' };
    function aplicar() {
      const q = filtro.q.trim().toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); let primero = null;
      $$('.el', tp).forEach(b => {
        const e = BY[b.dataset.s], ok = (!filtro.cat || e.catid === filtro.cat) && (!q || e.s.toLowerCase() === q || e.slug.startsWith(q) || String(e.z) === q);
        b.classList.toggle('off', !ok); b.classList.toggle('hl', !!q && ok); if (q && ok && !primero) primero = e;
      });
      if (primero) mostrar(primero);
    }
    $$('.leyenda .chip').forEach(ch => ch.addEventListener('click', () => {
      filtro.cat = filtro.cat === ch.dataset.cat ? '' : ch.dataset.cat;
      $$('.leyenda .chip').forEach(c => c.setAttribute('aria-pressed', c.dataset.cat === filtro.cat)); aplicar();
    }));
    const bus = $('#tp-buscar');
    bus?.addEventListener('input', () => { filtro.q = bus.value; aplicar(); });
    bus?.addEventListener('keydown', e => { if (e.key === 'Enter') { const h = $('.el.hl', tp); if (h) abrir(BY[h.dataset.s]); } });
    if (location.hash && BY[location.hash.slice(1)]) setTimeout(() => abrir(BY[location.hash.slice(1)]), 200);
  }

  /* ---------- Masa molar ---------- */
  function parsear(f) {
    f = f.replace(/\s+/g, '').replace(/[·•*]/g, '.'); let i = 0;
    const num = () => { const m = /^\d+/.exec(f.slice(i)); if (!m) return 1; i += m[0].length; return +m[0]; };
    function grupo(cierre) {
      const c = {};
      while (i < f.length && f[i] !== cierre && f[i] !== '.') {
        if (f[i] === '(' || f[i] === '[') { const cl = f[i] === '(' ? ')' : ']'; i++; const sub = grupo(cl); if (f[i] !== cl) throw Error('Falta cerrar un paréntesis'); i++; const k = num(); for (const s in sub) c[s] = (c[s] || 0) + sub[s] * k; }
        else { const m = /^[A-Z][a-z]?/.exec(f.slice(i)); if (!m) throw Error(`Carácter no válido: «${f[i]}»`); if (!BY[m[0]]) throw Error(`«${m[0]}» no es un símbolo químico`); i += m[0].length; const k = num(); c[m[0]] = (c[m[0]] || 0) + k; }
      }
      return c;
    }
    const tot = {};
    while (i < f.length) { const k = num(); const g = grupo(); for (const s in g) tot[s] = (tot[s] || 0) + g[s] * k; if (f[i] === '.') i++; else if (i < f.length) throw Error(`Carácter no válido: «${f[i]}»`); }
    if (!Object.keys(tot).length) throw Error('Escribe una fórmula, por ejemplo H2SO4');
    return tot;
  }
  function herramienta(id, calc) {
    const form = $(`#${id}-form`); if (!form) return;
    const out = $(`#${id}-out`), run = () => { try { out.innerHTML = calc($(`#${id}-in`).value); } catch (err) { out.innerHTML = `<span class="err">${esc(err.message)}</span>`; } };
    form.addEventListener('submit', e => { e.preventDefault(); run(); });
    $$('[data-ej]', form.parentElement).forEach(b => b.addEventListener('click', () => { $(`#${id}-in`).value = b.dataset.ej; run(); }));
    run();
  }
  herramienta('mm', v => {
    const c = parsear(v), filas = Object.entries(c).map(([s, n]) => [s, n, n * BY[s].masa]), M = filas.reduce((a, r) => a + r[2], 0);
    return `<div class="eq">${fmt(M, 3)} g/mol</div><div class="tabla-scroll"><table class="tabla"><thead><tr><th>Elemento</th><th>Átomos</th><th>Masa atómica</th><th>Aporta</th><th>% en masa</th></tr></thead><tbody>${filas.map(([s, n, m]) => `<tr><td><strong>${s}</strong> · ${BY[s].n}</td><td>${n}</td><td>${fmt(BY[s].masa, 4)}</td><td>${fmt(m, 3)}</td><td>${fmt(m / M * 100, 2)} %</td></tr>`).join('')}</tbody></table></div>`;
  });

  /* ---------- Ajustador ---------- */
  const gcd = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
  const F = (n, d = 1n) => { if (d < 0n) { n = -n; d = -d; } const g = gcd(n, d) || 1n; return [n / g, d / g]; };
  const fsub = (a, b) => F(a[0] * b[1] - b[0] * a[1], a[1] * b[1]), fmul = (a, b) => F(a[0] * b[0], a[1] * b[1]), fdiv = (a, b) => F(a[0] * b[1], a[1] * b[0]);
  herramienta('aj', txt => {
    const lados = txt.split(/\s*(?:->|→|=|⟶)\s*/); if (lados.length !== 2) throw Error('Separa reactivos y productos con «->» o «=»');
    const esp = lados.map(l => l.split(/\s*\+\s*/).map(s => s.trim()).filter(Boolean)); if (!esp[0].length || !esp[1].length) throw Error('Faltan reactivos o productos');
    const todas = [...esp[0], ...esp[1]], comp = todas.map(s => parsear(s.replace(/^\d+/, ''))), elems = [...new Set(comp.flatMap(Object.keys))], nr = esp[0].length;
    for (const el of elems) { const iz = comp.slice(0, nr).some(c => c[el]), de = comp.slice(nr).some(c => c[el]); if (!iz || !de) throw Error(`El elemento ${el} solo aparece en un lado de la ecuación`); }
    const n = todas.length, A = elems.map(el => comp.map((c, j) => F(BigInt((c[el] || 0) * (j < nr ? 1 : -1)))));
    let fila = 0; const piv = [];
    for (let col = 0; col < n && fila < A.length; col++) {
      const p = A.findIndex((r, i) => i >= fila && r[col][0] !== 0n); if (p < 0) continue;
      [A[fila], A[p]] = [A[p], A[fila]]; const pv = A[fila][col]; A[fila] = A[fila].map(x => fdiv(x, pv));
      for (let i = 0; i < A.length; i++) if (i !== fila && A[i][col][0] !== 0n) { const k = A[i][col]; A[i] = A[i].map((x, j) => fsub(x, fmul(k, A[fila][j]))); }
      piv.push(col); fila++;
    }
    const libres = [...Array(n).keys()].filter(c => !piv.includes(c));
    if (!libres.length) throw Error('Esta ecuación no se puede ajustar: revisa las fórmulas');
    if (libres.length > 1) throw Error('La ecuación admite varios ajustes independientes: probablemente son dos reacciones juntas');
    const L = libres[0], x = Array(n).fill(null); x[L] = F(1n); piv.forEach((c, i) => { x[c] = F(-A[i][L][0], A[i][L][1]); });
    let mcm = 1n; x.forEach(v => { mcm = mcm * v[1] / gcd(mcm, v[1]); });
    let ent = x.map(v => v[0] * (mcm / v[1])); if (ent.some(v => v < 0n) && ent.some(v => v > 0n)) throw Error('No hay un ajuste con coeficientes positivos: revisa reactivos y productos');
    if (ent[0] < 0n) ent = ent.map(v => -v); const g = ent.reduce((a, b) => gcd(a, b)); ent = ent.map(v => v / g);
    const fsp = s => s.replace(/^\d+/, '').replace(/(\d+)/g, '<sub>$1</sub>'), lado = (arr, off) => arr.map((s, i) => (ent[off + i] > 1n ? `<b>${ent[off + i]}</b> ` : '') + fsp(s)).join(' + ');
    const cuenta = elems.map(el => { let i = 0, d = 0; comp.forEach((c, j) => { const v = (c[el] || 0) * Number(ent[j]); if (j < nr) i += v; else d += v; }); return `<tr><td><strong>${el}</strong></td><td>${i}</td><td>${d}</td><td>✓</td></tr>`; }).join('');
    return `<div class="eq">${lado(esp[0], 0)} → ${lado(esp[1], nr)}</div><p class="sub">Comprobación: mismos átomos de cada elemento a ambos lados.</p><div class="tabla-scroll"><table class="tabla"><thead><tr><th>Elemento</th><th>Reactivos</th><th>Productos</th><th></th></tr></thead><tbody>${cuenta}</tbody></table></div>`;
  });

  /* ---------- Configuración electrónica ---------- */
  const ORDEN = ['1s', '2s', '2p', '3s', '3p', '4s', '3d', '4p', '5s', '4d', '5p', '6s', '4f', '5d', '6p', '7s', '5f', '6d', '7p'], CAP = { s: 2, p: 6, d: 10, f: 14 };
  herramienta('ce', v => {
    v = v.trim(); const e = /^\d+$/.test(v) ? ELS[+v - 1] : BY[v.charAt(0).toUpperCase() + v.slice(1).toLowerCase()] || ELS.find(x => x.slug === v.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''));
    if (!e) throw Error('Escribe un número atómico (1–118), un símbolo (Fe) o un nombre (hierro).');
    let r = e.z; const auf = [];
    for (const o of ORDEN) { if (r <= 0) break; const k = Math.min(r, CAP[o[1]]); auf.push(o + '<sup>' + k + '</sup>'); r -= k; }
    const expandir = c => c.replace(/\[(\w+)\]/, (m, g) => expandir(BY[g].conf) + ' ');
    const mapa = t => { const o = {}; t.replace(/(\d[spdf])(\d+)/g, (m, k, n) => { o[k] = +n; }); return JSON.stringify(Object.keys(o).sort().map(k => k + o[k])); };
    const excepcion = mapa(expandir(e.conf)) !== mapa(auf.join(' ').replace(/<\/?sup>/g, ''));
    return `<p><strong>${e.n} (${e.s}, Z = ${e.z})</strong></p><p>Según el diagrama de Moeller (orden de llenado):</p><div class="eq">${auf.join(' ')}</div>
      <p style="margin-top:12px">Configuración real abreviada (PubChem):</p><div class="eq">${e.conf.replace(/([spdf])(\d+)/g, '$1<sup>$2</sup>')}</div>
      <p class="sub" style="margin-top:12px">Electrones por capa: ${e.capas.join(' · ')}. ${excepcion ? '⚠️ Este elemento es una <strong>excepción</strong> a la regla de llenado: su configuración real no coincide con el diagrama de Moeller.' : ''}</p>
      <p><button class="btn" type="button" data-abrir="${e.s}">Ver su historia y su átomo</button></p>`;
  });
})();
