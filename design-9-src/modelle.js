// Design 9, 3D-Modelle (auf Basis von Design 4): Sprühflasche und Abzieher. Einheiten = CSS-Pixel bei Maßstab 1.
import * as THREE from 'three'
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js'

const NAVY = 0x071a45, GELB = 0xf4f9fd, BLAU = 0x0a9cdd
const mat = (color, o = {}) => new THREE.MeshPhysicalMaterial({ color, roughness: .32, clearcoat: .7, clearcoatRoughness: .2, ...o })
const m = (g, ma) => new THREE.Mesh(g, ma)

function form(pfad, tiefe, fase, ma) {
  const g = new THREE.ExtrudeGeometry(pfad, { depth: tiefe - 2 * fase, bevelEnabled: true, bevelThickness: fase, bevelSize: fase, bevelOffset: -fase * .6, bevelSegments: 6, curveSegments: 20 })
  g.translate(0, 0, -(tiefe - 2 * fase) / 2)
  return m(g, ma)
}

// Etikett, das sich beschriften lässt: setze({ titel, zeilen, farbe })
function etikett(logo, erneuern) {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 820
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8
  const x = c.getContext('2d'); let stand = { titel: '', zeilen: [], farbe: '#0a9cdd' }
  const passt = (txt, px, max, gew) => { do { x.font = `${gew} ${px}px Bricolage, sans-serif`; px -= 3 } while (x.measureText(txt).width > max && px > 30) }
  const male = () => {
    const mit = !!stand.titel
    x.fillStyle = '#fff'; x.fillRect(0, 0, 1024, 820)
    x.fillStyle = stand.farbe; x.globalAlpha = .45; x.beginPath(); x.moveTo(0, 690); x.bezierCurveTo(260, 610, 620, 760, 1024, 640); x.lineTo(1024, 820); x.lineTo(0, 820); x.fill(); x.globalAlpha = 1
    x.fillStyle = '#071a45'; x.beginPath(); x.moveTo(0, 742); x.bezierCurveTo(280, 660, 640, 810, 1024, 700); x.lineTo(1024, 820); x.lineTo(0, 820); x.fill()
    const stern = (a, b, r, f) => { x.fillStyle = f; x.beginPath(); x.moveTo(a, b - r); x.quadraticCurveTo(a, b, a + r, b); x.quadraticCurveTo(a, b, a, b + r); x.quadraticCurveTo(a, b, a - r, b); x.quadraticCurveTo(a, b, a, b - r); x.fill() }
    if (!mit) { stern(250, 130, 70, '#0a9cdd'); stern(350, 76, 34, '#7fd3fa'); stern(790, 560, 44, '#0a9cdd') }
    if (logo.naturalWidth) { const viel = (stand.zeilen || []).length, w = mit ? viel ? 400 : 500 : 700, h = w * logo.naturalHeight / logo.naturalWidth; x.drawImage(logo, 512 - w / 2, (mit ? viel ? 96 : 150 : 345) - h / 2, w, h) }
    if (mit) {
      x.textAlign = 'center'; x.fillStyle = '#071a45'
      const teile = stand.titel.split('|'), n = teile.length; const viel = (stand.zeilen || []).length; let y = viel ? 268 : n > 1 ? 360 : 430
      const breit = teile.reduce((a, b) => a.length > b.length ? a : b); passt(breit, viel ? 108 : 138, 760, 800); const h = parseInt(x.font.split(' ')[1]) * .98
      for (const z of teile) { x.fillText(z, 512, y); y += h }
      y -= 14; x.fillStyle = '#0071ae'
      for (const z of stand.zeilen || []) { passt(z, 66, 720, 700); x.fillText(z, 512, y); y += 72 }
    }
    t.needsUpdate = true; erneuern()
  }
  male(); if (!logo.complete) logo.addEventListener('load', male)
  document.fonts.load('800 80px Bricolage').then(male, () => {})
  t.setze = s => { stand = s; male() }
  return t
}

