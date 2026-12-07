/**
 * Deux versions du projet, choisies par l'adresse :
 *   ?v=eco      → version économique (par défaut) : étage réduit, sans bibliothèque ni motricité
 *   ?v=complete → première version : étage complet, bibliothèque, salle de motricité
 */
export type Version = 'eco' | 'complete'
const fromUrl = typeof location !== 'undefined' ? new URLSearchParams(location.search).get('v') : null
export const VERSION: Version = fromUrl === 'complete' ? 'complete' : 'eco'
export const VERSIONS: { id: Version; label: string; hint: string }[] = [
  { id: 'eco', label: 'Économique', hint: '3 classes · étage réduit' },
  { id: 'complete', label: 'Complète', hint: '3 classes + motricité + bibliothèque' },
]
export function switchVersion(v: Version) {
  const u = new URL(location.href)
  u.searchParams.set('v', v)
  location.href = u.toString()
}
