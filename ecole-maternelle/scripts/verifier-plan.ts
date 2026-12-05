/**
 * Vérification du plan : dimensions des pièces, hauteurs et éclairage naturel.
 * Lancer : npx tsx scripts/verifier-plan.ts
 * Repère : surface vitrée ≥ 1/5 de la surface au sol pour les salles d'activité,
 * ≥ 1/8 pour les autres pièces de vie, ≥ 8 % pour les sanitaires (imposte haute, verre dépoli).
 */
import { LEVELS, STAIR, R1_FLOOR, LOT, WINGS, type Rect } from '../src/data/schoolPlan'

const f = (n: number) => n.toFixed(2).replace('.', ',')
const ACTIVITY = ['classe1', 'classe2', 'classe3', 'motricite', 'biblio', 'cantine']
let problems = 0

for (const L of LEVELS) {
  console.log(`\n=== ${L.name} — sol ${f(L.floorTop)} m, h.s.p. ${f(L.ceiling - L.floorTop)} m`)
  for (const r of L.rooms) {
    const [x0, y0, x1, y1] = r.rect
    const w = x1 - x0, d = y1 - y0, area = w * d
    let glass = 0
    for (const wall of L.walls.filter((w) => w.kind === 'ext')) {
      const [a0, b0, a1, b1] = wall.rect
      const alongX = a1 - a0 >= b1 - b0
      // le mur borde-t-il la pièce ?
      const touches = alongX
        ? (Math.abs(b1 - y0) < 0.2 || Math.abs(b0 - y1) < 0.2) && a0 < x1 && a1 > x0
        : (Math.abs(a1 - x0) < 0.2 || Math.abs(a0 - x1) < 0.2) && b0 < y1 && b1 > y0
      if (!touches) continue
      for (const o of wall.openings ?? []) {
        const inRoom = alongX ? o.at > x0 && o.at < x1 : o.at > y0 && o.at < y1
        if (!inRoom || o.kind === 'door') continue
        glass += o.width * Math.min(o.height, L.ceiling - L.floorTop - o.sill) * (o.kind === 'glassdoor' ? 0.8 : 0.85)
      }
    }
    const ratio = glass / area
    const need = ACTIVITY.includes(r.id) ? 0.2 : r.id.startsWith('sanit') ? 0.08 : r.id.startsWith('couloir') || r.id === 'entretien' || r.id === 'reserve' ? 0 : 0.125
    const ok = ratio >= need
    if (!ok) problems++
    console.log(`${ok ? '✓' : '✗'} ${r.name.padEnd(30)} ${f(w)} × ${f(d)} m = ${f(area).padStart(6)} m²   vitrage ${f(glass).padStart(5)} m² (${Math.round(ratio * 100)} %${need ? `, mini ${Math.round(need * 100)} %` : ''})`)
  }
}
const rise = R1_FLOOR / (2 * STAIR.risersPerFlight)
const blondel = 2 * rise + STAIR.tread
console.log(`\nEscalier : largeur ${f(STAIR.x1 - STAIR.x0)} m, hauteur de marche ${f(rise * 100)} cm, giron ${f(STAIR.tread * 100)} cm, 2h+g = ${f(blondel * 100)} cm (confort : 60–64)`)
const built = WINGS.reduce((s, r: Rect) => s + (r[2] - r[0]) * (r[3] - r[1]), 0)
console.log(`Terrain ${LOT.width} × ${LOT.depth} = ${LOT.width * LOT.depth} m² · emprise ${f(built)} m² (${Math.round((built / (LOT.width * LOT.depth)) * 100)} %)`)
console.log(problems ? `\n${problems} pièce(s) sous le minimum de lumière` : '\nToutes les pièces ont assez de lumière naturelle.')
