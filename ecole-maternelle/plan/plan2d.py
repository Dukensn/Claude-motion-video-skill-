"""Plan 2D coté (RDC + R+1) de l'école maternelle — terrain 22 m (rue) × 30 m (profondeur).
Coordonnées en mètres : x vers la droite (0 = limite gauche), y vers le fond (0 = rue).
Sortie : plan.svg (rendu en PNG par render.cjs)."""

S = 22          # px par mètre
M = 70          # marge px
LOT_W, LOT_D = 30.0, 22.0   # terrain : 30 m le long de la rue, 22 m de profondeur
GAP = 120       # espace entre les deux plans

# ---- pièces : (nom, x0, y0, x1, y1, couleur) ----
RDC = [
    ("Direction\n4,50 × 4,00", 0.25, 4.25, 4.75, 8.25, "#f6d58e"),
    ("Hall", 4.90, 4.25, 7.25, 8.25, "#e9e4da"),
    ("Infirmerie", 0.25, 8.40, 3.40, 12.70, "#f7dede"),
    ("Local\nentretien", 3.55, 8.40, 7.25, 12.70, "#dcdcdc"),
    ("Couloir", 0.25, 12.85, 7.25, 14.60, "#efeae0"),
    ("Cantine\n4,00 × 7,00", 0.25, 14.75, 4.25, 21.75, "#f3c6a5"),
    ("Sanit.\n4 mini-WC\n+ PMR", 4.40, 14.75, 7.25, 21.75, "#bfe0e6"),
    ("Classe 1\nPetite section\n7,50 × 7,00\n27 élèves", 7.40, 14.75, 14.90, 21.75, "#cfe3c4"),
    ("Salle de\nmotricité / sieste\n7,50 × 7,00", 15.05, 14.75, 22.55, 21.75, "#e3d7ef"),
]
R1 = [
    ("Bibliothèque\n7,00 × 4,00", 0.25, 4.25, 7.25, 8.25, "#e3d7ef"),
    ("Réserve matériel", 0.25, 8.40, 7.25, 12.70, "#dcdcdc"),
    ("Couloir", 0.25, 12.85, 7.25, 14.60, "#efeae0"),
    ("Salle des\nenseignants", 0.25, 14.75, 4.25, 21.75, "#f6d58e"),
    ("Sanit.\n4 mini-WC", 4.40, 14.75, 7.25, 21.75, "#bfe0e6"),
    ("Classe 3\nGrande section\n7,50 × 7,00\n27 élèves", 7.40, 14.75, 14.90, 21.75, "#cfe3c4"),
    ("Classe 2\nMoyenne section\n7,50 × 7,00\n27 élèves", 15.05, 14.75, 22.55, 21.75, "#cfe3c4"),
]
# enveloppe bâtie (murs ext. 0,25) et galeries/coursives de 2,00 m côté cour
SHELL = [(0, 4.0, 7.5, 22), (7.5, 14.5, 22.8, 22)]
GALLERY = [(7.5, 4.0, 9.5, 14.5), (9.5, 12.5, 22.8, 14.5)]
FUTURE = [("Préau couvert\n= réserve extension\n(1 classe / niveau)", 23.05, 12.5, 30, 22)]

def X(ox, x): return ox + M + x * S
def Y(y): return M + (LOT_D - y) * S          # rue en bas

def rect(ox, x0, y0, x1, y1, **a):
    attrs = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in a.items())
    return f'<rect x="{X(ox,x0):.1f}" y="{Y(y1):.1f}" width="{(x1-x0)*S:.1f}" height="{(y1-y0)*S:.1f}" {attrs}/>'

def label(ox, txt, x, y, size=11, weight="normal", color="#222"):
    lines = txt.split("\n"); h = size * 1.2
    out = []
    for i, l in enumerate(lines):
        yy = Y(y) + (i - (len(lines) - 1) / 2) * h + size * 0.35
        out.append(f'<text x="{X(ox,x):.1f}" y="{yy:.1f}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="middle" font-family="DejaVu Sans">{l}</text>')
    return "".join(out)

def dim_h(ox, x0, x1, y, txt, off=0):
    yy = Y(y) + off
    return (f'<line x1="{X(ox,x0)}" y1="{yy}" x2="{X(ox,x1)}" y2="{yy}" stroke="#c0392b" stroke-width="1" marker-start="url(#a)" marker-end="url(#a)"/>'
            f'<text x="{(X(ox,x0)+X(ox,x1))/2}" y="{yy-4}" font-size="11" fill="#c0392b" text-anchor="middle" font-family="DejaVu Sans">{txt}</text>')

def dim_v(ox, y0, y1, x, txt, off=0):
    xx = X(ox, x) + off
    return (f'<line x1="{xx}" y1="{Y(y0)}" x2="{xx}" y2="{Y(y1)}" stroke="#c0392b" stroke-width="1" marker-start="url(#a)" marker-end="url(#a)"/>'
            f'<text x="{xx-5}" y="{(Y(y0)+Y(y1))/2}" font-size="11" fill="#c0392b" text-anchor="middle" font-family="DejaVu Sans" transform="rotate(-90 {xx-5} {(Y(y0)+Y(y1))/2})">{txt}</text>')

