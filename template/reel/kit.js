// Mesin Reel 3D @ipadevpro: semua gambar adalah fungsi waktu t (detik), jadi render selalu sama.
import * as THREE from 'three';
export { THREE };
export const W = 1080, H = 1920;
export const WARNA = { krem: 0xFFF6E3, navy: 0x1B2A5E, jingga: 0xF5A623, merah: 0xE4502B, hijau: 0x2E9E6B };

export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const smooth = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const p = (t, a, b) => smooth((t - a) / (b - a));            // progres halus 0..1 dari detik a ke b
export const mix = (a, b, k) => a + (b - a) * k;
export const pop = (t, a, d = .35) => { const k = clamp((t - a) / d); return k <= 0 ? 0 : 1 + 2.2 * Math.pow(k - 1, 3) + 1.2 * Math.pow(k - 1, 2); };
export function acak(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let x = Math.imul(seed ^ seed >>> 15, 1 | seed); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }

export const bahan = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: .62, metalness: 0, ...o });
export function mesh(geo, mat, x = 0, y = 0, z = 0) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; return m; }

// Kamera: daftar [detik, [posisi], [target], fov]; di antara dua kunci, bergerak halus.
export function kamera(cam, kunci, t) {
  let i = 0; while (i < kunci.length - 1 && t >= kunci[i + 1][0]) i++;
  const a = kunci[i], b = kunci[Math.min(i + 1, kunci.length - 1)];
  const k = b === a ? 0 : smooth((t - a[0]) / (b[0] - a[0]));
  const v = (u, w) => u.map((n, j) => mix(n, w[j], k));
  cam.position.set(...v(a[1], b[1])); cam.fov = mix(a[3] ?? 30, b[3] ?? 30, k);
  cam.updateProjectionMatrix(); cam.lookAt(...v(a[2], b[2]));
}

// Wajah maskot: grup mata + mulut menghadap +z. mood 1 = senang, 0 = cemas.
export function wajah(s = 1) {
  const g = new THREE.Group(), putih = bahan(0xffffff, { roughness: .25 }), tinta = bahan(0x1B1B1F, { roughness: .3 });
  const pupil = [];
  for (const x of [-.2, .2]) { g.add(mesh(new THREE.SphereGeometry(.17, 32, 24), putih, x, .1, 0)); const q = mesh(new THREE.SphereGeometry(.085, 24, 18), tinta, x, .1, .12); pupil.push([q, x]); g.add(q); }
  const mulut = up => mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(new THREE.Vector3(-.15, -.2, .08), new THREE.Vector3(0, -.2 + (up ? -.13 : .13), .12), new THREE.Vector3(.15, -.2, .08)), 16, .026, 8), tinta);
  const senang = mulut(true), cemas = mulut(false); g.add(senang, cemas); g.scale.setScalar(s);
  g.userData.set = (t, mood, lx = 0, ly = 0) => {
    senang.visible = mood > .5; cemas.visible = !senang.visible;
    const kedip = (t % 2.9) < .12 ? .12 : 1;
    pupil.forEach(([q, x]) => { q.position.set(x + lx * .06, .1 + ly * .06, .12); q.scale.y = kedip; });
  };
  return g;
}

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
export function subtitle(kata) {               // kelompok pendek, putus di tanda baca
  const g = []; let k = [];
  for (const w of kata) { k.push(w); if (k.length >= 4 || /[.,!?]$/.test(w.text)) { g.push(k); k = []; } }
  if (k.length) g.push(k); return g;
}

