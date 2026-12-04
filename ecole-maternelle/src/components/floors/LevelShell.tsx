import { Merged } from '../scene/Merged'
import { addWall } from '../../lib/walls'
import { LEVELS, R1_FLOOR, ROOF_TOP, WINGS, type LevelDef, type FloorFinish } from '../../data/schoolPlan'
import type { Builder } from '../../lib/builder'
import type { MatKey } from '../../materials'

const FLOOR: Record<FloorFinish, MatKey> = { tile: 'tile', tileWet: 'tileWet', vinyl: 'vinyl', wood: 'woodFloor' }
const ROOM_FLOOR: Record<string, MatKey> = { motricite: 'vinylBlue', profs: 'vinyl', direction: 'woodFloor' }

/** accents de couleur intérieurs : un mur plein (sans porte ni fenêtre) peint par pièce */
const ACCENT: Record<string, { mat: MatKey; side: 'n' | 's' | 'w' | 'e' }> = {
  classe1: { mat: 'plasterSage', side: 'e' },
  classe2: { mat: 'plasterBlue', side: 'w' },
  classe3: { mat: 'plasterOcre', side: 'e' },
  motricite: { mat: 'plasterPink', side: 'w' },
  hall: { mat: 'plasterOcre', side: 'n' },
  cantine: { mat: 'plasterSage', side: 'e' },
  direction: { mat: 'plasterSage', side: 'n' },
}

export function buildLevel(b: Builder, L: LevelDef) {
  const isRdc = L.id === 'rdc'
  const base = isRdc ? 0 : R1_FLOOR
  const top = isRdc ? R1_FLOOR : ROOF_TOP - 0.035 // sous la membrane du toit (évite les traits blancs)
  for (const w of L.walls) {
    addWall(b, w, {
      base: w.kind === 'ext' ? base : L.floorTop,
      top: w.kind === 'ext' ? top : L.ceiling,
      floorTop: L.floorTop,
      wings: WINGS,
    })
  }
  for (const r of L.rooms) {
    const [x0, y0, x1, y1] = r.rect
    // revêtement de sol
    b.box(ROOM_FLOOR[r.id] ?? FLOOR[r.floor], x0, y0, L.floorTop - 0.012, x1, y1, L.floorTop)
    // plinthes
    b.box('birch', x0, y0, L.floorTop, x1, y0 + 0.012, L.floorTop + 0.07)
    b.box('birch', x0, y1 - 0.012, L.floorTop, x1, y1, L.floorTop + 0.07)
    // pan de mur peint (accent)
    const a = ACCENT[r.id]
    if (a) {
      const e = 0.008, z0 = L.floorTop + 0.07, z1 = L.ceiling
      if (a.side === 'n') b.box(a.mat, x0, y1 - e, z0, x1, y1, z1)
      if (a.side === 's') b.box(a.mat, x0, y0, z0, x1, y0 + e, z1)
      if (a.side === 'w') b.box(a.mat, x0, y0, z0, x0 + e, y1, z1)
      if (a.side === 'e') b.box(a.mat, x1 - e, y0, z0, x1, y1, z1)
    }
    // dalles LED encastrées
    const nx = Math.max(1, Math.round((x1 - x0) / 2.4)), ny = Math.max(1, Math.round((y1 - y0) / 2.4))
    for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) {
      const cx = x0 + ((i + 0.5) * (x1 - x0)) / nx, cy = y0 + ((j + 0.5) * (y1 - y0)) / ny
      b.box('ledPanel', cx - 0.3, cy - 0.3, L.ceiling - 0.015, cx + 0.3, cy + 0.3, L.ceiling)
    }
  }
}

export function LevelShell({ id }: { id: 'rdc' | 'r1' }) {
  const L = LEVELS.find((l) => l.id === id)!
  return <Merged make={(b) => buildLevel(b, L)} />
}
