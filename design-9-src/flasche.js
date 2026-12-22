// Design 9: Flasche und Abzieher. Die Flasche reist von Abschnitt zu Abschnitt, ihr Etikett zeigt die Auswahl.
// Bauen: npm i three esbuild && npx esbuild design-9-src/flasche.js --bundle --minify --format=esm --outfile=public/design-9/flasche.js
import * as THREE from 'three'
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js'
import { flasche, abzieher } from './modelle.js'

const $ = s => document.querySelector(s), ruhig = matchMedia('(prefers-reduced-motion: reduce)').matches
const glatt = t => (t = Math.min(1, Math.max(0, t)), t * t * (3 - 2 * t)), mix = (a, b, t) => a + (b - a) * t
// Handy und Tablet: die Leinwand sitzt im jeweiligen Abschnitt und scrollt mit, sonst liegt sie fest über der Seite
const mobil = matchMedia('(max-width: 900px), (hover: none)').matches
const lw = $('#b3'); let W = 1, H = 1, raum = null, raumDa = true

const r = new THREE.WebGLRenderer({ canvas: lw, antialias: true, alpha: true, powerPreference: 'high-performance' })
r.toneMapping = THREE.NeutralToneMapping
const szene = new THREE.Scene(), FOV = 18, kam = new THREE.PerspectiveCamera(FOV, 1, 10, 20000)
szene.environment = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture; szene.environmentIntensity = .75
const sonne = new THREE.DirectionalLight(0xffffff, 1.7); sonne.position.set(-300, 500, 700); szene.add(sonne)
const logo = new Image(); logo.src = 'img/logo.webp'
const F = flasche(logo, () => {}), A = abzieher(); F.rotation.order = A.rotation.order = 'ZXY'; A.visible = false
szene.add(F, A)

// Sprühnebel
const N = 320, pos = new Float32Array(N * 3), gr = new Float32Array(N), al = new Float32Array(N), T = Array.from({ length: N }, () => ({ l: 0 }))
const pg = new THREE.BufferGeometry()
pg.setAttribute('position', new THREE.BufferAttribute(pos, 3)); pg.setAttribute('gr', new THREE.BufferAttribute(gr, 1)); pg.setAttribute('al', new THREE.BufferAttribute(al, 1))
const pm = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { dpr: { value: 1 } },
  vertexShader: 'attribute float gr;attribute float al;varying float a;uniform float dpr;void main(){a=al;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_PointSize=gr*dpr;}',
  fragmentShader: 'varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;float k=smoothstep(1.,.15,d);gl_FragColor=vec4(mix(vec3(.55,.83,.98),vec3(.95,.99,1.),k),k*a);}' })
const nebel = new THREE.Points(pg, pm); nebel.frustumCulled = false; szene.add(nebel)
let pi = 0, druck = 0, plan = [], zeit = 0, nass = false
const v = new THREE.Vector3(), w = new THREE.Vector3()
function stoss(n) {
  F.updateMatrixWorld(); v.copy(F.userData.duese).applyMatrix4(F.matrixWorld); w.set(-1, .03, 0).transformDirection(F.matrixWorld); const s = F.scale.x
  for (let i = 0; i < n; i++) {
    const t = T[pi = (pi + 1) % N], k = (420 + Math.random() * 560) * s, a = (Math.random() - .5) * .6
    t.l = t.m = .5 + Math.random() * .5; t.x = v.x; t.y = v.y; t.z = v.z
    t.vx = (w.x * Math.cos(a) - w.y * Math.sin(a)) * k; t.vy = (w.x * Math.sin(a) + w.y * Math.cos(a)) * k; t.vz = w.z * k; t.g = (5 + Math.random() * 17) * s
  }
}
function spruehe(mal = 2, warte = .05) { if (!ruhig) for (let i = 0; i < mal; i++) plan.push(zeit + warte + i * .3) }

