// NEUER LOOK (22.12., Bericht reports/Blockstadt Videos sichtbar verbessern.md) – nur mit FIGURSTIL.neu, in Folgen: B.neuerLook() statt B.Fg.zweiD().
//   Luft     Dunst in Himmelsfarbe (Ferne wird heller und ruhiger) + blaue Berührungsschatten in Ecken, 2D-Figuren bleiben klar davor
//   Sonne    fester Stand pro Ort statt Licht an der Kamera, echte Schatten; B.sonne(azimut, hoehe) stellt sie ein. Innenräume behalten ihr Raumlicht.
//   Laub     Bäume (O.baum) und Hecken (userData.laub) bekommen automatisch Blätter statt glatter Kugeln
//   gras()   Grasbüschel auf einer Fläche: gras(gruppe, { x0, x1, z0, z1, n, frei: (x, z) => true })
import { ShaderPass } from "three/addons/postprocessing/ShaderPass.js";
import * as Wt from "./welt.js";
const { THREE, scene, cam, composer, renderer, U, W, H } = Wt;
const zufall = (s = 5) => () => (s = (s * 16807) % 2147483647) / 2147483647;
export const LOOK = { azimut: 0.9, hoehe: 0.82, innen: false, dunst: 1, start: 16, dunstFarbe: null };

