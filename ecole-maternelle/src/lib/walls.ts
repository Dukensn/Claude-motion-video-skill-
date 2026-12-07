import type { Builder, Face } from './builder'
import type { MatKey } from '../materials'
import type { Rect, WallDef } from '../data/schoolPlan'

export const inside = (r: Rect, x: number, y: number) => x > r[0] && x < r[2] && y > r[1] && y < r[3]

/** rétrécit chaque rectangle de `d` sur ses bords libres (pas sur les bords collés à un autre rectangle) */
export function insetRects(rects: Rect[], d: number): Rect[] {
  return rects.map((r, i) => {
    const others = rects.filter((_, j) => j !== i)
    const touches = (x: number, y: number) => others.some((o) => x >= o[0] && x <= o[2] && y >= o[1] && y <= o[3])
    const mx = (r[0] + r[2]) / 2, my = (r[1] + r[3]) / 2, e = 0.05
    return [
      touches(r[0] - e, my) ? r[0] : r[0] + d,
      touches(mx, r[1] - e) ? r[1] : r[1] + d,
      touches(r[2] + e, my) ? r[2] : r[2] - d,
      touches(mx, r[3] + e) ? r[3] : r[3] - d,
    ] as Rect
  })
}

interface WallOpts {
  base: number
  top: number
  floorTop: number
  wings: Rect[]
  /** matériau intérieur / courant */
  mat?: MatKey
}

/**
 * Construit un mur (rectangle en plan) entre `base` et `top` en le découpant
 * autour de ses ouvertures, puis ajoute menuiseries noires, vitrages et portes.
 */
export function addWall(b: Builder, w: WallDef, o: WallOpts) {
  const [x0, y0, x1, y1] = w.rect
  const alongX = x1 - x0 >= y1 - y0
  const a0 = alongX ? x0 : y0, a1 = alongX ? x1 : y1
  const t0 = alongX ? y0 : x0, t1 = alongX ? y1 : x1
  const thick = t1 - t0
  const mat: MatKey = o.mat ?? (w.kind === 'ext' ? 'plaster' : 'plasterInt')

  // boîte dans le repère du mur : a = le long du mur, t = épaisseur
  const piece = (m: MatKey, A0: number, A1: number, z0: number, z1: number, T0 = t0, T1 = t1, skip?: ('lo' | 'hi')[]) => {
    if (A1 - A0 < 1e-3 || z1 - z0 < 1e-3) return
    const sk = skip?.map((e) => ((e === 'lo' ? '-' : '+') + (alongX ? 'x' : 'y')) as Face)
    if (alongX) b.box(m, A0, T0, z0, A1, T1, z1, sk)
    else b.box(m, T0, A0, z0, T1, A1, z1, sk)
  }
  // bouts cachés contre un bloc voisin (on garde ceux des extrémités du mur)
  const ends = (A0: number, A1: number) => [...(A0 > a0 + 1e-6 ? ['lo' as const] : []), ...(A1 < a1 - 1e-6 ? ['hi' as const] : [])]

  // côté extérieur : celui dont le voisin immédiat n'est dans aucune aile
  let outerSign = 0
  if (w.kind === 'ext') {
    const am = (a0 + a1) / 2
    const pt = (t: number) => (alongX ? [am, t] : [t, am]) as [number, number]
    const inWing = (p: [number, number]) => o.wings.some((r) => inside(r, p[0], p[1]))
    const lowOut = !inWing(pt(t0 - 0.05)), highOut = !inWing(pt(t1 + 0.05))
    outerSign = lowOut && !highOut ? -1 : highOut && !lowOut ? 1 : 0
  }
  const outerT = outerSign < 0 ? t0 : t1

  const ops = [...(w.openings ?? [])].sort((p, q) => p.at - q.at)
  let cursor = a0
  for (const op of ops) {
    const s = op.at - op.width / 2, e = op.at + op.width / 2
    const zb = o.floorTop + op.sill, zt = Math.min(o.top - 0.05, o.floorTop + op.sill + op.height)
    piece(mat, cursor, s, o.base, o.top, t0, t1, ends(cursor, s)) // trumeau
    piece(mat, s, e, o.base, zb, t0, t1, ['lo', 'hi']) // allège
    piece(mat, s, e, zt, o.top, t0, t1, ['lo', 'hi']) // linteau
    // tableaux (joues de l'ouverture) : seule la face tournée vers la baie est générée
    piece(mat, s, s + 0.002, zb, zt, t0, t1, ['lo'])
    piece(mat, e - 0.002, e, zb, zt, t0, t1, ['hi'])
    cursor = e
    fillOpening(b, piece, op.kind, s, e, zb, zt, t0, t1, w.kind === 'ext', outerSign, outerT)
  }
  piece(mat, cursor, a1, o.base, o.top, t0, t1, ends(cursor, a1))

  // bardage (bois / noir) collé sur la face extérieure, entre les ouvertures
  if (w.finish && w.finish !== 'white' && outerSign !== 0) {
    const cm: MatKey = w.finish === 'wood' ? 'woodClad' : w.finish === 'sand' ? 'plasterSand' : 'blackAlu'
    const T0 = outerSign < 0 ? t0 - 0.035 : t1, T1 = outerSign < 0 ? t0 : t1 + 0.035
    let c = a0
    for (const op of ops) {
      const s = op.at - op.width / 2 - 0.05, e = op.at + op.width / 2 + 0.05
      const zb = o.floorTop + op.sill - 0.05, zt = o.floorTop + op.sill + op.height + 0.05
      piece(cm, c, s, o.base, o.top, T0, T1)
      piece(cm, s, e, o.base, zb, T0, T1)
      piece(cm, s, e, zt, o.top, T0, T1)
      c = e
    }
    piece(cm, c, a1, o.base, o.top, T0, T1)
  }
  return thick
}

