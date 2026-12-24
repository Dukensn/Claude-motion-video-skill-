"""Formulaire très simple — 6 premiers axes, questions courtes, grands espaces."""
import html, os
HERE = os.environ.get('SORTIE', os.path.dirname(os.path.abspath(__file__)))
e = html.escape

def q(text, n): return f'<div class="q{" gap" if n == 0 else ""}"><div class="t">{e(text)}</div>' + '<div class="ln"></div>' * n + '</div>'
def ax(num, title, qs): return f'<div class="ax"><div class="h"><span>{num}</span>{e(title)}</div>{"".join(q(t, n) for t, n in qs)}</div>'

AX = [
 ax(1, 'Le projet', [('Pourquoi voulons-nous ouvrir cette école ?', 3), ('Pour quels enfants ? Combien ?', 2), ('Quand voulons-nous ouvrir ?', 1)]),
 ax(2, 'Notre école', [('Comment s\'appellera l\'école ?', 1), ('Qu\'est-ce qui est important pour nous ? (3 mots)', 1), ('En quoi serons-nous différents des autres écoles ?', 2)]),
 ax(3, 'Les familles', [('Y a-t-il assez d\'enfants dans le quartier ?', 2), ('Quelles écoles existent déjà près de nous ?', 2), ('Combien les parents peuvent-ils payer ?', 1)]),
 ax(4, 'Les élèves', [('Élèves à l\'ouverture ?   Maternelle 1 : ____   2 : ____   3 : ____   1re année : ____', 0), ('Combien d\'élèves par classe ? (le ministère demande 25 au plus en maternelle)', 1), ('Combien d\'élèves dans 5 ans ?', 2)]),
 ax(5, 'L\'enseignement', [('Qu\'est-ce que les enfants vont apprendre ?', 2), ('Comment ? (jeux, chants, histoires…)', 2), ('Comment saurons-nous qu\'ils progressent ?', 2)]),
 ax(6, 'Le bâtiment', [('Quelle version ?    ☐ Avec étage (9 classes)    ☐ Sans étage (3 classes)', 0), ('Que faut-il changer ?', 3), ('Quels espaces pour jouer et circuler ?', 2)]),
]

CSS = '''
@page { size: A4; margin: 13mm 14mm 13mm; }
* { box-sizing: border-box; }
body { font-family: "DejaVu Sans", Arial, sans-serif; color: #1f2933; font-size: 10.5pt; margin: 0; }
.top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 3px solid #b45309; padding-bottom: 2mm; margin-bottom: 4mm; }
h1 { font-size: 17pt; margin: 0; } .sub { color: #52606d; font-size: 9.5pt; } .who { font-size: 9.5pt; text-align: right; line-height: 1.9; }
.ax { break-inside: avoid; margin-bottom: 5mm; }
.h { display: flex; align-items: center; gap: 3mm; font-size: 13pt; font-weight: bold; color: #b45309; margin-bottom: 1.5mm; }
.h span { background: #b45309; color: #fff; width: 9mm; height: 9mm; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font-size: 12pt; }
.q { margin: 0 0 2.5mm 12mm; } .q.gap { margin-bottom: 5mm; } .t { font-weight: bold; margin-bottom: .5mm; }
.ln { height: 8.5mm; border-bottom: 0.35mm solid #c4ccd4; }
.page2 { break-before: page; }
.end { margin-top: 4mm; border: 1.5px solid #1f2933; border-radius: 2mm; padding: 3mm 4mm; }
'''
top = '''<div class="top"><div><h1>Projet d’école à Léogâne</h1><div class="sub">Formulaire simple — répondez avec vos mots, en créole ou en français.</div></div>
<div class="who">Date : ____ / ____ / ________<br>Rempli par : _______________________</div></div>'''
end = '<div class="end"><b>Prochaine étape :</b><div class="ln"></div><div class="ln"></div><b>Qui s\'en occupe ?</b> _____________________________ &nbsp; <b>Pour quand ?</b> ______________</div>'
doc = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Formulaire simple</title><style>{CSS}</style></head><body>{top}{"".join(AX[:3])}<div class="page2">{"".join(AX[3:])}{end}</div></body></html>'
open(f'{HERE}/5-Formulaire-simple.html', 'w').write(doc)
print('ok')
