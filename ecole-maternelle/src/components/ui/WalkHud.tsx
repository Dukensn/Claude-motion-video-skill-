import { useRef, useState } from 'react'
import { walkInput } from '../scene/Walker'
import { isMobile, useStore } from '../../state/store'

/** interface de la visite à pied : consignes, joystick tactile, zone de regard, bouton de sortie */
export function WalkHud() {
  const setWalk = useStore((s) => s.setWalk)
  const [knob, setKnob] = useState({ x: 0, y: 0 })
  const base = useRef<{ id: number; x: number; y: number } | null>(null)
  const look = useRef<{ id: number; x: number; y: number } | null>(null)
  const R = 50

  const onJoy = (e: React.TouchEvent) => {
    for (const t of Array.from(e.changedTouches)) {
      if (e.type === 'touchstart' && !base.current) base.current = { id: t.identifier, x: t.clientX, y: t.clientY }
      if (!base.current || t.identifier !== base.current.id) continue
      if (e.type === 'touchend' || e.type === 'touchcancel') {
        base.current = null; walkInput.move.x = walkInput.move.y = 0; setKnob({ x: 0, y: 0 }); continue
      }
      let dx = t.clientX - base.current.x, dy = t.clientY - base.current.y
      const l = Math.hypot(dx, dy)
      if (l > R) { dx *= R / l; dy *= R / l }
      walkInput.move.x = dx / R
      walkInput.move.y = -dy / R
      walkInput.run = l > R * 1.6
      setKnob({ x: dx, y: dy })
    }
  }
  const onLook = (e: React.TouchEvent) => {
    for (const t of Array.from(e.changedTouches)) {
      if (e.type === 'touchstart' && !look.current) { look.current = { id: t.identifier, x: t.clientX, y: t.clientY }; continue }
      if (!look.current || t.identifier !== look.current.id) continue
      if (e.type === 'touchend' || e.type === 'touchcancel') { look.current = null; continue }
      walkInput.look.dx += t.clientX - look.current.x
      walkInput.look.dy += t.clientY - look.current.y
      look.current.x = t.clientX; look.current.y = t.clientY
    }
  }

  return (
    <div className="pointer-events-none absolute inset-0 select-none">
      <div className="absolute left-1/2 top-1/2 h-1.5 w-1.5 -translate-x-1/2 -translate-y-1/2 rounded-full bg-white/80 shadow" />
      <div className="absolute left-1/2 top-3 -translate-x-1/2 rounded-full bg-black/55 px-4 py-1.5 text-center text-[12px] text-white backdrop-blur">
        {isMobile
          ? 'Joystick à gauche pour marcher · glissez à droite pour regarder'
          : 'Cliquez pour regarder à la souris · Z Q S D ou flèches pour marcher · Maj pour courir · Échap pour libérer la souris'}
      </div>
      <button
        onClick={() => setWalk(false)}
        className="pointer-events-auto absolute right-3 top-3 rounded-xl bg-white/90 px-3 py-2 text-[13px] font-semibold shadow"
      >
        ✕ Quitter la visite
      </button>
      {isMobile && (
        <>
          <div
            className="pointer-events-auto absolute bottom-0 right-0 top-14 w-1/2"
            onTouchStart={onLook} onTouchMove={onLook} onTouchEnd={onLook} onTouchCancel={onLook}
          />
          <div
            className="pointer-events-auto absolute bottom-6 left-6 h-32 w-32 rounded-full border-2 border-white/60 bg-black/25"
            onTouchStart={onJoy} onTouchMove={onJoy} onTouchEnd={onJoy} onTouchCancel={onJoy}
          >
            <div
              className="absolute left-1/2 top-1/2 h-12 w-12 rounded-full bg-white/85 shadow"
              style={{ transform: `translate(calc(-50% + ${knob.x}px), calc(-50% + ${knob.y}px))` }}
            />
          </div>
        </>
      )}
    </div>
  )
}
