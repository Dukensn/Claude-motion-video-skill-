import { Canvas } from '@react-three/fiber'
import { Suspense } from 'react'
import * as THREE from 'three'
import { School as SchoolEco } from './components/School'
import { School as SchoolComplete } from './versions/complete/School'
import { VERSION } from './version'
import { Lights } from './components/scene/Lights'
import { Effects } from './components/scene/Effects'
import { CameraRig } from './components/scene/CameraRig'
import { PathTracer } from './components/scene/PathTracer'
import { Toolbar } from './components/ui/Toolbar'
import { Walker } from './components/scene/Walker'
import { WalkHud } from './components/ui/WalkHud'
import { isMobile, useStore } from './state/store'

const School = VERSION === 'complete' ? SchoolComplete : SchoolEco

export default function App() {
  const ptActive = useStore((s) => s.pt.active)
  const walk = useStore((s) => s.walk)
  return (
    <div className="relative h-full w-full bg-neutral-200">
      <Canvas
        shadows
        dpr={isMobile ? [1, 1.5] : [1, 2]}
        gl={{ antialias: !isMobile, toneMapping: THREE.NeutralToneMapping, toneMappingExposure: 1.0 }}
        camera={{ fov: 50, near: 0.1, far: 400, position: [6, 6.5, 24] }}
      >
        <Suspense fallback={null}>
          <Lights />
          <School />
          {ptActive ? <PathTracer /> : <Effects />}
        </Suspense>
        {walk ? <Walker /> : <CameraRig />}
      </Canvas>
      {walk ? <WalkHud /> : <Toolbar />}
    </div>
  )
}
