import { Merged } from '../scene/Merged'
import type { Builder } from '../../lib/builder'

// ----------------------------------------------------------------------------- jeux
function buildPlay(b: Builder) {
  // tour, toboggan, balançoires, bascule et jeux à ressort : modèles 3D réels (Models.tsx)

  // --- bac à sable avec bordure bois
  b.box('birch', 12.4, 3.0, 0, 15.0, 3.15, 0.3)
  b.box('birch', 12.4, 5.55, 0, 15.0, 5.7, 0.3)
  b.box('birch', 12.4, 3.15, 0, 12.55, 5.55, 0.3)
  b.box('birch', 14.85, 3.15, 0, 15.0, 5.55, 0.3)
  b.box('epdmSand', 12.55, 3.15, 0, 14.85, 5.55, 0.2)

}

// ----------------------------------------------------------------------------- végétation
export const Playground = () => <Merged make={buildPlay} />
