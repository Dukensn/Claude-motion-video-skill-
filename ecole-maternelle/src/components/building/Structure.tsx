import { Merged } from '../scene/Merged'
import { insetRects } from '../../lib/walls'
import type { Builder } from '../../lib/builder'
import {
  GALLERIES, GALLERIES_R1, GUARDRAIL_HEIGHT, LEVELS, LOW_ROOFS, PARAPET, PLINTH, R1_FLOOR, ROOF_TOP, SLAB, STAIR, WINGS, WINGS_R1, type Rect,
} from '../../data/schoolPlan'

const RDC_CEIL = LEVELS[0].ceiling
const R1_CEIL = LEVELS[1].ceiling
const ALL = [...WINGS, ...GALLERIES]
const ALL_R1 = [...WINGS_R1, ...GALLERIES_R1]

/** poteaux de galerie (noirs, 25×25) le long des bords côté cour */
export const COLUMNS: [number, number][] = [
  [9.375, 4.125], [9.375, 8.3], [9.375, 12.625],
  [13.0, 12.625], [15.025, 12.625], [18.9, 12.625], [22.675, 12.625],
]
/** poteaux qui montent jusqu'au toit de l'étage */
const COLUMNS_R1 = COLUMNS.filter(([x, y]) => x <= 15.1 && y >= 8.2)

/** garde-corps 1,20 m à barreaudage vertical (non escaladable : pas de lisse intermédiaire) */
export function guardrail(b: Builder, ax: number, ay: number, bx: number, by: number, z0: number, h = GUARDRAIL_HEIGHT) {
  const len = Math.hypot(bx - ax, by - ay)
  const ux = (bx - ax) / len, uy = (by - ay) / len
  const nPosts = Math.max(1, Math.ceil(len / 1.6))
  for (let i = 0; i <= nPosts; i++) {
    const t = (i / nPosts) * len
    b.boxC('blackAlu', ax + ux * t, ay + uy * t, z0 + h / 2, 0.05, 0.05, h, Math.atan2(uy, ux))
  }
  const rot = Math.atan2(uy, ux)
  const cx = (ax + bx) / 2, cy = (ay + by) / 2
  b.boxC('blackAlu', cx, cy, z0 + 0.08, len, 0.04, 0.03, rot)
  b.boxC('blackAlu', cx, cy, z0 + h - 0.03, len, 0.05, 0.04, rot)
  b.boxC('blackAlu', cx, cy, z0 + h + 0.02, len, 0.07, 0.04, rot) // main courante noire
  const n = Math.floor(len / 0.11)
  for (let i = 1; i < n; i++) {
    const t = (i / n) * len
    b.boxC('blackAlu', ax + ux * t, ay + uy * t, z0 + 0.08 + (h - 0.11) / 2, 0.018, 0.018, h - 0.11, rot)
  }
}

function buildGround(b: Builder) {
  // soubassement du RDC (+0,15) et sol des galeries
  for (const r of insetRects(WINGS, 0.03)) b.box('concrete', r[0], r[1], 0, r[2], r[3], PLINTH - 0.012)
  for (const r of insetRects(ALL, 0.0).slice(2)) {
    b.box('concrete', r[0], r[1], 0, r[2], r[3], PLINTH - 0.012)
    b.box('tile', r[0], r[1], PLINTH - 0.012, r[2], r[3], PLINTH)
  }
  // poteaux RDC
  for (const [x, y] of COLUMNS) b.box('blackMatte', x - 0.125, y - 0.125, PLINTH, x + 0.125, y + 0.125, RDC_CEIL)
}

/** bandeau noir (acrotère) le long d'un bord de toit, tracé vers l'intérieur du rectangle `inside` */
function band(b: Builder, ax: number, ay: number, bx: number, by: number, z0: number, z1: number, inX: number, inY: number, t = 0.2) {
  if (ay === by) {
    const y0 = inY > 0 ? ay : ay - t, y1 = inY > 0 ? ay + t : ay
    b.box('blackMatte', Math.min(ax, bx), y0, z0, Math.max(ax, bx), y1, z1)
  } else {
    const x0 = inX > 0 ? ax : ax - t, x1 = inX > 0 ? ax + t : ax
    b.box('blackMatte', x0, Math.min(ay, by), z0, x1, Math.max(ay, by), z1)
  }
}

