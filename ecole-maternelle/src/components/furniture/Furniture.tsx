import { Merged } from '../scene/Merged'
import type { Builder } from '../../lib/builder'
import type { MatKey } from '../../materials'
import { LEVELS, type Rect } from '../../data/schoolPlan'

const room = (lvl: 0 | 1, id: string) => LEVELS[lvl].rooms.find((r) => r.id === id)!.rect
const COLORS: MatKey[] = ['red', 'yellow', 'blue', 'green', 'orange', 'sky', 'pink', 'purple']

// ----------------------------------------------------------------------------- éléments de base

/** chaise enfant (assise 31 cm), `rot` = direction vers laquelle l'enfant regarde */
function chair(b: Builder, x: number, y: number, z: number, rot: number, m: MatKey) {
  const s = 0.3, sh = 0.31
  for (const [dx, dy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) b.boxC('steel', x + dx * 0.12, y + dy * 0.12, z + sh / 2, 0.022, 0.022, sh)
  b.boxC(m, x, y, z + sh, s, s, 0.025, rot)
  const bx = x - Math.cos(rot) * 0.15, by = y - Math.sin(rot) * 0.15
  b.boxC(m, bx, by, z + sh + 0.2, 0.025, s, 0.18, rot)
}

function table(b: Builder, cx: number, cy: number, z: number, w: number, d: number, h: number, top: MatKey = 'birch', legs: MatKey = 'birch') {
  b.box(top, cx - w / 2, cy - d / 2, z + h - 0.03, cx + w / 2, cy + d / 2, z + h)
  for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
    const x = cx + sx * (w / 2 - 0.05), y = cy + sy * (d / 2 - 0.05)
    b.box(legs, x - 0.025, y - 0.025, z, x + 0.025, y + 0.025, z + h - 0.03)
  }
}

/** meuble bas à casiers colorés le long d'un mur (alongX = parallèle à x) */
function lowShelf(b: Builder, x0: number, y0: number, x1: number, y1: number, z: number, h = 0.8, bins = true) {
  b.box('whiteLam', x0, y0, z, x1, y1, z + h)
  b.box('birch', x0 - 0.01, y0 - 0.01, z + h, x1 + 0.01, y1 + 0.01, z + h + 0.025)
  if (!bins) return
  const alongX = x1 - x0 > y1 - y0
  const L = alongX ? x1 - x0 : y1 - y0
  const n = Math.floor(L / 0.36)
  for (let i = 0; i < n; i++) for (let j = 0; j < 2; j++) {
    const a = (alongX ? x0 : y0) + 0.03 + i * (L / n)
    const zz = z + 0.06 + j * (h / 2)
    const m = COLORS[(i + j * 3) % COLORS.length]
    if (alongX) b.box(m, a, y0 - 0.01, zz, a + L / n - 0.06, y1 - 0.05, zz + h / 2 - 0.12)
    else b.box(m, x0 - 0.01, a, zz, x1 - 0.05, a + L / n - 0.06, zz + h / 2 - 0.12)
  }
}

function tallCabinet(b: Builder, x0: number, y0: number, x1: number, y1: number, z: number, h = 1.9, m: MatKey = 'whiteLam') {
  b.box(m, x0, y0, z, x1, y1, z + h)
  const alongX = x1 - x0 > y1 - y0
  const L = alongX ? x1 - x0 : y1 - y0
  for (let a = 0.5; a < L; a += 0.5) {
    if (alongX) b.box('steel', x0 + a - 0.01, y0 - 0.012, z + h / 2 - 0.1, x0 + a + 0.01, y0, z + h / 2 + 0.1)
    else b.box('steel', x1, y0 + a - 0.01, z + h / 2 - 0.1, x1 + 0.012, y0 + a + 0.01, z + h / 2 + 0.1)
  }
}

