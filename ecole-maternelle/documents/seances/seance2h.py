"""Version courte : séance de cadrage de 2 h (tous les axes, l'essentiel seulement)."""
import html, os
HERE = os.environ.get('SORTIE', os.path.dirname(os.path.abspath(__file__)))
e = html.escape

def lines(n): return '<div class="lines">' + '<div class="ln"></div>' * max(2, round(n * 1.7)) + '</div>'
def field(label, hint, n): return f'<div class="field"><div class="lab">{e(label)}</div>{f"<div class=hint>{e(hint)}</div>" if hint else ""}{lines(n)}</div>'
def opts(label, choices, other=True):
    c = ''.join(f'<span class="op">☐ {e(x)}</span>' for x in choices)
    o = '<span class="op">☐ Autre : ______________________</span>' if other else ''
    return f'<div class="field"><div class="lab">{e(label)}</div><div class="ops">{c}{o}</div></div>'
def table(label, cols, rows, prefill=None, widths=None):
    ws = widths or [None] * len(cols)
    th = ''.join(f'<th{f" style=width:{w}" if w else ""}>{e(c)}</th>' for c, w in zip(cols, ws))
    body = ''
    for i in range(rows):
        first = prefill[i] if prefill and i < len(prefill) else ''
        body += '<tr>' + f'<td>{e(first)}</td>' + '<td></td>' * (len(cols) - 1) + '</tr>'
    return f'<div class="field"><div class="lab">{e(label)}</div><table class="form"><tr>{th}</tr>{body}</table></div>'
def two(a, b): return f'<div class="two"><div>{a}</div><div>{b}</div></div>'

def block(letter, time, title, axes, goal, body):
    return f'''<div class="block"><div class="bh"><span class="bl">{letter}</span><div><h2>{e(title)}</h2>
<div class="meta">⏱ {e(time)} · Axes {e(axes)} · {e(goal)}</div></div></div>{body}
<div class="mini">À approfondir plus tard (grand cahier) : {lines(1.2)}</div></div>'''

B = []
B.append(block('A', '0:10 → 0:25 (15 min)', 'Le projet et son identité', '1 et 2', 'Se mettre d\'accord sur le pourquoi.',
  field('Pourquoi cette école à Léogâne ? (le problème à résoudre)', '', 3)
  + two(field('Objectif principal (une phrase)', '', 2), field('Bénéficiaires : combien d\'enfants, quel quartier ?', '', 2))
  + two(field('Vision : l\'école dans 10 ans', '', 2), field('3 valeurs clés', '', 2))
  + field('Ce qui nous rendra différents des autres écoles', '', 2)
  + field('Nom(s) proposé(s) pour l\'école', '', 1)))

B.append(block('B', '0:25 → 0:40 (15 min)', 'Le marché et les effectifs', '3 et 4', 'Vérifier qu\'il y a des familles et fixer la taille.',
  table('Écoles concurrentes connues', ['École', 'Distance', 'Frais / an', 'Remarque'], 3)
  + opts('Ce que les familles attendent le plus', ['Prix bas', 'Qualité / encadrement', 'Sécurité', 'Goûter ou repas', 'Transport', 'Français dès la maternelle'])
  + table('Effectifs visés à l\'ouverture', ['Niveau', 'Nb de classes', 'Élèves / classe', 'Total'], 5,
          ['Maternelle 1 (3 ans)', 'Maternelle 2 (4 ans)', 'Maternelle 3 (5 ans)', '1re année (6 ans)', 'TOTAL'])
  + opts('Qui fait l\'enquête auprès des familles ?', ['Nous-mêmes', 'Enquêteurs payés', 'Bénévoles / église'])))

B.append(block('C', '0:40 → 0:55 (15 min)', 'Pédagogie et bâtiment', '5, 6 et 7', 'Valider les grands choix, pas les détails.',
  opts('Langue(s) d\'enseignement', ['Créole', 'Français', 'Créole + français', 'Anglais en plus'])
  + opts('Horaires', ['Matin seulement', 'Journée complète', 'Garderie après l\'école'])
  + field('Méthode / style pédagogique souhaité', '', 2)
  + opts('Version du plan', ['Avec étage (9 classes)', 'Sans étage (3 classes)', 'À revoir'], other=False)
  + field('Changements demandés sur le plan', '', 2)
  + opts('Chantier', ['En une fois', 'Rez-de-chaussée d\'abord, étage ensuite', 'Pas encore décidé'], other=False)
  + two(field('Ingénieur pressenti (nom, téléphone)', '', 1), field('Étude de sol : qui, quand ?', '', 1))))

