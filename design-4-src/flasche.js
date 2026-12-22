// Design 4: Flasche und Abzieher begleiten die Seite.
// Bauen: npm i three esbuild && npx esbuild design-4-src/flasche.js --bundle --minify --format=esm --outfile=public/design-4/flasche.js
import * as THREE from 'three'
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js'
import { flasche, abzieher } from './modelle.js'

const $ = s => document.querySelector(s), lauf = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 1
const glatt = t => (t = Math.min(1, Math.max(0, t)), t * t * (3 - 2 * t)), mix = (a, b, t) => a + (b - a) * t
const leinwand = $('#b3')
let W, H, dirty = true, gelb = 0
// Handy/Touch: nach dem Vorspann ruhige Bilder statt der mitlaufenden 3D-Szene (kein Ruckeln beim Scrollen)
const handy = matchMedia('(max-width: 900px), (hover: none)').matches
let still = false, stillUhr = 0
function statisch(an) { clearTimeout(stillUhr); still = an; document.documentElement.classList.toggle('statisch', an); if (!an) dirty = true }

const r = new THREE.WebGLRenderer({ canvas: leinwand, antialias: true, alpha: true, powerPreference: 'high-performance' })
r.toneMapping = THREE.NeutralToneMapping
const szene = new THREE.Scene(), FOV = 18, kam = new THREE.PerspectiveCamera(FOV, 1, 10, 20000)
szene.environment = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture; szene.environmentIntensity = .75
const sonne = new THREE.DirectionalLight(0xffffff, 1.7); sonne.position.set(-300, 500, 700); szene.add(sonne)

const logo = new Image(); logo.src = 'img/logo.webp'
const F = flasche(logo, () => { dirty = true }), A = abzieher(); F.rotation.order = A.rotation.order = 'ZXY'
szene.add(F, A)

// Sprühnebel
const N = 320, pos = new Float32Array(N * 3), gr = new Float32Array(N), al = new Float32Array(N), T = []
const pg = new THREE.BufferGeometry()
pg.setAttribute('position', new THREE.BufferAttribute(pos, 3)); pg.setAttribute('gr', new THREE.BufferAttribute(gr, 1)); pg.setAttribute('al', new THREE.BufferAttribute(al, 1))
const pm = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { dpr: { value: 1 } },
  vertexShader: 'attribute float gr;attribute float al;varying float a;uniform float dpr;void main(){a=al;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_PointSize=gr*dpr;}',
  fragmentShader: 'varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;float k=smoothstep(1.,.15,d);gl_FragColor=vec4(mix(vec3(.45,.78,.97),vec3(.93,.98,1.),k),k*a);}' })
const nebel = new THREE.Points(pg, pm); nebel.frustumCulled = false; szene.add(nebel)
for (let i = 0; i < N; i++) T.push({ l: 0 })
let pi = 0
const v = new THREE.Vector3(), w = new THREE.Vector3()
function stoss(n) {
  F.updateMatrixWorld(); v.copy(F.userData.duese).applyMatrix4(F.matrixWorld)
  w.set(-1, .03, 0).transformDirection(F.matrixWorld); const s = F.scale.x
  for (let i = 0; i < n; i++) {
    const t = T[pi = (pi + 1) % N], k = (420 + Math.random() * 520) * s, a = (Math.random() - .5) * .55
    t.l = t.m = .5 + Math.random() * .5; t.x = v.x; t.y = v.y; t.z = v.z
    t.vx = (w.x * Math.cos(a) - w.y * Math.sin(a)) * k; t.vy = (w.x * Math.sin(a) + w.y * Math.cos(a)) * k; t.vz = w.z * k; t.g = (4 + Math.random() * 15) * s
  }
}
let druck = 0, plan = []
function spruehe(mal = 2) { if (!lauf) return; for (let i = 0; i < mal; i++) plan.push(zeit + .12 + i * .34) }

