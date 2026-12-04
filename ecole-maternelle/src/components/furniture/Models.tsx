import { useGLTF } from '@react-three/drei'
import { useEffect, useMemo } from 'react'
import * as THREE from 'three'
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js'
import { P } from '../../lib/builder'
import { LEVELS } from '../../data/schoolPlan'

/**
 * Modèles 3D réels téléchargés depuis Poly Haven (licence CC0) et optimisés
 * (public/models/*.glb). Chaque modèle est « cuit » à toutes ses positions en
 * un seul maillage par matériau : rapide à afficher et compatible path tracing.
 */

/** position en coordonnées du plan ; `face` = direction (rad, plan) vers laquelle regarde l'avant du modèle */
export interface Place { x: number; y: number; z: number; face?: number; s?: number }

const UP = new THREE.Vector3(0, 1, 0)
const KEEP = ['position', 'normal', 'uv']

function Baked({ url, at }: { url: string; at: Place[] }) {
  const gltf = useGLTF(url)
  const parts = useMemo(() => {
    gltf.scene.updateMatrixWorld(true)
    const groups = new Map<THREE.Material, THREE.BufferGeometry[]>()
    const m = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = new THREE.Vector3(), full = new THREE.Matrix4()
    gltf.scene.traverse((o) => {
      const mesh = o as THREE.Mesh
      if (!mesh.isMesh) return
      const mat = mesh.material as THREE.Material
      for (const p of at) {
        q.setFromAxisAngle(UP, (p.face ?? -Math.PI / 2) + Math.PI / 2)
        m.compose(P(p.x, p.y, p.z), q, sc.setScalar(p.s ?? 1))
        full.multiplyMatrices(m, mesh.matrixWorld)
        const g = mesh.geometry.clone()
        for (const k of Object.keys(g.attributes)) if (!KEEP.includes(k)) g.deleteAttribute(k)
        g.applyMatrix4(full)
        const list = groups.get(mat) ?? []
        list.push(g)
        groups.set(mat, list)
      }
    })
    const out: { mat: THREE.Material; geometry: THREE.BufferGeometry }[] = []
    groups.forEach((list, mat) => {
      const merged = mergeGeometries(list.map((g) => (g.index ? g : g)), false)
      list.forEach((g) => g.dispose())
      if (merged) out.push({ mat, geometry: merged })
    })
    return out
  }, [gltf, at])
  useEffect(() => () => parts.forEach((p) => p.geometry.dispose()), [parts])
  return (
    <>
      {parts.map((p, i) => (
        <mesh key={i} geometry={p.geometry} material={p.mat} castShadow receiveShadow />
      ))}
    </>
  )
}

const url = (id: string) => `/models/${id}.glb`

// ----------------------------------------------------------------------------- placements

const room = (lvl: 0 | 1, id: string) => LEVELS[lvl].rooms.find((r) => r.id === id)!.rect
const N = Math.PI / 2, S = -Math.PI / 2, E = 0, W = Math.PI
const KID = 0.62 // mobilier scolaire adulte ramené à la taille maternelle (table ≈ 55 cm, assise ≈ 28 cm)

/** classe de 27 : 4 îlots de 6 + 1 îlot de 3 (bureaux d'écolier accolés face à face) */
function classSeats(lvl: 0 | 1, id: string) {
  const [x0, y0] = room(lvl, id)
  const z = LEVELS[lvl].floorTop
  const desks: Place[] = [], chairs: Place[] = []
  const islands: [number, number, number][] = [
    [x0 + 1.5, y0 + 1.85, 3], [x0 + 3.75, y0 + 1.85, 3], [x0 + 6.0, y0 + 1.85, 3],
    [x0 + 1.5, y0 + 3.75, 3], [x0 + 3.75, y0 + 3.75, 3], [x0 + 6.0, y0 + 3.75, 2],
  ]
  let count = 0
  for (const [cx, cy, n] of islands) {
    for (let i = 0; i < n && count < 27; i++) {
      const dx = (i - (n - 1) / 2) * 0.46
      for (const side of [-1, 1]) {
        if (count >= 27) break
        // élève côté sud regarde vers le nord (N) et inversement
        const face = side < 0 ? N : S
        desks.push({ x: cx + dx, y: cy + side * 0.18, z, face, s: KID })
        chairs.push({ x: cx + dx, y: cy + side * 0.55, z, face, s: KID })
        count++
      }
    }
  }
  return { desks, chairs }
}

const C1 = classSeats(0, 'classe1'), C2 = classSeats(1, 'classe2'), C3 = classSeats(1, 'classe3')
const DESKS = [...C1.desks, ...C2.desks, ...C3.desks]
const CHAIRS = [...C1.chairs, ...C2.chairs, ...C3.chairs]

const z0 = LEVELS[0].floorTop, z1 = LEVELS[1].floorTop
const dir = room(0, 'direction'), bib = room(1, 'biblio'), prof = room(1, 'profs'), cant = room(0, 'cantine'), hall = room(0, 'hall'), inf = room(0, 'infirmerie')