/** bibliothèque ouverte avec livres colorés */
function bookcase(b: Builder, x0: number, y0: number, x1: number, y1: number, z: number, h: number) {
  const alongX = x1 - x0 > y1 - y0
  const L = alongX ? x1 - x0 : y1 - y0
  const shelves = Math.round(h / 0.35)
  b.box('birch', x0, y0, z, x1, y1, z + 0.02)
  for (let k = 1; k <= shelves; k++) b.box('birch', x0, y0, z + k * (h / shelves) - 0.02, x1, y1, z + k * (h / shelves))
  if (alongX) { b.box('birch', x0, y0, z, x0 + 0.02, y1, z + h); b.box('birch', x1 - 0.02, y0, z, x1, y1, z + h) }
  else { b.box('birch', x0, y0, z, x1, y0 + 0.02, z + h); b.box('birch', x0, y1 - 0.02, z, x1, y1, z + h) }
  let s = 7
  const r = () => ((s = (s * 16807) % 2147483647) / 2147483647)
  for (let k = 0; k < shelves; k++) {
    let a = 0.05
    const zz = z + k * (h / shelves) + 0.02
    while (a < L - 0.1) {
      const t = 0.03 + r() * 0.04, bh = 0.18 + r() * 0.1
      const m = COLORS[Math.floor(r() * COLORS.length)]
      if (r() > 0.12) {
        if (alongX) b.box(m, x0 + a, y0 + 0.03, zz, x0 + a + t, y1 - 0.03, zz + bh)
        else b.box(m, x0 + 0.03, y0 + a, zz, x1 - 0.03, y0 + a + t, zz + bh)
      }
      a += t + 0.005
    }
  }
}

function wc(b: Builder, x: number, y: number, z: number, child: boolean, facing: number) {
  const h = child ? 0.28 : 0.42, r = child ? 0.16 : 0.2
  b.cyl('ceramic', x, y, z, z + h - 0.04, r * 0.7, r, 16)
  b.cyl('whiteLam', x, y, z + h - 0.04, z + h, r + 0.01, r + 0.01, 16)
  const bx = x - Math.cos(facing) * (r + 0.08), by = y - Math.sin(facing) * (r + 0.08)
  b.boxC('ceramic', bx, by, z + h + 0.15, 0.16, child ? 0.32 : 0.4, child ? 0.3 : 0.4, facing)
}

// ----------------------------------------------------------------------------- pièces

