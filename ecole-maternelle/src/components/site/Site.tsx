import { Merged } from '../scene/Merged'
import type { Builder } from '../../lib/builder'
import type { MatKey } from '../../materials'
import { LOT, PREAU, PREAU_HEIGHT, STAIR, R1_FLOOR, GUARDRAIL_HEIGHT } from '../../data/schoolPlan'
import { guardrail } from '../building/Structure'

const W = LOT.width, D = LOT.depth, FH = LOT.fenceHeight

// ----------------------------------------------------------------------------- sol, rue, voisins
function buildGround(b: Builder) {
  // terrain : pavés autobloquants partout, puis zones de sol souple
  b.box('pavers', 0, 0, -0.04, W, D, 0)
  // cour en EPDM (bordure béton)
  const epdm = (m: MatKey, x0: number, y0: number, x1: number, y1: number) => {
    b.box('curb', x0 - 0.08, y0 - 0.08, 0, x1 + 0.08, y1 + 0.08, 0.025)
    b.box(m, x0, y0, 0, x1, y1, 0.03)
  }
  epdm('epdmGreen', 11.6, 2.6, 29.6, 11.9)
  epdm('epdmRed', 15.4, 3.4, 22.2, 9.6) // aire de jeux (amortissant)
  epdm('epdmBlue', 23.2, 3.4, 29.2, 8.6) // balançoires
  epdm('epdmYellow', 12.2, 8.3, 15.0, 11.4) // marelle / jeux au sol
  b.box('epdmSand', PREAU[0], PREAU[1] + 0.3, 0, PREAU[2] - 0.2, PREAU[3] - 0.2, 0.03) // sol du préau
  // marelle peinte
  const hop: [number, number][] = [[13.6, 8.7], [13.6, 9.3], [13.3, 9.9], [13.9, 9.9], [13.6, 10.5], [13.3, 11.1], [13.9, 11.1]]
  hop.forEach(([x, y], i) => b.box(i % 2 ? 'yellow' : 'roadLine', x - 0.26, y - 0.26, 0.03, x + 0.26, y + 0.26, 0.034))

  // trottoir, bordure, chaussée, trottoir d'en face
  b.box('sidewalk', -40, -3, -0.02, 70, 0, 0)
  b.box('curb', -40, -3.15, -0.15, 70, -3, 0)
  b.box('asphalt', -40, -11, -0.17, 70, -3.15, -0.15)
  for (let x = -38; x < 70; x += 6) b.box('roadLine', x, -7.1, -0.15, x + 3, -6.95, -0.148)
  b.box('curb', -40, -11.15, -0.15, 70, -11, 0)
  b.box('sidewalk', -40, -15, -0.02, 70, -11.15, 0)
  b.box('grass', -40, -40, -0.06, 70, -15, -0.02)
  // passage piéton devant l'école
  for (let k = 0; k < 7; k++) b.box('roadLine', 16 + k * 0.9, -10.6, -0.15, 16.5 + k * 0.9, -3.6, -0.147)
  // abords latéraux et arrière
  b.box('grass', -40, 0, -0.06, 0, 45, -0.02)
  b.box('grass', W, 0, -0.06, 70, 45, -0.02)
  b.box('grass', 0, D, -0.06, W, 45, -0.02)

  // bâtiments voisins (volumes simples, enduits clairs)
  const house = (x0: number, y0: number, x1: number, y1: number, h: number, m: MatKey) => {
    b.box(m, x0, y0, 0, x1, y1, h)
    b.box('concrete', x0 - 0.3, y0 - 0.3, h, x1 + 0.3, y1 + 0.3, h + 0.2)
    for (let x = x0 + 1.5; x < x1 - 1; x += 3) {
      for (let z = 1.0; z < h - 1; z += 3.2) b.box('blackAlu', x, y0 - 0.04, z, x + 1.4, y0, z + 1.5)
    }
  }
  house(-19, 3, -1.5, 16, 6.6, 'plasterPink')
  b.box('plaster', -20, 0, 0, -0.1, 0.2, 1.6) // clôture voisine
  house(31.5, 5, 46, 18, 9.8, 'plasterBlue')
  b.box('plaster', 30.1, 0, 0, 50, 0.2, 1.6)
  house(-6, 26, 14, 34, 7, 'plaster')
  house(16, 25, 34, 33, 10, 'plasterOcre')
  // en face
  house(-25, -27, -5, -17, 7, 'plasterSage')
  house(-1, -26, 22, -17, 10, 'plaster')
  house(26, -27, 45, -17, 6.5, 'plasterOcre')
}