B.append(block('D', '0:55 → 1:15 (20 min)', 'Équipement, juridique et équipe', '8, 9 et 10', 'Savoir ce qu\'il faut et qui le fait.',
  field('Équipements indispensables le jour de l\'ouverture', '', 2)
  + opts('Statut juridique envisagé', ['Entreprise', 'Fondation', 'Association', 'École religieuse'])
  + table('Autorisations à obtenir', ['Autorisation', 'Organisme', 'Qui s\'en occupe ?'], 3, ['Ouverture, permis de fonctionner et de diriger', 'Permis de construire', ''])
  + table('Équipe à l\'ouverture', ['Poste', 'Nombre', 'Salaire mensuel estimé'], 5, ['Directeur(trice)', 'Professeurs', 'Aides de maternelle', 'Secrétaire / caisse', 'Entretien / gardien'])))

B.append(block('E', '1:15 → 1:35 (20 min)', 'L\'argent', '11 et 12', 'Avoir un premier ordre de grandeur, même approximatif.',
  opts('Monnaie de travail', ['Gourdes (HTG)', 'Dollars (USD)'], other=False)
  + table('Besoins (estimation)', ['Poste', 'Montant estimé'], 6, ['Construction', 'Équipements', 'Autorisations / études', 'Recrutement / formation', 'Réserve (combien de mois ?)', 'TOTAL'], ['65%', '35%'])
  + two(field('Frais de scolarité envisagés (par an / par mois)', '', 2), field('Combien d\'élèves pour couvrir les charges ?', '', 2))
  + table('Sources de financement', ['Source', 'Montant', 'Sûr / probable / à chercher'], 4, ['Apport des porteurs', 'Partenaires / dons', 'Crédit', 'Diaspora / autres'])))

B.append(block('F', '1:35 → 1:50 (15 min)', 'Risques, lancement et calendrier', '13, 14 et 15', 'Fixer les dates et anticiper.',
  table('3 plus grands risques', ['Risque', 'Ce qu\'on fait pour l\'éviter'], 3, widths=['40%', '60%'])
  + opts('Comment faire connaître l\'école', ['Radio locale', 'Églises', 'WhatsApp / Facebook', 'Affiches', 'Portes ouvertes'])
  + table('Calendrier des grandes phases', ['Phase', 'Date visée'], 7,
          ['1. Études et cadrage', '2. Conception', '3. Budget et financement', '4. Autorisations et construction', '5. Équipement et recrutement', '6. Communication et inscriptions', '7. Ouverture'], ['65%', '35%'])))

head = '''<section class="first"><div class="kicker">Séance de cadrage · 2 heures</div>
<h1>Projet d’école à Léogâne<br>Planifier le projet en une séance</h1>
<div class="sub">Objectif : passer sur les 15 axes en 2 h, prendre les grandes décisions et répartir le travail. Les détails se rempliront ensuite dans le grand cahier, une séance par axe.</div>
<table class="form idt"><tr><th style="width:22%">Date</th><td></td><th style="width:18%">Lieu</th><td></td></tr>
<tr><th>Animateur</th><td></td><th>Secrétaire</th><td></td></tr><tr><th>Participants</th><td colspan="3" style="height:20mm"></td></tr></table>
<h3>Déroulé et règles</h3>
<table class="form pre"><tr><th style="width:22%">Heure</th><th>Partie</th></tr>
<tr><td>0:00 → 0:10</td><td>Ouverture : tour de table, objectif de la séance</td></tr>
<tr><td>0:10 → 0:25</td><td>A — Le projet et son identité (axes 1, 2)</td></tr>
<tr><td>0:25 → 0:40</td><td>B — Le marché et les effectifs (axes 3, 4)</td></tr>
<tr><td>0:40 → 0:55</td><td>C — Pédagogie et bâtiment (axes 5, 6, 7)</td></tr>
<tr><td>0:55 → 1:15</td><td>D — Équipement, juridique et équipe (axes 8, 9, 10)</td></tr>
<tr><td>1:15 → 1:35</td><td>E — L'argent (axes 11, 12)</td></tr>
<tr><td>1:35 → 1:50</td><td>F — Risques, lancement et calendrier (axes 13, 14, 15)</td></tr>
<tr><td>1:50 → 2:00</td><td>Clôture : décisions, actions, prochaines séances</td></tr></table>
<div class="instr"><ol><li>Respectez le temps : quand l'heure est passée, notez la question dans « À approfondir » et avancez.</li>
<li>Cochez plutôt que d'écrire de longues phrases ; un chiffre approximatif vaut mieux qu'une case vide.</li>
<li>Si personne ne sait, écrivez « à vérifier » et nommez qui vérifiera.</li></ol></div></section>'''