/** classe de 27 élèves : 4 tables de 6 + 1 table de 3, coin regroupement, tableau, rangements */
function classroom(b: Builder, r: Rect, z: number, accent: MatKey) {
  const [x0, y0, x1, y1] = r
  // tableau blanc bas (hauteur enfant) + affichage liège
  b.box('blackAlu', x0 + 0.45, y1 - 0.03, z + 0.68, x0 + 3.05, y1, z + 1.72)
  b.box('chalk', x0 + 0.5, y1 - 0.035, z + 0.72, x0 + 3.0, y1 - 0.03, z + 1.68)
  b.box('corkBoard', x0 + 3.4, y1 - 0.025, z + 0.9, x0 + 5.6, y1, z + 1.8)
  for (let i = 0; i < 8; i++) b.box(COLORS[i], x0 + 3.5 + (i % 4) * 0.52, y1 - 0.03, z + 1.0 + Math.floor(i / 4) * 0.42, x0 + 3.85 + (i % 4) * 0.52, y1 - 0.025, z + 1.3 + Math.floor(i / 4) * 0.42)
  // coin regroupement : tapis + bancs
  b.box('rug', x0 + 0.4, y1 - 2.5, z, x0 + 3.1, y1 - 0.35, z + 0.012)
  b.box(accent === 'plasterBlue' ? 'rugBlue' : 'mint', x0 + 0.9, y1 - 2.1, z + 0.012, x0 + 2.6, y1 - 0.75, z + 0.016)
  b.box('birch', x0 + 0.35, y1 - 2.55, z, x0 + 3.15, y1 - 2.25, z + 0.26)
  b.box('birch', x0 + 0.1, y1 - 2.5, z, x0 + 0.4, y1 - 0.35, z + 0.26)
  // tables (h 53 cm) et 27 chaises
  const T = [[x0 + 1.5, y0 + 1.85], [x0 + 3.75, y0 + 1.85], [x0 + 6.0, y0 + 1.85], [x0 + 1.5, y0 + 3.75], [x0 + 3.75, y0 + 3.75]]
  let c = 0
  T.forEach(([tx, ty], i) => {
    table(b, tx, ty, z, 1.4, 0.75, 0.53, 'birch', COLORS[i % COLORS.length])
    const seats: [number, number, number][] = [
      [tx - 0.4, ty - 0.6, Math.PI / 2], [tx + 0.4, ty - 0.6, Math.PI / 2],
      [tx - 0.4, ty + 0.6, -Math.PI / 2], [tx + 0.4, ty + 0.6, -Math.PI / 2],
      [tx - 0.95, ty, 0], [tx + 0.95, ty, Math.PI],
    ]
    for (const [sx, sy, rot] of seats) if (c < 27) chair(b, sx, sy, z, rot, COLORS[c++ % 4])
  })
  // dernière table : 3 chaises
  table(b, x0 + 6.0, y0 + 3.75, z, 1.2, 0.75, 0.53, 'birch', 'purple')
  for (const [sx, sy, rot] of [[x0 + 5.6, y0 + 3.15, Math.PI / 2], [x0 + 6.4, y0 + 3.15, Math.PI / 2], [x0 + 6.0, y0 + 4.35, -Math.PI / 2]] as [number, number, number][]) if (c < 27) chair(b, sx, sy, z, rot, COLORS[c++ % 4])
  // bureau de l'enseignant
  table(b, x1 - 1.2, y1 - 1.0, z, 1.4, 0.7, 0.75, 'whiteLam', 'blackAlu')
  b.box('blackMatte', x1 - 1.45, y1 - 0.65, z + 0.75, x1 - 0.95, y1 - 0.55, z + 1.05)
  b.boxC('blackMatte', x1 - 1.2, y1 - 1.6, z + 0.46, 0.45, 0.45, 0.06)
  b.boxC('steel', x1 - 1.2, y1 - 1.6, z + 0.22, 0.05, 0.05, 0.44)
  // rangements bas (côté mur latéral) + bibliothèque du coin lecture
  lowShelf(b, x1 - 0.42, y0 + 0.9, x1 - 0.02, y1 - 2.2, z, 0.8)
  bookcase(b, x0 + 3.5, y1 - 0.32, x0 + 5.8, y1 - 0.02, z, 0.7)
  // casiers à doudous près de la porte
  lowShelf(b, x0 + 0.02, y0 + 1.2, x0 + 0.4, y0 + 3.6, z, 1.1)
  // plantes
  b.cyl('concrete', x1 - 0.4, y0 + 0.4, z, z + 0.35, 0.18, 0.22)
  b.blob('leaves', x1 - 0.4, y0 + 0.4, z + 0.65, 0.32, 1.1, 1)
}

