import { useMemo } from 'react'
import * as THREE from 'three'
import { P } from '../../lib/builder'
import { LEVELS } from '../../data/schoolPlan'

function canvasTex(w: number, h: number, draw: (ctx: CanvasRenderingContext2D, w: number, h: number) => void) {
  const c = document.createElement('canvas')
  c.width = w; c.height = h
  draw(c.getContext('2d')!, w, h)
  const t = new THREE.CanvasTexture(c)
  t.colorSpace = THREE.SRGBColorSpace
  t.anisotropy = 8
  return t
}

function Plane({ tex, w, h, pos, rotY = 0, rough = 0.6, emissive = 0 }: { tex: THREE.Texture; w: number; h: number; pos: THREE.Vector3; rotY?: number; rough?: number; emissive?: number }) {
  return (
    <mesh position={pos} rotation={[0, rotY, 0]} receiveShadow>
      <planeGeometry args={[w, h]} />
      <meshStandardMaterial map={tex} roughness={rough} emissiveMap={emissive ? tex : null} emissive={emissive ? '#ffffff' : '#000000'} emissiveIntensity={emissive} />
    </mesh>
  )
}

/** bandeau noir « École Maternelle » sur la façade rue, au niveau de la dalle */
export function SchoolSign() {
  const tex = useMemo(() => canvasTex(2048, 160, (ctx, w, h) => {
    ctx.fillStyle = '#131415'; ctx.fillRect(0, 0, w, h)
    ctx.fillStyle = '#ffffff'; ctx.textBaseline = 'middle'
    ctx.font = 'bold 86px "Trebuchet MS", "DejaVu Sans", sans-serif'
    ctx.textAlign = 'left'; ctx.fillText('ÉCOLE MATERNELLE', 70, h / 2 + 4)
    ctx.font = '500 50px "Trebuchet MS", "DejaVu Sans", sans-serif'
    ctx.fillStyle = '#e8c06a'; ctx.textAlign = 'right'; ctx.fillText('Apprendre · Grandir · Réussir', w - 70, h / 2 + 4)
    // petit soleil-logo
    ctx.fillStyle = '#f2b632'; ctx.beginPath(); ctx.arc(30, h / 2, 14, 0, Math.PI * 2); ctx.fill()
  }), [])
  const z0 = LEVELS[0].ceiling + 0.02, z1 = LEVELS[1].floorTop - 0.04
  return (
    <group>
      <mesh position={P(4.75, 3.95, (z0 + z1) / 2)} castShadow>
        <boxGeometry args={[9.7, z1 - z0, 0.1]} />
        <meshStandardMaterial color="#131415" roughness={0.45} metalness={0.2} />
      </mesh>
      <Plane tex={tex} w={9.5} h={(z1 - z0) * 0.92} pos={P(4.75, 3.894, (z0 + z1) / 2)} rough={0.4} emissive={0.15} />
    </group>
  )
}
