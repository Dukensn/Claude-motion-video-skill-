import * as THREE from 'three'
import { grainy, grass, pavers, planks, plaster, speckled, tiles, type TexSet } from './textures'

/**
 * Bibliothèque de matériaux PBR (MeshPhysicalMaterial).
 * Palette : blanc cassé + noir anthracite + bois, accents ocre / sauge / pastel.
 * Les matériaux sont créés à la demande puis réutilisés (un seul exemplaire par clé).
 */

type Def = () => THREE.Material

const P = (p: THREE.MeshPhysicalMaterialParameters) => new THREE.MeshPhysicalMaterial(p)
const withTex = (t: TexSet, p: THREE.MeshPhysicalMaterialParameters = {}, normal = 1) =>
  P({ map: t.map, normalMap: t.normalMap, normalScale: new THREE.Vector2(normal, normal), roughnessMap: t.roughnessMap, roughness: 1, ...p })

let texCache: Record<string, TexSet> = {}
const T = (key: string, make: () => TexSet) => (texCache[key] ??= make())

const plain = (color: string, roughness = 0.6, metalness = 0, extra: THREE.MeshPhysicalMaterialParameters = {}) =>
  () => P({ color, roughness, metalness, ...extra })

const DEFS = {
  // ---- enveloppe
  plaster: () => withTex(T('plaster', () => plaster(1, 2)), { color: '#f4f1ea' }, 0.6),
  plasterInt: () => withTex(T('plaster', () => plaster(1, 2)), { color: '#f7f4ee' }, 0.3),
  plasterOcre: () => withTex(T('plaster', () => plaster(1, 2)), { color: '#e2b25c' }, 0.6),
  plasterSage: () => withTex(T('plaster', () => plaster(1, 2)), { color: '#a9bb98' }, 0.6),
  plasterBlue: () => withTex(T('plaster', () => plaster(1, 2)), { color: '#b9d3e6' }, 0.6),
  plasterPink: () => withTex(T('plaster', () => plaster(1, 2)), { color: '#f1c7cf' }, 0.6),
  ceiling: plain('#f6f5f2', 0.95),
  concrete: () => withTex(T('concrete', () => grainy(2, 21, '#bdbab3', 0.18, 24, 2)), { color: '#ffffff' }),
  woodClad: () => withTex(T('woodClad', () => planks(1.2, 10, '#b77a45', 5, true, 0.07)), { color: '#ffffff', clearcoat: 0.15, clearcoatRoughness: 0.6 }, 1.2),
  blackAlu: plain('#26282b', 0.38, 0.65),
  blackMatte: plain('#1d1e20', 0.7, 0.2),
  steel: plain('#9aa0a6', 0.35, 0.9),
  glass: () => P({ color: '#ffffff', metalness: 0, roughness: 0.04, transmission: 1, thickness: 0.012, ior: 1.5, transparent: false, attenuationColor: new THREE.Color('#d8efe9'), attenuationDistance: 0.6, specularIntensity: 1 }),
  signBlack: plain('#121314', 0.45, 0.1),
  roofMembrane: () => withTex(T('gravel', () => grainy(2, 33, '#a8a6a0', 0.35, 64, 5)), { color: '#ffffff' }),
  ledPanel: () => P({ color: '#ffffff', emissive: new THREE.Color('#fff6e8'), emissiveIntensity: 2.2, roughness: 0.4 }),

  // ---- sols intérieurs
  tile: () => withTex(T('tile', () => tiles(0.3, 1.2, '#b9b2a6', 3, 0.05)), { color: '#f1ebe1' }),
  tileWet: () => withTex(T('tileWet', () => tiles(0.2, 1.2, '#9fb3b8', 4, 0.15)), { color: '#e3eef0' }),
  tileWall: () => withTex(T('tileWall', () => tiles(0.15, 0.9, '#c9d6d8', 6, 0)), { color: '#ffffff', clearcoat: 0.4, clearcoatRoughness: 0.2 }),
  vinyl: () => withTex(T('vinyl', () => speckled(1.5, 7, 32, 0.12)), { color: '#c9dbb7' }),
  vinylBlue: () => withTex(T('vinyl', () => speckled(1.5, 7, 32, 0.12)), { color: '#b8d0e6' }),
  woodFloor: () => withTex(T('woodFloor', () => planks(1.2, 8, '#c7955f', 8, false, 0.03)), { color: '#ffffff', clearcoat: 0.3, clearcoatRoughness: 0.35 }),

  // ---- sols extérieurs
  epdmRed: () => withTex(T('epdm', () => speckled(1, 11, 64, 0.25)), { color: '#c8553d' }),
  epdmBlue: () => withTex(T('epdm', () => speckled(1, 11, 64, 0.25)), { color: '#3f7fc4' }),
  epdmGreen: () => withTex(T('epdm', () => speckled(1, 11, 64, 0.25)), { color: '#5c9d4e' }),
  epdmYellow: () => withTex(T('epdm', () => speckled(1, 11, 64, 0.25)), { color: '#e8b739' }),
  epdmSand: () => withTex(T('epdm', () => speckled(1, 11, 64, 0.25)), { color: '#d9c39a' }),
  pavers: () => withTex(T('pavers', () => pavers(1.6, 13)), { color: '#ffffff' }),
  asphalt: () => withTex(T('asphalt', () => grainy(3, 17, '#3d3f42', 0.4, 64, 3)), { color: '#ffffff' }),
  sidewalk: () => withTex(T('sidewalk', () => grainy(3, 19, '#bcb7ad', 0.2, 32, 2, 2)), { color: '#ffffff' }),
  grass: () => withTex(T('grass', () => grass(2, 23)), { color: '#ffffff' }),
  soil: () => withTex(T('soil', () => grainy(1, 29, '#5a4331', 0.5, 48, 5)), { color: '#ffffff' }),
  roadLine: plain('#f2f0e6', 0.7),
  curb: plain('#9d9a93', 0.85),

  // ---- mobilier
  birch: () => withTex(T('birch', () => planks(1, 4, '#e2c79c', 41, false, 0.01)), { color: '#ffffff', clearcoat: 0.3, clearcoatRoughness: 0.4 }),
  wood: () => withTex(T('woodClad', () => planks(1.2, 10, '#b77a45', 5, true, 0.07)), { color: '#ffffff' }),
  whiteLam: plain('#f3f2ee', 0.45),
  ceramic: plain('#fbfbf9', 0.12, 0, { clearcoat: 0.8, clearcoatRoughness: 0.1 }),
  mirror: plain('#e8eef0', 0.03, 1),
  chalk: plain('#ffffff', 0.25, 0, { clearcoat: 0.6 }),
  corkBoard: plain('#b48a5a', 0.9),
  mattress: plain('#5b8fcf', 0.75),
  fabricBeige: plain('#d8cbb3', 0.95),
  fabricSage: plain('#9fb489', 0.95),
  rug: plain('#e4a24f', 0.98),
  rugBlue: plain('#6aa3d5', 0.98),

  // ---- couleurs vives (jeux, chaises, accents)
  red: plain('#d9473b', 0.35, 0, { clearcoat: 0.5 }),
  orange: plain('#ee8a2f', 0.35, 0, { clearcoat: 0.5 }),
  yellow: plain('#f2c230', 0.35, 0, { clearcoat: 0.5 }),
  green: plain('#58a956', 0.35, 0, { clearcoat: 0.5 }),
  blue: plain('#2f78c8', 0.35, 0, { clearcoat: 0.5 }),
  sky: plain('#69b8e4', 0.35, 0, { clearcoat: 0.5 }),
  pink: plain('#ec8fb0', 0.35, 0, { clearcoat: 0.5 }),
  purple: plain('#8a6cc7', 0.35, 0, { clearcoat: 0.5 }),
  ocre: plain('#d9a441', 0.55),
  sage: plain('#9caf88', 0.6),
  pastelBlue: plain('#a9c8e0', 0.6),
  pastelPink: plain('#f2b8c6', 0.6),
  mint: plain('#a7dcc8', 0.6),

  // ---- végétation
  leaves: plain('#3f7a34', 0.8, 0, { sheen: 0.5, sheenColor: new THREE.Color('#7fb069') }),
  leavesLight: plain('#5f9a3c', 0.8, 0, { sheen: 0.5, sheenColor: new THREE.Color('#a2c870') }),
  palm: plain('#4e8a3a', 0.7, 0, { side: THREE.DoubleSide, sheen: 0.4, sheenColor: new THREE.Color('#9cc46a') }),
  trunk: plain('#7b6650', 0.95),
  palmTrunk: plain('#9b8a73', 0.95),
  hedge: plain('#41703a', 0.9),

  // ---- fantômes (extension future)
  ghost: () => P({ color: '#9b6fd6', transparent: true, opacity: 0.18, roughness: 0.5, depthWrite: false }),
  ghostEdge: () => P({ color: '#8e44ad', transparent: true, opacity: 0.55, roughness: 0.5 }),
} satisfies Record<string, Def>

export type MatKey = keyof typeof DEFS

const cache = new Map<MatKey, THREE.Material>()
export function M(key: MatKey): THREE.Material {
  let m = cache.get(key)
  if (!m) {
    m = DEFS[key]()
    m.name = key
    cache.set(key, m)
  }
  return m
}

export function resetMaterials() {
  cache.forEach((m) => m.dispose())
  cache.clear()
  texCache = {}
}