// ---------- Luft: Dunst + Berührungsschatten (vor der Farbabstufung) ----------
let PASS = null, A, F; const GRUND = new THREE.MeshBasicMaterial();
const ziel = () => new THREE.WebGLRenderTarget(4, 4, { depthTexture: new THREE.DepthTexture(4, 4, THREE.UnsignedIntType), minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
const luftBauen = () => { A = ziel(); F = ziel();
  PASS = new ShaderPass({ uniforms: { tDiffuse: { value: null }, tW: { value: null }, tF: { value: null }, uFog: { value: new THREE.Color() }, uPx: { value: new THREE.Vector2() }, uN: { value: 0.1 }, uS: { value: 16 }, uD: { value: 1 }, uNacht: { value: 0 }, uAO: { value: 1 } },
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `uniform sampler2D tDiffuse, tW, tF; uniform vec3 uFog; uniform vec2 uPx; uniform float uN, uS, uD, uNacht, uAO; varying vec2 vUv;
      float lin(float z){ float f = 3000.; return uN * f / (f - z * (f - uN)); } float wl(vec2 o){ return lin(texture2D(tW, vUv + o).x); }
      void main(){ vec4 c = texture2D(tDiffuse, vUv); float zw = texture2D(tW, vUv).x, zf = texture2D(tF, vUv).x, d0 = lin(zw); float fig = step(zf, zw) * step(zf, .99999);
        if (fig < .5 && zw < .99999) { float iz = 1. / d0, ao = 0., pr = clamp(1.7 / d0, .004, .10); vec2 asp = vec2(1., uPx.y / uPx.x);
          for (int i = 0; i < 28; i++) { float a = float(i) * .1122 + .2, r = pr * (.25 + .6 * fract(float(i) * .618 + .2)); vec2 q = vec2(cos(a), sin(a)) * asp * r; float e = ((1. / wl(q) + 1. / wl(-q)) * .5 - iz) / iz * d0; ao += smoothstep(.04, .7, e) * (1. - smoothstep(.8, 1.7, e)); } /* weiter entfernte Dinge (Stuhlbeine vor dem Boden) zählen nicht */
          c.rgb *= mix(vec3(1.), vec3(.34, .38, .54), clamp(ao / 28. * 1.5, 0., 1.) * uAO);
          c.rgb += uNacht * vec3(.006, .011, .032) * (1. - smoothstep(0., .12, dot(c.rgb, vec3(.33))));     // Nacht ist blau, nicht schwarz
          c.rgb = mix(c.rgb, uFog, (1. - exp(-max(d0 - uS, 0.) * .0042)) * .66 * uD); }
        c.rgb *= 1. - .2 * uNacht;     // Nacht etwas dunkler (Schnee)
        float hl = max(c.r, max(c.g, c.b)); if (hl > .5) c.rgb *= (.5 + .42 * (1. - exp(-(hl - .5) / .42))) / hl;     // Lichter weich begrenzen: nichts blendet (Jonathan 22.12.)
        gl_FragColor = c; }` });
  PASS.uniforms.tW.value = A.depthTexture; PASS.uniforms.tF.value = F.depthTexture; composer.insertPass(PASS, composer.passes.indexOf(Wt.grade));
  const malen = PASS.render.bind(PASS), nachtF = new THREE.Color(0.05, 0.075, 0.2), tagF = new THREE.Color(0.42, 0.60, 0.82), abendF = new THREE.Color(0.62, 0.36, 0.34);
  PASS.render = (r, ...rest) => { const w = Math.round(W * r.getPixelRatio()), h = Math.round(H * r.getPixelRatio()); if (A.width !== w || A.height !== h) { for (const z of [A, F]) z.setSize(w, h); PASS.uniforms.uPx.value.set(1 / w, 1 / h); }
    const m = cam.layers.mask, auto = r.shadowMap.autoUpdate, weg = durchsichtig(), bg = scene.background; r.shadowMap.autoUpdate = false; weg.forEach(o => (o.visible = false));
    scene.overrideMaterial = GRUND; cam.layers.set(0); r.setRenderTarget(A); r.clear(); r.render(scene, cam); scene.overrideMaterial = null; weg.forEach(o => (o.visible = true));
    cam.layers.set(1); r.setRenderTarget(F); r.clear(); r.render(scene, cam); cam.layers.mask = m; r.shadowMap.autoUpdate = auto; scene.background = bg;
    const u = PASS.uniforms, t = U.uTag.value, ab = U.uAbend.value; u.uN.value = cam.near; u.uS.value = LOOK.start; u.uD.value = LOOK.innen ? 0 : LOOK.dunst; u.uNacht.value = LOOK.innen ? 0 : 1 - t; u.uAO.value = LOOK.innen ? 0.7 : 1;
    if (LOOK.dunstFarbe) u.uFog.value.set(LOOK.dunstFarbe); else u.uFog.value.copy(nachtF).lerp(tagF, t).lerp(abendF, ab * 0.6); malen(r, ...rest); }; };
// Glas, Lichtkegel, Blätter usw. gehören nicht in das Tiefenbild (sonst Ränder um Lichtkegel)
const durchsichtig = () => { const l = []; const geh = (o) => { if (!o.visible) return; const m = o.material; if (m && o.layers.mask !== 2 && ((m.transparent ?? false) || m.alphaTest > 0 || m.isShaderMaterial && m.transparent)) l.push(o); for (const k of o.children) geh(k); }; geh(scene); return l; };

// ---------- Sonne: Richtung fest in der Welt, Schattenkarte auf ihr Raster eingerastet (sonst flimmern die Schattenränder) ----------
export const sonne = (azimut = 0.9, hoehe = 0.82) => { LOOK.azimut = azimut; LOOK.hoehe = hoehe; };
export const sonnenRichtung = () => ({ x: Math.sin(LOOK.azimut), z: Math.cos(LOOK.azimut), lang: Math.cos(LOOK.hoehe) / Math.sin(LOOK.hoehe) * 0.85 });
const RE = new THREE.Vector3(), OB = new THREE.Vector3(), DI = new THREE.Vector3(), Z0 = new THREE.Vector3();
export const lichtSetzen = (zielPunkt) => { const k = Wt.key; LOOK.start = Math.max(16, cam.position.distanceTo(zielPunkt) * 1.1); scene.fog.density = 0; k.castShadow = !LOOK.innen;
  if (LOOK.innen) return; const c = Math.cos(LOOK.hoehe); DI.set(Math.sin(LOOK.azimut) * c, Math.sin(LOOK.hoehe), Math.cos(LOOK.azimut) * c);
  RE.set(DI.z, 0, -DI.x).normalize(); OB.crossVectors(DI, RE).normalize(); const px = 80 / 2048, a = Math.round(zielPunkt.dot(RE) / px) * px, b = Math.round(zielPunkt.dot(OB) / px) * px, d = Math.round(zielPunkt.dot(DI));
  Z0.set(0, 0, 0).addScaledVector(RE, a).addScaledVector(OB, b).addScaledVector(DI, d); k.target.position.copy(Z0); k.position.copy(Z0).addScaledVector(DI, 120); };

// ---------- Laub: Blattkarten auf den Kugeln; Licht wie auf der runden Krone, deshalb weich statt fleckig ----------
let BLATT = null; const blattMat = () => { if (BLATT) return BLATT; const r = zufall(5), cv = document.createElement("canvas"); cv.width = cv.height = 128; const x = cv.getContext("2d"); x.fillStyle = "#fff";
  for (let i = 0; i < 15; i++) { const a = r() * 7, d = r() * 40; x.beginPath(); x.ellipse(64 + Math.cos(a) * d, 64 + Math.sin(a) * d, 20, 10, r() * 7, 0, 7); x.fill(); }
  const m = new THREE.MeshStandardMaterial({ alphaMap: new THREE.CanvasTexture(cv), alphaTest: 0.5, side: THREE.DoubleSide, roughness: 1 });
  m.onBeforeCompile = (S) => { S.vertexShader = S.vertexShader.replace("#include <common>", "#include <common>\nattribute vec3 aN;").replace("#include <beginnormal_vertex>", "vec3 objectNormal = aN;").replace("#include <defaultnormal_vertex>", "vec3 transformedNormal = normalize(normalMatrix * objectNormal);");
    S.fragmentShader = S.fragmentShader.replace("#include <normal_fragment_begin>", "vec3 normal = normalize(vNormal); vec3 nonPerturbedNormal = normal;").replace("#include <alphamap_fragment>", "diffuseColor.a *= texture2D(alphaMap, vAlphaMapUv).r; if (length(vViewPosition) < 7.) discard;"); };
  return (BLATT = m); };
// kugeln: [{ p: Vector3, r: Vector3 (Halbachsen), f: Color }]
const blaetter = (eltern, kugeln, je, saat) => { const r = zufall(saat), n = kugeln.length * je, geo = new THREE.PlaneGeometry(1, 1), aN = new Float32Array(n * 3); geo.setAttribute("aN", new THREE.InstancedBufferAttribute(aN, 3));
  const im = new THREE.InstancedMesh(geo, blattMat(), n), M = new THREE.Matrix4(), N = new THREE.Vector3(), P = new THREE.Vector3(), Q = new THREE.Quaternion(), Q2 = new THREE.Quaternion(), E = new THREE.Euler(), S = new THREE.Vector3(), Zv = new THREE.Vector3(0, 0, 1), C = new THREE.Color(), hell = new THREE.Color("#c8d84a"); let k = 0;
  let u = Infinity, o = -Infinity; for (const g of kugeln) { u = Math.min(u, g.p.y - g.r.y); o = Math.max(o, g.p.y + g.r.y); }
  for (const g of kugeln) for (let j = 0; j < je; j++) { const y = r() * 2 - 1, a = r() * 6.283, h = Math.sqrt(1 - y * y), R = (g.r.x + g.r.z) / 2; N.set(h * Math.cos(a), y, h * Math.sin(a)); P.set(N.x * g.r.x, N.y * g.r.y, N.z * g.r.z).multiplyScalar(0.97).add(g.p);
    Q.setFromUnitVectors(Zv, N).multiply(Q2.setFromEuler(E.set((r() - 0.5) * 1.1, (r() - 0.5) * 1.1, r() * 6))); const z = R * (0.42 + r() * 0.36); M.compose(P, Q, S.set(z, z, z)); im.setMatrixAt(k, M);
    N.y += 0.35; N.normalize(); aN[k * 3] = N.x; aN[k * 3 + 1] = N.y; aN[k * 3 + 2] = N.z; const hh = Math.min(1, Math.max(0, (P.y - u) / (o - u))); im.setColorAt(k, C.copy(g.f).multiplyScalar((0.76 + 0.36 * hh) * (0.92 + r() * 0.16)).lerp(hell, hh * 0.07)); k++; }
  im.receiveShadow = true; im.userData.ohneSchatten = true; im.userData.nurBild = true; eltern.add(im); return im; };
export const belauben = () => { let nB = 0, nK = 0; const baeume = [], hecken = [], kern = new Map(); scene.traverse(o => { if (o.userData.baum) baeume.push(o); if (o.userData.laub) hecken.push(o); });
  const dunkler = (m) => { if (!kern.has(m)) { const d = m.clone(); d.color.multiplyScalar(0.82); kern.set(m, d); } return kern.get(m); };
  for (const g of baeume) { const ks = g.children.filter(c => c.isMesh && c.geometry.type === "SphereGeometry"); if (!ks.length) continue; const liste = ks.map(c => ({ p: c.position.clone(), r: c.scale.clone().multiplyScalar(c.geometry.parameters.radius), f: c.material.color.clone() }));
    blaetter(g, liste, 80, 7 + nB); ks.forEach(c => (c.material = dunkler(c.material))); nB++; nK += liste.length * 80; }
  for (const h of hecken) { const M = new THREE.Matrix4(), q = new THREE.Quaternion(), liste = []; for (let i = 0; i < h.count; i++) { const p = new THREE.Vector3(), s = new THREE.Vector3(), f = new THREE.Color(); h.getMatrixAt(i, M); M.decompose(p, q, s); h.getColorAt(i, f); liste.push({ p, r: s, f }); }
    blaetter(h.parent, liste, 95, 11); h.material.color.setScalar(0.82); nK += liste.length * 95; }
  return { baeume: nB, karten: nK }; };

// ---------- Gras: Büschel aus 5 Halmen, dunkler Fuß → helle Spitze; frei(x, z) = false hält Wege und Häuser frei ----------
export const GRAS = [];
export const gras = (gruppe, o) => { GRAS.push([gruppe, o]); };
const grasBauen = () => { if (!GRAS.length) return; const bl = [], idx = [], vc = [], nr = [];
  for (let b = 0; b < 5; b++) { const a = b * 1.26, c = Math.cos(a), s = Math.sin(a), wd = 0.07, h = 0.5 + 0.3 * ((b * 7) % 5) / 5, i0 = bl.length / 3; bl.push(c * 0.16 - wd * s, 0, s * 0.16 + wd * c, c * 0.16 + wd * s, 0, s * 0.16 - wd * c, c * 0.46, h, s * 0.46); idx.push(i0, i0 + 1, i0 + 2); vc.push(0.72, 0.72, 0.72, 0.72, 0.72, 0.72, 1.35, 1.35, 1.05); for (let z = 0; z < 3; z++) nr.push(0, 1, 0); }
  const mat = new THREE.MeshStandardMaterial({ vertexColors: true, side: THREE.DoubleSide, roughness: 1 }); mat.onBeforeCompile = (S) => { S.fragmentShader = S.fragmentShader.replace("#include <normal_fragment_begin>", "vec3 normal = normalize(vNormal); vec3 nonPerturbedNormal = normal;"); };
  for (const [gruppe, { x0, x1, z0, z1, n = 9000, y = 0.07, frei = () => true, farben = ["#5e9438", "#7cae4c"], saat = 21 }] of GRAS) { const r = zufall(saat), KX = Math.max(1, Math.round((x1 - x0) / 32)), KZ = Math.max(1, Math.round((z1 - z0) / 32)), M = new THREE.Matrix4(), E = new THREE.Euler(), Q = new THREE.Quaternion(), P = new THREE.Vector3(), S = new THREE.Vector3(), C = new THREE.Color();
    const kacheln = Array.from({ length: KX * KZ }, () => []); for (let i = 0; i < n; i++) { const X = x0 + r() * (x1 - x0), Z = z0 + r() * (z1 - z0), a = r(), b = r(), c = r(); if (!frei(X, Z)) continue; const f = Math.sin(X * 0.21 + Math.sin(Z * 0.17) * 2) * Math.sin(Z * 0.19 + X * 0.05); kacheln[Math.min(KX - 1, Math.floor((X - x0) / (x1 - x0) * KX)) + KX * Math.min(KZ - 1, Math.floor((Z - z0) / (z1 - z0) * KZ))].push([X, Z, a, b, c, f]); }
    for (const l of kacheln) { if (!l.length) continue; const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.Float32BufferAttribute(bl, 3)); geo.setAttribute("color", new THREE.Float32BufferAttribute(vc, 3)); geo.setAttribute("normal", new THREE.Float32BufferAttribute(nr, 3)); geo.setIndex(idx); const im = new THREE.InstancedMesh(geo, mat, l.length);
      l.forEach(([X, Z, a, b, c, f], i) => { const z = (0.6 + a * 0.6) * (f > 0 ? 1.2 : 0.7); M.compose(P.set(X, y, Z), Q.setFromEuler(E.set(0, b * 6.28, 0)), S.set(z, z, z)); im.setMatrixAt(i, M); im.setColorAt(i, C.set(farben[f > 0 ? 0 : 1]).multiplyScalar(0.9 + c * 0.25)); });
      im.receiveShadow = true; im.userData.ohneSchatten = true; im.userData.nurBild = true; gruppe.add(im); } } };

// ---------- Vollbild-Tafel vor der Kamera (Karte, Fernglas …): bleibt ohne Dunst ----------
// Riesige Flächen (Wiese 6000, Straße/Schnee 600) in kleine Dreiecke teilen: an der Kamera abgeschnittene Riesendreiecke bekommen sonst ungenaue Tiefen,
// dann blitzt die Wiese oder der Schnee für einzelne Bilder durch die Straße (gefunden 22.12. an q06, Bild 4731/4736).
const teilen = (geo) => { const g = geo.index ? geo.toNonIndexed() : geo, P = g.attributes.position, namen = Object.keys(g.attributes), A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3(); let lang = 0;
  for (let i = 0; i < P.count; i += 3) { A.fromBufferAttribute(P, i); B.fromBufferAttribute(P, i + 1); C.fromBufferAttribute(P, i + 2); lang = Math.max(lang, A.distanceTo(B), B.distanceTo(C), C.distanceTo(A)); }
  const n = Math.min(72, Math.ceil(lang / 14)), aus = Object.fromEntries(namen.map(k => [k, []])), punkt = (i, u, v) => { const w = n - u - v; for (const k of namen) { const a = g.attributes[k], z = a.itemSize; for (let c = 0; c < z; c++) aus[k].push((a.array[i * z + c] * w + a.array[(i + 1) * z + c] * u + a.array[(i + 2) * z + c] * v) / n); } };
  for (let i = 0; i < P.count; i += 3) for (let u = 0; u < n; u++) for (let v = 0; v < n - u; v++) { punkt(i, u, v); punkt(i, u + 1, v); punkt(i, u, v + 1); if (v < n - u - 1) { punkt(i, u + 1, v); punkt(i, u + 1, v + 1); punkt(i, u, v + 1); } }
  const r = new THREE.BufferGeometry(); for (const k of namen) r.setAttribute(k, new THREE.Float32BufferAttribute(aus[k], g.attributes[k].itemSize)); return r; };
const grosseFlaechen = () => { const fertig = new Map(); scene.traverse(o => { const g = o.geometry; if (!o.isMesh || o.isInstancedMesh || !g || !["PlaneGeometry", "BoxGeometry"].includes(g.type) || Array.isArray(o.material)) return; g.computeBoundingSphere(); if (g.boundingSphere.radius < 90) return;
  if (!fertig.has(g)) fertig.set(g, teilen(g)); o.geometry = fertig.get(g); }); return fertig.size; };

export const starten = () => { Wt.bloom.strength = 0.1; Wt.bloom.radius = 0.2; Wt.bloom.threshold = 1.2; renderer.toneMappingExposure = 0.88;   // ruhiges Licht: kaum Leuchten, etwas dunkler (Jonathan 22.12.: „nicht so grell, verschwimmt nicht“)
  grosseFlaechen(); luftBauen(); const b = belauben(); grasBauen(); const nur = []; scene.traverse(o => { if (o.userData.nurBild) nur.push(o); });
  const rr = renderer.render.bind(renderer); renderer.render = (s, c) => { const weg = s === scene && s.overrideMaterial ? nur.filter(o => o.visible) : []; weg.forEach(o => (o.visible = false)); rr(s, c); weg.forEach(o => (o.visible = true)); }; return b; };
