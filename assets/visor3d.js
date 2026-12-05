// Visor 3D bajo demanda: solo para elementos .visor[data-tipo]. Cada visor crea su propio renderer
// cuando entra en pantalla, se pausa cuando sale y en móvil se limita a 30 fps.
import * as THREE from '/assets/vendor/three.module.min.js';

const reducir = matchMedia('(prefers-reduced-motion: reduce)').matches;
const movil = matchMedia('(max-width: 900px), (pointer: coarse)').matches;
const CPK = { H: 0xf4f6fa, C: 0x3d4654, N: 0x2f5fe0, O: 0xe5352b, F: 0x7ccf3c, Cl: 0x22b14c, S: 0xf2c80f, B: 0xf0a08c, Na: 0x8e5bd8, P: 0xff8000 };
const RAD = { H: 0.22, C: 0.34, N: 0.33, O: 0.32, F: 0.3, Cl: 0.42, S: 0.42, B: 0.3, Na: 0.5, P: 0.4 };
function rng(seed) { let s = seed % 2147483647 || 1; return () => (s = s * 16807 % 2147483647) / 2147483647; }
let G = null;
function geos() {
  if (G) return G;
  return G = { esf: new THREE.SphereGeometry(1, movil ? 18 : 28, movil ? 14 : 20), cil: new THREE.CylinderGeometry(1, 1, 1, movil ? 10 : 14), anillo: new THREE.TorusGeometry(1, 0.008, 8, 120) };
}

function atomo(capas, color) {
  const g = new THREE.Group(), z = capas.reduce((a, b) => a + b, 0) || 1, Gm = geos();
  const nuc = new THREE.Group(); g.add(nuc);
  const pro = new THREE.MeshStandardMaterial({ color: 0xff7a6b, roughness: .35, metalness: .05 }), neu = new THREE.MeshStandardMaterial({ color: 0x9fb4c4, roughness: .4 });
  const r = rng(z * 97 + 13), nN = Math.min(z * 2, movil ? 28 : 46), rn = 0.07 + 0.11 * Math.cbrt(nN / 46);
  for (let i = 0; i < nN; i++) {
    const m = new THREE.Mesh(Gm.esf, i % 2 ? neu : pro), u = r() * 2 - 1, t = r() * 6.283, d = rn * Math.cbrt(r());
    m.position.set(d * Math.sqrt(1 - u * u) * Math.cos(t), d * Math.sqrt(1 - u * u) * Math.sin(t), d * u); m.scale.setScalar(0.046); nuc.add(m);
  }
  const halo = new THREE.Mesh(Gm.esf, new THREE.MeshBasicMaterial({ color: new THREE.Color(color || '#10b5ae'), transparent: true, opacity: .22, depthWrite: false })); halo.scale.setScalar(rn + .1); nuc.add(halo);
  const n = capas.length, orb = [], total = Math.max(1, z);
  const eMat = new THREE.MeshStandardMaterial({ color: 0x0e6ea3, emissive: 0x0e6ea3, emissiveIntensity: .45, roughness: .3 });
  const inst = new THREE.InstancedMesh(Gm.esf, eMat, total); g.add(inst);
  capas.forEach((ne, k) => {
    const rad = 0.3 + 0.66 * (n === 1 ? 0.5 : k / (n - 1)), piv = new THREE.Group(); piv.rotation.set(r() * Math.PI, r() * Math.PI, 0); g.add(piv);
    const an = new THREE.Mesh(Gm.anillo, new THREE.MeshBasicMaterial({ color: k % 2 ? 0x10b5ae : 0x0e6ea3, transparent: true, opacity: .55 })); an.scale.setScalar(rad); piv.add(an);
    orb.push({ piv, rad, ne, vel: (0.9 - k * 0.08) * (k % 2 ? -1 : 1), fase: r() * 6 });
  });
  const tmp = new THREE.Object3D(), v = new THREE.Vector3();
  g.userData.anim = t => {
    nuc.rotation.y = t * .4; nuc.rotation.x = t * .25; let i = 0;
    for (const o of orb) for (let e = 0; e < o.ne; e++) {
      const a = o.fase + t * o.vel + e / o.ne * 6.283;
      v.set(Math.cos(a) * o.rad, Math.sin(a) * o.rad, 0).applyEuler(o.piv.rotation);
      tmp.position.copy(v); tmp.scale.setScalar(0.03); tmp.updateMatrix(); inst.setMatrixAt(i++, tmp.matrix);
    }
    inst.instanceMatrix.needsUpdate = true;
  };
  g.userData.anim(0); return g;
}

