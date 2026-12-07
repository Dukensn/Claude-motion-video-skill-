import { useFrame, useThree } from '@react-three/fiber'
import { useEffect, useRef } from 'react'
import * as THREE from 'three'
import { acceleratedRaycast, computeBoundsTree } from 'three-mesh-bvh'
import { toThree } from '../../lib/builder'

/**
 * Visite à pied, à la première personne (comme dans un jeu).
 * Ordinateur : clic pour capturer la souris, ZQSD / WASD / flèches pour marcher, Maj pour courir.
 * Téléphone : joystick à gauche (walkInput.move), glisser à droite pour regarder (walkInput.look).
 * Collisions par lancer de rayons (BVH) : murs, mobilier ; les portes et vitrages de porte s'ouvrent seuls.
 */
THREE.Mesh.prototype.raycast = acceleratedRaycast
;(THREE.BufferGeometry.prototype as unknown as { computeBoundsTree: typeof computeBoundsTree }).computeBoundsTree = computeBoundsTree

/** entrées partagées avec l'interface tactile (WalkHud) */
export const walkInput = { move: { x: 0, y: 0 }, look: { dx: 0, dy: 0 }, run: false }

const EYE = 1.6, RADIUS = 0.3, STEP = 0.25, GRAVITY = 9.8
const PASS = new Set(['glass', 'wood', 'ghost', 'ghostEdge']) // portes (bois, vitrées) : franchissables
const START = { plan: [6.1, 2.3, 0.0] as [number, number, number], yaw: 0 } // devant l'entrée, regard vers le hall

export function Walker() {
  const { camera, scene, gl } = useThree()
  const st = useRef({ feet: new THREE.Vector3(), yaw: START.yaw, pitch: 0, vy: 0, keys: new Set<string>(), meshes: [] as THREE.Object3D[] })
  const ray = useRef(new THREE.Raycaster())

  useEffect(() => {
    const s = st.current
    const p = toThree(START.plan)
    s.feet.set(p[0], p[1], p[2])
    s.yaw = START.yaw
    s.pitch = 0
    const cam = camera as THREE.PerspectiveCamera
    const fov0 = cam.fov
    cam.fov = 70
    cam.near = 0.05
    cam.updateProjectionMatrix()
    // obstacles : tous les maillages visibles sauf portes / vitres / fantômes
    const list: THREE.Object3D[] = []
    scene.traverseVisible((o) => {
      const m = o as THREE.Mesh
      if (!m.isMesh) return
      const mats = Array.isArray(m.material) ? m.material : [m.material]
      if (mats.some((x) => PASS.has(x.name))) return
      const g = m.geometry as THREE.BufferGeometry & { boundsTree?: unknown; computeBoundsTree?: () => void }
      if (!g.boundsTree) g.computeBoundsTree?.()
      list.push(m)
    })
    s.meshes = list
    const el = gl.domElement
    const down = (e: KeyboardEvent) => s.keys.add(e.code)
    const up = (e: KeyboardEvent) => s.keys.delete(e.code)
    const click = () => { if (!('ontouchstart' in window)) el.requestPointerLock?.() }
    const mouse = (e: MouseEvent) => {
      if (document.pointerLockElement !== el) return
      s.yaw -= e.movementX * 0.0022
      s.pitch = THREE.MathUtils.clamp(s.pitch - e.movementY * 0.0022, -1.4, 1.4)
    }
    window.addEventListener('keydown', down)
    window.addEventListener('keyup', up)
    el.addEventListener('click', click)
    document.addEventListener('mousemove', mouse)
    return () => {
      window.removeEventListener('keydown', down)
      window.removeEventListener('keyup', up)
      el.removeEventListener('click', click)
      document.removeEventListener('mousemove', mouse)
      if (document.pointerLockElement === el) document.exitPointerLock()
      cam.fov = fov0
      cam.near = 0.1
      cam.updateProjectionMatrix()
    }
  }, [camera, scene, gl])

  const hit = (o: THREE.Vector3, d: THREE.Vector3, far: number) => {
    const r = ray.current
    r.set(o, d)
    r.far = far
    r.firstHitOnly = true
    return r.intersectObjects(st.current.meshes, false)[0]
  }

  useFrame((_, dtRaw) => {
    const s = st.current, dt = Math.min(dtRaw, 0.05), k = s.keys
    // regard (tactile)
    s.yaw -= walkInput.look.dx * 0.005
    s.pitch = THREE.MathUtils.clamp(s.pitch - walkInput.look.dy * 0.005, -1.4, 1.4)
    walkInput.look.dx = walkInput.look.dy = 0
    // direction voulue
    let f = walkInput.move.y, r = walkInput.move.x
    if (k.has('KeyW') || k.has('KeyZ') || k.has('ArrowUp')) f += 1
    if (k.has('KeyS') || k.has('ArrowDown')) f -= 1
    if (k.has('KeyD') || k.has('ArrowRight')) r += 1
    if (k.has('KeyA') || k.has('KeyQ') || k.has('ArrowLeft')) r -= 1
    const run = walkInput.run || k.has('ShiftLeft') || k.has('ShiftRight')
    const fwd = new THREE.Vector3(-Math.sin(s.yaw), 0, -Math.cos(s.yaw))
    const right = new THREE.Vector3(-fwd.z, 0, fwd.x)
    const move = fwd.multiplyScalar(f).add(right.multiplyScalar(r))
    if (move.lengthSq() > 1) move.normalize()
    move.multiplyScalar((run ? 3.2 : 1.5) * dt)
    // collisions horizontales avec glissement le long des murs
    for (let pass = 0; pass < 2 && move.lengthSq() > 1e-8; pass++) {
      const dir = move.clone().normalize(), len = move.length()
      let blocked: THREE.Intersection | undefined
      for (const h of [STEP + 0.05, 0.9, 1.5]) {
        const o = s.feet.clone().setY(s.feet.y + h)
        const it = hit(o, dir, len + RADIUS)
        if (it && (!blocked || it.distance < blocked.distance)) blocked = it
      }
      if (!blocked?.face) break
      const n = blocked.face.normal.clone().transformDirection(blocked.object.matrixWorld).setY(0)
      if (n.lengthSq() < 1e-6) break
      n.normalize()
      if (n.dot(dir) > 0) n.negate()
      const into = move.dot(n)
      move.addScaledVector(n, -into) // garde la composante tangente au mur
      const room = Math.max(0, blocked.distance - RADIUS)
      if (pass === 1 && room < 1e-3) move.set(0, 0, 0)
    }
    s.feet.add(move)
    // sol : marches montées automatiquement, chute sinon
    const g = hit(s.feet.clone().setY(s.feet.y + STEP + 0.04), new THREE.Vector3(0, -1, 0), 40)
    const ground = g ? g.point.y : -0.05
    if (ground >= s.feet.y - 0.06) { s.feet.y = ground; s.vy = 0 }
    else {
      s.vy -= GRAVITY * dt
      s.feet.y = Math.max(ground, s.feet.y + s.vy * dt)
      if (s.feet.y === ground) s.vy = 0
    }
    camera.position.set(s.feet.x, s.feet.y + EYE, s.feet.z)
    camera.rotation.set(s.pitch, s.yaw, 0, 'YXZ')
  })
  return null
}
