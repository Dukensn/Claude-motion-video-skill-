import { LevelShell } from './components/floors/LevelShell'
import { GroundStructure, R1Structure, RoofStructure } from './components/building/Structure'
import { SchoolSign } from './components/building/Signs'
import { FutureGhost } from './components/building/Future'
import { FurnitureR1, FurnitureRdc } from './components/furniture/Furniture'
import { RealFurnitureR1, RealFurnitureRdc, RealFurnitureSite } from './components/furniture/Models'
import { Fence, Preau, SiteGround, Stair } from './components/site/Site'
import { useStore } from '../../state/store'

/** première version : étage complet (bibliothèque, classe 2 à l'étage), salle de motricité */
export function School() {
  const level = useStore((s) => s.level)
  const showFuture = useStore((s) => s.showFuture)
  const ptActive = useStore((s) => s.pt.active)
  return (
    <>
      <SiteGround />
      <Fence />
      <Preau />
      <Stair />
      <RealFurnitureSite />
      <GroundStructure />
      <LevelShell id="rdc" />
      <FurnitureRdc />
      <RealFurnitureRdc />

      <group visible={level !== 'rdc'}>
        <R1Structure />
        <LevelShell id="r1" />
        <FurnitureR1 />
        <RealFurnitureR1 />
        <SchoolSign />
      </group>

      <group visible={level === 'all'}>
        <RoofStructure />
      </group>

      {showFuture && level === 'all' && !ptActive && <FutureGhost />}
    </>
  )
}
