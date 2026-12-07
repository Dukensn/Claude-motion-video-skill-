/**
 * PLAN DE L'ÉCOLE MATERNELLE — toutes les cotes sont en mètres.
 *
 * Repère du plan (comme sur le plan 2D) :
 *   x = distance depuis la limite GAUCHE du terrain (0 → 30, le long de la rue)
 *   y = distance depuis la RUE vers le fond        (0 → 22)
 * Un rectangle s'écrit [x0, y0, x1, y1].
 *
 * Pour modifier le projet, changez les nombres ci-dessous : la 3D se reconstruit seule.
 */

export type Rect = [number, number, number, number]

/** Ouverture dans un mur. `at` = position du CENTRE le long du mur (coordonnée x ou y du plan). */
export interface Opening {
  at: number
  width: number
  /** hauteur d'allège au-dessus du sol fini du niveau */
  sill: number
  height: number
  kind: 'window' | 'door' | 'glassdoor' | 'high'
}

export interface WallDef {
  rect: Rect
  /** ext = mur extérieur 0,25 m (traverse la dalle) ; part = cloison 0,15 m (sol → plafond) */
  kind: 'ext' | 'part'
  openings?: Opening[]
  /** finition côté extérieur (couleur d'accent de la façade) */
  finish?: 'white' | 'wood' | 'black' | 'sand'
}

export type FloorFinish = 'tile' | 'tileWet' | 'vinyl' | 'wood'

export interface RoomDef {
  id: string
  name: string
  rect: Rect
  floor: FloorFinish
}

export interface LevelDef {
  id: 'rdc' | 'r1'
  /** emprise bâtie de ce niveau (sert à savoir quel côté d'un mur est dehors) */
  wings: Rect[]
  name: string
  /** cote du sol fini */
  floorTop: number
  /** cote du plafond (sous-face de la dalle au-dessus) */
  ceiling: number
  walls: WallDef[]
  rooms: RoomDef[]
}

// ---------------------------------------------------------------- terrain
export const LOT = {
  width: 30, // le long de la rue (façade)
  depth: 22,
  fenceHeight: 2.0,
  /** portail principal (coulissant) et portillon piéton, sur la rue */
  gate: { x0: 10.0, x1: 14.5 },
  pedestrianGate: { x0: 5.5, x1: 6.7 },
}

// ---------------------------------------------------------------- épaisseurs & hauteurs
export const WALL_EXT = 0.25
export const WALL_PART = 0.15
export const SLAB = 0.3
export const PLINTH = 0.15 // le RDC est surélevé de 0,15 m (une marche)
export const RDC_HSP = 3.2 // hauteur sous plafond RDC
export const R1_HSP = 3.1 // hauteur sous plafond R+1
export const R1_FLOOR = PLINTH + RDC_HSP + SLAB // 3,65
export const ROOF_TOP = R1_FLOOR + R1_HSP + SLAB // 7,05
export const PARAPET = 0.6 // acrotère du toit technique (bandeau noir)

// ---------------------------------------------------------------- volumes bâtis (en L)
/** aile gauche (le long de la limite gauche) et aile du fond (le long du fond) */
export const WINGS: Rect[] = [
  [0, 4.0, 7.5, 14.5],
  [0, 14.5, 22.8, 22],
]
/** galerie (RDC) / coursive (R+1) de 2,00 m côté cour */
export const GALLERIES: Rect[] = [
  [7.5, 4.0, 9.5, 14.5],
  [9.5, 12.5, 22.8, 14.5],
]
export const GUARDRAIL_HEIGHT = 1.2

/**
 * ÉTAGE RÉDUIT (version économique) : pas de bibliothèque au-dessus de la direction et du hall,
 * pas d'étage au-dessus de la classe 2. L'étage ne porte que la grande section, la salle des
 * enseignants, les sanitaires et la réserve. Les parties sans étage reçoivent un toit plat.
 */