export function flasche(logo, erneuern) {
  const g = new THREE.Group(), koerper = new THREE.Group()
  koerper.scale.z = .66
  const p = [[0, -150], [40, -150], [48, -147], [52, -139], [53, -120], [53, -20], [52, 12], [47, 38], [36, 60], [25, 74], [19, 82], [18, 96]]
  const k = new THREE.SplineCurve(p.slice(1).map(a => new THREE.Vector2(a[0], a[1]))).getPoints(90)
  const haut = mat(BLAU, { roughness: .18, clearcoat: 1, clearcoatRoughness: .08 })
  koerper.add(m(new THREE.LatheGeometry([new THREE.Vector2(0, -150), ...k], 96), haut))
  const tex = etikett(logo, erneuern), lm = mat(0xffffff, { map: tex, roughness: .5, clearcoat: .25 })
  for (const s of [0, 1]) koerper.add(m(new THREE.CylinderGeometry(53.9, 53.9, 112, 64, 1, true, s * Math.PI - 1.22, 2.44).translate(0, -72, 0), lm))
  g.add(koerper)
  // Überwurf mit Riffeln
  const kr = m(new THREE.CylinderGeometry(23, 24, 22, 48), mat(NAVY)); kr.position.y = 92; g.add(kr)
  const rg = new THREE.BoxGeometry(2.4, 18, 2), ri = new THREE.InstancedMesh(rg, mat(0x12306f), 30), M = new THREE.Matrix4()
  for (let i = 0; i < 30; i++) { const a = i / 30 * 2 * Math.PI; M.makeRotationY(-a + Math.PI / 2); M.setPosition(Math.cos(a) * 23.8, 92, Math.sin(a) * 23.8); ri.setMatrixAt(i, M) } g.add(ri)
  // Kopf
  const s = new THREE.Shape(); s.moveTo(-60, 148); s.lineTo(-60, 131); s.quadraticCurveTo(-40, 130, -27, 126); s.quadraticCurveTo(-17, 120, -16, 102); s.lineTo(17, 102)
  s.quadraticCurveTo(20, 118, 36, 125); s.quadraticCurveTo(56, 134, 49, 150); s.quadraticCurveTo(42, 164, 14, 163); s.lineTo(-46, 159); s.quadraticCurveTo(-60, 158, -60, 148)
  g.add(form(s, 32, 6, mat(NAVY)))
  const st = new THREE.Shape(); st.moveTo(-44, 154.5); st.lineTo(16, 158.5); st.quadraticCurveTo(38, 159, 43, 149); st.lineTo(38, 146); st.quadraticCurveTo(28, 152, 14, 151.5); st.lineTo(-44, 149); st.closePath()
  g.add(form(st, 35, 2, mat(GELB)))
  const d = m(new THREE.CylinderGeometry(8.5, 10.5, 15, 8).rotateZ(Math.PI / 2), mat(GELB)); d.position.set(-67, 144, 0); g.add(d)
  const l = m(new THREE.CylinderGeometry(3, 3, 1, 20).rotateZ(Math.PI / 2), mat(NAVY)); l.position.set(-75, 144, 0); g.add(l)
  // Abzug
  const ab = new THREE.Group(); ab.position.set(-30, 129, 0)
  const a = new THREE.Shape(); a.moveTo(-9, 2); a.quadraticCurveTo(-4, -22, -19, -50); a.quadraticCurveTo(-21, -58, -13, -57); a.quadraticCurveTo(3, -30, 8, 2); a.closePath()
  ab.add(form(a, 18, 4, mat(GELB))); g.add(ab)
  g.userData = { haut, etikett: tex, abzug: ab, duese: new THREE.Vector3(-78, 144, 0) }
  return g
}

export function abzieher() {
  const g = new THREE.Group() // Klinge liegt auf x, Griff nach -y, Breite 200
  const sch = m(new RoundedBoxGeometry(200, 13, 13, 4, 4), mat(0xdfe7f2, { metalness: .85, roughness: .25 })); g.add(sch)
  const gu = m(new THREE.BoxGeometry(204, 13, 3.4), mat(0x10182c, { roughness: .6, clearcoat: .1 })); gu.position.y = 10; g.add(gu)
  const kl = m(new RoundedBoxGeometry(44, 22, 22, 4, 6), mat(NAVY)); kl.position.y = -9; g.add(kl)
  const pr = [[0, -18], [10, -18], [10, -34], [8, -42], [11, -56], [12, -90], [10, -118], [11.5, -138], [9, -148], [0, -150]].map(a => new THREE.Vector2(a[0], a[1]))
  g.add(m(new THREE.LatheGeometry(pr.reverse(), 40), mat(BLAU)))
  for (const y of [-62, -71, -80, -89, -98]) { const r = m(new THREE.TorusGeometry(11.9, 1.9, 10, 40).rotateX(Math.PI / 2), mat(NAVY)); r.position.y = y; g.add(r) }
  return g
}
