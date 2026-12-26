import * as THREE from 'three'

/**
 * Textures procédurales (aucune image à télécharger) : chaque générateur dessine
 * une carte de couleur + une carte de hauteur, convertie ensuite en normal map.
 * Une texture représente `meters` mètres de surface (les UV du projet sont en mètres).
 */

export interface TexSet {
  map: THREE.Texture
  normalMap: THREE.Texture
  roughnessMap?: THREE.Texture
}

type Ctx = CanvasRenderingContext2D

function canvas(size: number): [HTMLCanvasElement, Ctx] {
  const c = document.createElement('canvas')
  c.width = c.height = size
  return [c, c.getContext('2d', { willReadFrequently: true })!]
}

// petit bruit de valeur pseudo-aléatoire, répétable et raccordable (tileable)
function rng(seed: number) {
  let s = seed >>> 0
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0
    return s / 4294967296
  }
}

function noiseField(size: number, cells: number, seed: number): Float32Array {
  const r = rng(seed)
  const grid = new Float32Array(cells * cells).map(() => r())
  const out = new Float32Array(size * size)
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      const gx = (x / size) * cells
      const gy = (y / size) * cells
      const x0 = Math.floor(gx), y0 = Math.floor(gy)
      const fx = gx - x0, fy = gy - y0
      const sx = fx * fx * (3 - 2 * fx), sy = fy * fy * (3 - 2 * fy)
      const g = (i: number, j: number) => grid[((j % cells) * cells + (i % cells))]
      const a = g(x0, y0), b = g(x0 + 1, y0), c = g(x0, y0 + 1), d = g(x0 + 1, y0 + 1)
      out[y * size + x] = a + (b - a) * sx + (c - a) * sy + (a - b - c + d) * sx * sy
    }
  }
  return out
}

/** bruit fractal 0..1 */
function fbm(size: number, seed: number, base = 4, octaves = 5): Float32Array {
  const out = new Float32Array(size * size)
  let amp = 0.5, total = 0
  for (let o = 0; o < octaves; o++) {
    const n = noiseField(size, base << o, seed + o * 101)
    for (let i = 0; i < out.length; i++) out[i] += n[i] * amp
    total += amp
    amp *= 0.5
  }
  for (let i = 0; i < out.length; i++) out[i] /= total
  return out
}

function heightToNormal(h: Float32Array, size: number, strength: number): HTMLCanvasElement {
  const [c, ctx] = canvas(size)
  const img = ctx.createImageData(size, size)
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      const l = h[y * size + ((x - 1 + size) % size)], r = h[y * size + ((x + 1) % size)]
      const u = h[((y - 1 + size) % size) * size + x], d = h[((y + 1) % size) * size + x]
      let nx = (l - r) * strength, ny = (u - d) * strength
      const nz = 1
      const len = Math.hypot(nx, ny, nz)
      nx /= len; ny /= len
      const i = (y * size + x) * 4
      img.data[i] = (nx * 0.5 + 0.5) * 255
      img.data[i + 1] = (ny * 0.5 + 0.5) * 255
      img.data[i + 2] = (nz / len * 0.5 + 0.5) * 255
      img.data[i + 3] = 255
    }
  }
  ctx.putImageData(img, 0, 0)
  return c
}

function grayCanvas(h: Float32Array, size: number, lo: number, hi: number): HTMLCanvasElement {
  const [c, ctx] = canvas(size)
  const img = ctx.createImageData(size, size)
  for (let i = 0; i < h.length; i++) {
    const v = (lo + (hi - lo) * h[i]) * 255
    img.data[i * 4] = img.data[i * 4 + 1] = img.data[i * 4 + 2] = v
    img.data[i * 4 + 3] = 255
  }
  ctx.putImageData(img, 0, 0)
  return c
}

function tex(c: HTMLCanvasElement, meters: number, srgb: boolean): THREE.Texture {
  const t = new THREE.CanvasTexture(c)
  t.wrapS = t.wrapT = THREE.RepeatWrapping
  t.repeat.set(1 / meters, 1 / meters)
  t.anisotropy = 8
  if (srgb) t.colorSpace = THREE.SRGBColorSpace
  t.needsUpdate = true
  return t
}