// ----------------------------------------------------------------------------- clôture & portails
function buildFence(b: Builder) {
  const gate = LOT.gate, ped = LOT.pedestrianGate
  // clôture sur rue : muret blanc 1,00 m + lames noires jusqu'à 2,00 m, piliers maçonnés
  const segments: [number, number][] = [[0, ped.x0], [ped.x1, gate.x0], [gate.x1, W]]
  for (const [a, c] of segments) {
    b.box('plaster', a, 0, 0, c, 0.2, 1.0)
    b.box('steel', a, -0.02, 1.0, c, 0.22, 1.03)
    const n = Math.max(1, Math.round((c - a) / 2.5))
    for (let i = 0; i <= n; i++) {
      const x = Math.min(c - 0.15, Math.max(a + 0.15, a + ((c - a) * i) / n))
      b.box('plaster', x - 0.15, -0.05, 0, x + 0.15, 0.25, FH + 0.05)
      b.box('blackAlu', x - 0.17, -0.07, FH + 0.05, x + 0.17, 0.27, FH + 0.09)
    }
    for (let x = a + 0.3; x < c - 0.25; x += 0.1) b.box('blackAlu', x, 0.07, 1.03, x + 0.04, 0.13, FH - 0.04)
    b.box('blackAlu', a, 0.06, FH - 0.06, c, 0.14, FH)
  }
  // murs de clôture maçonnés 2,00 m (côtés et fond)
  b.box('plaster', 0, 0.2, 0, 0.2, 4.0, FH)
  b.box('plaster', W - 0.2, 0.2, 0, W, D, FH)
  b.box('plaster', 22.8, D - 0.2, 0, W - 0.2, D, FH)
  b.box('steel', W - 0.22, 0.2, FH, W + 0.02, D, FH + 0.03)

  // portail coulissant noir (4,50 m) + rail
  b.box('steel', gate.x0, 0.0, 0, gate.x1 + 4.6, 0.16, 0.02)
  b.box('blackAlu', gate.x0 + 0.02, 0.04, 0.08, gate.x1, 0.12, 0.16)
  b.box('blackAlu', gate.x0 + 0.02, 0.04, FH - 0.08, gate.x1, 0.12, FH)
  b.box('blackAlu', gate.x0 + 0.02, 0.04, 0.08, gate.x0 + 0.1, 0.12, FH)
  b.box('blackAlu', gate.x1 - 0.08, 0.04, 0.08, gate.x1, 0.12, FH)
  for (let x = gate.x0 + 0.18; x < gate.x1 - 0.1; x += 0.1) b.box('blackAlu', x, 0.05, 0.16, x + 0.06, 0.11, FH - 0.08)
  // portillon piéton sécurisé (ventouse + visiophone)
  b.box('blackAlu', ped.x0 + 0.03, 0.05, 0.05, ped.x1 - 0.03, 0.13, 0.12)
  b.box('blackAlu', ped.x0 + 0.03, 0.05, FH - 0.08, ped.x1 - 0.03, 0.13, FH)
  for (let x = ped.x0 + 0.05; x < ped.x1 - 0.05; x += 0.1) b.box('blackAlu', x, 0.06, 0.12, x + 0.06, 0.12, FH - 0.08)
  b.box('steel', ped.x0 - 0.12, -0.08, 1.25, ped.x0 - 0.02, -0.05, 1.5) // visiophone
  b.box('plaster', ped.x0 - 0.3, -0.05, 0, ped.x0, 0.25, FH + 0.4)
  b.box('plaster', ped.x1, -0.05, 0, ped.x1 + 0.3, 0.25, FH + 0.4)

  // accès piéton couvert : pergola noire du portillon jusqu'au hall
  const px0 = ped.x0 - 0.3, px1 = ped.x1 + 0.3
  for (const y of [0.45, 2.2, 3.9]) {
    b.box('blackAlu', px0, y - 0.05, 0, px0 + 0.1, y + 0.05, 2.75)
    b.box('blackAlu', px1 - 0.1, y - 0.05, 0, px1, y + 0.05, 2.75)
  }
  b.box('blackAlu', px0 - 0.1, 0.25, 2.75, px1 + 0.1, 4.0, 2.9)
  for (let y = 0.4; y < 3.9; y += 0.18) b.box('woodClad', px0, y, 2.68, px1, y + 0.08, 2.75)
  // bande podotactile / cheminement
  b.box('sidewalk', ped.x0, 0.2, 0, ped.x1, 4.0, 0.012)
}

