import { Merged } from '../scene/Merged'
import { insetRects } from '../../lib/walls'
import type { Builder } from '../../lib/builder'
import {
  GALLERIES, GUARDRAIL_HEIGHT, LEVELS, PARAPET, PLINTH, R1_FLOOR, ROOF_TOP, SLAB, STAIR, WINGS, type Rect,
} from '../../data/schoolPlan'

const RDC_CEIL = LEVELS[0].ceiling
const R1_CEIL = LEVELS[1].ceiling
const ALL = [...WINGS, ...GALLERIES]

/** poteaux de galerie (blancs, 25×25) le long des bords côté cour */
export const COLUMNS: [number, number][] = [
  [9.375, 4.125], [9.375, 8.3], [9.375, 12.625],
  [13.0, 12.625], [16.4, 12.625], [19.8, 12.625], [22.675, 12.625],
]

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
  b.boxC('wood', cx, cy, z0 + h + 0.02, len, 0.09, 0.04, rot) // main courante bois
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
  for (const [x, y] of COLUMNS) b.box('plaster', x - 0.125, y - 0.125, PLINTH, x + 0.125, y + 0.125, RDC_CEIL)
  // dalles LED sous la galerie
  for (let y = 5.5; y < 12.5; y += 3) b.box('ledPanel', 8.2, y - 0.3, RDC_CEIL - 0.015, 8.8, y + 0.3, RDC_CEIL)
  for (let x = 11; x < 22.8; x += 3) b.box('ledPanel', x - 0.3, 13.2, RDC_CEIL - 0.015, x + 0.3, 13.8, RDC_CEIL)
}

function buildR1(b: Builder) {
  // dalle du R+1 (ailes + coursives en porte-à-faux)
  for (const r of insetRects(ALL, 0.02)) b.box('ceiling', r[0], r[1], RDC_CEIL, r[2], r[3], R1_FLOOR - 0.012)
  // sol antidérapant de la coursive
  for (const r of GALLERIES) b.box('tile', r[0], r[1], R1_FLOOR - 0.012, r[2], r[3], R1_FLOOR)
  // poteaux étage
  for (const [x, y] of COLUMNS) b.box('plaster', x - 0.125, y - 0.125, R1_FLOOR, x + 0.125, y + 0.125, R1_CEIL)
  // garde-corps de la coursive (ouverture au débouché de l'escalier)
  const z = R1_FLOOR
  guardrail(b, 7.55, 4.08, 9.25, 4.08, z) // bout de la coursive côté rue
  guardrail(b, 9.42, 4.25, 9.42, 12.5, z) // le long de la cour
  guardrail(b, STAIR.x1 + 0.05, 12.58, 22.55, 12.58, z) // aile du fond
  guardrail(b, 22.72, 12.75, 22.72, 14.45, z) // bout côté préau
  for (let y = 5.5; y < 12.5; y += 3) b.box('ledPanel', 8.2, y - 0.3, R1_CEIL - 0.015, 8.8, y + 0.3, R1_CEIL)
  for (let x = 11; x < 22.8; x += 3) b.box('ledPanel', x - 0.3, 13.2, R1_CEIL - 0.015, x + 0.3, 13.8, R1_CEIL)
  // bandeau de rive de dalle (noir) côté cour
  b.box('blackAlu', 9.5, 4.0, RDC_CEIL + 0.02, 9.54, 12.54, R1_FLOOR - 0.05)
  b.box('blackAlu', 9.5, 12.5, RDC_CEIL + 0.02, 22.84, 12.54, R1_FLOOR - 0.05)
}

/** contour du toit (polygone en L, sens horaire) */
const OUTLINE: [number, number][] = [[0, 4], [9.5, 4], [9.5, 12.5], [22.8, 12.5], [22.8, 22], [0, 22]]

