import { Canvas } from '@react-three/fiber'
import { Suspense } from 'react'
import * as THREE from 'three'
import { LevelShell } from './components/floors/LevelShell'
import { GroundStructure, R1Structure, RoofStructure } from './components/building/Structure'
import { SchoolSign, Mural, Handprints } from './components/building/Signs'
import { FutureGhost } from './components/building/Future'
import { FurnitureR1, FurnitureRdc } from './components/furniture/Furniture'
import { RealFurnitureR1, RealFurnitureRdc, RealFurnitureSite } from './components/furniture/Models'
import { Fence, Preau, SiteGround, Stair } from './components/site/Site'
import { Lights } from './components/scene/Lights'
import { Effects } from './components/scene/Effects'
import { CameraRig } from './components/scene/CameraRig'
import { PathTracer } from './components/scene/PathTracer'
import { Toolbar } from './components/ui/Toolbar'
import { Walker } from './components/scene/Walker'
import { WalkHud } from './components/ui/WalkHud'
import { isMobile, useStore } from './state/store'

function School() {
  const level = useStore((s) => s.level)
  const showFuture = useStore((s) => s.showFuture)
  const ptActive = useStore((s) => s.pt.active)
  return (
    <>
      {/* site (toujours visible) */}
      <SiteGround />
      <Fence />
      <Handprints />
      <Mural />
      <Preau />
      <Stair />
      <RealFurnitureSite />

      {/* rez-de-chaussée */}
      <GroundStructure />
      <LevelShell id="rdc" />
      <FurnitureRdc />
      <RealFurnitureRdc />

      {/* étage */}
      <group visible={level !== 'rdc'}>
        <R1Structure />
        <LevelShell id="r1" />
        <FurnitureR1 />
        <RealFurnitureR1 />
        <SchoolSign />
      </group>

      {/* toit-terrasse */}
      <group visible={level === 'all'}>
        <RoofStructure />
      </group>

      {showFuture && level === 'all' && !ptActive && <FutureGhost />}
    </>
  )
}

export default function App() {
  const ptActive = useStore((s) => s.pt.active)
  const walk = useStore((s) => s.walk)
  return (
    <div className="relative h-full w-full bg-neutral-200">
      <Canvas
        shadows
        dpr={isMobile ? [1, 1.5] : [1, 2]}
        gl={{ antialias: !isMobile, toneMapping: THREE.ACESFilmicToneMapping, toneMappingExposure: 1.0 }}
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