// Positionen
const teile = [...document.querySelectorAll('[data-pose]')].map(el => ({ el, spot: el.querySelector('.spot'), rz: +el.dataset.rz || 0, ry: +el.dataset.ry || 0 }))
const spotA = $('.spot-a')
function groesse() {
  W = document.documentElement.clientWidth; H = innerHeight
  const d = Math.min(devicePixelRatio || 1, W < 800 ? 2 : 1.75); r.setPixelRatio(d); r.setSize(W, H, false); pm.uniforms.dpr.value = d
  kam.aspect = W / H; kam.position.z = H / 2 / Math.tan(FOV * Math.PI / 360); kam.updateProjectionMatrix(); dirty = true
}
function pose(t) {
  const q = t.spot && t.spot.getBoundingClientRect()
  if (q && q.width > 0) return { x: q.left + q.width / 2, y: q.top + q.height / 2, s: q.height / 330 }
  const wrap = $('.wrap').getBoundingClientRect(), rand = W - wrap.right + 22 // Innenabstand des Containers
  if (rand > 120) { const s = Math.min(1.02, H / 730, (rand + 26) / 168); return { x: W - rand / 2 + 4, y: H * .56, s } }
  return { x: W + 160, y: H * .5, s: .5 }
}
let aktiv = 0
function ziel() {
  const ref = H * .42, d = H * .22; let i = 0
  const oben = teile.map(t => t.el.getBoundingClientRect().top)
  for (let k = 1; k < teile.length; k++) if (oben[k] < ref + d) i = k
  const t = i ? glatt((ref + d - oben[i]) / (2 * d)) : 1
  const b = teile[i], pb = pose(b), neu = t > .85 ? i : i - 1
  if (neu > aktiv && i) { spruehe(2); b.el.classList.add('besprueht') } aktiv = Math.max(0, neu)
  const dreh = k => teile[k].ry + k * Math.PI * 2
  if (!i || t >= 1) return { ...pb, rz: b.rz, ry: dreh(i) }
  const a = teile[i - 1], pa = pose(a)
  return { x: mix(pa.x, pb.x, t), y: mix(pa.y, pb.y, t), s: mix(pa.s, pb.s, t), rz: mix(a.rz, b.rz, t) + Math.sin(t * Math.PI) * .16, ry: mix(dreh(i - 1), dreh(i), t) }
}

// Vorspann: Schmutz, Schaum, drei Bahnen
const D = window.schmutz, ring = $('#zaehler'), zahl = ring.querySelector('b')
let intro = null
function starte() { if (!lauf || !D || D.aus || scrollY > 60) return ende(true); intro = { t: 0, x: null, bahn: 0, weg: 0, schaum: 0 }; document.documentElement.classList.add('putzt'); A.visible = true }
function ende(sofort) {
  intro = null; document.documentElement.classList.remove('putzt'); document.documentElement.classList.add('blank')
  if (D) D.weg(sofort); dispatchEvent(new Event('blank'))
  if (handy) { clearTimeout(stillUhr); stillUhr = setTimeout(() => { if (!intro) statisch(true) }, sofort ? 0 : 1300) }
}
const BAHN = .74, DREH = .2, START = 1.15
function wische(dt) {
  const o = intro; o.t += dt
  const bl = H / 3, s = (bl + 26) / 204, zeilen = [1, 3, 5].map(k => H * k / 6)
  // Flasche sprüht von rechts
  const fs = Math.min(1.15, H / 620), fx = W * (W < 800 ? .8 : .86)
  const raus = glatt((o.t - START - .1) / .5)
  const f = { x: mix(W + 180, fx, glatt(o.t / .45)) + raus * 420, y: H * .55 + Math.sin(o.t * 5) * 14 - raus * 40, s: fs, rz: .1 + Math.sin(o.t * 6.5) * .16, ry: -.25 }
  if (o.schaum < 3 && o.t > .34 + o.schaum * .27) { stoss(70); druck = 1; D.schaum(o.schaum++, f.x - 80 * fs, f.y - 144 * fs) }
  // Abzieher
  let t = o.t - START, x = -260, y = zeilen[0], z = -Math.PI / 2
  if (t > 0) {
    const n = Math.min(2, Math.floor(t / (BAHN + DREH))), u = t - n * (BAHN + DREH), re = n % 2 === 0
    const e = glatt(u / BAHN), a = re ? -40 : W + 40, b = re ? W + 40 : -40
    x = mix(a, b, e); y = zeilen[n]; z = re ? -Math.PI / 2 : Math.PI / 2
    if (n !== o.bahn) { D.loesche(o.bahn % 2 ? 0 : 0, W, o.bahn); o.bahn = n }
    D.loesche(re ? 0 : x, re ? x : W, n); o.weg = (n + e) / 3
    if (u > BAHN && n < 2) { const q = glatt((u - BAHN) / DREH); y = mix(zeilen[n], zeilen[n + 1], q); z = mix(z, re ? Math.PI / 2 : Math.PI / 2 * 3, q) ; if (!re) z = mix(Math.PI / 2, -Math.PI / 2, q); x += (re ? 1 : -1) * Math.sin(q * Math.PI) * 50 }
    const pz = Math.round(o.weg * 100); zahl.textContent = pz + ' %'; ring.style.setProperty('--p', pz)
    if (n === 2 && u >= BAHN) { D.loesche(0, W, 2); a0 = { x, y, s, z: -Math.PI / 2 }; at = 0; return ende() }
  }
  return { f, a: { x, y, s, z } }
}
let a0 = null, at = 1