function molecula(m) {
  const g = new THREE.Group(), Gm = geos(), P = m.atomos.map(a => new THREE.Vector3(...a.p));
  const c = P.reduce((a, b) => a.add(b), new THREE.Vector3()).multiplyScalar(1 / P.length); P.forEach(p => p.sub(c));
  const k = 1 / Math.max(...P.map(p => p.length() + .5)), mats = {};
  m.atomos.forEach((a, i) => {
    const mat = mats[a.e] || (mats[a.e] = new THREE.MeshStandardMaterial({ color: CPK[a.e] ?? 0xff66cc, roughness: .28, metalness: .08 }));
    const s = new THREE.Mesh(Gm.esf, mat); s.position.copy(P[i]).multiplyScalar(k); s.scale.setScalar((RAD[a.e] || .38) * k * (m.atomos.length > 20 ? .8 : 1)); g.add(s);
  });
  const enl = new THREE.MeshStandardMaterial({ color: 0xb7c6d2, roughness: .35, metalness: .2 }), ion = new THREE.MeshBasicMaterial({ color: 0x8aa3b5, transparent: true, opacity: .55 });
  const up = new THREE.Vector3(0, 1, 0);
  m.enlaces.forEach(([i, j, o]) => {
    const a = P[i].clone().multiplyScalar(k), b = P[j].clone().multiplyScalar(k), d = b.clone().sub(a), L = d.length(), mid = a.clone().add(b).multiplyScalar(.5);
    const q = new THREE.Quaternion().setFromUnitVectors(up, d.clone().normalize());
    const perp = new THREE.Vector3(0, 0, 1).cross(d).normalize(); if (perp.lengthSq() < 1e-6) perp.set(1, 0, 0);
    const n = o === 0 ? 1 : o, off = .12 * k;
    for (let t = 0; t < n; t++) {
      const cyl = new THREE.Mesh(Gm.cil, o === 0 ? ion : enl); cyl.quaternion.copy(q); cyl.position.copy(mid).addScaledVector(perp, (t - (n - 1) / 2) * off);
      const rr = (o === 0 ? .018 : n > 1 ? .034 : .05) * k * 1.6; cyl.scale.set(rr, L, rr); g.add(cyl);
    }
  });
  g.userData.anim = () => {}; return g;
}

function crearVisor(el) {
  if (el.__v) return;
  const v = el.__v = { r: null, obj: null, drag: 0, dragX: 0, visible: false, t0: performance.now(), ultimo: 0 };
  const sc = new THREE.Scene(), cam = new THREE.PerspectiveCamera(32, 1, .1, 50); cam.position.set(0, 0, 4.2);
  sc.add(new THREE.HemisphereLight(0xffffff, 0xbfd7e3, 1.6));
  const key = new THREE.DirectionalLight(0xffffff, 2.2); key.position.set(3, 4, 5); sc.add(key);
  const rim = new THREE.DirectionalLight(0x7fe9e1, 1.1); rim.position.set(-4, -2, -3); sc.add(rim);
  function modelo() {
    if (v.obj) { sc.remove(v.obj); v.obj.traverse(o => o.material && !Array.isArray(o.material) && o.material.dispose()); }
    v.obj = el.dataset.tipo === 'mol' ? molecula((window.MOLS || {})[el.dataset.mol] || { atomos: [], enlaces: [] }) : atomo((el.dataset.capas || '1').split(',').map(Number), el.dataset.color);
    sc.add(v.obj);
  }
  function arrancar() {
    if (v.r) return;
    try {
      v.r = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' });
      v.r.setPixelRatio(Math.min(devicePixelRatio, movil ? 1.5 : 2)); v.r.toneMapping = THREE.ACESFilmicToneMapping;
      el.prepend(v.r.domElement); modelo(); tam(); el.classList.add('listo'); bucle();
    } catch (e) { v.r = null; }
  }
  function tam() { if (!v.r) return; const w = el.clientWidth, h = el.clientHeight; if (!w || !h) return; v.r.setSize(w, h, false); cam.aspect = w / h; cam.position.z = w < h ? 4.2 * (h / w) * .9 : 4.2; cam.updateProjectionMatrix(); }
  function bucle(ahora = performance.now()) {
    if (!v.r) return;
    requestAnimationFrame(bucle);
    if (!v.visible || document.hidden) return;
    if (movil && ahora - v.ultimo < 32) return; v.ultimo = ahora;
    const t = reducir ? 0 : (ahora - v.t0) / 1000;
    v.obj.rotation.y = v.drag + t * (el.dataset.tipo === 'mol' ? .3 : .12); v.obj.rotation.x = .3 + v.dragX;
    v.obj.userData.anim(t); v.r.render(sc, cam);
  }
  new ResizeObserver(tam).observe(el);
  new IntersectionObserver(([e]) => { v.visible = e.isIntersecting; if (v.visible) arrancar(); }).observe(el);
  new MutationObserver(() => { if (v.r) modelo(); }).observe(el, { attributes: true, attributeFilter: ['data-capas', 'data-mol', 'data-color'] });
  let x0 = null, y0 = 0;
  el.addEventListener('pointerdown', e => { x0 = e.clientX; y0 = e.clientY; el.setPointerCapture(e.pointerId); });
  el.addEventListener('pointermove', e => { if (x0 === null) return; v.drag += (e.clientX - x0) * .012; if (e.pointerType !== 'touch') v.dragX += (e.clientY - y0) * .01; x0 = e.clientX; y0 = e.clientY; });
  const fin = () => x0 = null; el.addEventListener('pointerup', fin); el.addEventListener('pointercancel', fin);
}

export function activar(raiz = document) { raiz.querySelectorAll('.visor[data-tipo]').forEach(crearVisor); }
activar();