export const WINGS_R1: Rect[] = [
  [0, 8.15, 7.5, 14.5],
  [0, 14.5, 15.15, 22],
]
export const GALLERIES_R1: Rect[] = [
  [7.5, 8.15, 9.5, 14.5],
  [9.5, 12.5, 15.15, 14.5],
]
/** toits plats au niveau de l'étage, là où il n'y a pas d'étage */
export const LOW_ROOFS: Rect[] = [
  [0, 4.0, 9.5, 8.15],
  [15.15, 12.5, 22.8, 22],
]

/** escalier extérieur : 1,50 m de large, 2 volées de 11 marches + palier, arrive au coin de la coursive */
export const STAIR = {
  x0: 9.6,
  x1: 11.1,
  yStart: 5.1, // première marche (côté rue)
  tread: 0.29,
  risersPerFlight: 11,
  landing: 1.5,
}

/** préau couvert au fond à droite = réserve d'extension pour la future école fondamentale */
export const PREAU: Rect = [23.05, 12.5, 30, 22]
export const PREAU_HEIGHT = 3.2

/** réserves pour l'école fondamentale (affichées en transparence) */
export const FUTURE = {
  extension: [23.05, 14.5, 30, 22] as Rect, // prolongement de l'aile du fond (1 classe / niveau)
  r2: true, // un étage R+2 sur toute l'emprise
  /** étage au-dessus de la classe 2, construit plus tard si besoin */
  r1East: [15.15, 14.5, 22.8, 22] as Rect,
}

// ---------------------------------------------------------------- outils
const win = (at: number, width = 2.2, sill = 0.9, height = 1.6): Opening => ({ at, width, sill, height, kind: 'window' })
const low = (at: number, width = 2.2): Opening => ({ at, width, sill: 0.6, height: 1.9, kind: 'window' })
const door = (at: number, width = 0.93): Opening => ({ at, width, sill: 0, height: 2.2, kind: 'door' })
const glass = (at: number, width = 1.8): Opening => ({ at, width, sill: 0, height: 2.5, kind: 'glassdoor' })
const high = (at: number, width = 2.4, sill = 2.2, height = 0.6): Opening => ({ at, width, sill, height, kind: 'high' })

// murs extérieurs du rez-de-chaussée
const rdcWalls: WallDef[] = [
  // façade de l'aile gauche, côté rue (direction + hall)
  { rect: [0, 4.0, 7.5, 4.25], kind: 'ext', finish: 'white', openings: [win(2.5, 2.6, 0.9, 1.7), glass(6.1, 1.8)] },
  // côté gauche : fenêtres pour chaque pièce (aucun voisin bâti)
  { rect: [0, 4.0, 0.25, 22], kind: 'ext',
    openings: [win(6.25, 1.8), win(10.55, 1.6), win(13.7, 1.0), win(16.5, 2.2), win(20.0, 2.2)] },
  // façade arrière (fond) : peu d'ouvertures — une fenêtre par classe + imposte haute des sanitaires
  { rect: [0, 21.75, 22.8, 22], kind: 'ext',
    openings: [high(5.8, 2.4, 2.1, 0.9), win(13.9, 1.5), win(21.55, 1.5)] },
  // pignon droit de l'aile du fond (côté préau)
  { rect: [22.55, 14.5, 22.8, 21.75], kind: 'ext', openings: [win(16.6, 2.2), win(19.9, 2.2)] },
  // façade de l'aile du fond côté cour : porte vitrée + 3 baies basses sécurisées par classe
  { rect: [7.25, 14.5, 22.8, 14.75], kind: 'ext',
    openings: [glass(8.05, 1.0), low(9.75), low(12.15), low(14.2, 1.0), glass(15.6, 1.0), low(17.3), low(19.7), low(21.85, 1.0)] },
  // façade de l'aile gauche côté cour
  { rect: [7.25, 4.25, 7.5, 14.5], kind: 'ext', openings: [glass(6.25, 1.8), door(10.6, 1.0), win(11.9, 1.0, 1.2, 1.0), door(13.7, 1.2)] },
]