const ist = { x: 0, y: 0, s: 1, rz: 0, ry: 0, an: false }
function setze(o, x, y, s, rz, ry, rx = .07) { o.position.set(x - W / 2, H / 2 - y, 0); o.scale.setScalar(s); o.rotation.set(rx, ry, rz) }
let zeit = 0, vorher = 0, letzterY = -1
function bild(jetzt) {
  requestAnimationFrame(bild)
  if (still) { vorher = jetzt; return }
  const dt = Math.min(.05, (jetzt - vorher) / 1000 || .016); vorher = jetzt; zeit += dt
  let z, k = 1 - Math.exp(-dt * 13), a
  if (intro) { if (scrollY > 60) ende(); const q = intro && wische(dt); if (q) { z = q.f; a = q.a; k = 1 } }
  if (!z) z = ziel()
  if (!ist.an) { Object.assign(ist, z, { an: true }) }
  for (const n of ['x', 'y', 's', 'rz', 'ry']) ist[n] = mix(ist[n], z[n], k)
  while (plan.length && plan[0] < zeit) { plan.shift(); druck = 1; stoss(34) }
  druck *= Math.exp(-dt * 8)
  const ruhe = lauf * (intro ? 0 : 1)
  setze(F, ist.x + druck * 7, ist.y + Math.sin(zeit * 1.7) * 6 * ruhe, ist.s, ist.rz - druck * .07, ist.ry + Math.sin(zeit * .9) * .13 * ruhe)
  F.userData.abzug.rotation.z = druck * .3
  F.visible = ist.x < W + 150
  // Abzieher: Vorspann oder Ablage neben dem Foto
  if (a) setze(A, a.x, a.y, a.s, a.z, .22, .16)
  else if (spotA) {
    const q = spotA.getBoundingClientRect(); A.visible = q.bottom > -60 && q.width > 0
    if (A.visible) {
      const e = { x: q.left + q.width / 2, y: q.top + q.height * .1, s: q.height / 165, z: -.32 }
      if (at < 1 && a0) { at = Math.min(1, at + dt / .8); const g = glatt(at); setze(A, mix(a0.x, e.x, g), mix(a0.y, e.y, g) - Math.sin(g * Math.PI) * 90, mix(a0.s, e.s, g), mix(a0.z, e.z, g), .22 + g * .2, .16) } else setze(A, e.x, e.y, e.s, e.z, .42, .16)
    }
  }
  for (let i = 0; i < N; i++) {
    const t = T[i]; if (t.l > 0) { t.l -= dt; const b = Math.exp(-dt * 2.6); t.vx *= b; t.vy = t.vy * b - 150 * dt; t.x += t.vx * dt; t.y += t.vy * dt; t.z += t.vz * dt; const q = Math.max(0, t.l / t.m); al[i] = q * .62; gr[i] = t.g * (1.9 - q) } else al[i] = 0
    pos[i * 3] = t.x || 0; pos[i * 3 + 1] = t.y || 0; pos[i * 3 + 2] = (t.z || 0) + 60
  }
  for (const n in pg.attributes) pg.attributes[n].needsUpdate = true
  if (!lauf && !dirty && scrollY === letzterY && Math.abs(ist.x - z.x) < .5) return
  letzterY = scrollY; dirty = false; r.render(szene, kam)
}
addEventListener('resize', groesse); groesse()
window.putzen = () => { if (intro) return; statisch(false); scrollTo({ top: 0, behavior: 'instant' }); document.documentElement.classList.remove('blank'); D.aus = 0; D.neu(); starte() }
$('#ueber').addEventListener('click', () => ende())
window.flascheDa = true
r.compile(szene, kam); r.render(szene, kam); starte(); requestAnimationFrame(bild)
