import { CameraControls } from '@react-three/drei'
import { useEffect, useRef } from 'react'
import { CAMERAS } from '../../data/schoolPlan'
import { toThree } from '../../lib/builder'
import { useStore } from '../../state/store'

/** caméras prédéfinies avec transitions douces (CameraControls.setLookAt) */
export function CameraRig() {
  const ref = useRef<CameraControls>(null)
  const camera = useStore((s) => s.camera)
  const nonce = useStore((s) => s.cameraNonce)
  const ptActive = useStore((s) => s.pt.active)
  const first = useRef(true)
  useEffect(() => {
    const c = CAMERAS.find((k) => k.id === camera)
    if (!c || !ref.current) return
    const p = toThree(c.pos), t = toThree(c.target)
    ref.current.setLookAt(p[0], p[1], p[2], t[0], t[1], t[2], !first.current)
    first.current = false
  }, [camera, nonce])
  return (
    <CameraControls
      ref={ref}
      makeDefault
      enabled={!ptActive}
      smoothTime={0.6}
      minDistance={0.3}
      maxDistance={90}
      maxPolarAngle={Math.PI * 0.495}
      dollyToCursor
    />
  )
}