// murs extérieurs de l'étage (emprise réduite)
const r1Walls: WallDef[] = [
  // façade rue de l'étage : enduit blanc, brise-soleil noir devant la fenêtre de gauche
  { rect: [0, 8.15, 7.5, 8.4], kind: 'ext', finish: 'white', openings: [win(1.6, 2.2), win(5.2, 2.0)] },
  { rect: [0, 8.15, 0.25, 22], kind: 'ext', openings: [win(10.55, 1.6), win(13.7, 1.0), win(16.5, 2.2), win(20.0, 2.2)] },
  { rect: [0, 21.75, 15.15, 22], kind: 'ext', openings: [high(5.8, 2.4, 2.1, 0.9), win(11.1, 1.5)] },
  // pignon est de la grande section : fenêtres pour la ventilation traversante
  { rect: [14.9, 14.5, 15.15, 21.75], kind: 'ext', openings: [win(16.6, 2.2), win(19.9, 2.2)] },
  { rect: [7.25, 14.5, 15.15, 14.75], kind: 'ext', openings: [glass(8.05, 1.0), low(9.75), low(12.15), low(14.2, 1.0)] },
  { rect: [7.25, 8.4, 7.5, 14.5], kind: 'ext', openings: [door(10.6, 1.0), win(11.9, 1.2), door(13.7, 1.2)] },
]

// ---------------------------------------------------------------- niveaux
export const LEVELS: LevelDef[] = [
  {
    id: 'rdc',
    name: 'Rez-de-chaussée',
    floorTop: PLINTH,
    ceiling: PLINTH + RDC_HSP,
    wings: WINGS,
    rooms: [
      { id: 'direction', name: 'Direction & secrétariat', rect: [0.25, 4.25, 4.75, 8.25], floor: 'vinyl' },
      { id: 'hall', name: "Hall d'accueil", rect: [4.9, 4.25, 7.25, 8.25], floor: 'tile' },
      { id: 'infirmerie', name: 'Infirmerie', rect: [0.25, 8.4, 3.4, 12.7], floor: 'tileWet' },
      { id: 'entretien', name: 'Local entretien', rect: [3.55, 8.4, 7.25, 12.7], floor: 'tileWet' },
      { id: 'couloir0', name: 'Couloir', rect: [0.25, 12.85, 7.25, 14.6], floor: 'tile' },
      { id: 'cantine', name: 'Cantine / goûter', rect: [0.25, 14.75, 4.25, 21.75], floor: 'tileWet' },
      { id: 'sanit0', name: 'Sanitaires enfants', rect: [4.4, 14.75, 7.25, 21.75], floor: 'tileWet' },
      { id: 'classe1', name: 'Classe 1 — Petite section', rect: [7.4, 14.75, 14.9, 21.75], floor: 'tile' },
      { id: 'classe2', name: 'Classe 2 — Moyenne section', rect: [15.05, 14.75, 22.55, 21.75], floor: 'tile' },
    ],
    walls: [
      ...rdcWalls,
      { rect: [4.75, 4.25, 4.9, 8.25], kind: 'part', openings: [door(7.3, 0.9)] }, // direction | hall
      { rect: [0.25, 8.25, 7.25, 8.4], kind: 'part' },
      { rect: [3.4, 8.4, 3.55, 12.7], kind: 'part' }, // infirmerie | entretien
      { rect: [0.25, 12.7, 7.25, 12.85], kind: 'part', openings: [door(1.8, 0.9)] }, // → couloir
      { rect: [0.25, 14.6, 7.25, 14.75], kind: 'part', openings: [door(2.25, 1.0), door(5.8, 1.0)] }, // couloir → cantine, sanitaires
      { rect: [4.25, 14.75, 4.4, 21.75], kind: 'part' }, // cantine | sanitaires
      { rect: [7.25, 14.75, 7.4, 21.75], kind: 'part' }, // sanitaires | classe 1
      { rect: [14.9, 14.75, 15.05, 21.75], kind: 'part' }, // classe 1 | classe 2
    ],
  },
  {
    id: 'r1',
    name: 'Étage R+1',
    floorTop: R1_FLOOR,
    ceiling: R1_FLOOR + R1_HSP,
    wings: WINGS_R1,
    rooms: [
      { id: 'reserve', name: 'Réserve matériel', rect: [0.25, 8.4, 7.25, 12.7], floor: 'tile' },
      { id: 'couloir1', name: 'Couloir', rect: [0.25, 12.85, 7.25, 14.6], floor: 'tile' },
      { id: 'profs', name: 'Salle des enseignants', rect: [0.25, 14.75, 4.25, 21.75], floor: 'vinyl' },
      { id: 'sanit1', name: 'Sanitaires enfants', rect: [4.4, 14.75, 7.25, 21.75], floor: 'tileWet' },
      { id: 'classe3', name: 'Classe 3 — Grande section', rect: [7.4, 14.75, 14.9, 21.75], floor: 'tile' },
    ],
    walls: [
      ...r1Walls,
      { rect: [0.25, 12.7, 7.25, 12.85], kind: 'part', openings: [door(3.5, 1.0)] },
      { rect: [0.25, 14.6, 7.25, 14.75], kind: 'part', openings: [door(2.25, 1.0), door(5.8, 1.0)] },
      { rect: [4.25, 14.75, 4.4, 21.75], kind: 'part' },
      { rect: [7.25, 14.75, 7.4, 21.75], kind: 'part' },
    ],
  },
]

