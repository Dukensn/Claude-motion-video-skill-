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

/** enseigne blanche « École Maternelle » posée sur l'auvent d'entrée (inspirée de la photo de référence) */
export function SchoolSign() {
  const tex = useMemo(() => canvasTex(1700, 500, (ctx, w, h) => {
    ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, w, h)
    // logo : livre ouvert bleu + deux enfants (orange, bleu ciel)
    const cx = w / 2, ly = 150
    ctx.fillStyle = '#1f6fc5'
    ctx.beginPath(); ctx.moveTo(cx - 150, ly + 40); ctx.quadraticCurveTo(cx - 75, ly + 10, cx, ly + 45); ctx.lineTo(cx, ly + 85)
    ctx.quadraticCurveTo(cx - 75, ly + 50, cx - 150, ly + 80); ctx.closePath(); ctx.fill()
    ctx.beginPath(); ctx.moveTo(cx + 150, ly + 40); ctx.quadraticCurveTo(cx + 75, ly + 10, cx, ly + 45); ctx.lineTo(cx, ly + 85)
    ctx.quadraticCurveTo(cx + 75, ly + 50, cx + 150, ly + 80); ctx.closePath(); ctx.fill()
    ctx.fillStyle = '#2f9be0'; ctx.beginPath(); ctx.arc(cx - 45, ly - 50, 26, 0, Math.PI * 2); ctx.fill()
    ctx.beginPath(); ctx.ellipse(cx - 45, ly + 2, 30, 42, 0, 0, Math.PI * 2); ctx.fill()
    ctx.fillStyle = '#f08a24'; ctx.beginPath(); ctx.arc(cx + 45, ly - 62, 28, 0, Math.PI * 2); ctx.fill()
    ctx.beginPath(); ctx.ellipse(cx + 45, ly - 6, 32, 46, 0, 0, Math.PI * 2); ctx.fill()
    // texte
    ctx.fillStyle = '#1b2433'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'
    ctx.font = 'bold 150px "Trebuchet MS", "DejaVu Sans", sans-serif'
    ctx.fillText('École Maternelle', cx, 330)
    ctx.font = '600 64px "Trebuchet MS", "DejaVu Sans", sans-serif'; ctx.fillStyle = '#2a3445'
    ctx.fillText('Apprendre · Grandir · Réussir', cx, 440)
  }), [])
  const z0 = LEVELS[0].ceiling + 0.02, h = 1.05, y = 1.66
  return (
    <group>
      <mesh position={P(6.1, y + 0.14, z0 + h / 2)} castShadow receiveShadow>
        <boxGeometry args={[3.5, h, 0.28]} />
        <meshStandardMaterial color="#f7f7f5" roughness={0.6} />
      </mesh>
      <Plane tex={tex} w={3.4} h={h * 0.96} pos={P(6.1, y - 0.005, z0 + h / 2)} rough={0.5} emissive={0.08} />
    </group>
  )
}
