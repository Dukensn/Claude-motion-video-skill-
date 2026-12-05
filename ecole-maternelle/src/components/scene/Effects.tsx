import { Bloom, EffectComposer, N8AO, ToneMapping } from '@react-three/postprocessing'
import { ToneMappingMode } from 'postprocessing'
import { isMobile } from '../../state/store'

export function Effects() {
  return (
    <EffectComposer multisampling={isMobile ? 0 : 4} enableNormalPass={false}>
      <N8AO aoRadius={1.1} distanceFalloff={0.6} intensity={2.2} halfRes={isMobile} quality={isMobile ? 'performance' : 'medium'} />
      <Bloom intensity={0.22} luminanceThreshold={0.92} luminanceSmoothing={0.1} mipmapBlur />
      <ToneMapping mode={ToneMappingMode.ACES_FILMIC} />
    </EffectComposer>
  )
}