/** sanitaires enfants : 4 mini-WC à cloisons basses, auge de lavabos à 55 cm, WC adulte/PMR */
function sanitaires(b: Builder, r: Rect, z: number) {
  const [x0, y0, x1, y1] = r
  // faïence murale jusqu'à 1,50 m
  b.box('tileWall', x0, y0 + 0.15, z, x0 + 0.01, y1, z + 1.5)
  b.box('tileWall', x1 - 0.01, y0 + 0.15, z, x1, y1, z + 1.5)
  b.box('tileWall', x0, y1 - 0.01, z, x1, y1, z + 1.5)
  // 4 mini-WC + cloisons basses colorées (h 1,20, surélevées de 15 cm, sans porte)
  const pitch = 0.9, first = y0 + 1.45
  const parts: MatKey[] = ['mint', 'pastelBlue', 'pastelPink', 'ocre', 'mint']
  for (let i = 0; i <= 4; i++) {
    const y = first - pitch / 2 + i * pitch
    b.box(parts[i], x0, y - 0.015, z + 0.15, x0 + 1.15, y + 0.015, z + 1.35)
    b.box('steel', x0 + 1.1, y - 0.02, z, x0 + 1.14, y + 0.02, z + 0.15)
  }
  for (let i = 0; i < 4; i++) {
    const y = first + i * pitch
    wc(b, x0 + 0.42, y, z, true, 0)
    b.cyl('whiteLam', x0 + 0.04, y + 0.32, z + 0.55, z + 0.67, 0.06, 0.06, 10) // dérouleur
  }
  // auge de lavabos collective à 0,55 m + 4 robinets + miroir bas
  const ty0 = y0 + 0.9, ty1 = y0 + 4.2
  b.box('ceramic', x1 - 0.5, ty0, z + 0.4, x1, ty1, z + 0.55)
  b.box('steel', x1 - 0.48, ty0, z, x1 - 0.44, ty1, z + 0.4)
  for (let i = 0; i < 4; i++) {
    const y = ty0 + 0.4 + i * 0.8
    b.box('steel', x1 - 0.12, y - 0.03, z + 0.55, x1 - 0.06, y + 0.03, z + 0.72)
    b.box('steel', x1 - 0.22, y - 0.015, z + 0.68, x1 - 0.06, y + 0.015, z + 0.71)
    b.box('whiteLam', x1 - 0.1, y + 0.25, z + 0.8, x1 - 0.01, y + 0.37, z + 1.0) // savon
  }
  b.box('mirror', x1 - 0.015, ty0, z + 0.78, x1 - 0.005, ty1, z + 1.3)
  // WC adulte / PMR fermé (cloison pleine + porte)
  const yp = y1 - 1.85
  b.box('plasterInt', x0, yp - 0.05, z, x0 + 1.75, yp + 0.05, z + 2.4)
  b.box('plasterInt', x0 + 2.65, yp - 0.05, z, x1, yp + 0.05, z + 2.4)
  b.box('plasterInt', x0, yp - 0.05, z + 2.2, x1, yp + 0.05, z + 2.4)
  b.boxC('whiteLam', x0 + 1.78, yp - 0.42, z + 1.05, 0.04, 0.9, 2.08, 0) // porte ouverte
  wc(b, x0 + 0.45, y1 - 0.5, z, false, 0)
  b.bar('steel', [x0 + 0.06, y1 - 0.9, z + 0.75], [x0 + 0.06, y1 - 0.15, z + 0.75], 0.018)
  b.box('ceramic', x1 - 0.45, y1 - 0.7, z + 0.7, x1, y1 - 0.2, z + 0.82)
}

