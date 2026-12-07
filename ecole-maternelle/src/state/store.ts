import { create } from 'zustand'

export type LevelFilter = 'all' | 'r1' | 'rdc'

interface State {
  level: LevelFilter
  camera: string
  cameraNonce: number
  showFuture: boolean
  walk: boolean
  setWalk: (w: boolean) => void
  pt: { active: boolean; samples: number; target: number; status: string }
  setLevel: (l: LevelFilter) => void
  goTo: (id: string) => void
  toggleFuture: () => void
  startPT: () => void
  stopPT: () => void
  setPT: (p: Partial<State['pt']>) => void
}

export const isMobile = typeof navigator !== 'undefined' && /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent)

export const useStore = create<State>((set) => ({
  level: 'all',
  camera: 'facade',
  cameraNonce: 0,
  showFuture: false,
  walk: false,
  setWalk: (walk) => set(walk ? { walk, level: 'all', showFuture: false } : { walk }),
  pt: { active: false, samples: 0, target: isMobile ? 96 : 384, status: '' },
  setLevel: (level) => set({ level }),
  goTo: (camera) => set((s) => ({ camera, cameraNonce: s.cameraNonce + 1 })),
  toggleFuture: () => set((s) => ({ showFuture: !s.showFuture })),
  startPT: () => set((s) => ({ pt: { ...s.pt, active: true, samples: 0, status: 'Préparation de la scène…' } })),
  stopPT: () => set((s) => ({ pt: { ...s.pt, active: false, status: '' } })),
  setPT: (p) => set((s) => ({ pt: { ...s.pt, ...p } })),
}))