/** colorise un champ de hauteur : couleur de base ± variation */
function colorize(ctx: Ctx, size: number, h: Float32Array, base: [number, number, number], vary: number) {
  const img = ctx.getImageData(0, 0, size, size)
  for (let i = 0; i < h.length; i++) {
    const k = 1 + (h[i] - 0.5) * vary
    img.data[i * 4] = Math.min(255, img.data[i * 4] * k * base[0])
    img.data[i * 4 + 1] = Math.min(255, img.data[i * 4 + 1] * k * base[1])
    img.data[i * 4 + 2] = Math.min(255, img.data[i * 4 + 2] * k * base[2])
  }
  ctx.putImageData(img, 0, 0)
}

function finish(color: HTMLCanvasElement, height: Float32Array, size: number, meters: number, strength: number, rough?: [number, number]): TexSet {
  return {
    map: tex(color, meters, true),
    normalMap: tex(heightToNormal(height, size, strength), meters, false),
    roughnessMap: rough ? tex(grayCanvas(height, size, rough[0], rough[1]), meters, false) : undefined,
  }
}

// --------------------------------------------------------------------------- générateurs

/** enduit / crépi fin */
export function plaster(seed = 1, meters = 2): TexSet {
  const S = 512
  const h = fbm(S, seed, 8, 6)
  const [c, ctx] = canvas(S)
  ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, S, S)
  colorize(ctx, S, h, [1, 1, 1], 0.06)
  return finish(c, h, S, meters, 3, [0.82, 0.95])
}

/** carrelage en grille (taille du carreau en m), joints + légère irrégularité */
export function tiles(cell: number, meters: number, joint: string, seed = 3, antiSlip = 0.0): TexSet {
  const S = 512
  const n = Math.round(meters / cell)
  const px = S / n
  const fine = fbm(S, seed, 16, 4)
  const h = new Float32Array(S * S)
  const [c, ctx] = canvas(S)
  const r = rng(seed)
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    const v = 236 + r() * 14
    ctx.fillStyle = `rgb(${v},${v},${v})`
    ctx.fillRect(i * px, j * px, px, px)
  }
  const jw = Math.max(1.5, px * 0.03)
  ctx.fillStyle = joint
  for (let k = 0; k <= n; k++) {
    ctx.fillRect(k * px - jw / 2, 0, jw, S)
    ctx.fillRect(0, k * px - jw / 2, S, jw)
  }
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const gx = x % px, gy = y % px
    const inJoint = gx < jw / 2 || gx > px - jw / 2 || gy < jw / 2 || gy > px - jw / 2
    h[y * S + x] = (inJoint ? 0 : 1) * 0.8 + fine[y * S + x] * (0.05 + antiSlip)
  }
  colorize(ctx, S, fine, [1, 1, 1], 0.05 + antiSlip * 0.4)
  return finish(c, h, S, meters, 2.5, [0.35 + antiSlip, 0.6 + antiSlip])
}

/** sol souple coloré moucheté (vinyle / EPDM) – blanc moucheté, teinté par la couleur du matériau */
export function speckled(meters: number, seed: number, grain: number, contrast: number): TexSet {
  const S = 512
  const h = fbm(S, seed, grain, 3)
  const r = rng(seed + 9)
  const [c, ctx] = canvas(S)
  ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, S, S)
  colorize(ctx, S, h, [1, 1, 1], contrast)
  for (let k = 0; k < S * S * 0.02; k++) {
    const v = r() > 0.5 ? 255 : 190 + r() * 30
    ctx.fillStyle = `rgba(${v},${v},${v},0.55)`
    ctx.fillRect(r() * S, r() * S, 1.6, 1.6)
  }
  return finish(c, h, S, meters, 4, [0.8, 0.98])
}