function buildR1(b: Builder) {
  // dalle haute du RDC (= plancher de l'étage, ou toit plat là où il n'y a pas d'étage)
  for (const r of insetRects(ALL, 0.02)) b.box('ceiling', r[0], r[1], RDC_CEIL, r[2], r[3], R1_FLOOR - 0.012)
  // sol antidérapant de la coursive
  for (const r of GALLERIES_R1) b.box('tile', r[0], r[1], R1_FLOOR - 0.012, r[2], r[3], R1_FLOOR)
  // toits plats (étanchéité) + bandeau noir épais, comme sur la photo de référence
  for (const r of LOW_ROOFS) b.box('roofMembrane', r[0] + 0.02, r[1] + 0.02, R1_FLOOR - 0.012, r[2] - 0.02, r[3] - 0.02, R1_FLOOR)
  const zb0 = RDC_CEIL + 0.02, zb1 = R1_FLOOR + 0.55
  band(b, 0, 4.0, 9.5, 4.0, zb0, zb1, 0, 1) // façade rue
  band(b, 9.5, 4.0, 9.5, 8.15, zb0, zb1, -1, 0)
  band(b, 0, 4.0, 0, 8.15, zb0, zb1, 1, 0)
  band(b, 15.15, 12.5, 22.8, 12.5, zb0, zb1, 0, 1) // toit de la classe 2
  band(b, 22.8, 12.5, 22.8, 22, zb0, zb1, -1, 0)
  band(b, 15.15, 22, 22.8, 22, zb0, zb1, 0, -1)
  // poteaux étage
  for (const [x, y] of COLUMNS_R1) b.box('blackMatte', x - 0.125, y - 0.125, R1_FLOOR, x + 0.125, y + 0.125, R1_CEIL)
  // garde-corps de la coursive (ouverture au débouché de l'escalier)
  const z = R1_FLOOR
  guardrail(b, 7.55, 8.23, 9.25, 8.23, z) // bout de la coursive côté rue
  guardrail(b, 9.42, 8.4, 9.42, 12.5, z) // le long de la cour
  guardrail(b, STAIR.x1 + 0.05, 12.58, 14.9, 12.58, z) // aile du fond
  guardrail(b, 15.07, 12.75, 15.07, 14.45, z) // bout côté toit plat
  // bandeau de rive de dalle (noir) côté cour
  b.box('blackAlu', 9.5, 8.15, RDC_CEIL + 0.02, 9.54, 12.54, R1_FLOOR - 0.05)
  b.box('blackAlu', 9.5, 12.5, RDC_CEIL + 0.02, 15.15, 12.54, R1_FLOOR - 0.05)
  // brise-soleil à lames verticales noires devant la fenêtre de gauche de la façade rue
  for (let x = 0.35; x < 2.95; x += 0.16) b.box('blackAlu', x, 7.9, R1_FLOOR, x + 0.05, 8.12, ROOF_TOP - 0.25)
}

/** contour du toit de l'étage (polygone en L, sens horaire) */
const OUTLINE: [number, number][] = [[0, 8.15], [9.5, 8.15], [9.5, 12.5], [15.15, 12.5], [15.15, 22], [0, 22]]
const inPoly = (x: number, y: number) => {
  let c = false
  for (let i = 0, j = OUTLINE.length - 1; i < OUTLINE.length; j = i++) {
    const [xi, yi] = OUTLINE[i], [xj, yj] = OUTLINE[j]
    if (yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) c = !c
  }
  return c
}

