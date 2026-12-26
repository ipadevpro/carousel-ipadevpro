import { THREE, mulai, kamera, bahan, mesh, wajah, acak, p, pop, mix, clamp } from 'kit';
const kata = await (await fetch('/reel/kata.json')).json();
const V = (x, y, z = 0) => new THREE.Vector3(x, y, z);

function adegan({ scene, cam, catatan }) {
  const iris = new THREE.Plane(V(0, 0, -1), 9);                    // membuang bagian z > konstanta
  const kulit = bahan(0xF2BE9A, { clippingPlanes: [iris], side: 2 }), kulitTua = bahan(0xE9A67F, { clippingPlanes: [iris], side: 2 });
  const daging = bahan(0xE98C86), lapis = bahan(0xF9CDB8, { side: 2, roughness: .45 });

  // --- daun telinga (dibuat menghadap +z lalu diputar menghadap -x) ---
  const telinga = new THREE.Group();
  const luar = new THREE.CatmullRomCurve3([[.9, .9], [.95, 2], [.3, 2.9], [-.8, 3.2], [-1.9, 2.6], [-2.4, 1.4], [-2.2, 0], [-1.5, -1.2], [-.95, -2.2], [-.1, -2.75], [.6, -2.3], [.75, -1.3], [1.05, -.6], [1.15, .2]].map(a => V(...a)), true);
  const bentuk = new THREE.Shape(luar.getPoints(120).map(q => new THREE.Vector2(q.x, q.y)));
  const lubang = new THREE.Path(); lubang.absellipse(-.05, 0, .82, .95, 0, Math.PI * 2, true); bentuk.holes.push(lubang);
  telinga.add(mesh(new THREE.ExtrudeGeometry(bentuk, { depth: .3, bevelEnabled: true, bevelSize: .1, bevelThickness: .12, bevelSegments: 6, curveSegments: 40 }), kulit, 0, 0, .05));
  const pipa = (pts, r, m = kulit) => telinga.add(mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(a => V(...a))), 90, r, 18), m));
  pipa([[.35, .75, .45], [.85, 1.5, .6], [.65, 2.5, .62], [-.3, 3.05, .62], [-1.35, 2.85, .62], [-2.15, 1.85, .62], [-2.25, .5, .6], [-1.85, -.65, .55], [-1.3, -1.6, .45]], .27);
  pipa([[-.45, 2.2, .42], [-1.15, 1.7, .5], [-1.4, .7, .52], [-1.25, -.4, .5], [-.7, -1.15, .5], [.1, -1.35, .46]], .24, kulitTua);
  const tragus = mesh(new THREE.SphereGeometry(.42, 32, 24), kulit, 1.0, -.1, .42); tragus.scale.set(.7, 1.1, .8); telinga.add(tragus);
  telinga.rotation.y = -Math.PI / 2; scene.add(telinga);
  const s2 = new THREE.Shape(); s2.absellipse(-.5, .15, 3.1, 3.75, 0, Math.PI * 2); const l2 = new THREE.Path(); l2.absarc(0, 0, .98, 0, Math.PI * 2, true); s2.holes.push(l2);
  const pipi2 = mesh(new THREE.ExtrudeGeometry(s2, { depth: .2, bevelEnabled: false, curveSegments: 60 }), bahan(0xF6CDAE, { clippingPlanes: [iris], side: 2 })); pipi2.rotation.y = -Math.PI / 2; pipi2.position.x = .2; scene.add(pipi2);
  const gelap = mesh(new THREE.CircleGeometry(1.05, 48), bahan(0x7A4032), .45, 0, 0); gelap.rotation.y = -Math.PI / 2; scene.add(gelap);

  // --- liang telinga dibelah memanjang: balok setengah dengan alur setengah lingkaran ---
  const r = 1, P = 5.6, T = 2.15;
  const penampang = new THREE.Shape(); penampang.moveTo(0, -r); penampang.lineTo(0, -T); penampang.lineTo(1.9, -T); penampang.lineTo(1.9, T); penampang.lineTo(0, T); penampang.lineTo(0, r);
  penampang.absarc(0, 0, r, Math.PI / 2, -Math.PI / 2, true);
  const blok = mesh(new THREE.ExtrudeGeometry(penampang, { depth: P, bevelEnabled: false, curveSegments: 40 }), daging, .2, 0, 0); blok.rotation.y = Math.PI / 2;
  const belah = new THREE.Group(); belah.add(blok);
  // lapisan kulit di dalam alur + tepi irisan
  const pelapis = mesh(new THREE.CylinderGeometry(r - .01, r - .01, P, 60, 1, true, Math.PI / 2, Math.PI), lapis, .2 + P / 2, 0, 0); pelapis.rotation.z = Math.PI / 2; belah.add(pelapis);
  for (const s of [1, -1]) { const tepi = mesh(new THREE.BoxGeometry(P, .13, .06), bahan(0xF9CDB8), .2 + P / 2, s * (r + .06), .02); belah.add(tepi); }
  const gendang = mesh(new THREE.CylinderGeometry(r * .99, r * .99, .1, 60, 1, false, Math.PI / 2, Math.PI), bahan(0xF4EDE4, { roughness: .3, side: 2 }), .2 + P - .1, 0, 0); gendang.rotation.z = Math.PI / 2; belah.add(gendang);
  scene.add(belah);

  // --- panah "kulit bergeser" ---
  const panah = [...Array(7)].map((_, i) => { const m = mesh(new THREE.ConeGeometry(.13, .3, 24), bahan(0x2E9E6B), 0, -1.45, .16); m.rotation.z = Math.PI / 2; scene.add(m); return m; });

  // --- serumen (tokoh) ---
  const buatLilin = (R, seed) => { const g = new THREE.SphereGeometry(R, 56, 40), q = g.attributes.position, v = V(0, 0), f = seed * 1.7;
    for (let i = 0; i < q.count; i++) { v.fromBufferAttribute(q, i); const n = v.clone().normalize(); v.multiplyScalar(1 + .07 * Math.sin(n.x * 4 + f) * Math.cos(n.y * 5 + f) + .05 * Math.sin(n.z * 6 + f)); q.setXYZ(i, v.x, v.y, v.z); }
    g.computeVertexNormals(); return g; };
  const bLilin = bahan(0xF0A92C, { roughness: .28 }), warnaMuda = new THREE.Color(0xF0A92C), warnaPadat = new THREE.Color(0x9A5A14);
  const tokoh = new THREE.Group(), badan = mesh(buatLilin(.62, 1), bLilin), muka = wajah(1.05); muka.position.z = .56; tokoh.add(badan, muka); scene.add(tokoh);
  const rnd = acak(7), kecil = [...Array(9)].map((_, i) => { const m = mesh(buatLilin(.13 + rnd() * .1, i + 3), bahan(0xF4BC4E, { roughness: .3 }), .9 + i * .52, -.84 + rnd() * .06, -.35 + rnd() * .2); m.scale.y = .6; scene.add(m); return m; });

  // --- debu ---
  const debu = [...Array(26)].map((_, i) => { const m = mesh(new THREE.DodecahedronGeometry(.05 + rnd() * .05, 0), bahan(0x6F7A8C), 0, 0, 0); scene.add(m); const a = rnd() * 6.28, b = (rnd() - .5) * 1.5;
    return { m, mulai: 8.75 + rnd() * 1.1, dari: V(-1.8 - rnd() * 2, (rnd() - .5) * 1.1, .2 + rnd() * .5), arah: V(Math.cos(a) * Math.cos(b), Math.sin(a) * Math.cos(b), .25 + Math.abs(Math.sin(b)) * .6).normalize().multiplyScalar(.64) }; });

  // --- cotton bud ---
  const bud = new THREE.Group(), gagang = mesh(new THREE.CylinderGeometry(.11, .11, 6, 24), bahan(0x6FB7E9, { roughness: .35 }), -3.4, 0, 0); gagang.rotation.z = Math.PI / 2;
  const kapas = mesh(new THREE.CapsuleGeometry(.34, .5, 12, 32), bahan(0xffffff, { roughness: .95 }), -.6, 0, 0); kapas.rotation.z = Math.PI / 2; bud.add(gagang, kapas); scene.add(bud);
  // --- kain ---
  const gk = new THREE.BoxGeometry(.5, 1.9, 1.7, 6, 24, 24), qk = gk.attributes.position; for (let i = 0; i < qk.count; i++) qk.setX(i, qk.getX(i) + .13 * Math.sin(qk.getY(i) * 5) * Math.cos(qk.getZ(i) * 4)); gk.computeVertexNormals();
  const kain = mesh(gk, bahan(0x4FB3A5, { roughness: .95 })); scene.add(kain);

  const depan = [[-27, 1.6, 9.5], [0, .45, .25], 30], sisi = [[.6, 3.2, 35], [1.75, .75, 0], 26];
  const notes = catatan([
    [3.7, 5.2, 118, 560, '#2E9E6B', 'bukan jorok!'],
    [5.6, 8.6, 118, 560, '#E4502B', 'serumen = lilin alami'],
    [9.3, 11.6, 118, 560, '#1B2A5E', 'debu? ketangkap!'],
    [12.6, 15.6, 118, 560, '#2E9E6B', 'kulit bergeser keluar'],
    [17.4, 19.3, 118, 560, '#2E9E6B', 'keluar sendiri, dadah!'],
    [22.2, 24.1, 118, 560, '#E4502B', 'malah masuk!'],
    [24.3, 26.7, 118, 560, '#E4502B', 'memadat, terasa penuh'],
    [28.0, 30.4, 118, 560, '#2E9E6B', 'cukup bagian luar'],
  ]);
  return t => {
    const tutup = Math.max(1 - p(t, 3.0, 4.2), p(t, 26.5, 27.3));       // 1 = telinga utuh, 0 = terbelah
    iris.constant = mix(-.02, 3.4, tutup); const belahAda = tutup < .98; belah.visible = belahAda; gelap.visible = !belahAda;
    kamera(cam, [[0, [-23, 1.4, 8], [0, .45, .2], 30], [2.95, ...depan], [4.6, ...sisi], [5.4, ...sisi], [6.4, [2.2, 2, 26], [2.6, .75, 0], 26], [8.5, [2.4, 2, 26], [2.5, .75, 0], 26], [9.2, ...sisi], [19.3, ...sisi], [23.4, ...sisi], [24.6, [3.6, 2, 26], [3.4, .75, 0], 26], [26.5, [3.7, 2, 24], [3.6, .75, 0], 26], [27.4, ...depan], [40, [-24, 1.4, 9], [0, .45, .25], 30]], t);

    // tokoh lilin: babak 1 berjalan keluar, babak 2 terdorong ke dalam
    const babak2 = t >= 19.3, dorong = p(t, 21.5, 23.5), padat = p(t, 23.7, 24.9);
    const x1 = mix(2.9, -2.6, Math.pow(clamp((t - 13) / 6.1), 1.6));
    tokoh.visible = t > 3.1 && t < 26.8;
    const x = babak2 ? mix(2.6, 4.75, dorong) : x1, muncul = babak2 ? pop(t, 19.35) : pop(t, 3.3);
    tokoh.position.set(x, -.12 + (babak2 ? 0 : .06 * Math.abs(Math.sin(t * 5)) * p(t, 13, 14)), .1);
    tokoh.scale.set(muncul * mix(1, .84, padat), muncul * mix(1, 1.32, padat), muncul);
    tokoh.rotation.z = babak2 ? 0 : .1 * Math.sin(t * 5) * p(t, 13, 14);
    bLilin.color.lerpColors(warnaMuda, warnaPadat, babak2 ? padat : 0);
    muka.userData.set(t, babak2 && t > 20.4 ? 0 : 1, babak2 ? -1 : (t < 11.6 && t > 8.8 ? -1 : 0), 0);
    kecil.forEach((m, i) => { m.visible = belahAda; m.position.x = 5.2 - ((i * .62 + 5 - Math.max(0, Math.min(t, 19.3) - 12) * .28 + 60) % 5) ; m.position.x = 5.1 - (((5.1 - m.position.x) % 4.9) + 4.9) % 4.9; });

    debu.forEach(({ m, mulai, dari, arah }) => { const k = p(t, mulai, mulai + .8); m.visible = t > mulai && t < 19.3; m.position.lerpVectors(dari, tokoh.position.clone().add(arah), k); m.rotation.set(t * 3 * (1 - k), k * 4, 0); });
    panah.forEach((m, i) => { const u = ((i - (t - 12) * 1.1) % 7 + 7) % 7; m.position.x = .5 + u * .76; m.visible = t > 12 && t < 19.2; m.scale.setScalar(p(t, 12, 12.5) * Math.sin(Math.PI * clamp(u / 6.6 + .06))); });

    // cotton bud
    if (t < 3.6) { bud.visible = true; bud.position.set(mix(-3.3, -1.0, p(t, 0, 1.5)) - 4 * p(t, 2.7, 3.5) + (t > 1.5 && t < 2.6 ? .1 * Math.sin(t * 26) : 0), .05, .1); bud.rotation.set(0, .32, .1); }
    else { bud.visible = t > 19.7 && t < 26.8; bud.rotation.set(t * 5 * (dorong > 0 && dorong < 1), 0, 0); bud.position.set(mix(mix(-3.5, 1.95, p(t, 19.8, 21.5)), 4.12, dorong), -.08, .1); }
    // kain mengelap bagian luar
    const ka = (t - 27.4) * 2.6; kain.visible = t > 27.2 && t < 30.6; kain.position.set(-1.0 - 5 * (1 - p(t, 27.2, 27.9)) - 5 * p(t, 30.1, 30.6), .3 + 1.7 * Math.cos(ka), .5 + 1.25 * Math.sin(ka)); kain.rotation.x = .3 * Math.sin(ka);

    let h = notes(t);
    if (t > 1.8 && t < 3.0) h += `<svg style="position:absolute;left:230px;top:620px;opacity:${1 - p(t, 2.8, 3)};transform:scale(${pop(t, 1.84, .25)})" width=560 height=560 viewBox="0 0 100 100"><circle cx=50 cy=50 r=43 fill=none stroke=#E4502B stroke-width=9 /><path d="M20 20L80 80" stroke=#E4502B stroke-width=9 /></svg>`;
    if (t > 30.5 && t < 35.5) { const li = (a, s) => `<div style="display:flex;gap:22px;align-items:center;margin-top:26px;font-size:50px;opacity:${p(t, a, a + .25)}"><i style="flex:none;width:26px;height:26px;border-radius:50%;background:#E4502B"></i>${s}</div>`;
      h += `<div class=kartu style="top:600px;transform:translateY(${(1 - pop(t, 30.45)) * 90}px);opacity:${p(t, 30.45, 30.7) * (1 - p(t, 35.3, 35.5))}"><div style="font-size:38px;opacity:.65">Ke dokter kalau:</div>${li(30.68, 'Nyeri')}${li(31.44, 'Keluar cairan')}${li(32.8, 'Pendengaran berkurang')}</div>`; }
    if (t >= 35.45) h += `<div class=kartu style="top:640px;background:#1B2A5E;color:#FFF6E3;transform:rotate(-2deg) scale(${pop(t, 35.45)})"><div style="font-size:62px;line-height:1.15">Kirim ke yang masih suka ngorek telinga anaknya.</div></div>`;
    return h;
  };
}
await mulai({ data: { seri: 'Jangan Dulu!', judul: 'Kotoran telinga banyak? <b>Jangan dikorek.</b>', kata, durasi: 39, tanpaSub: [[35.45, 40]] }, adegan });