type PieceFn = (m: MatKey, A0: number, A1: number, z0: number, z1: number, T0?: number, T1?: number) => void

function fillOpening(
  _b: Builder, piece: PieceFn, kind: string, s: number, e: number, zb: number, zt: number,
  t0: number, t1: number, ext: boolean, outerSign: number, outerT: number,
) {
  const f = 0.055 // largeur des profilés
  if (!ext) {
    // porte intérieure : simple chambranle bois clair, passage libre
    piece('birch', s - 0.04, s, zb, zt + 0.04, t0 - 0.01, t1 + 0.01)
    piece('birch', e, e + 0.04, zb, zt + 0.04, t0 - 0.01, t1 + 0.01)
    piece('birch', s - 0.04, e + 0.04, zt, zt + 0.04, t0 - 0.01, t1 + 0.01)
    return
  }
  // plan des menuiseries : à 6 cm de la face extérieure
  const mid = outerSign === 0 ? (t0 + t1) / 2 : outerT - outerSign * 0.09
  const F0 = mid - 0.035, F1 = mid + 0.035
  // dormant noir
  piece('blackAlu', s, s + f, zb, zt, F0, F1)
  piece('blackAlu', e - f, e, zb, zt, F0, F1)
  piece('blackAlu', s, e, zt - f, zt, F0, F1)
  if (kind !== 'door' && kind !== 'glassdoor') piece('blackAlu', s, e, zb, zb + f, F0, F1)

  if (kind === 'door') {
    // porte pleine bois avec oculus vitré à hauteur d'enfant et d'adulte
    piece('wood', s + f, e - f, zb, zt - f, mid - 0.025, mid + 0.025)
    const w = e - s
    piece('glass', s + w * 0.35, e - w * 0.35, zb + 0.9, zb + 1.9, mid - 0.03, mid + 0.03)
    piece('steel', e - f - 0.18, e - f - 0.04, zb + 1.0, zb + 1.03, mid - 0.07, mid + 0.07)
    return
  }
  // vitrage
  piece('glass', s + f, e - f, zb + (kind === 'glassdoor' ? 0 : f), zt - f, mid - 0.006, mid + 0.006)
  // meneaux
  const w = e - s
  const n = Math.max(1, Math.round(w / 1.25))
  for (let k = 1; k < n; k++) {
    const a = s + (w * k) / n
    piece('blackAlu', a - f / 2, a + f / 2, zb, zt, F0, F1)
  }
  if (kind === 'glassdoor') piece('blackAlu', s, e, zb, zb + 0.08, F0, F1)
  // traverse basse de sécurité sur les grandes baies (vitrage feuilleté au-dessous)
  if (kind === 'window' && zt - zb > 1.7) piece('blackAlu', s, e, zb + 0.95, zb + 0.95 + f, F0, F1)
  // appui extérieur
  if (kind !== 'glassdoor' && outerSign !== 0) {
    const T0 = outerSign < 0 ? outerT - 0.06 : outerT - 0.02, T1 = outerSign < 0 ? outerT + 0.02 : outerT + 0.06
    piece('blackAlu', s - 0.03, e + 0.03, zb - 0.03, zb, T0, T1)
  }
}