/** caméras prédéfinies : position et cible en coordonnées du PLAN (x, y) + hauteur z */
export interface CameraPreset { id: string; label: string; pos: [number, number, number]; target: [number, number, number]; level?: 'all' | 'r1' | 'rdc' }
export const CAMERAS: CameraPreset[] = [
  { id: 'facade', label: 'Façade 30 m (rue)', pos: [1.0, -12.0, 4.2], target: [7.5, 7.5, 3.6], level: 'all' },
  { id: 'cour', label: 'Cour de récréation', pos: [25.8, 1.7, 2.1], target: [10, 14, 3.0], level: 'all' },
  { id: 'arriere', label: 'Façade arrière', pos: [21.5, 40.0, 5.0], target: [10.5, 21.0, 3.6], level: 'all' },
  { id: 'hall', label: "Hall d'accueil", pos: [6.95, 8.0, 1.75], target: [5.2, 4.5, 1.3], level: 'all' },
  { id: 'cantine', label: 'Cantine', pos: [3.95, 15.05, 1.8], target: [1.0, 21.0, 0.6], level: 'all' },
  { id: 'entree', label: 'Entrée (auvent)', pos: [9.6, -7.0, 1.7], target: [5.6, 4.0, 3.0], level: 'all' },
  { id: 'classe2', label: 'Classe 2 (moyenne section)', pos: [22.25, 15.05, 2.2], target: [16.5, 20.5, 0.4], level: 'all' },
  { id: 'direction', label: 'Direction', pos: [4.5, 8.1, 2.4], target: [1.6, 4.7, 0.7], level: 'all' },
  { id: 'classe1', label: 'Classe RDC (27 élèves)', pos: [14.3, 15.3, 2.4], target: [9.0, 20.5, 0.4], level: 'all' },
  { id: 'classe3', label: 'Classe étage', pos: [14.3, 15.3, R1_FLOOR + 2.4], target: [9.0, 20.5, R1_FLOOR + 0.4], level: 'all' },
  { id: 'sanit', label: 'Sanitaires enfants', pos: [6.95, 15.0, 1.55], target: [4.9, 19.3, 0.5], level: 'all' },
  { id: 'ciel', label: 'Vue du ciel', pos: [15, 10.6, 46], target: [15, 11, 0], level: 'all' },
  { id: 'plan', label: 'Vue en plan 3D', pos: [15, -4, 34], target: [12, 12, 0], level: 'all' },
]
