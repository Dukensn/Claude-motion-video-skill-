import { Merged } from '../scene/Merged'
import type { Builder } from '../../lib/builder'
import type { MatKey } from '../../materials'

// ----------------------------------------------------------------------------- jeux
function buildPlay(b: Builder) {
  // --- tour avec toit, toboggan et mur d'escalade (aire rouge 15,4–22,2 × 3,4–9,6)
  const tx = 18.0, ty = 6.8, s = 1.6, zp = 1.2
  const posts: [number, number][] = [[tx - s / 2, ty - s / 2], [tx + s / 2, ty - s / 2], [tx - s / 2, ty + s / 2], [tx + s / 2, ty + s / 2]]
  for (const [x, y] of posts) b.box('birch', x - 0.06, y - 0.06, 0, x + 0.06, y + 0.06, 2.75)
  b.box('birch', tx - s / 2, ty - s / 2, zp - 0.06, tx + s / 2, ty + s / 2, zp)
  // panneaux latéraux colorés
  b.box('blue', tx - s / 2 + 0.06, ty + s / 2 - 0.03, zp, tx + s / 2 - 0.06, ty + s / 2, zp + 0.8)
  b.box('yellow', tx + s / 2 - 0.03, ty - s / 2 + 0.06, zp, tx + s / 2, ty + s / 2 - 0.06, zp + 0.8)
  for (let x = tx - s / 2 + 0.1; x < tx + s / 2 - 0.1; x += 0.11) b.box('birch', x, ty - s / 2 - 0.02, zp, x + 0.04, ty - s / 2 + 0.02, zp + 0.8)
  b.box('birch', tx - s / 2, ty - s / 2 - 0.03, zp + 0.78, tx + s / 2, ty - s / 2 + 0.03, zp + 0.84)
  // toit en pyramide (4 pans)
  const roofZ = 2.75
  for (let k = 0; k < 4; k++) {
    const a = (k * Math.PI) / 2
    const cx = tx + Math.cos(a) * 0.45, cy = ty + Math.sin(a) * 0.45
    b.boxC(k % 2 ? 'red' : 'orange', cx, cy, roofZ + 0.36, 1.9, 1.2, 0.05, a + Math.PI / 2, 0.68)
  }
  b.cyl('yellow', tx, ty, roofZ + 0.7, roofZ + 0.9, 0.06, 0.02)
  // toboggan vers −x
  const len = 2.8, ang = Math.atan2(zp, len - 0.4)
  b.boxC('yellow', tx - s / 2 - len / 2 + 0.15, ty, zp / 2 + 0.06, len, 0.62, 0.05, 0, 0, ang)
  for (const dy of [-0.31, 0.31]) b.boxC('orange', tx - s / 2 - len / 2 + 0.15, ty + dy, zp / 2 + 0.18, len, 0.05, 0.25, 0, 0, ang)
  b.box('yellow', tx - s / 2 - len - 0.25, ty - 0.31, 0, tx - s / 2 - len + 0.3, ty + 0.31, 0.12)
  // mur d'escalade vers +x
  b.boxC('green', tx + s / 2 + 0.55, ty, zp / 2, 1.3, 1.2, 0.06, 0, 0, -Math.atan2(zp, 1.1))
  const holds: MatKey[] = ['red', 'yellow', 'blue', 'purple', 'orange']
  for (let i = 0; i < 9; i++) b.blob(holds[i % 5], tx + s / 2 + 0.15 + (i % 3) * 0.35, ty - 0.4 + Math.floor(i / 3) * 0.4, 0.25 + (i % 3) * 0.38, 0.06, 0.7, 0)
  // pont de corde vers une seconde petite plateforme
  const t2x = 18.0, t2y = 4.6
  for (const [x, y] of [[t2x - 0.5, t2y - 0.5], [t2x + 0.5, t2y - 0.5], [t2x - 0.5, t2y + 0.5], [t2x + 0.5, t2y + 0.5]]) b.box('birch', x - 0.05, y - 0.05, 0, x + 0.05, y + 0.05, 1.9)
  b.box('birch', t2x - 0.5, t2y - 0.5, 0.86, t2x + 0.5, t2y + 0.5, 0.9)
  b.box('pink', t2x - 0.55, t2y - 0.55, 1.9, t2x + 0.55, t2y + 0.55, 1.98)
  for (let k = 0; k < 7; k++) {
    const y = t2y + 0.55 + k * 0.17
    b.box('birch', t2x - 0.4, y, 0.88 + k * 0.045, t2x + 0.4, y + 0.12, 0.92 + k * 0.045)
  }
  b.bar('red', [t2x - 0.45, t2y + 0.5, 1.5], [tx - 0.45, ty - s / 2, zp + 0.8], 0.02)
  b.bar('red', [t2x + 0.45, t2y + 0.5, 1.5], [tx + 0.45, ty - s / 2, zp + 0.8], 0.02)

  // --- portique de balançoires (aire bleue 23,2–29,2 × 3,4–8,6)
  const sx0 = 24.0, sx1 = 28.4, sy = 6.0, sh = 2.3
  for (const x of [sx0, sx1]) {
    b.bar('red', [x, sy - 0.9, 0], [x, sy, sh], 0.06)
    b.bar('red', [x, sy + 0.9, 0], [x, sy, sh], 0.06)
  }
  b.bar('blue', [sx0 - 0.1, sy, sh], [sx1 + 0.1, sy, sh], 0.07)
  for (const [x, m] of [[25.1, 'yellow'], [27.3, 'green']] as [number, MatKey][]) {
    for (const dx of [-0.22, 0.22]) b.bar('steel', [x + dx, sy, sh], [x + dx, sy, 0.45], 0.008, 4)
    b.box(m, x - 0.25, sy - 0.12, 0.42, x + 0.25, sy + 0.12, 0.47)
  }
  // --- jeux à ressort
  const spring = (x: number, y: number, m: MatKey) => {
    b.cyl('steel', x, y, 0.03, 0.35, 0.09)
    b.blob(m, x, y, 0.55, 0.28, 0.75)
    b.blob(m, x + 0.25, y, 0.82, 0.14)
    b.bar('steel', [x + 0.12, y - 0.15, 0.78], [x + 0.12, y + 0.15, 0.78], 0.015)
  }
  spring(21.0, 8.6, 'sky')
  spring(16.4, 8.8, 'pink')

  // --- bac à sable avec bordure bois
  b.box('birch', 12.4, 3.0, 0, 15.0, 3.15, 0.3)
  b.box('birch', 12.4, 5.55, 0, 15.0, 5.7, 0.3)
  b.box('birch', 12.4, 3.15, 0, 12.55, 5.55, 0.3)
  b.box('birch', 14.85, 3.15, 0, 15.0, 5.55, 0.3)
  b.box('epdmSand', 12.55, 3.15, 0, 14.85, 5.55, 0.2)

  // --- bancs (assise bois, piètement noir)
  const bench = (x: number, y: number, rot: number, len = 1.8) => {
    b.boxC('birch', x, y, 0.42, len, 0.42, 0.05, rot)
    b.boxC('birch', x - Math.sin(rot) * 0.2, y + Math.cos(rot) * 0.2, 0.68, len, 0.05, 0.3, rot)
    for (const t of [-len / 2 + 0.15, len / 2 - 0.15]) b.boxC('blackAlu', x + Math.cos(rot) * t, y + Math.sin(rot) * t, 0.21, 0.06, 0.4, 0.42, rot)
  }
  bench(26.0, 10.9, 0)
  bench(23.0, 10.9, 0)
  bench(16.0, 11.2, 0)
  bench(12.0, 1.0, Math.PI)
}

