import { useState } from 'react'
import { CAMERAS } from '../../data/cameras'
import { useStore, type LevelFilter } from '../../state/store'
import { VERSION, VERSIONS, switchVersion } from '../../version'

const LEVELS: { id: LevelFilter; label: string; hint: string }[] = [
  { id: 'all', label: 'Complet', hint: 'Bâtiment entier' },
  { id: 'r1', label: 'Coupe R+1', hint: 'Toit masqué' },
  { id: 'rdc', label: 'Coupe RDC', hint: 'Étage + toit masqués' },
]

function Btn({ active, onClick, children, title }: { active?: boolean; onClick: () => void; children: React.ReactNode; title?: string }) {
  return (
    <button
      title={title}
      onClick={onClick}
      className={`rounded-lg px-3 py-2 text-left text-[13px] leading-tight transition active:scale-[0.98] ${
        active ? 'bg-neutral-900 text-white shadow' : 'bg-white/70 text-neutral-800 hover:bg-white'
      }`}
    >
      {children}
    </button>
  )
}

export function Toolbar() {
  const [open, setOpen] = useState(false)
  const { level, setLevel, camera, goTo, showFuture, toggleFuture, pt, startPT, stopPT, setWalk } = useStore()
  const pct = Math.min(100, Math.round((pt.samples / pt.target) * 100))

  return (
    <div className="pointer-events-none fixed right-0 top-0 z-10 flex justify-end p-3 sm:inset-x-auto sm:bottom-auto sm:left-0 sm:top-0 sm:block sm:p-4">
      <div className={`pointer-events-auto ${open ? "w-full max-w-md sm:w-72" : "w-auto"} rounded-2xl border border-white/60 bg-white/75 shadow-xl backdrop-blur-md`}>
        <button onClick={() => setOpen(!open)} className="flex w-full items-center justify-between gap-2 px-4 py-3 text-left">
          <div>
            <div className="text-[14px] font-semibold text-neutral-900">{open ? "École maternelle · R+1" : `☰ Menu · ${VERSION === 'eco' ? 'Éco' : 'Complète'}`}</div>
            {open && <div className="text-[11px] text-neutral-500">Terrain 30 × 22 m · 3 classes de 27 élèves</div>}
          </div>
          <span className="text-lg text-neutral-500">{open ? '▾' : '▸'}</span>
        </button>

        {open && (
          <div className="max-h-[45vh] space-y-4 overflow-y-auto px-4 pb-4 sm:max-h-[calc(100vh-7rem)]">
            <section>
              <h3 className="mb-1.5 text-[11px] font-semibold uppercase tracking-wide text-neutral-500">Version du projet</h3>
              <div className="grid grid-cols-2 gap-1.5">
                {VERSIONS.map((v) => (
                  <Btn key={v.id} active={VERSION === v.id} onClick={() => VERSION !== v.id && switchVersion(v.id)} title={v.hint}>
                    {v.label}
                    <span className="block text-[11px] opacity-70">{v.hint}</span>
                  </Btn>
                ))}
              </div>
            </section>

            <section>
              <h3 className="mb-1.5 text-[11px] font-semibold uppercase tracking-wide text-neutral-500">Niveaux</h3>
              <div className="grid grid-cols-3 gap-1.5">
                {LEVELS.map((l) => (
                  <Btn key={l.id} active={level === l.id} onClick={() => setLevel(l.id)} title={l.hint}>
                    <span className="block text-center">{l.label}</span>
                  </Btn>
                ))}
              </div>
            </section>

            <section>
              <h3 className="mb-1.5 text-[11px] font-semibold uppercase tracking-wide text-neutral-500">Caméras</h3>
              <div className="grid grid-cols-2 gap-1.5">
                {CAMERAS.map((c) => (
                  <Btn key={c.id} active={camera === c.id} onClick={() => { goTo(c.id); setOpen(false) }}>
                    {c.label}
                  </Btn>
                ))}
              </div>
            </section>

            <section>
              <label className="flex cursor-pointer items-center justify-between gap-3 rounded-lg bg-white/70 px-3 py-2 text-[13px]">
                <span>
                  Afficher l'extension future
                  <span className="block text-[11px] text-neutral-500">R+2 + aile sur le préau (école fondamentale)</span>
                </span>
                <input type="checkbox" checked={showFuture} onChange={toggleFuture} className="h-4 w-4 accent-violet-600" />
              </label>
            </section>

            <section>
              {!pt.active ? (
                <button
                  onClick={startPT}
                  className="w-full rounded-xl bg-gradient-to-r from-amber-500 to-orange-600 px-4 py-3 text-[14px] font-semibold text-white shadow-lg active:scale-[0.98]"
                >
                  📷 Rendu Photo HD (Path Tracing)
                </button>
              ) : (
                <div className="space-y-2 rounded-xl bg-neutral-900 p-3 text-white">
                  <div className="flex items-center justify-between text-[12px]">
                    <span>{pt.status}</span>
                    <span className="tabular-nums">{pt.samples}/{pt.target}</span>
                  </div>
                  <div className="h-2 overflow-hidden rounded-full bg-white/20">
                    <div className="h-full rounded-full bg-amber-400 transition-all" style={{ width: `${pct}%` }} />
                  </div>
                  <button onClick={stopPT} className="w-full rounded-lg bg-white/15 py-2 text-[13px] hover:bg-white/25">
                    Revenir au temps réel
                  </button>
                </div>
              )}
              <p className="mt-1.5 text-[11px] leading-snug text-neutral-500">
                Le calcul affine l'image pas à pas ; le PNG se télécharge à la fin. Ne bougez pas la vue pendant le rendu.
              </p>
            </section>
            <a href="/models/CREDITS.md" target="_blank" rel="noreferrer" className="block text-center text-[11px] text-neutral-500 underline">
              Crédits des modèles 3D (Poly Haven CC0, Objaverse CC-BY)
            </a>
          </div>
        )}
      </div>
      {!open && !pt.active && (
        <button
          onClick={() => setWalk(true)}
          className="pointer-events-auto fixed bottom-5 left-1/2 z-10 -translate-x-1/2 rounded-full bg-neutral-900/85 px-5 py-3 text-[14px] font-semibold text-white shadow-xl backdrop-blur"
        >
          🚶 Visiter à pied
        </button>
      )}
    </div>
  )
}