function buildRoof(b: Builder) {
  for (const r of insetRects(ALL_R1, 0.02)) {
    b.box('ceiling', r[0], r[1], R1_CEIL, r[2], r[3], ROOF_TOP - 0.03)
    b.box('roofMembrane', r[0], r[1], ROOF_TOP - 0.03, r[2], r[3], ROOF_TOP)
  }
  // casquette (pare-soleil) : débord de 0,80 m sur la rue et sur la cour, sous-face bois
  const zc = ROOF_TOP - 0.3
  const cas: Rect[] = [[0, 7.35, 10.3, 8.15], [9.5, 8.15, 10.3, 11.7], [9.5, 11.7, 15.95, 12.5], [15.15, 12.5, 15.95, 22]]
  for (const r of cas) {
    b.box('plaster', r[0], r[1], zc, r[2], r[3], ROOF_TOP)
    b.box('woodClad', r[0], r[1], zc - 0.02, r[2], r[3], zc)
  }
  // grand bandeau noir : rive de la casquette + acrotère, d'un seul tenant (≈ 0,90 m)
  const zt = ROOF_TOP + PARAPET
  b.box('blackMatte', 0, 7.3, zc - 0.05, 10.35, 7.35, zt)
  b.box('blackMatte', 10.3, 7.35, zc - 0.05, 10.35, 11.7, zt)
  b.box('blackMatte', 10.3, 11.65, zc - 0.05, 16.0, 11.7, zt)
  b.box('blackMatte', 15.95, 11.7, zc - 0.05, 16.0, 22, zt)
  // acrotère sur le contour (côtés sans casquette compris)
  const t = 0.2
  for (let i = 0; i < OUTLINE.length; i++) {
    const [ax, ay] = OUTLINE[i], [bx, by] = OUTLINE[(i + 1) % OUTLINE.length]
    const mx = (ax + bx) / 2, my = (ay + by) / 2
    const inX = ax === bx ? (inPoly(ax + 0.1, my) ? 1 : -1) : 0, inY = ay === by ? (inPoly(mx, ay + 0.1) ? 1 : -1) : 0
    band(b, ax, ay, bx, by, ROOF_TOP - 0.02, zt, inX, inY, t)
    // couvertine
    if (ay === by) b.box('blackAlu', Math.min(ax, bx), inY > 0 ? ay - 0.03 : ay - t - 0.03, zt, Math.max(ax, bx), inY > 0 ? ay + t + 0.03 : ay + 0.03, zt + 0.03)
    else b.box('blackAlu', inX > 0 ? ax - 0.03 : ax - t - 0.03, Math.min(ay, by), zt, inX > 0 ? ax + t + 0.03 : ax + 0.03, Math.max(ay, by), zt + 0.03)
  }
  // toit technique : panneaux solaires, groupes de ventilation, réserve d'eau, trappe d'accès
  for (let i = 0; i < 5; i++) {
    const x = 0.9 + i * 2.75
    b.boxC('blackAlu', x + 1.1, 20.4, ROOF_TOP + 0.55, 2.1, 1.7, 0.04, 0, -0.3)
    b.boxC('steel', x + 1.1, 19.8, ROOF_TOP + 0.2, 2.0, 0.05, 0.05)
    b.boxC('steel', x + 1.1, 21.1, ROOF_TOP + 0.45, 2.0, 0.05, 0.05)
  }
  b.box('steel', 2.0, 15.8, ROOF_TOP, 3.4, 16.8, ROOF_TOP + 0.9)
  b.box('steel', 4.2, 15.8, ROOF_TOP, 5.6, 16.8, ROOF_TOP + 0.9)
  b.box('blackMatte', 2.2, 16.0, ROOF_TOP + 0.9, 3.2, 16.6, ROOF_TOP + 0.92)
  b.box('blackMatte', 4.4, 16.0, ROOF_TOP + 0.9, 5.4, 16.6, ROOF_TOP + 0.92)
  b.cyl('whiteLam', 5.2, 10.4, ROOF_TOP, ROOF_TOP + 1.6, 0.6) // réserve d'eau
  b.box('concrete', 2.4, 10.0, ROOF_TOP, 3.6, 11.2, ROOF_TOP + 0.4) // trappe
  b.box('steel', 2.5, 10.1, ROOF_TOP + 0.4, 3.5, 11.1, ROOF_TOP + 0.45)
}

export const GroundStructure = () => <Merged make={buildGround} />
export const R1Structure = () => <Merged make={buildR1} />
export const RoofStructure = () => <Merged make={buildRoof} />
export { SLAB }