close = f'''<section style="break-before: page"><div class="bh"><span class="bl">✓</span><div><h2>Clôture de la séance</h2><div class="meta">⏱ 1:50 → 2:00 (10 min)</div></div></div>
{field('Les décisions les plus importantes d\'aujourd\'hui', '', 5)}
{table('Actions à faire avant la prochaine séance', ['Action', 'Responsable', 'Date limite'], 8, widths=['55%', '25%', '20%'])}
{table('Prochaines séances (grand cahier, un ou deux axes par séance)', ['Date', 'Axes à traiter', 'Qui doit venir'], 5, widths=['20%', '45%', '35%'])}
</section>'''

CSS = '''
@page { size: A4; margin: 12mm 13mm 14mm; }
* { box-sizing: border-box; }
body { font-family: "DejaVu Sans", Arial, sans-serif; color: #1f2933; font-size: 9.3pt; margin: 0; }
section { page-break-after: always; } section:last-child { page-break-after: auto; }
h1 { font-size: 22pt; line-height: 1.2; margin: 3mm 0 3mm; } h2 { font-size: 14pt; margin: 0; } h3 { font-size: 11pt; margin: 4mm 0 2mm; color: #b45309; }
.kicker { text-transform: uppercase; letter-spacing: .12em; color: #b45309; font-weight: bold; } .sub { color: #52606d; font-size: 10.5pt; margin-bottom: 4mm; }
.block { break-before: page; } .bh { display: flex; gap: 3mm; align-items: center; border-bottom: 3px solid #b45309; padding-bottom: 1.5mm; margin-bottom: 3mm; }
.bl { background: #b45309; color: #fff; font-size: 17pt; font-weight: bold; width: 12mm; height: 12mm; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex: none; }
.meta { color: #52606d; font-size: 9pt; }
.field { margin-bottom: 3.2mm; break-inside: avoid; } .lab { font-weight: bold; font-size: 10pt; margin-bottom: 1mm; } .hint { color: #6b7280; font-size: 8.5pt; margin-bottom: 1mm; }
.lines { border: 1px solid #cbd2d9; border-radius: 1.5mm; } .ln { height: 8mm; border-bottom: 0.3mm solid #d5dbe1; } .ln:last-child { border-bottom: none; }
.ops { display: flex; flex-wrap: wrap; gap: 1.5mm 6mm; font-size: 10pt; } .op { white-space: nowrap; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm; }
table.form { width: 100%; border-collapse: collapse; } table.form th, table.form td { border: 1px solid #b8c0c8; padding: 1.3mm 2mm; text-align: left; vertical-align: top; }
table.form th { background: #f3f4f6; font-size: 8.8pt; } table.form td { height: 11mm; } table.pre td { height: 6.5mm; } table.idt th { background: #fff7ed; } table.idt td { height: 10mm; }
.instr { background: #fff7ed; border-left: 4px solid #b45309; padding: 2mm 4mm; margin-top: 3mm; } .instr ol { margin: 0; padding-left: 5mm; } .instr li { margin-bottom: .8mm; }
.mini { margin-top: 2mm; color: #b45309; font-weight: bold; font-size: 9pt; }
'''
open(f'{HERE}/4-Seance-de-2-heures.html', 'w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Séance de cadrage 2 h</title><style>{CSS}</style></head><body>{head}{"".join(B)}{close}</body></html>')
print('ok')