// ----------------------------------------------------------------------------- escalier extérieur
/**
 * Escalier extérieur 1,50 m : 2 volées de 11 contremarches (h ≈ 16,6 cm, giron 29 cm),
 * palier intermédiaire de 1,50 m, contremarches pleines, nez de marche antidérapants
 * jaunes, garde-corps 1,20 m et double main courante (adulte 0,90 m / enfant 0,60 m),
 * portillon en pied d'escalier.
 */
export function buildStair(b: Builder) {
  const { x0, x1, yStart, tread, risersPerFlight: n, landing } = STAIR
  const total = 2 * n
  const rise = R1_FLOOR / total
  const flight2Start = yStart + (n - 1) * tread + landing
  // marches
  const step = (k: number, y0: number) => {
    const ztop = k * rise
    b.box('concrete', x0, y0, Math.max(0, ztop - rise - 0.18), x1, y0 + tread, ztop - 0.012)
    b.box('tile', x0, y0, ztop - 0.012, x1, y0 + tread, ztop)
    b.box('yellow', x0 + 0.05, y0, ztop - 0.002, x1 - 0.05, y0 + 0.05, ztop + 0.004) // nez antidérapant
  }
  for (let k = 1; k < n; k++) step(k, yStart + (k - 1) * tread)
  const zl = n * rise
  // palier + poteau
  b.box('concrete', x0, flight2Start - landing, zl - 0.2, x1, flight2Start, zl - 0.012)
  b.box('tile', x0, flight2Start - landing, zl - 0.012, x1, flight2Start, zl)
  for (let k = n + 1; k < total; k++) step(k, flight2Start + (k - n - 1) * tread)
  b.box('blackAlu', x1 - 0.2, flight2Start - landing + 0.1, 0, x1 - 0.08, flight2Start - landing + 0.22, zl - 0.2)
  b.box('blackAlu', x1 - 0.2, flight2Start - 0.22, 0, x1 - 0.08, flight2Start - 0.1, zl - 0.2)
  // limons noirs
  const yEnd = flight2Start + (n - 1) * tread
  for (const x of [x0 - 0.03, x1 + 0.03]) {
    b.beam('blackAlu', [x, yStart - 0.1, 0], [x, yStart + (n - 1) * tread, zl - 0.12], 0.06, 0.3)
    b.beam('blackAlu', [x, flight2Start - landing, zl - 0.12], [x, flight2Start, zl - 0.12], 0.06, 0.3)
    b.beam('blackAlu', [x, flight2Start, zl - 0.12], [x, yEnd, R1_FLOOR - 0.12], 0.06, 0.3)
  }
  // garde-corps et double main courante, côté cour (x1) et côté galerie (x0)
  const H = GUARDRAIL_HEIGHT
  const slope = (y: number) => (y < yStart ? 0 : y < yStart + (n - 1) * tread ? ((y - yStart) / ((n - 1) * tread)) * (zl - rise) + rise
    : y < flight2Start ? zl : Math.min(R1_FLOOR, zl + ((y - flight2Start) / ((n - 1) * tread)) * (R1_FLOOR - zl - rise) + rise))
  for (const [x, outer] of [[x1 + 0.04, true], [x0 - 0.04, false]] as [number, boolean][]) {
    const ys: number[] = []
    for (let y = yStart; y <= yEnd + 0.001; y += 0.11) ys.push(y)
    for (const y of ys) if (outer) b.box('blackAlu', x - 0.009, y - 0.009, slope(y), x + 0.009, y + 0.009, slope(y) + H)
    const pts = [yStart - 0.3, yStart, yStart + (n - 1) * tread, flight2Start, yEnd, yEnd + 0.15]
    for (let i = 0; i < pts.length - 1; i++) {
      const ya = pts[i], yb = pts[i + 1]
      if (outer) b.bar('wood', [x, ya, slope(ya) + H], [x, yb, slope(yb) + H], 0.03)
      b.bar('steel', [x + (outer ? -0.06 : 0.06), ya, slope(ya) + 0.9], [x + (outer ? -0.06 : 0.06), yb, slope(yb) + 0.9], 0.022)
      b.bar('steel', [x + (outer ? -0.06 : 0.06), ya, slope(ya) + 0.6], [x + (outer ? -0.06 : 0.06), yb, slope(yb) + 0.6], 0.02)
    }
    for (const y of [yStart, yStart + (n - 1) * tread, flight2Start, yEnd]) b.box('blackAlu', x - 0.025, y - 0.025, slope(y), x + 0.025, y + 0.025, slope(y) + H + 0.02)
  }
  // portillon (fermé) en pied d'escalier, poignée en hauteur adulte
  b.box('blackAlu', x0, yStart - 0.45, 0, x0 + 0.05, yStart - 0.4, 1.25)
  b.box('blackAlu', x1 - 0.05, yStart - 0.45, 0, x1, yStart - 0.4, 1.25)
  b.box('blackAlu', x0 + 0.05, yStart - 0.44, 1.12, x1 - 0.05, yStart - 0.41, 1.15)
  b.box('blackAlu', x0 + 0.05, yStart - 0.44, 0.1, x1 - 0.05, yStart - 0.41, 0.13)
  for (let x = x0 + 0.12; x < x1 - 0.08; x += 0.11) b.box('blackAlu', x, yStart - 0.435, 0.13, x + 0.018, yStart - 0.415, 1.12)
  b.box('steel', x1 - 0.2, yStart - 0.47, 1.4, x1 - 0.06, yStart - 0.38, 1.48)
  // garde-corps du palier côté rue
  guardrail(b, x1 + 0.04, flight2Start - landing, x1 + 0.04, flight2Start, zl, H)
}