// Stationen
const orte = [...document.querySelectorAll('[data-flasche]')].map(spot => ({ spot, sek: spot.closest('section'), raum: spot.closest('[data-raum]'), id: spot.dataset.flasche, rz: +spot.dataset.rz || 0, ry: +spot.dataset.ry || 0 }))
  .filter(o => !mobil || o.raum)
const rect = () => raum ? raum.getBoundingClientRect() : { left: 0, top: 0 }
function groesse() {
  W = raum ? raum.clientWidth : document.documentElement.clientWidth; H = raum ? raum.clientHeight : innerHeight
  const d = Math.min(devicePixelRatio || 1, mobil ? 2 : 1.6); r.setPixelRatio(d); r.setSize(W, H, false); pm.uniforms.dpr.value = d
  kam.aspect = W / H; kam.position.z = H / 2 / Math.tan(FOV * Math.PI / 360); kam.updateProjectionMatrix()
}
function pose(o, c) { const q = o.spot.getBoundingClientRect(); return { x: q.left + q.width / 2 - c.left, y: q.top + q.height / 2 - c.top, s: q.height / 330, rz: o.rz, ry: o.ry, da: q.height > 0 } }
let aktiv = -1, dreh = 0, drehZiel = 0, wechsel = 0
const farbe = new THREE.Color(0x0a9cdd), farbZiel = new THREE.Color(0x0a9cdd)
const LEER = { titel: '', zeilen: [], farbe: '#0a9cdd', haut: '#0a9cdd' }
let gezeigt = ''
function schild(sofort) { // Etikett während der Drehung tauschen
  const s = (window.flStand || {})[orte[Math.max(0, aktiv)].id] || LEER, k = JSON.stringify(s); if (k === gezeigt) return; gezeigt = k
  const tu = () => { F.userData.etikett.setze(s); farbZiel.set(s.haut || s.farbe) }
  clearTimeout(wechsel); if (sofort || ruhig) tu(); else wechsel = setTimeout(tu, 190)
}
addEventListener('fl', e => { const d = e.detail || {}; if (d.dreh && !ruhig) drehZiel += Math.PI * 2; schild(!d.dreh); if (d.spruehe) spruehe(d.spruehe, d.warte) })