const OFFICE_DESK: Place[] = [{ x: dir[0] + 2.3, y: dir[1] + 1.25, z: z0, face: N }]
const ARMCHAIR: Place[] = [{ x: dir[0] + 2.3, y: dir[1] + 1.95, z: z0, face: S }]
const CABINETS: Place[] = [
  { x: dir[0] + 2.6, y: dir[3] - 0.3, z: z0, face: S },
  { x: prof[2] - 0.3, y: prof[1] + 1.2, z: z1, face: W },
  { x: inf[2] - 0.3, y: inf[1] + 2.2, z: z0, face: W },
]
const SHELVES: Place[] = [
  { x: dir[0] + 1.0, y: dir[3] - 0.15, z: z0, face: S },
  { x: bib[2] - 1.6, y: bib[3] - 0.15, z: z1, face: S },
  { x: bib[2] - 2.7, y: bib[3] - 0.15, z: z1, face: S },
]
const LOW_SHELVES: Place[] = [
  { x: bib[0] + 1.3, y: bib[3] - 0.2, z: z1, face: S },
  { x: bib[0] + 1.85, y: bib[3] - 0.2, z: z1, face: S },
  { x: bib[0] + 2.4, y: bib[3] - 0.2, z: z1, face: S },
]
const SOFAS: Place[] = [
  { x: bib[2] - 1.5, y: bib[1] + 0.5, z: z1, face: N },
  { x: prof[0] + 2.0, y: prof[3] - 1.3, z: z1, face: S },
]
const ROUND_TABLE: Place[] = [{ x: bib[2] - 1.5, y: bib[1] + 1.6, z: z1, s: 0.8 }]
const DINING_CHAIRS: Place[] = []
for (let k = 0; k < 4; k++) for (const s of [-1, 1]) {
  DINING_CHAIRS.push({ x: (prof[0] + prof[2]) / 2 + s * 0.75, y: (prof[1] + prof[3]) / 2 - 1.1 + k * 0.73, z: z1, face: s < 0 ? E : W })
}
const KID_CHAIRS: Place[] = [] // cantine : chaises coque enfant
for (let i = 0; i < 3; i++) {
  const cy = cant[1] + 1.2 + i * 1.65, cx = (cant[0] + cant[2]) / 2
  for (const dx of [-0.8, 0, 0.8]) for (const s of [-1, 1]) KID_CHAIRS.push({ x: cx + dx, y: cy + s * 0.6, z: z0, face: s < 0 ? N : S, s: 0.58 })
}
const BENCHES: Place[] = [
  { x: 26.0, y: 11.2, z: 0, face: S }, { x: 23.2, y: 11.2, z: 0, face: S }, { x: 16.0, y: 11.4, z: 0, face: S },
  { x: hall[2] - 0.3, y: hall[1] + 2.2, z: z0, face: W },
]
const PICNIC: Place[] = [
  { x: 25.0, y: 16.0, z: 0, face: E }, { x: 27.6, y: 16.0, z: 0, face: E },
  { x: 25.0, y: 19.0, z: 0, face: E }, { x: 27.6, y: 19.0, z: 0, face: E },
]
const PLANTS: Place[] = [
  { x: dir[2] - 0.35, y: dir[3] - 0.35, z: z0, s: 2.5 },
  { x: hall[0] + 0.35, y: hall[1] + 1.2, z: z0 + 1.1, s: 1.6 },
  ...[room(0, 'classe1'), room(1, 'classe2'), room(1, 'classe3')].map((r, i) => ({ x: r[0] + 4.3, y: r[3] - 0.17, z: (i ? z1 : z0) + 0.7, s: 1.5 })),
]

export function RealFurnitureRdc() {
  return (
    <>
      <Baked url={url('SchoolDesk_01')} at={C1.desks} />
      <Baked url={url('SchoolChair_01')} at={C1.chairs} />
      <Baked url={url('metal_office_desk')} at={OFFICE_DESK} />
      <Baked url={url('modern_arm_chair_01')} at={ARMCHAIR} />
      <Baked url={url('drawer_cabinet')} at={[CABINETS[0], CABINETS[2]]} />
      <Baked url={url('Shelf_01')} at={[SHELVES[0]]} />
      <Baked url={url('plastic_monobloc_chair_01')} at={KID_CHAIRS} />
      <Baked url={url('potted_plant_04')} at={[PLANTS[0], PLANTS[1], PLANTS[2]]} />
    </>
  )
}

export function RealFurnitureR1() {
  return (
    <>
      <Baked url={url('SchoolDesk_01')} at={[...C2.desks, ...C3.desks]} />
      <Baked url={url('SchoolChair_01')} at={[...C2.chairs, ...C3.chairs]} />
      <Baked url={url('drawer_cabinet')} at={[CABINETS[1]]} />
      <Baked url={url('Shelf_01')} at={[SHELVES[1], SHELVES[2]]} />
      <Baked url={url('painted_wooden_shelves')} at={LOW_SHELVES} />
      <Baked url={url('Sofa_01')} at={SOFAS} />
      <Baked url={url('coffee_table_round_01')} at={ROUND_TABLE} />
      <Baked url={url('dining_chair_02')} at={DINING_CHAIRS} />
      <Baked url={url('potted_plant_04')} at={[PLANTS[3], PLANTS[4]]} />
    </>
  )
}

export function RealFurnitureSite() {
  return (
    <>
      <Baked url={url('painted_wooden_bench')} at={BENCHES} />
      <Baked url={url('outdoor_table_chair_set_01')} at={PICNIC} />
    </>
  )
}

export { DESKS, CHAIRS }