function buildRoof(b: Builder) {
  for (const r of insetRects(ALL, 0.02)) {
    b.box('ceiling', r[0], r[1], R1_CEIL, r[2], r[3], ROOF_TOP - 0.03)
    b.box('roofMembrane', r[0], r[1], ROOF_TOP - 0.03, r[2], r[3], ROOF_TOP)
  }
  // acrotère 1,00 m + couvertine métallique
  const t = 0.2
  for (let i = 0; i < OUTLINE.length; i++) {
    const [ax, ay] = OUTLINE[i], [bx, by] = OUTLINE[(i + 1) % OUTLINE.length]
    const r: Rect = [Math.min(ax, bx), Math.min(ay, by), Math.max(ax, bx), Math.max(ay, by)]
    // l'acrotère est tracé vers l'intérieur du contour
    if (ay === by) {
      const inward = ay === 4 || ay === 12.5 ? 1 : -1
      const y0 = inward > 0 ? ay : ay - t, y1 = inward > 0 ? ay + t : ay
      b.box('plaster', r[0], y0, ROOF_TOP - 0.02, r[2], y1, ROOF_TOP + PARAPET)
      b.box('steel', r[0] - 0.02, y0 - 0.03, ROOF_TOP + PARAPET, r[2] + 0.02, y1 + 0.03, ROOF_TOP + PARAPET + 0.03)
    } else {
      const inward = ax === 0 ? 1 : -1
      const x0 = inward > 0 ? ax : ax - t, x1 = inward > 0 ? ax + t : ax
      b.box('plaster', x0, r[1], ROOF_TOP - 0.02, x1, r[3], ROOF_TOP + PARAPET)
      b.box('steel', x0 - 0.03, r[1] - 0.02, ROOF_TOP + PARAPET, x1 + 0.03, r[3] + 0.02, ROOF_TOP + PARAPET + 0.03)
    }
  }
  // casquette (pare-soleil) : débord de 0,80 m sur la rue et sur la cour, sous-face bois
  const zc = ROOF_TOP - 0.25
  const cas: Rect[] = [[-0.0, 3.2, 10.3, 4.0], [9.5, 4.0, 10.3, 11.7], [9.5, 11.7, 23.6, 12.5], [22.8, 12.5, 23.6, 22]]
  for (const r of cas) {
    b.box('plaster', r[0], r[1], zc, r[2], r[3], ROOF_TOP + 0.1)
    b.box('woodClad', r[0], r[1], zc - 0.02, r[2], r[3], zc)
  }
  // rive noire de la casquette
  b.box('blackAlu', 0, 3.17, zc - 0.05, 10.33, 3.2, ROOF_TOP + 0.12)
  b.box('blackAlu', 10.3, 3.2, zc - 0.05, 10.33, 11.7, ROOF_TOP + 0.12)
  b.box('blackAlu', 10.3, 11.67, zc - 0.05, 23.63, 11.7, ROOF_TOP + 0.12)
  b.box('blackAlu', 23.6, 11.7, zc - 0.05, 23.63, 22, ROOF_TOP + 0.12)

  // toit technique : panneaux solaires, groupes de ventilation, trappe d'accès
  for (let i = 0; i < 5; i++) {
    const x = 9.0 + i * 2.6
    b.boxC('blackAlu', x + 1.1, 18.6, ROOF_TOP + 0.55, 2.1, 1.7, 0.04, 0, -0.3)
    b.boxC('steel', x + 1.1, 18.0, ROOF_TOP + 0.2, 2.0, 0.05, 0.05)
    b.boxC('steel', x + 1.1, 19.3, ROOF_TOP + 0.45, 2.0, 0.05, 0.05)
  }
  b.box('steel', 2.0, 16.0, ROOF_TOP, 3.4, 17.0, ROOF_TOP + 0.9)
  b.box('steel', 2.0, 18.0, ROOF_TOP, 3.4, 19.0, ROOF_TOP + 0.9)
  b.box('blackMatte', 2.2, 16.2, ROOF_TOP + 0.9, 3.2, 16.8, ROOF_TOP + 0.92)
  b.box('blackMatte', 2.2, 18.2, ROOF_TOP + 0.9, 3.2, 18.8, ROOF_TOP + 0.92)
  b.cyl('whiteLam', 5.2, 10.2, ROOF_TOP, ROOF_TOP + 1.6, 0.6) // réserve d'eau
  b.box('concrete', 3.0, 9.0, ROOF_TOP, 4.2, 10.2, ROOF_TOP + 0.4) // trappe
  b.box('steel', 3.1, 9.1, ROOF_TOP + 0.4, 4.1, 10.1, ROOF_TOP + 0.45)
}

export const GroundStructure = () => <Merged make={buildGround} />
export const R1Structure = () => <Merged make={buildR1} />
export const RoofStructure = () => <Merged make={buildRoof} />
export { SLAB }