// ----------------------------------------------------------------------------- végétation
function palm(b: Builder, x: number, y: number, h: number, seed: number) {
  // stipe légèrement courbe, en tronçons annelés
  const segs = 9
  let px = x, py = y
  const lean = (seed % 2 ? 1 : -1) * 0.05
  for (let i = 0; i < segs; i++) {
    const z0 = (h * i) / segs, z1 = (h * (i + 1)) / segs
    const nx = px + lean * (i / segs), ny = py + lean * 0.5 * (i / segs)
    b.cyl('palmTrunk', nx, ny, z0, z1 + 0.02, 0.17 - i * 0.008, 0.155 - i * 0.008, 10)
    b.cyl('trunk', nx, ny, z1 - 0.03, z1, 0.175 - i * 0.008, 0.175 - i * 0.008, 10)
    px = nx; py = ny
  }
  // palmes : feuilles arquées en deux tronçons
  const n = 11
  for (let k = 0; k < n; k++) {
    const a = (k / n) * Math.PI * 2 + seed
    const ca = Math.cos(a), sa = Math.sin(a)
    const L1 = 1.2, L2 = 1.3
    const droop = 0.25 + (k % 3) * 0.12
    b.boxC('palm', px + ca * L1 * 0.5, py + sa * L1 * 0.5, h + 0.35, L1, 0.5, 0.02, a, 0, 0.3)
    b.boxC('palm', px + ca * (L1 + L2 * 0.45), py + sa * (L1 + L2 * 0.45), h + 0.18 - droop * 0.9, L2, 0.42, 0.02, a, 0, -(droop + 0.35))
  }
  b.blob('trunk', px, py, h + 0.05, 0.25, 0.8, 1)
}

