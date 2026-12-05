import { useMemo } from 'react'
import * as THREE from 'three'
import { P } from '../../lib/builder'
import { LOT, LEVELS } from '../../data/schoolPlan'

function canvasTex(w: number, h: number, draw: (ctx: CanvasRenderingContext2D, w: number, h: number) => void) {
  const c = document.createElement('canvas')
  c.width = w; c.height = h
  draw(c.getContext('2d')!, w, h)
  const t = new THREE.CanvasTexture(c)
  t.colorSpace = THREE.SRGBColorSpace
  t.anisotropy = 8
  return t
}

const HAND_COLORS = ['#e94b3c', '#f2a922', '#3f8fd6', '#5cb85c', '#9b59b6', '#ec6fa6', '#16a5a5']

export function drawHand(ctx: CanvasRenderingContext2D, x: number, y: number, s: number, rot: number, color: string) {
  ctx.save()
  ctx.translate(x, y); ctx.rotate(rot); ctx.fillStyle = color; ctx.globalAlpha = 0.92
  ctx.beginPath(); ctx.ellipse(0, 0, s * 0.42, s * 0.5, 0, 0, Math.PI * 2); ctx.fill()
  const fingers: [number, number, number, number][] = [[-0.33, -0.55, 0.11, 0.3], [-0.12, -0.75, 0.11, 0.34], [0.1, -0.78, 0.11, 0.35], [0.3, -0.62, 0.1, 0.3]]
  for (const [fx, fy, rx, ry] of fingers) { ctx.beginPath(); ctx.ellipse(fx * s, fy * s, rx * s, ry * s, fx * 0.4, 0, Math.PI * 2); ctx.fill() }
  ctx.beginPath(); ctx.ellipse(-0.5 * s, 0.05 * s, 0.11 * s, 0.28 * s, -0.9, 0, Math.PI * 2); ctx.fill()
  ctx.restore()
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

/** fresque sur le mur de clôture droit (côté cour) */
export function Mural() {
  const tex = useMemo(() => canvasTex(2048, 340, (ctx, w, h) => {
    ctx.fillStyle = '#f6f3ec'; ctx.fillRect(0, 0, w, h)
    // arc-en-ciel
    const cols = ['#e94b3c', '#f2a922', '#f5d33b', '#5cb85c', '#3f8fd6', '#9b59b6']
    cols.forEach((c, i) => { ctx.strokeStyle = c; ctx.lineWidth = 16; ctx.beginPath(); ctx.arc(230, h + 30, 210 - i * 17, Math.PI, Math.PI * 2); ctx.stroke() })
    // soleil
    ctx.fillStyle = '#f5c02e'; ctx.beginPath(); ctx.arc(w - 170, 110, 62, 0, Math.PI * 2); ctx.fill()
    for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2; ctx.fillRect(w - 170 + Math.cos(a) * 82 - 6, 110 + Math.sin(a) * 82 - 6, 12, 12) }
    ctx.fillStyle = '#2d3a4a'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'
    ctx.font = 'bold 74px "Trebuchet MS", "DejaVu Sans", sans-serif'
    ctx.fillText('Une meilleure éducation', w / 2 + 40, h * 0.36)
    ctx.font = 'bold 74px "Trebuchet MS", "DejaVu Sans", sans-serif'
    ctx.fillStyle = '#d9822b'
    ctx.fillText('pour un avenir lumineux', w / 2 + 40, h * 0.68)
    let s = 3
    const r = () => ((s = (s * 16807) % 2147483647) / 2147483647)
    for (let k = 0; k < 16; k++) drawHand(ctx, 480 + r() * 1150, k % 2 ? 40 + r() * 30 : h - 50 - r() * 20, 34, (r() - 0.5) * 1.2, HAND_COLORS[k % HAND_COLORS.length])
  }), [])
  // mur de droite (x = 30), face côté cour (vers −x)
  return <Plane tex={tex} w={11} h={1.83} pos={P(LOT.width - 0.205, 6.8, 1.0)} rotY={-Math.PI / 2} rough={0.85} />
}

/** empreintes de mains peintes sur le muret de la clôture, côté rue */
export function Handprints() {
  const tex = useMemo(() => canvasTex(1024, 128, (ctx, w, h) => {
    ctx.fillStyle = '#f4f1ea'; ctx.fillRect(0, 0, w, h)
    for (let k = 0; k < 9; k++) drawHand(ctx, 60 + k * 112 + (k % 2) * 20, 64 + (k % 3 - 1) * 14, 42, (k % 2 ? 0.3 : -0.25), HAND_COLORS[k % HAND_COLORS.length])
  }), [])
  const spans: [number, number][] = [[0.3, 5.3], [15.0, 20.0], [21.5, 26.5]]
  return (
    <group>
      {spans.map(([a, b2]) => (
        <Plane key={a} tex={tex} w={b2 - a} h={0.6} pos={P((a + b2) / 2, -0.006, 0.5)} rough={0.8} />
      ))}
    </group>
  )
}
