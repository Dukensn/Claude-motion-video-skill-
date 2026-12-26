import { useEffect, useMemo } from 'react'
import { Builder } from '../../lib/builder'
import { M } from '../../materials'

/** Rend un Builder : un maillage par matériau. `make` n'est appelé qu'une fois. */
export function Merged({ make, shadows = true }: { make: (b: Builder) => void; shadows?: boolean }) {
  const parts = useMemo(() => {
    const b = new Builder()
    make(b)
    return b.build()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])
  useEffect(() => () => parts.forEach((p) => p.geometry.dispose()), [parts])
  return (
    <>
      {parts.map((p) => {
        const mat = M(p.mat)
        const transparent = mat.transparent || p.mat === 'glass'
        return (
          <mesh
            key={p.mat}
            geometry={p.geometry}
            material={mat}
            castShadow={shadows && !transparent}
            receiveShadow={shadows}
          />
        )
      })}
    </>
  )
}