// ----------------------------------------------------------------------------- préau
function buildPreau(b: Builder) {
  const [x0, y0, x1, y1] = PREAU
  const h = PREAU_HEIGHT
  const cols: [number, number][] = [[x0 + 0.4, y0 + 0.4], [x0 + 3.5, y0 + 0.4], [x1 - 0.5, y0 + 0.4], [x1 - 0.5, (y0 + y1) / 2 + 0.5], [x1 - 0.5, y1 - 0.5]]
  for (const [x, y] of cols) b.box('blackAlu', x - 0.08, y - 0.08, 0, x + 0.08, y + 0.08, h)
  b.box('blackMatte', x0 - 0.2, y0 - 0.3, h, x1 + 0.1, y1, h + 0.25) // toiture sombre
  b.box('woodClad', x0 - 0.2, y0 - 0.3, h - 0.02, x1 + 0.1, y1, h)
  b.box('blackAlu', x0 - 0.22, y0 - 0.33, h - 0.05, x1 + 0.12, y0 - 0.3, h + 0.3)
  for (let x = x0 + 1; x < x1 - 0.6; x += 2.2) b.box('ledPanel', x, (y0 + y1) / 2 - 0.3, h - 0.035, x + 0.6, (y0 + y1) / 2 + 0.3, h - 0.02)
  // bancs et tables basses
  for (const y of [15.5, 18.5]) {
    b.box('birch', 24.2, y, 0.52, 28.4, y + 0.7, 0.56)
    for (const x of [24.4, 28.0]) b.box('blackAlu', x, y + 0.1, 0, x + 0.06, y + 0.6, 0.52)
    for (const dy of [-0.45, 1.05]) {
      b.box('birch', 24.2, y + dy, 0.3, 28.4, y + dy + 0.3, 0.34)
      for (const x of [24.4, 28.0]) b.box('blackAlu', x, y + dy + 0.05, 0, x + 0.06, y + dy + 0.25, 0.3)
    }
  }
  // fontaine à eau
  b.cyl('steel', 29.3, 13.6, 0, 0.75, 0.18)
  b.cyl('steel', 29.3, 13.6, 0.75, 0.82, 0.25)
  // casiers / bacs à jouets colorés
  ;(['red', 'yellow', 'blue', 'green'] as MatKey[]).forEach((m, i) => b.box(m, 23.4 + i * 0.7, 21.0, 0, 24.0 + i * 0.7, 21.6, 0.55))
}

export const SiteGround = () => <Merged make={buildGround} />
export const Fence = () => <Merged make={buildFence} />
export const Stair = () => <Merged make={buildStair} />
export const Preau = () => <Merged make={buildPreau} />