def level(ox, rooms, title, rdc):
    o = [f'<text x="{X(ox, LOT_W/2)}" y="{M-38}" font-size="20" font-weight="bold" text-anchor="middle" font-family="DejaVu Sans">{title}</text>']
    o.append(rect(ox, 0, 0, LOT_W, LOT_D, fill="#eef5e6" if rdc else "#f4f4f4", stroke="#555", stroke_width=3 if rdc else 1, stroke_dasharray="0" if rdc else "6 4"))
    if rdc:
        o.append(rect(ox, 9.5, 0, 30, 12.5, fill="#d7ecc5"))
        o.append(label(ox, "COUR DE RÉCRÉATION\n(sol EPDM + jeux)", 19.5, 6.5, 14, "bold", "#3d6b2a"))
        o.append(rect(ox, 10.0, -0.15, 14.5, 0.15, fill="#222")); o.append(label(ox, "Portail 4,50 m", 12.25, -0.9, 11, "bold"))
        o.append(rect(ox, 5.5, -0.15, 6.7, 0.15, fill="#666")); o.append(label(ox, "piéton", 6.1, -0.9, 10))
        o.append(rect(ox, 5.2, 0.15, 7.0, 4.0, fill="#d9cbb3", stroke="#b49a6c", stroke_dasharray="3 3"))
        o.append(label(ox, "accès\ncouvert", 6.1, 2.0, 9))
    for (n, x0, y0, x1, y1) in FUTURE:
        if rdc:
            o.append(rect(ox, x0, y0, x1, y1, fill="none", stroke="#8e44ad", stroke_width=1.5, stroke_dasharray="7 5"))
            o.append(label(ox, n, (x0 + x1) / 2, (y0 + y1) / 2, 10, "normal", "#8e44ad"))
    for s in SHELL: o.append(rect(ox, *s, fill="#444"))
    for g in GALLERY: o.append(rect(ox, *g, fill="#f1ede4" if rdc else "#e6eef5", stroke="#999"))
    gx, gy = X(ox, 8.5), Y(8.5)
    o.append(f'<text x="{gx}" y="{gy}" font-size="10" fill="#333" text-anchor="middle" font-family="DejaVu Sans" transform="rotate(-90 {gx} {gy})">{"galerie / préau 2,00 m" if rdc else "coursive 2,00 m · garde-corps 1,20 m"}</text>')
    # escalier extérieur 1,50 m (2 volées de 11 + palier) dans la cour, arrivée au coin de la coursive
    o.append(rect(ox, 9.6, 5.1, 11.1, 12.4, fill="#cfd6de", stroke="#333"))
    for k in range(10):
        for y in (5.1 + k * 0.29, 9.5 + k * 0.29):
            o.append(f'<line x1="{X(ox,9.6)}" y1="{Y(y)}" x2="{X(ox,11.1)}" y2="{Y(y)}" stroke="#666" stroke-width="0.7"/>')
    sx, sy = X(ox, 10.35), Y(8.75)
    o.append(f'<text x="{sx}" y="{sy}" font-size="9" fill="#222" text-anchor="middle" font-family="DejaVu Sans" transform="rotate(-90 {sx} {sy})">escalier ext. 1,50 m ↑</text>')
    for (n, x0, y0, x1, y1, c) in rooms:
        o.append(rect(ox, x0, y0, x1, y1, fill=c))
        o.append(label(ox, n, (x0 + x1) / 2, (y0 + y1) / 2, 10 if (x1 - x0) > 3 else 9))
    # cotes
    o.append(dim_h(ox, 0, LOT_W, 0, "30,00 m (façade sur rue)", off=46))
    o.append(dim_v(ox, 0, LOT_D, LOT_W, "22,00 m", off=30))
    o.append(dim_h(ox, 0, 22.8, 22, "bâtiment 22,80 m", off=-14))
    o.append(dim_v(ox, 4.0, 22, 0, "bâtiment 18,00 m", off=-14))
    o.append(dim_v(ox, 0, 4.0, 0, "4,00", off=-14))
    o.append(dim_h(ox, 0, 9.5, 4.0, "9,50", off=14) if rdc else "")
    o.append(label(ox, "RUE", LOT_W / 2, -2.6, 14, "bold", "#555") if rdc else label(ox, "(vide sur cour)", 19.5, 6.5, 12, "normal", "#999"))
    return "".join(o)

W = 2 * (2 * M + LOT_W * S) + GAP
H = 2 * M + LOT_D * S + 80
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       '<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,5 L10,0 L10,10 z" fill="#c0392b"/></marker></defs>',
       f'<rect width="{W}" height="{H}" fill="white"/>',
       level(0, RDC, "REZ-DE-CHAUSSÉE (h.s.p. 3,20 m)", True),
       level(2 * M + LOT_W * S + GAP, R1, "ÉTAGE R+1 (h.s.p. 3,10 m)", False),
       f'<text x="{W/2}" y="{H-18}" font-size="12" fill="#555" text-anchor="middle" font-family="DejaVu Sans">Murs ext. 0,25 m · cloisons 0,15 m · violet pointillé = réserves pour la future école fondamentale (+ R+2 possible) · terrain 30 × 22 = 660 m² · emprise bâtie ≈ 300 m² · cour ≈ 325 m² (dont préau) + 45 m² de galeries</text>',
       '</svg>']
open(__file__.replace("plan2d.py", "plan.svg"), "w").write("".join(svg))
print("plan.svg ok", W, H)