function tree(b: Builder, x: number, y: number, h: number, r: number, seed: number) {
  b.cyl('trunk', x, y, 0, h * 0.55, 0.13, 0.09, 10)
  const rnd = (k: number) => (Math.sin(seed * 12.9 + k * 78.2) * 43758.5) % 1
  for (let k = 0; k < 7; k++) {
    const a = k * 2.4 + seed
    const d = k === 0 ? 0 : r * 0.55
    b.blob(k % 2 ? 'leaves' : 'leavesLight', x + Math.cos(a) * d, y + Math.sin(a) * d, h * 0.62 + Math.abs(rnd(k)) * r * 0.6 + (k === 0 ? r * 0.4 : 0), r * (k === 0 ? 0.85 : 0.6), 0.85, 2)
  }
}

function planter(b: Builder, x0: number, y0: number, x1: number, y1: number, h = 0.5, plants = true) {
  b.box('concrete', x0, y0, 0, x1, y1, h)
  b.box('soil', x0 + 0.08, y0 + 0.08, 0, x1 - 0.08, y1 - 0.08, h + 0.01)
  if (!plants) return
  const n = Math.max(1, Math.round(Math.max(x1 - x0, y1 - y0) / 0.6))
  for (let i = 0; i < n; i++) {
    const t = (i + 0.5) / n
    const cx = x0 + (x1 - x0) * (x1 - x0 > y1 - y0 ? t : 0.5), cy = y0 + (y1 - y0) * (x1 - x0 > y1 - y0 ? 0.5 : t)
    b.blob(i % 2 ? 'hedge' : 'leavesLight', cx, cy, h + 0.22, 0.32, 0.8, 1)
    if (i % 3 === 1) b.blob(i % 2 ? 'pink' : 'yellow', cx + 0.1, cy - 0.1, h + 0.48, 0.07, 1, 0)
  }
}

function buildGreen(b: Builder) {
  // palmiers (comme sur la photo) : entrée et long de la clôture
  palm(b, 1.3, 1.9, 5.6, 1)
  palm(b, 8.6, 2.0, 6.2, 2)
  palm(b, 29.3, 0.6, 6.4, 3)
  palm(b, 29.2, 12.6, 5.8, 4)
  palm(b, 20.6, 0.9, 5.2, 5)
  // arbres d'ombrage dans la cour (fosses plantées)
  planter(b, 12.0, 10.6, 13.2, 11.8, 0.4, false)
  tree(b, 12.6, 11.2, 5.0, 1.6, 2)
  planter(b, 28.4, 9.4, 29.6, 10.6, 0.4, false)
  tree(b, 29.0, 10.0, 4.6, 1.4, 5)
  // jardinières le long de la clôture et devant la façade
  planter(b, 0.3, 0.3, 5.1, 1.0)
  planter(b, 6.9, 0.3, 9.6, 1.0)
  planter(b, 15.0, 0.3, 20.0, 1.0)
  planter(b, 21.3, 0.3, 28.6, 1.0)
  planter(b, 0.3, 3.0, 4.8, 3.7, 0.45)
  // potager pédagogique
  planter(b, 11.6, 0.6, 13.6, 1.6, 0.6)
  // arbres hors terrain (rue / voisins)
  tree(b, -3, -13, 6.5, 2.2, 7)
  tree(b, 9, -13, 7, 2.4, 8)
  tree(b, 21, -13, 6.2, 2.1, 9)
  tree(b, 33, -13, 6.8, 2.3, 10)
  tree(b, 26, 27, 7.5, 2.8, 11)
  tree(b, -8, 24, 6.5, 2.5, 12)
  tree(b, 38, 2, 6, 2.2, 13)
}

export const Playground = () => <Merged make={buildPlay} />
export const Greenery = () => <Merged make={buildGreen} />
