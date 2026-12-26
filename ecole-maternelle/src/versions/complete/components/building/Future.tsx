import { Merged } from '../../../../components/scene/Merged'
import type { Builder } from '../../../../lib/builder'
import { FUTURE, GALLERIES, ROOF_TOP, WINGS, type Rect } from '../../data/schoolPlan'

/** volumes réservés pour la future école fondamentale (R+2 + extension sur le préau) */
function ghostBox(b: Builder, r: Rect, z0: number, z1: number) {
  b.box('ghost', r[0], r[1], z0, r[2], r[3], z1)
  const e = 0.04
  const xs = [r[0], r[2]], ys = [r[1], r[3]]
  for (const x of xs) for (const y of ys) b.box('ghostEdge', x - e, y - e, z0, x + e, y + e, z1)
  for (const z of [z0, z1]) {
    for (const y of ys) b.box('ghostEdge', r[0], y - e, z - e, r[2], y + e, z + e)
    for (const x of xs) b.box('ghostEdge', x - e, r[1], z - e, x + e, r[3], z + e)
  }
}

function build(b: Builder) {
  const H = 3.45
  if (FUTURE.r2) {
    for (const r of WINGS) ghostBox(b, r, ROOF_TOP + 0.05, ROOF_TOP + H)
    for (const r of GALLERIES) ghostBox(b, r, ROOF_TOP + 0.05, ROOF_TOP + 0.4)
  }
  ghostBox(b, FUTURE.extension, 0.02, ROOF_TOP + (FUTURE.r2 ? H : 0))
}

export const FutureGhost = () => <Merged make={build} shadows={false} />
