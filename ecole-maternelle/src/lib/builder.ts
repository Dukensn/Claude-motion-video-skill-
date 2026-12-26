import * as THREE from 'three'
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js'
import type { MatKey } from '../materials'

/**
 * Repère : le plan (x le long de la rue, y vers le fond, z hauteur) devient
 * three.js (X = x − 15, Y = z, Z = 11 − y) : la rue est du côté +Z.
 */
export const OX = 15
export const OY = 11
export const P = (x: number, y: number, z: number) => new THREE.Vector3(x - OX, z, OY - y)
export const toThree = ([x, y, z]: [number, number, number]): [number, number, number] => [x - OX, z, OY - y]

export type V3 = [number, number, number]

const tmpM = new THREE.Matrix4()
const tmpQ = new THREE.Quaternion()
const tmpE = new THREE.Euler()
const UP = new THREE.Vector3(0, 1, 0)

/**
 * Collecte des primitives par matériau puis les fusionne : un seul maillage par
 * matériau → peu d'appels de dessin, et une scène simple pour le path tracer.
 * Les UV sont recalculées en mètres (projection « boîte ») : les textures gardent
 * la même échelle sur tous les objets.
 */

/** face d'une boîte dans le repère du plan */
export type Face = '+x' | '-x' | '+y' | '-y'
// groupes de THREE.BoxGeometry : +x, -x, +y(haut), -y, +z, -z ; plan +y = three −z
const FACE_GROUP: Record<Face, number> = { '+x': 0, '-x': 1, '+y': 5, '-y': 4 }
function dropFaces(g: THREE.BufferGeometry, skip: Face[]) {
  const drop = new Set(skip.map((f) => FACE_GROUP[f]))
  const idx = g.getIndex()!
  const keep: number[] = []
  g.groups.forEach((gr, i) => {
    if (drop.has(i)) return
    for (let k = gr.start; k < gr.start + gr.count; k++) keep.push(idx.getX(k))
  })
  g.setIndex(keep)
  g.clearGroups()
  return g
}

export class Builder {
  private groups = new Map<MatKey, THREE.BufferGeometry[]>()

  add(mat: MatKey, geo: THREE.BufferGeometry, matrix?: THREE.Matrix4) {
    const g = geo.index ? geo.toNonIndexed() : geo
    if (g !== geo) geo.dispose()
    if (matrix) g.applyMatrix4(matrix)
    let list = this.groups.get(mat)
    if (!list) this.groups.set(mat, (list = []))
    list.push(g)
    return this
  }

  /** boîte alignée sur les axes, coins opposés en coordonnées du plan */
  /** `skip` : faces (repère du plan) à ne pas générer — faces cachées contre un autre bloc, sources de fines lignes claires */
  box(mat: MatKey, x0: number, y0: number, z0: number, x1: number, y1: number, z1: number, skip?: Face[]) {
    const sx = Math.abs(x1 - x0), sy = Math.abs(y1 - y0), sz = Math.abs(z1 - z0)
    if (sx < 1e-4 || sy < 1e-4 || sz < 1e-4) return this
    let g: THREE.BufferGeometry = new THREE.BoxGeometry(sx, sz, sy)
    if (skip?.length) g = dropFaces(g, skip)
    const c = P((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)
    g.translate(c.x, c.y, c.z)
    return this.add(mat, g)
  }

  /** boîte centrée (cx, cy, cz) de dimensions (sx, sy, sz), tournée de `rot` rad autour de la verticale */
  boxC(mat: MatKey, cx: number, cy: number, cz: number, sx: number, sy: number, sz: number, rot = 0, tiltX = 0, tiltZ = 0) {
    const g = new THREE.BoxGeometry(sx, sz, sy)
    tmpE.set(tiltX, rot, tiltZ, 'YXZ')
    tmpQ.setFromEuler(tmpE)
    tmpM.compose(P(cx, cy, cz), tmpQ, new THREE.Vector3(1, 1, 1))
    return this.add(mat, g, tmpM)
  }

  /** cylindre vertical (r0 en bas, r1 en haut) */
  cyl(mat: MatKey, cx: number, cy: number, z0: number, z1: number, r0: number, r1 = r0, seg = 14) {
    const g = new THREE.CylinderGeometry(r1, r0, z1 - z0, seg)
    const c = P(cx, cy, (z0 + z1) / 2)
    g.translate(c.x, c.y, c.z)
    return this.add(mat, g)
  }

  /** barre cylindrique entre deux points du plan */
  bar(mat: MatKey, a: V3, b: V3, r: number, seg = 8) {
    const A = P(...a), B = P(...b)
    const dir = B.clone().sub(A)
    const len = dir.length()
    if (len < 1e-4) return this
    const g = new THREE.CylinderGeometry(r, r, len, seg)
    tmpQ.setFromUnitVectors(UP, dir.normalize())
    tmpM.compose(A.add(B).multiplyScalar(0.5), tmpQ, new THREE.Vector3(1, 1, 1))
    return this.add(mat, g, tmpM)
  }

  /** profilé carré entre deux points du plan */
  beam(mat: MatKey, a: V3, b: V3, w: number, h = w) {
    const A = P(...a), B = P(...b)
    const dir = B.clone().sub(A)
    const len = dir.length()
    if (len < 1e-4) return this
    const g = new THREE.BoxGeometry(w, len, h)
    tmpQ.setFromUnitVectors(UP, dir.normalize())
    tmpM.compose(A.add(B).multiplyScalar(0.5), tmpQ, new THREE.Vector3(1, 1, 1))
    return this.add(mat, g, tmpM)
  }

  /** sphère / ellipsoïde */
  blob(mat: MatKey, cx: number, cy: number, cz: number, r: number, sz = 1, detail = 1) {
    const g = new THREE.IcosahedronGeometry(r, detail)
    g.scale(1, sz, 1)
    const c = P(cx, cy, cz)
    g.translate(c.x, c.y, c.z)
    return this.add(mat, g)
  }

  isEmpty() {
    return this.groups.size === 0
  }

  build(worldUV = true): { mat: MatKey; geometry: THREE.BufferGeometry }[] {
    const out: { mat: MatKey; geometry: THREE.BufferGeometry }[] = []
    this.groups.forEach((list, mat) => {
      for (const g of list) {
        for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(k)) g.deleteAttribute(k)
      }
      const merged = mergeGeometries(list, false)
      list.forEach((g) => g.dispose())
      if (!merged) return
      if (worldUV) boxUV(merged)
      merged.computeBoundingSphere()
      out.push({ mat, geometry: merged })
    })
    return out
  }
}

/** UV en mètres par projection selon la normale dominante */
function boxUV(g: THREE.BufferGeometry) {
  const pos = g.attributes.position as THREE.BufferAttribute
  const nor = g.attributes.normal as THREE.BufferAttribute
  const uv = new Float32Array(pos.count * 2)
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i)
    const ax = Math.abs(nor.getX(i)), ay = Math.abs(nor.getY(i)), az = Math.abs(nor.getZ(i))
    if (ay >= ax && ay >= az) { uv[i * 2] = x; uv[i * 2 + 1] = -z }
    else if (ax >= az) { uv[i * 2] = -z; uv[i * 2 + 1] = y }
    else { uv[i * 2] = x; uv[i * 2 + 1] = y }
  }
  g.setAttribute('uv', new THREE.BufferAttribute(uv, 2))
}
