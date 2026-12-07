import { Environment } from '@react-three/drei'
import { isMobile } from '../../state/store'

/**
 * Éclairage : HDRI (ciel + lumière d'ambiance réaliste) et un soleil fixe
 * (pas de simulation de course solaire) avec ombres 2048 px.
 */
export function Lights() {
  return (
    <>
      <Environment files="/hdri/quarry_01_2k.hdr" background backgroundBlurriness={0.02} environmentIntensity={0.9} />
      <hemisphereLight args={['#dfe9f5', '#8a7f6e', 0.25]} />
      <directionalLight
        position={[22, 34, 26]}
        intensity={2.6}
        color="#fff3e2"
        castShadow
        shadow-mapSize-width={isMobile ? 2048 : 4096}
        shadow-mapSize-height={isMobile ? 2048 : 4096}
        shadow-camera-left={-32}
        shadow-camera-right={32}
        shadow-camera-top={32}
        shadow-camera-bottom={-32}
        shadow-camera-near={1}
        shadow-camera-far={110}
        shadow-bias={-0.0004}
        shadow-normalBias={0.03}
      />
    </>
  )
}
