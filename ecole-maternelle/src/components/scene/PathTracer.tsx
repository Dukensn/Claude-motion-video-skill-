import { useFrame, useThree } from '@react-three/fiber'
import { useEffect, useRef } from 'react'
import { WebGLPathTracer } from 'three-gpu-pathtracer'
import { isMobile, useStore } from '../../state/store'

/**
 * « Rendu Photo HD » : remplace le rendu temps réel par un path tracer GPU
 * (lumière physiquement exacte, rebonds, vitrages). À la fin, l'image PNG est téléchargée.
 */
export function PathTracer() {
  const { gl, scene, camera } = useThree()
  const pt = useRef<WebGLPathTracer | null>(null)
  const ready = useRef(false)
  const done = useRef(false)
  const setPT = useStore((s) => s.setPT)
  const target = useStore((s) => s.pt.target)

  useEffect(() => {
    const tracer = new WebGLPathTracer(gl)
    tracer.tiles.set(isMobile ? 3 : 2, isMobile ? 3 : 2)
    tracer.bounces = isMobile ? 3 : 6
    tracer.transmissiveBounces = 6
    tracer.filterGlossyFactor = 0.5
    tracer.multipleImportanceSampling = true
    tracer.minSamples = 0
    tracer.renderDelay = 0
    tracer.fadeDuration = 0
    tracer.dynamicLowRes = false
    pt.current = tracer
    ready.current = false
    done.current = false
    let cancelled = false
    // construction synchrone de la BVH (quelques secondes), lancée après l'affichage du statut
    const timer = window.setTimeout(() => {
      if (cancelled) return
      try {
        tracer.setScene(scene, camera)
        ready.current = true
        setPT({ status: 'Calcul de la lumière…' })
      } catch (e) {
        console.error(e)
        setPT({ status: 'Erreur : ' + String((e as Error)?.message ?? e) })
      }
    }, 80)
    return () => { cancelled = true; window.clearTimeout(timer); tracer.dispose(); pt.current = null }
  }, [gl, scene, camera, setPT])

  useFrame(() => {
    const tracer = pt.current
    if (!tracer || !ready.current) { gl.render(scene, camera); return }
    tracer.pausePathTracing = done.current
    tracer.renderSample()
    const n = Math.floor(tracer.samples)
    if (!done.current && n % 4 === 0) setPT({ samples: n })
    if (!done.current && n >= target) {
      done.current = true
      const url = gl.domElement.toDataURL('image/png')
      const a = document.createElement('a')
      a.href = url
      a.download = `ecole-maternelle-rendu-${new Date().toISOString().slice(0, 19).replace(/[:T]/g, '-')}.png`
      a.click()
      setPT({ samples: n, status: 'Terminé ✓ — image PNG téléchargée' })
    }
  }, 1)
  return null
}
