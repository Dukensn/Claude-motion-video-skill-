import { LevelShell } from './floors/LevelShell'
import { GroundStructure, R1Structure, RoofStructure } from './building/Structure'
import { SchoolSign } from './building/Signs'
import { FutureGhost } from './building/Future'
import { FurnitureR1, FurnitureRdc } from './furniture/Furniture'
import { RealFurnitureR1, RealFurnitureRdc, RealFurnitureSite } from './furniture/Models'
import { Fence, Preau, SiteGround, Stair } from './site/Site'
import { useStore } from '../state/store'

/** version économique : étage réduit, auvent d'entrée, bandeaux noirs */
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
      <SchoolSign />

      <GroundStructure />
      <LevelShell id="rdc" />
      <FurnitureRdc />
      <RealFurnitureRdc />

      <group visible={level !== 'rdc'}>
        <R1Structure />
        <LevelShell id="r1" />
        <FurnitureR1 />
        <RealFurnitureR1 />
      </group>

      <group visible={level === 'all'}>
        <RoofStructure />
      </group>

      {showFuture && level === 'all' && !ptActive && <FutureGhost />}
    </>
  )
}