function ziel() {
  const c = rect()
  if (mobil) { const i = orte.findIndex(o => o.raum === raum); if (i !== aktiv) { aktiv = i; schild(true) } return pose(orte[Math.max(0, i)], c) }
  const ref = H * .5, d = H * .24, oben = orte.map(o => o.sek.getBoundingClientRect().top); let i = 0
  for (let k = 1; k < orte.length; k++) if (oben[k] < ref + d) i = k
  const t = i ? glatt((ref + d - oben[i]) / (2 * d)) : 1, neu = t > .5 ? i : i - 1
  if (neu !== aktiv) { const vor = aktiv; aktiv = Math.max(0, neu); schild(vor < 0); if (vor >= 0 && !ruhig) drehZiel += Math.PI * 2 * Math.sign(neu - vor) }
  const pb = pose(orte[i], c); if (!i || t >= 1) return pb
  const pa = pose(orte[i - 1], c), q = {}
  for (const n of ['x', 'y', 's', 'rz', 'ry']) q[n] = mix(pa[n], pb[n], t)
  q.rz += Math.sin(t * Math.PI) * .18; q.da = 1; return q
}
function setze(o, x, y, s, rz, ry, rx) { o.position.set(x - W / 2, H / 2 - y, 0); o.scale.setScalar(s); o.rotation.set(rx, ry, rz) }
const ist = { an: false }, ab = { an: false, x: 0, y: 0, z: 0, weg: 0 }
let vorher = 0, leer = false
function bild(jetzt) {
  requestAnimationFrame(bild)
  const dt = Math.min(.05, (jetzt - vorher) / 1000 || .016); vorher = jetzt; zeit += dt
  if (mobil && !raumDa) return
  const z = ziel(); if (!ist.an) Object.assign(ist, z, { an: true, x: ruhig ? z.x : z.x + 420 })
  const k = 1 - Math.exp(-dt * (mobil ? 9 : 12)); for (const n of ['x', 'y', 's', 'rz', 'ry']) ist[n] = mix(ist[n], z[n], ruhig ? 1 : k)
  dreh = mix(dreh, drehZiel, ruhig ? 1 : 1 - Math.exp(-dt * 6)); farbe.lerp(farbZiel, ruhig ? 1 : 1 - Math.exp(-dt * 7)); F.userData.haut.color.copy(farbe)
  while (plan.length && plan[0] < zeit) { plan.shift(); druck = 1; stoss(44) }
  druck *= Math.exp(-dt * 8); const u = ruhig ? 0 : 1
  setze(F, ist.x + druck * 9 * ist.s, ist.y + Math.sin(zeit * 1.7) * 6 * u, ist.s, ist.rz - druck * .08, ist.ry + dreh + Math.sin(zeit * .9) * .13 * u, .07)
  F.userData.abzug.rotation.z = druck * .3
  F.visible = z.da !== false && ist.x < W + 260 && ist.y > -400 && ist.y < H + 400
  // Abzieher folgt dem Wischen
  const o = window.wisch, c = rect(), hq = o && o.box.getBoundingClientRect(); let zeig = false
  if (o && (o.an || ab.weg > 0)) {
    if (o.an) { ab.weg = 1; ab.x = o.x; ab.y = o.y; let dz = o.z - ab.z; dz = Math.atan2(Math.sin(dz), Math.cos(dz)); ab.z += ab.an ? dz * (1 - Math.exp(-dt * 11)) : dz; ab.an = true }
    else { ab.weg = Math.max(0, ab.weg - dt * 1.7); ab.x += dt * 900 * (1 - ab.weg); ab.y += dt * 1200 * (1 - ab.weg); if (!ab.weg) ab.an = false }
    if (ab.weg > 0) { zeig = true; setze(A, ab.x + hq.left - c.left, ab.y + hq.top - c.top, (o.b + 20) / 204, ab.z, .2, .16) }
  }
  A.visible = zeig
  let lebt = 0
  for (let i = 0; i < N; i++) {
    const t = T[i]; if (t.l > 0) { t.l -= dt; const br = Math.exp(-dt * 2.6); t.vx *= br; t.vy = t.vy * br - 130 * dt; t.x += t.vx * dt; t.y += t.vy * dt; t.z += t.vz * dt; lebt++ }
    pos[i * 3] = t.x || 0; pos[i * 3 + 1] = t.y || 0; pos[i * 3 + 2] = t.z || 0; gr[i] = t.l > 0 ? t.g * (1.7 - t.l / t.m) : 0; al[i] = t.l > 0 ? .8 * t.l / t.m : 0
  }
  if (lebt || nass) for (const n of ['position', 'gr', 'al']) pg.attributes[n].needsUpdate = true
  nass = !!lebt; const nix = !F.visible && !A.visible && !lebt
  if (nix && leer) return; leer = nix; r.render(szene, kam)
}

if (mobil) {
  const anteil = new Map(), io = new IntersectionObserver(es => {
    es.forEach(e => anteil.set(e.target, e.isIntersecting ? e.intersectionRect.height : 0))
    let best = null, m = 0; anteil.forEach((h, el) => { if (h > m) { m = h; best = el } }); raumDa = !!best
    if (best && best !== raum) { raum = best; raum.append(lw); lw.classList.add('innen'); ist.an = false; groesse() }
  }, { threshold: [0, .15, .3, .45, .6, .75, .9] })
  orte.forEach(o => io.observe(o.raum)); raum = orte[0].raum; raum.append(lw); lw.classList.add('innen')
}
groesse(); addEventListener('resize', groesse)
lw.addEventListener('webglcontextlost', e => { e.preventDefault(); document.documentElement.classList.remove('d3') })
r.compile(szene, kam); document.documentElement.classList.add('d3'); window.flascheDa = true
requestAnimationFrame(t => { vorher = t; bild(t); dispatchEvent(new Event('flasche-da')) })
