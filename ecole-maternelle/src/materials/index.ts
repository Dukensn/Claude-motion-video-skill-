import * as THREE from 'three'
import { grainy, speckled, type TexSet } from './textures'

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

// ---------------------------------------------------------------- textures photographiées (Poly Haven, CC0)
// fichiers dans public/textures/<id>_{diff,nor,rough}.webp ; taille réelle (m) dans SIZES
const SIZES: Record<string, number> = {
  white_stucco: 2.0, wood_planks: 1.5, anti_skid_tiles: 1.8, laminate_floor_02: 1.7, 
  asphalt_02: 3.0, concrete_pavement: 1.8, leafy_grass: 2.0, gravel_concrete: 2.12, white_oak_veneer: 0.5,
  interior_tiles: 1.9, long_white_tiles: 1.27, patterned_concrete_pavers: 1.8,
}
const loader = new THREE.TextureLoader()
const photoCache: Record<string, TexSet> = {}
function photoTex(id: string, rotate = false): TexSet {
  const key = id + (rotate ? '@r' : '')
  if (photoCache[key]) return photoCache[key]
  const m = SIZES[id] ?? 1
  const load = (tag: string, srgb: boolean) => {
    const t = loader.load(`/textures/${id}_${tag}.webp`)
    t.wrapS = t.wrapT = THREE.RepeatWrapping
    t.repeat.set(1 / m, 1 / m)
    t.anisotropy = 16
    if (rotate) t.rotation = Math.PI / 2
    if (srgb) t.colorSpace = THREE.SRGBColorSpace
    return t
  }
  return (photoCache[key] = { map: load('diff', true), normalMap: load('nor', false), roughnessMap: load('rough', false) })
}
const photo = (id: string, p: THREE.MeshPhysicalMaterialParameters = {}, normal = 1, rotate = false) =>
  () => withTex(photoTex(id, rotate), p, normal)
const T = (key: string, make: () => TexSet) => (texCache[key] ??= make())

const plain = (color: string, roughness = 0.6, metalness = 0, extra: THREE.MeshPhysicalMaterialParameters = {}) =>
  () => P({ color, roughness, metalness, ...extra })

const DEFS = {
  // ---- enveloppe
  plaster: photo('white_stucco', { color: '#ffffff' }, 0.8),
  plasterInt: photo('white_stucco', { color: '#fbf8f2' }, 0.4),
  plasterOcre: photo('white_stucco', { color: '#e9bb68' }, 0.6),
  plasterSand: photo('white_stucco', { color: '#d9c4a3' }, 0.9),
  plasterSage: photo('white_stucco', { color: '#b3c4a2' }, 0.6),
  plasterBlue: photo('white_stucco', { color: '#c0d8ea' }, 0.6),
  plasterPink: photo('white_stucco', { color: '#f3ccd3' }, 0.6),
  ceiling: plain('#f6f5f2', 0.95, 0, { emissive: new THREE.Color('#fffaf0'), emissiveIntensity: 0.18 }),
  concrete: photo('gravel_concrete', { color: '#ffffff' }),
  woodClad: photo('wood_planks', { color: '#ffffff', clearcoat: 0.15, clearcoatRoughness: 0.6 }, 1.2, true),
  blackAlu: plain('#26282b', 0.38, 0.65),
  blackMatte: plain('#1d1e20', 0.7, 0.2),
  steel: plain('#9aa0a6', 0.35, 0.9),
  glass: () => P({ color: '#ffffff', metalness: 0, roughness: 0.04, transmission: 1, thickness: 0.012, ior: 1.5, transparent: false, attenuationColor: new THREE.Color('#d8efe9'), attenuationDistance: 0.6, specularIntensity: 1 }),
  signBlack: plain('#121314', 0.45, 0.1),
  roofMembrane: photo('gravel_concrete', { color: '#d8d6d0' }),
  ledPanel: () => P({ color: '#ffffff', emissive: new THREE.Color('#fff6e8'), emissiveIntensity: 2.2, roughness: 0.4 }),

  // ---- sols intérieurs
  tile: photo('interior_tiles', { color: new THREE.Color(1.3, 1.27, 1.22) }),
  tileWet: photo('anti_skid_tiles', { color: new THREE.Color(1.25, 1.35, 1.4) }),
  tileWall: photo('long_white_tiles', { color: '#ffffff', clearcoat: 0.4, clearcoatRoughness: 0.2 }),
  vinyl: () => withTex(T('vinyl', () => speckled(1.5, 7, 32, 0.12)), { color: '#c9dbb7' }),
  vinylBlue: () => withTex(T('vinyl', () => speckled(1.5, 7, 32, 0.12)), { color: '#b8d0e6' }),
  woodFloor: photo('laminate_floor_02', { color: '#ffffff', clearcoat: 0.3, clearcoatRoughness: 0.35 }),

  // ---- sols extérieurs
  epdmBlue: () => withTex(T('epdm', () => speckled(1, 11, 64, 0.25)), { color: '#3f7fc4' }),
  epdmGreen: () => withTex(T('epdm', () => speckled(1, 11, 64, 0.25)), { color: '#5c9d4e' }),
  epdmYellow: () => withTex(T('epdm', () => speckled(1, 11, 64, 0.25)), { color: '#e8b739' }),
  epdmSand: () => withTex(T('epdm', () => speckled(1, 11, 64, 0.25)), { color: '#d9c39a' }),
  courtConcrete: photo('concrete_pavement', { color: '#e9e6df' }),
  pavers: photo('patterned_concrete_pavers', { color: '#ffffff' }),
  asphalt: photo('asphalt_02', { color: '#ffffff' }),
  sidewalk: photo('concrete_pavement', { color: '#ffffff' }),
  grass: photo('leafy_grass', { color: '#ffffff' }),
  soil: () => withTex(T('soil', () => grainy(1, 29, '#5a4331', 0.5, 48, 5)), { color: '#ffffff' }),
  roadLine: plain('#f2f0e6', 0.7),
  curb: plain('#9d9a93', 0.85),

  // ---- mobilier
  birch: photo('white_oak_veneer', { color: '#ffffff', clearcoat: 0.3, clearcoatRoughness: 0.4 }),
  wood: photo('wood_planks', { color: '#ffffff' }, 1, true),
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