/** lames de bois (parquet ou bardage). vertical = lames verticales (bardage) */
export function planks(meters: number, count: number, base: string, seed: number, vertical: boolean, groove = 0.06): TexSet {
  const S = 512
  const [c, ctx] = canvas(S)
  const r = rng(seed)
  const w = S / count
  const grain = fbm(S, seed, 4, 5)
  const h = new Float32Array(S * S)
  ctx.fillStyle = base; ctx.fillRect(0, 0, S, S)
  for (let i = 0; i < count; i++) {
    ctx.fillStyle = `rgba(${r() > 0.5 ? '255,235,210' : '70,40,20'},${0.04 + r() * 0.12})`
    if (vertical) ctx.fillRect(i * w, 0, w, S); else ctx.fillRect(0, i * w, S, w)
  }
  const img = ctx.getImageData(0, 0, S, S)
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const a = vertical ? x : y, b = vertical ? y : x
    const inPlank = a % w
    const isGroove = inPlank < w * groove
    // veinage : bruit étiré dans le sens des lames
    const gi = vertical ? (Math.floor(b / 6) % S) * S + x : y * S + (Math.floor(b / 6) % S)
    const g = grain[gi]
    const k = isGroove ? 0.45 : 0.9 + (g - 0.5) * 0.35 + Math.sin(g * 40) * 0.03
    const i = (y * S + x) * 4
    img.data[i] *= k; img.data[i + 1] *= k; img.data[i + 2] *= k
    h[y * S + x] = isGroove ? 0 : 0.7 + g * 0.1
  }
  ctx.putImageData(img, 0, 0)
  return finish(c, h, S, meters, 3, [0.55, 0.8])
}

/** pavés autobloquants (rectangles 20×10 en chevrons simples / quinconce) */
export function pavers(meters: number, seed: number): TexSet {
  const S = 512
  const [c, ctx] = canvas(S)
  const r = rng(seed)
  const n = Math.round(meters / 0.2) // pavés de 20 cm de long
  const pw = S / n, ph = pw / 2
  const h = new Float32Array(S * S).fill(0)
  ctx.fillStyle = '#5f5a52'; ctx.fillRect(0, 0, S, S)
  const gap = 1.5
  const fine = fbm(S, seed, 32, 3)
  for (let row = 0; row < S / ph; row++) {
    const off = (row % 2) * pw / 2
    for (let col = -1; col <= n; col++) {
      const x = col * pw + off, y = row * ph
      const t = r()
      const base = t < 0.33 ? [178, 170, 158] : t < 0.66 ? [160, 152, 142] : [192, 183, 168]
      ctx.fillStyle = `rgb(${base[0]},${base[1]},${base[2]})`
      ctx.fillRect(x + gap, y + gap, pw - 2 * gap, ph - 2 * gap)
      for (let yy = Math.max(0, Math.floor(y + gap)); yy < Math.min(S, y + ph - gap); yy++)
        for (let xx = Math.max(0, Math.floor(x + gap)); xx < Math.min(S, x + pw - gap); xx++)
          h[yy * S + xx] = 0.8 + fine[yy * S + xx] * 0.1
    }
  }
  colorize(ctx, S, fine, [1, 1, 1], 0.18)
  return finish(c, h, S, meters, 3, [0.75, 0.95])
}

/** surface granuleuse générique (asphalte, béton, gravier, herbe, terre) */
export function grainy(meters: number, seed: number, base: string, vary: number, grain = 32, strength = 3, joints = 0): TexSet {
  const S = 512
  const h = fbm(S, seed, grain, 5)
  const [c, ctx] = canvas(S)
  ctx.fillStyle = base; ctx.fillRect(0, 0, S, S)
  colorize(ctx, S, h, [1, 1, 1], vary)
  if (joints) {
    const step = S / joints
    ctx.fillStyle = 'rgba(40,40,40,0.35)'
    for (let k = 0; k < joints; k++) { ctx.fillRect(k * step, 0, 2, S); ctx.fillRect(0, k * step, S, 2) }
    for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) if (x % step < 2 || y % step < 2) h[y * S + x] = 0
  }
  return finish(c, h, S, meters, strength, [0.75, 1])
}

/** herbe : brins */
export function grass(meters: number, seed: number): TexSet {
  const S = 512
  const h = fbm(S, seed, 24, 5)
  const [c, ctx] = canvas(S)
  ctx.fillStyle = '#5d8a3a'; ctx.fillRect(0, 0, S, S)
  const r = rng(seed)
  for (let k = 0; k < 9000; k++) {
    const x = r() * S, y = r() * S
    const g = 90 + r() * 90
    ctx.strokeStyle = `rgba(${40 + r() * 50},${g},${20 + r() * 30},0.7)`
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + (r() - 0.5) * 3, y - 2 - r() * 5); ctx.stroke()
  }
  return finish(c, h, S, meters, 4, [0.85, 1])
}