function buildRdc(b: Builder) {
  const z = LEVELS[0].floorTop
  classroom(b, room(0, 'classe1'), z, 'plasterSage')
  sanitaires(b, room(0, 'sanit0'), z)

  // direction : bureau face à la fenêtre (vue sur le portail), armoires, table de réunion
  {
    const [x0, y0, x1, y1] = room(0, 'direction')
    table(b, x0 + 2.2, y0 + 1.3, z, 1.6, 0.8, 0.75, 'woodFloor', 'blackAlu')
    b.box('blackMatte', x0 + 1.95, y0 + 1.5, z + 0.75, x0 + 2.45, y0 + 1.58, z + 1.08)
    b.boxC('blackMatte', x0 + 2.2, y0 + 2.05, z + 0.48, 0.5, 0.5, 0.08)
    b.boxC('blackMatte', x0 + 2.2, y0 + 2.27, z + 0.8, 0.5, 0.06, 0.55)
    b.boxC('steel', x0 + 2.2, y0 + 2.05, z + 0.22, 0.05, 0.05, 0.44)
    tallCabinet(b, x0 + 0.02, y0 + 0.3, x0 + 0.45, y1 - 0.3, z, 1.95)
    table(b, x0 + 2.4, y1 - 1.1, z, 1.2, 1.2, 0.74, 'whiteLam', 'blackAlu')
    for (const [dx, dy] of [[-0.75, 0], [0.75, 0], [0, 0.75]]) b.boxC('fabricSage', x0 + 2.4 + dx, y1 - 1.1 + dy, z + 0.46, 0.45, 0.45, 0.07)
    b.box('whiteLam', x1 - 0.5, y0 + 0.3, z, x1 - 0.02, y0 + 1.5, z + 0.9) // imprimante / rangement
    b.cyl('concrete', x1 - 0.35, y1 - 0.35, z, z + 0.4, 0.18, 0.22)
    b.blob('leaves', x1 - 0.35, y1 - 0.35, z + 0.8, 0.35, 1.3, 1)
  }
  // hall : banque d'accueil, banc, panneau d'affichage
  {
    const [x0, y0, x1, y1] = room(0, 'hall')
    b.box('woodClad', x0 + 0.1, y0 + 2.2, z, x0 + 0.6, y1 - 0.4, z + 1.05)
    b.box('whiteLam', x0 + 0.05, y0 + 2.15, z + 1.05, x0 + 0.65, y1 - 0.35, z + 1.1)
    b.box('birch', x1 - 0.45, y0 + 1.2, z + 0.32, x1 - 0.05, y0 + 3.2, z + 0.37)
    b.box('blackAlu', x1 - 0.4, y0 + 1.3, z, x1 - 0.1, y0 + 1.36, z + 0.32)
    b.box('blackAlu', x1 - 0.4, y0 + 3.04, z, x1 - 0.1, y0 + 3.1, z + 0.32)
    b.box('corkBoard', x1 - 0.02, y0 + 1.2, z + 1.2, x1, y0 + 3.2, z + 2.0)
  }
  // infirmerie : lit, lavabo, armoire à pharmacie, bureau
  {
    const [x0, y0, x1, y1] = room(0, 'infirmerie')
    b.box('whiteLam', x0 + 0.1, y1 - 2.1, z, x0 + 0.95, y1 - 0.1, z + 0.45)
    b.box('mattress', x0 + 0.12, y1 - 2.08, z + 0.45, x0 + 0.93, y1 - 0.12, z + 0.6)
    b.box('fabricBeige', x0 + 0.2, y1 - 0.55, z + 0.6, x0 + 0.85, y1 - 0.2, z + 0.7)
    b.box('whiteLam', x1 - 0.6, y0 + 0.2, z, x1 - 0.02, y0 + 1.4, z + 0.85)
    b.box('ceramic', x1 - 0.55, y0 + 0.45, z + 0.85, x1 - 0.1, y0 + 1.0, z + 0.9)
    b.box('steel', x1 - 0.15, y0 + 0.7, z + 0.9, x1 - 0.08, y0 + 0.76, z + 1.1)
    b.box('mirror', x1 - 0.015, y0 + 0.45, z + 1.1, x1 - 0.005, y0 + 1.0, z + 1.6)
    tallCabinet(b, x1 - 0.45, y0 + 1.6, x1 - 0.02, y0 + 2.6, z, 1.9)
    b.box('red', x1 - 0.03, y0 + 1.95, z + 1.4, x1 - 0.015, y0 + 2.25, z + 1.7)
    table(b, x0 + 1.9, y0 + 0.65, z, 1.1, 0.6, 0.75, 'whiteLam', 'blackAlu')
  }
  // local entretien
  {
    const [x0, y0, x1, y1] = room(0, 'entretien')
    tallCabinet(b, x0 + 0.02, y0 + 0.2, x0 + 0.5, y1 - 0.2, z, 1.95, 'steel')
    b.box('ceramic', x1 - 0.65, y1 - 0.65, z + 0.5, x1 - 0.05, y1 - 0.05, z + 0.85)
    b.box('blue', x1 - 1.5, y0 + 0.5, z + 0.1, x1 - 0.8, y0 + 1.2, z + 0.9)
  }
  // couloir : patères et bancs pour les manteaux
  {
    const [x0, , x1, y1] = room(0, 'couloir0')
    b.box('birch', x0 + 0.5, y1 - 0.4, z + 0.3, x1 - 0.6, y1 - 0.05, z + 0.34)
    b.box('birch', x0 + 0.5, y1 - 0.06, z + 1.0, x1 - 0.6, y1 - 0.02, z + 1.15)
    for (let x = x0 + 0.7; x < x1 - 0.7; x += 0.3) b.box(COLORS[Math.round(x * 10) % 8], x, y1 - 0.12, z + 1.05, x + 0.03, y1 - 0.06, z + 1.1)
  }
  // cantine : point d'eau, 3 tables basses et bancs
  {
    const [x0, y0, x1, y1] = room(0, 'cantine')
    b.box('whiteLam', x0 + 0.05, y1 - 0.6, z, x0 + 2.6, y1 - 0.02, z + 0.85)
    b.box('steel', x0 + 0.03, y1 - 0.62, z + 0.85, x0 + 2.62, y1 - 0.02, z + 0.88)
    b.box('steel', x0 + 0.9, y1 - 0.5, z + 0.7, x0 + 1.5, y1 - 0.1, z + 0.86)
    b.box('steel', x0 + 1.15, y1 - 0.1, z + 0.88, x0 + 1.22, y1 - 0.04, z + 1.15)
    b.box('tileWall', x0 + 0.05, y1 - 0.01, z + 0.88, x0 + 2.6, y1, z + 1.5)
    tallCabinet(b, x1 - 0.65, y1 - 0.65, x1 - 0.05, y1 - 0.05, z, 1.8, 'steel') // réfrigérateur
    for (let i = 0; i < 3; i++) {
      const cy = y0 + 1.2 + i * 1.65
      table(b, (x0 + x1) / 2, cy, z, 2.4, 0.7, 0.53, 'whiteLam', COLORS[i])
      for (const dy of [-0.6, 0.6]) {
        b.box(COLORS[i + 3], (x0 + x1) / 2 - 1.15, cy + dy - 0.15, z + 0.28, (x0 + x1) / 2 + 1.15, cy + dy + 0.15, z + 0.31)
        for (const dx of [-1.0, 1.0]) b.box('steel', (x0 + x1) / 2 + dx - 0.02, cy + dy - 0.1, z, (x0 + x1) / 2 + dx + 0.02, cy + dy + 0.1, z + 0.28)
      }
    }
  }
  // motricité / sieste : tapis, blocs de mousse, espalier, couchettes empilées
  {
    const [x0, y0, x1, y1] = room(0, 'motricite')
    const mats: MatKey[] = ['blue', 'red', 'yellow', 'green', 'blue', 'orange']
    mats.forEach((m, i) => b.box(m, x0 + 1.0 + (i % 3) * 1.25, y0 + 1.6 + Math.floor(i / 3) * 2.05, z, x0 + 2.2 + (i % 3) * 1.25, y0 + 3.6 + Math.floor(i / 3) * 2.05, z + 0.08))
    b.box('purple', x1 - 2.6, y0 + 1.5, z, x1 - 2.0, y0 + 2.1, z + 0.6)
    b.cyl('yellow', x1 - 1.4, y0 + 1.8, z, z + 0.5, 0.3, 0.3, 18)
    b.boxC('green', x1 - 2.2, y0 + 3.2, z + 0.2, 1.2, 0.6, 0.4, 0, 0, -0.3)
    b.box('red', x1 - 1.6, y0 + 4.0, z, x1 - 1.0, y0 + 4.6, z + 0.3)
    for (let k = 0; k < 9; k++) b.box('birch', x0 + 2.2 + k * 0.4, y1 - 0.12, z, x0 + 2.25 + k * 0.4, y1 - 0.05, z + 2.2)
    for (let j = 1; j < 11; j++) b.bar('birch', [x0 + 2.2, y1 - 0.1, z + j * 0.2], [x0 + 5.45, y1 - 0.1, z + j * 0.2], 0.018, 6)
    for (let k = 0; k < 8; k++) b.box(k % 2 ? 'mattress' : 'sky', x1 - 1.45, y1 - 1.7, z + k * 0.12, x1 - 0.15, y1 - 0.2, z + k * 0.12 + 0.1)
  }
}

