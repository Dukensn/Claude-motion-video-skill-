"""Formulaire très simple — 6 premiers axes, questions courtes, grands espaces."""
import html, os
HERE = os.environ.get('SORTIE', os.path.dirname(os.path.abspath(__file__)))
e = html.escape

def q(text, n): return f'<div class="q{" gap" if n == 0 else ""}"><div class="t">{e(text)}</div>' + '<div class="ln"></div>' * n + '</div>'
def ax(num, title, qs): return f'<div class="ax"><div class="h"><span>{num}</span>{e(title)}</div>{"".join(q(t, n) for t, n in qs)}</div>'

def money(rows):
    r = ''.join(f'<tr><td>{e(x)}</td><td></td></tr>' for x in rows)
    return f'<table class="m"><tr><th>Quoi</th><th style="width:38%">Combien ? (HTG / USD)</th></tr>{r}</table>'
def axm(num, title, qs, rows=None, after=None):
    t = money(rows) if rows else ''
    return f'<div class="ax"><div class="h"><span>{num}</span>{e(title)}</div>{"".join(q(x, n) for x, n in qs)}<div class="q">{t}</div>{"".join(q(x, n) for x, n in (after or []))}</div>'
AX = [
 axm(1, 'Combien coûte le projet ?', [('Monnaie utilisée :    ☐ Gourdes (HTG)    ☐ Dollars (USD)', 0)],
     ['Construction du bâtiment', 'Mobilier et matériel', 'Papiers et autorisations', 'Premiers salaires (avant l\'ouverture)', 'Réserve pour les imprévus', 'TOTAL']),
 axm(2, 'Combien coûte l\'école chaque mois ?', [], ['Salaires', 'Électricité et eau', 'Fournitures et entretien', 'Autres', 'TOTAL par mois']),
 axm(3, 'Combien l\'école va-t-elle gagner ?', [('Frais de scolarité par enfant :  ________ par mois   ou   ________ par an', 0), ('Frais d\'inscription par enfant :  ________', 0)], None,
     [('Combien d\'enfants faut-il pour payer toutes les dépenses du mois ?', 2)]),
 axm(4, 'D\'où vient l\'argent ?', [], ['Notre propre argent', 'Famille et diaspora', 'Partenaires, église, ONG', 'Prêt (banque, mutuelle)', 'Autres', 'TOTAL trouvé']),
 axm(5, 'Et s\'il manque de l\'argent ?', [('Que faisons-nous ?    ☐ Construire par étapes    ☐ Ouvrir moins de classes    ☐ Chercher d\'autres partenaires', 0),
     ('Qui allons-nous contacter, et quand ?', 3)]),
]
CSS = '''
@page { size: A4; margin: 13mm 14mm 13mm; }
* { box-sizing: border-box; }
body { font-family: "DejaVu Sans", Arial, sans-serif; color: #1f2933; font-size: 10.5pt; margin: 0; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 3px solid #b45309; padding-bottom: 2mm; margin-bottom: 4mm; }
h1 { font-size: 17pt; margin: 0; } .sub { color: #52606d; font-size: 9.5pt; } .who { white-space: nowrap; font-size: 9.5pt; text-align: right; line-height: 1.9; }
.ax { break-inside: avoid; margin-bottom: 5mm; }
.h { display: flex; align-items: center; gap: 3mm; font-size: 13pt; font-weight: bold; color: #b45309; margin-bottom: 1.5mm; }
.h span { background: #b45309; color: #fff; width: 9mm; height: 9mm; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font-size: 12pt; }
.q { margin: 0 0 2.5mm 12mm; } .q.gap { margin-bottom: 5mm; } .t { font-weight: bold; margin-bottom: .5mm; }
.ln { height: 8.5mm; border-bottom: 0.35mm solid #c4ccd4; }
.page2 { break-before: page; }
.end { margin-top: 4mm; border: 1.5px solid #1f2933; border-radius: 2mm; padding: 3mm 4mm; }
table.m { width: 100%; border-collapse: collapse; } table.m th, table.m td { border: 1px solid #b8c0c8; padding: 1.5mm 2.5mm; text-align: left; } table.m th { background: #fff7ed; font-size: 9pt; } table.m td { height: 9.5mm; }
'''
top = '''<div class="top" style="gap:6mm"><div><h1>Projet d’école à Léogâne</h1><div class="sub">Formulaire simple — le financement</div></div>
<div class="who">Date : ____ / ____ / ________<br>Rempli par : _______________________</div></div>'''
end = '<div class="end"><b>Prochaine étape :</b><div class="ln"></div><div class="ln"></div><b>Qui s\'en occupe ?</b> _____________________________ &nbsp; <b>Pour quand ?</b> ______________</div>'
doc = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Formulaire financement</title><style>{CSS}</style></head><body>{top}{"".join(AX[:3])}<div class="page2">{"".join(AX[3:])}<div class="ax"><div class="h"><span>?</span>Questions et remarques</div><div class="q"><div class="ln"></div><div class="ln"></div><div class="ln"></div><div class="ln"></div><div class="ln"></div><div class="ln"></div></div></div>{end}<p style="color:#52606d;font-size:9pt">Astuce : un chiffre approximatif (« environ … ») vaut mieux qu\'une case vide.</p></div></body></html>'
open(f'{HERE}/6-Formulaire-argent.html', 'w').write(doc)
print('ok')