export async function mulai({ data, adegan }) {
  document.head.insertAdjacentHTML('beforeend', `<style>
@font-face{font-family:PJS;font-weight:800;src:url(/node_modules/@fontsource/plus-jakarta-sans/files/plus-jakarta-sans-latin-800-normal.woff2)}
@font-face{font-family:PJS;font-weight:600;src:url(/node_modules/@fontsource/plus-jakarta-sans/files/plus-jakarta-sans-latin-600-normal.woff2)}
@font-face{font-family:Cav;font-weight:700;src:url(/node_modules/@fontsource/caveat/files/caveat-latin-700-normal.woff2)}
*{box-sizing:border-box;margin:0}body{width:${W}px;height:${H}px;overflow:hidden;font-family:PJS;color:#1B2A5E;background:#FFF6E3}
#kertas{position:absolute;inset:0;background-image:linear-gradient(#1b2a5e12 2px,transparent 2px),linear-gradient(90deg,#1b2a5e12 2px,transparent 2px);background-size:54px 54px}
#kertas:after{content:"";position:absolute;left:84px;top:0;bottom:0;width:3px;background:#E4502B66}
canvas{position:absolute;inset:0}
#seri{position:absolute;left:112px;top:236px;background:#1B2A5E;color:#FFF6E3;font-weight:800;font-size:34px;padding:12px 24px;border-radius:14px;transform:rotate(-2deg)}
#judul{position:absolute;left:112px;top:322px;width:800px;font-weight:800;font-size:70px;line-height:1.08;letter-spacing:-.03em}
#judul b{background:linear-gradient(transparent 58%,#F5A623 58%,#F5A623 92%,transparent 92%)}
#sub{position:absolute;left:112px;width:738px;top:1300px;text-align:center;font-weight:800;font-size:56px;line-height:1.2;letter-spacing:-.02em;text-shadow:-5px -5px 0 #FFF6E3,-5px 0px 0 #FFF6E3,-5px 5px 0 #FFF6E3,0px -5px 0 #FFF6E3,0px 5px 0 #FFF6E3,5px -5px 0 #FFF6E3,5px 0px 0 #FFF6E3,5px 5px 0 #FFF6E3}
#sub span{padding:0 .06em;opacity:.38}#sub span.s{opacity:1}#sub span.k{opacity:1;background:linear-gradient(transparent 55%,#F5A623 55%,#F5A623 94%,transparent 94%)}
#akun{position:absolute;left:112px;top:1462px;font-weight:600;font-size:26px;opacity:.6}
.cat{position:absolute;font-family:Cav;font-weight:700;font-size:74px;line-height:1;white-space:pre-line;text-shadow:-5px -5px 0 #FFF6E3,-5px 0px 0 #FFF6E3,-5px 5px 0 #FFF6E3,0px -5px 0 #FFF6E3,0px 5px 0 #FFF6E3,5px -5px 0 #FFF6E3,5px 0px 0 #FFF6E3,5px 5px 0 #FFF6E3}
.kartu{position:absolute;left:112px;width:738px;background:#fffdf6;border-radius:36px;padding:44px 48px;box-shadow:0 24px 60px -20px #1b2a5e55;font-weight:800}
</style>`);
  document.body.innerHTML = `<div id=kertas></div><canvas width=${W} height=${H}></canvas><div id=seri></div><div id=judul></div><div id=hud></div><div id=sub></div><div id=akun>@ipadevpro · ilustrasi disederhanakan</div>`;
  document.getElementById('seri').textContent = data.seri; document.getElementById('judul').innerHTML = data.judul;
  await Promise.all(['800 40px PJS', '600 40px PJS', '700 40px Cav'].map(f => document.fonts.load(f)));
  const r = new THREE.WebGLRenderer({ canvas: document.querySelector('canvas'), antialias: true, alpha: true, preserveDrawingBuffer: true });
  r.setSize(W, H, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.localClippingEnabled = true;
  r.toneMapping = THREE.NeutralToneMapping;
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(30, W / H, .1, 200);
  scene.add(new THREE.HemisphereLight(0xffffff, 0xf2d9b8, 2.1));
  const sun = new THREE.DirectionalLight(0xffffff, 2.3); sun.position.set(-5, 9, 10); sun.castShadow = true;
  sun.shadow.mapSize.set(1024, 1024); sun.shadow.radius = 5; sun.shadow.bias = -.0006; sun.shadow.normalBias = .03;
  Object.assign(sun.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9 }); scene.add(sun);
  const hud = document.getElementById('hud'), sub = document.getElementById('sub'), grup = subtitle(data.kata);
  // HUD: catatan tulisan tangan [mulai, selesai, x, y, warna, teks, putar]
  const catatan = daftar => t => daftar.filter(c => t >= c[0] && t < c[1]).map(([a, b, x, y, w, s, rot = -3]) =>
    `<div class=cat style="left:${x}px;top:${y}px;color:${w};transform:rotate(${rot}deg) scale(${pop(t, a)});opacity:${1 - p(t, b - .2, b)}">${esc(s)}</div>`).join('');
  const gambar = adegan({ scene, cam, catatan, renderer: r });
  window.durasi = data.durasi;
  window.renderAt = t => {
    hud.innerHTML = gambar(t) || '';
    const g = grup.find((g, i) => t >= g[0].start - .05 && t < (grup[i + 1]?.[0].start ?? g.at(-1).end + .4) - .05);
    sub.innerHTML = g && !(data.tanpaSub || []).some(([a, b]) => t >= a && t < b) ? g.map(w => `<span class="${t >= w.start ? 's' : ''} ${t >= w.start && t < w.end + .04 ? 'k' : ''}">${esc(w.text)}</span>`).join(' ') : '';
    r.render(scene, cam); r.getContext().finish();
  };
  window.siap = true;
}