function buildR1(b: Builder) {
  const z = LEVELS[1].floorTop
  classroom(b, room(1, 'classe3'), z, 'plasterOcre')
  classroom(b, room(1, 'classe2'), z, 'plasterBlue')
  sanitaires(b, room(1, 'sanit1'), z)
  // bibliothèque : rayonnages bas, tapis, poufs, tables rondes
  {
    const [x0, y0, x1, y1] = room(1, 'biblio')
    bookcase(b, x0 + 0.02, y0 + 0.3, x0 + 0.32, y1 - 0.3, z, 1.05)
    bookcase(b, x0 + 1.0, y1 - 0.32, x1 - 1.0, y1 - 0.02, z, 1.05)
    b.cyl('rugBlue', x0 + 2.4, y0 + 2.2, z, z + 0.012, 1.3, 1.3, 32)
    ;(['red', 'yellow', 'green', 'purple', 'orange'] as MatKey[]).forEach((m, i) => {
      const a = (i / 5) * Math.PI * 2
      b.blob(m, x0 + 2.4 + Math.cos(a) * 0.85, y0 + 2.2 + Math.sin(a) * 0.85, z + 0.17, 0.27, 0.6, 1)
    })
    for (const cx of [x1 - 2.6, x1 - 1.1]) {
      b.cyl('birch', cx, y0 + 1.6, z + 0.5, z + 0.53, 0.5, 0.5, 24)
      b.cyl('steel', cx, y0 + 1.6, z, z + 0.5, 0.04)
      for (let k = 0; k < 3; k++) chair(b, cx + Math.cos(k * 2.1) * 0.7, y0 + 1.6 + Math.sin(k * 2.1) * 0.7, z, k * 2.1 + Math.PI, COLORS[k + 2])
    }
  }
  // réserve : rayonnages métalliques
  {
    const [x0, y0, x1, y1] = room(1, 'reserve')
    for (const y of [y0 + 0.05, y1 - 0.55]) {
      b.box('steel', x0 + 0.3, y, z, x1 - 0.3, y + 0.5, z + 0.02)
      for (let k = 1; k <= 4; k++) b.box('steel', x0 + 0.3, y, z + k * 0.5, x1 - 0.3, y + 0.5, z + k * 0.5 + 0.02)
      for (let x = x0 + 0.5; x < x1 - 0.4; x += 0.55) for (let k = 0; k < 4; k++) b.box(COLORS[(Math.round(x * 3) + k) % 8], x, y + 0.05, z + k * 0.5 + 0.03, x + 0.4, y + 0.45, z + k * 0.5 + 0.33)
    }
  }
  // salle des enseignants : grande table, kitchenette, casiers
  {
    const [x0, y0, x1, y1] = room(1, 'profs')
    table(b, (x0 + x1) / 2, (y0 + y1) / 2, z, 1.1, 3.0, 0.75, 'woodFloor', 'blackAlu')
    for (let k = 0; k < 4; k++) for (const s of [-1, 1]) {
      const cx = (x0 + x1) / 2 + s * 0.8, cy = (y0 + y1) / 2 - 1.1 + k * 0.73
      b.boxC('fabricSage', cx, cy, z + 0.46, 0.46, 0.46, 0.07)
      b.boxC('fabricSage', cx + s * 0.21, cy, z + 0.78, 0.06, 0.46, 0.5)
      b.boxC('steel', cx, cy, z + 0.22, 0.05, 0.05, 0.44)
    }
    b.box('whiteLam', x0 + 0.05, y1 - 0.62, z, x1 - 0.05, y1 - 0.02, z + 0.9)
    b.box('concrete', x0 + 0.03, y1 - 0.64, z + 0.9, x1 - 0.03, y1 - 0.02, z + 0.94)
    b.box('whiteLam', x0 + 0.05, y1 - 0.4, z + 1.5, x1 - 0.05, y1 - 0.02, z + 2.2)
    tallCabinet(b, x0 + 0.02, y0 + 0.3, x0 + 0.45, y0 + 2.4, z, 1.95, 'woodClad')
  }
}

export const FurnitureRdc = () => <Merged make={buildRdc} />
export const FurnitureR1 = () => <Merged make={buildR1} />
