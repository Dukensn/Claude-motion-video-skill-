"""Cahier de planification (formulaire imprimable A4) — Projet d’école à Léogâne."""
import html, os
HERE = os.environ.get('SORTIE', os.path.dirname(os.path.abspath(__file__)))
e = html.escape

# ---------------------------------------------------------------- briques
def lines(n): return '<div class="lines">' + '<div class="ln"></div>' * n + '</div>'

def field(label, hint, n):
    return f'<div class="field"><div class="lab">{e(label)}</div><div class="hint">{e(hint)}</div>{lines(n)}</div>'

def table(label, hint, cols, rows, widths=None):
    ws = widths or [None] * len(cols)
    th = ''.join(f'<th{f" style=width:{w}" if w else ""}>{e(c)}</th>' for c, w in zip(cols, ws))
    body = ''.join('<tr>' + ''.join('<td></td>' for _ in cols) + '</tr>' for _ in range(rows))
    return f'<div class="field"><div class="lab">{e(label)}</div><div class="hint">{e(hint)}</div><table class="form"><tr>{th}</tr>{body}</table></div>'

def prefilled(label, hint, cols, rows_data):
    th = ''.join(f'<th>{e(c)}</th>' for c in cols)
    body = ''.join('<tr>' + ''.join(f'<td>{e(v)}</td>' for v in r) + '</tr>' for r in rows_data)
    return f'<div class="field"><div class="lab">{e(label)}</div><div class="hint">{e(hint)}</div><table class="form pre"><tr>{th}</tr>{body}</table></div>'

def frame(label, hint, h):
    return f'<div class="field"><div class="lab">{e(label)}</div><div class="hint">{e(hint)}</div><div class="frame" style="height:{h}mm"></div></div>'

STATUS = '<div class="status">Statut de l\'axe : <span>☐ À commencer</span><span>☐ En cours</span><span>☐ Terminé</span><span>☐ Validé</span>&nbsp;&nbsp; Date : ____ / ____ / ________</div>'

def closing(livrable):
    return f'''<div class="close">
<div class="lab">Bilan de l'axe</div>
<div class="hint">À remplir à la fin de chaque séance consacrée à cet axe.</div>
{field('Décisions prises', 'Ce qui est décidé et ne sera plus discuté (sauf fait nouveau).', 4)}
{field('Questions encore ouvertes / informations manquantes', 'Ce qu\'il faut vérifier, chercher ou demander avant la prochaine séance.', 4)}
{table('Actions à faire', 'Une ligne par action. Une action = un verbe + un résultat concret.', ['Action', 'Responsable', 'Échéance', 'Budget estimé (HTG/USD)'], 5, ['46%', '20%', '14%', '20%'])}
<div class="livr"><b>Livrable attendu :</b> {e(livrable)}</div>
{STATUS}</div>'''

def axis(num, title, goal, steps, body, livrable):
    st = ''.join(f'<li>{e(s)}</li>' for s in steps)
    return f'''<section class="axis"><div class="axhead"><div class="num">{num}</div><div><h2>{e(title)}</h2><div class="goal">{e(goal)}</div></div></div>
<div class="instr"><b>Instructions pour la séance</b><ol>{st}</ol></div>
{body}{closing(livrable)}</section>'''

# ---------------------------------------------------------------- les 15 axes
A = []
A.append(axis(1, 'Présentation générale du projet',
 'Expliquer en quelques pages pourquoi cette école doit exister, où, et pour qui.',
 ['Chaque participant dit en une phrase pourquoi il porte ce projet.', 'Remplissez les champs dans l\'ordre ; restez concrets (chiffres, lieux, noms).', 'Notez les sources de chaque chiffre (enquête, mairie, MENFP, observation).'],
 field('Contexte', 'Situation de l\'éducation préscolaire à Léogâne et dans le quartier. Qu\'est-ce qui manque aujourd\'hui ?', 8)
 + field('Justification', 'Quel problème l\'école résout-elle ? Pourquoi maintenant ? Pourquoi vous ?', 6)
 + field('Objectif général', 'Une seule phrase : ce que le projet veut changer.', 3)
 + field('Objectifs spécifiques', 'Mesurables et datés. Exemple : « accueillir 104 enfants de 3 à 6 ans dès la rentrée … ».', 7)
 + field('Localisation', 'Quartiers desservis, distance à pied, routes, voisinage. Repères du ministère : 300 m pour une maternelle, 1 km pour la 1re à la 6e année.', 5)
 + field('Bénéficiaires', 'Enfants (combien, quel âge), familles, enseignants, communauté. Bénéficiaires directs et indirects.', 5)
 + field('Porteurs du projet et partenaires pressentis', 'Noms, rôles, expérience utile de chacun.', 5),
 'Chapitre 1 du dossier complet de présentation du projet.'))

A.append(axis(2, 'Vision et identité institutionnelle',
 'Définir ce que l\'école veut être, ce en quoi elle croit, et comment elle se distingue.',
 ['Commencez par la vision (où serons-nous dans 10 ans ?), puis la mission (que faisons-nous chaque jour ?).', 'Choisissez 3 à 5 valeurs maximum, chacune expliquée par un comportement concret.', 'Proposez plusieurs noms et devises, puis votez.'],
 field('Vision', 'L\'école dans 10 ans : ce qu\'on dira d\'elle à Léogâne.', 4)
 + field('Mission', 'Ce que l\'école fait, pour qui, et comment — en 2 ou 3 phrases.', 4)
 + field('Valeurs (3 à 5)', 'Pour chaque valeur : le mot + un exemple de comportement attendu.', 6)
 + field('Philosophie éducative', 'Comment l\'enfant apprend selon vous : jeu, éveil, discipline, autonomie, foi, langue…', 5)
 + field('Positionnement', 'En quoi l\'école sera différente des écoles voisines (qualité, prix, horaires, langue, encadrement).', 5)
 + field('Nom de l\'école, devise, couleurs, langues de communication', 'Propositions et choix final.', 5),
 'Chapitre « Identité » du projet pédagogique et institutionnel.'))

A.append(axis(3, 'Étude de marché et faisabilité',
 'Vérifier qu\'il y a assez de familles qui veulent et peuvent payer ce type d\'école.',
 ['Décidez d\'abord comment collecter l\'information (enquête de porte-à-porte, églises, marchés, écoles).', 'Visitez ou appelez les écoles concurrentes et remplissez le tableau.', 'Concluez honnêtement : faisable, faisable sous conditions, ou à revoir.'],
 field('Méthode d\'enquête', 'Questionnaire, nombre de familles interrogées, zones couvertes, dates, enquêteurs.', 4)
 + field('Demande locale', 'Nombre estimé d\'enfants de 3 à 11 ans dans la zone, taux de scolarisation, sources.', 6)
 + table('Concurrence', 'Une ligne par école proche.', ['École', 'Distance', 'Frais / an', 'Effectif', 'Points forts', 'Points faibles'], 7)
 + field('Besoins et attentes des familles', 'Horaires, goûter, transport, sécurité, langue, frais acceptables, mode de paiement.', 6)
 + field('Opportunités et menaces', 'Ce qui joue pour vous (croissance, manque d\'écoles…) et contre vous (pouvoir d\'achat, insécurité…).', 6)
 + field('Conclusion de faisabilité', 'Faisable / faisable sous conditions / à revoir — et pourquoi.', 4),
 'Étude de marché et de faisabilité.'))

A.append(axis(4, 'Planification des effectifs scolaires',
 'Fixer combien d\'enfants, dans quelles classes, et comment l\'effectif évolue sur 5 ans.',
 ['Partez du bâtiment : l\'avant-projet a deux versions. Avec étage : 9 classes (3 maternelles et 6 années fondamentales). Sans étage : 3 maternelles. Chaque classe mesure 7,00 × 7,33 m (51,3 m²).', 'Consignes du ministère : 25 enfants au plus par classe de maternelle ; 4,3 m² de terrain par élève, soit 153 élèves (6 classes) sur 660 m². Au-delà, il faut son accord.', 'Décidez du nombre d\'élèves par classe, puis calculez la capacité.', 'Projetez sur 5 ans, une classe de plus chaque année dans la version avec étage.'],
 prefilled('Niveaux et classes (année 1)', 'Complétez les colonnes vides.', ['Niveau', 'Âge', 'Nb de classes', 'Élèves / classe', 'Total'],
   [['Maternelle 1', '3 ans', '', '', ''], ['Maternelle 2', '4 ans', '', '', ''], ['Maternelle 3', '5 ans', '', '', ''], ['1re année', '6 ans', '', '', ''], ['TOTAL', '', '', '', '']])
 + field('Capacité totale et hypothèses', 'Capacité maximale du bâtiment, taux de remplissage visé, horaires (matin seul / journée).', 4)
 + prefilled('Projection sur 5 ans', 'Nombre d\'élèves prévus par année.', ['Niveau', 'Année 1', 'Année 2', 'Année 3', 'Année 4', 'Année 5'],
   [['Maternelle 1'] + [''] * 5, ['Maternelle 2'] + [''] * 5, ['Maternelle 3'] + [''] * 5, ['1re année'] + [''] * 5, ['2e à 6e année'] + [''] * 5, ['TOTAL'] + [''] * 5])
 + field('Conditions d\'ouverture de la fondamentale', 'À partir de quand, combien de classes, et quand l\'étage doit être prêt (année 2 si l\'école ouvre avec la 1re année).', 5),
 'Tableau des effectifs et projections (annexe du dossier complet et des prévisions financières).'))

A.append(axis(5, 'Projet pédagogique',
 'Décrire ce que les enfants apprennent, comment, et comment on suit leurs progrès.',
 ['Appuyez-vous sur le programme officiel du préscolaire (MENFP) ; notez ce que vous ajoutez. Le ministère demande d\'enseigner d\'abord en créole.', 'Écrivez une journée type minute par minute.', 'Pensez aux parents : comment seront-ils informés et impliqués ?'],
 field('Programme éducatif', 'Référentiel suivi et domaines : langage, pré-lecture, pré-calcul, éveil, motricité, valeurs…', 6)
 + field('Méthodes d\'apprentissage', 'Jeu, ateliers, chant, histoires, coins d\'activités, travail en petits groupes…', 5)
 + field('Langues d\'enseignement', 'Place du créole et du français à chaque niveau ; autres langues éventuelles.', 3)
 + table('Emploi du temps type (une journée)', 'Heure de début et de fin de chaque moment.', ['Heure', 'Activité', 'Lieu', 'Encadrement'], 9, ['18%', '42%', '20%', '20%'])
 + field('Activités complémentaires', 'Art, musique, motricité, potager, sorties, fêtes, éducation à la santé…', 4)
 + field('Évaluation et suivi des enfants', 'Carnet, observations, bulletins, réunions de parents, fréquence.', 4)
 + field('Enfants à besoins particuliers', 'Accueil, repérage, accompagnement, partenariats.', 3),
 'Projet pédagogique et institutionnel.'))

A.append(axis(6, 'Conception architecturale',
 'Valider le plan du bâtiment et du terrain à partir de l\'avant-projet 3D.',
 ['Ayez sous les yeux le dossier ingénieur (plans des deux versions) et la maquette 3D.', 'Passez pièce par pièce : usage, surface, nombre d\'enfants, lumière, ventilation.', 'Notez chaque modification demandée avec sa raison.'],
 field('Étude du terrain', 'Pente, nature du sol, risque d\'inondation, accès, eau et électricité disponibles.', 6)
 + field('Plan de masse', 'Implantation du bâtiment en L, cour, préau, entrées, clôture ; modifications souhaitées.', 4)
 + field('Salles et surfaces', 'Classes (7,00 × 7,33 m), direction, salle d\'attente, salle de réunion des professeurs, WC des professeurs, toilettes des enfants… À garder, modifier, ajouter ?', 6)
 + field('Sanitaires', 'Consignes : 1 WC pour 20 filles, 1 WC pour 40 garçons, 1 urinoir pour 20 garçons, 1 lavabo pour 20 élèves, 1 WC pour fauteuil roulant par bloc.', 4)
 + field('Espaces de jeux et cour', 'Surface, revêtement, ombre, jeux éventuels, potager.', 4)
 + field('Circulation, accessibilité et sécurité', 'Consignes : 2 portes de 1,20 m par classe, 2 escaliers, garde-corps de 1,10 m au moins, une rampe. Contrôle des entrées.', 4)
 + field('Construire en une fois ou par étapes', 'Option A : tout en une fois. Option B : le rez-de-chaussée d\'abord (4 classes), puis l\'étage. Option C : sans étage. Choix et conséquences.', 4)
 + frame('Croquis / modifications', 'Dessinez ici les changements à reporter sur les plans.', 70),
 'Plans architecturaux validés (plan de masse, plans des niveaux, coupes, façades).'))

A.append(axis(7, 'Études techniques et construction',
 'Préparer, avec l\'ingénieur, tout ce qui rend le bâtiment solide, sûr et fonctionnel.',
 ['Cette séance se fait de préférence avec l\'ingénieur.', 'Pour chaque lot technique, notez la solution retenue, le responsable et ce qui reste à étudier.', 'Rappel : Haïti est en zone sismique et cyclonique — la conformité au code national du bâtiment est prioritaire.'],
 field('Structure (parasismique et paracyclonique)', 'Système porteur, portées des classes, joint entre les ailes, toit-terrasse, fondations et poteaux prévus pour l\'étage si on construit par étapes.', 6)
 + field('Étude de sol et fondations', 'Qui fait l\'étude de sol, quand, type de fondations retenu.', 4)
 + field('Matériaux', 'Blocs, béton, acier, menuiseries, toiture ; provenance et disponibilité locale.', 4)
 + field('Plomberie et eau', 'Source d\'eau, citerne, récupération d\'eau de pluie, fosse septique.', 4)
 + field('Électricité et énergie', 'Réseau, solaire, batteries, éclairage, ventilateurs, prises sécurisées.', 4)
 + field('Drainage et eaux pluviales', 'Pentes, caniveaux, évacuation, protection contre l\'inondation.', 3)
 + field('Sécurité incendie et finitions', 'Extincteurs, issues, matériaux ; peintures, carrelage, revêtements.', 4)
 + table('Intervenants', 'Toutes les personnes ou entreprises du chantier.', ['Rôle', 'Nom / entreprise', 'Téléphone', 'Mission', 'Coût'], 6),
 'Plans techniques, cahier des charges et devis quantitatif et estimatif de construction.'))

A.append(axis(8, 'Équipements et aménagement',
 'Lister tout ce qu\'il faut acheter pour que l\'école fonctionne le jour de l\'ouverture.',
 ['Faites une liste par catégorie ; cherchez au moins deux prix pour chaque article important.', 'Distinguez l\'indispensable pour l\'ouverture et ce qui peut attendre.'],
 table('Mobilier (classes, administration, salle de réunion)', 'Tables, chaises, armoires, tableaux, bureaux…', ['Article', 'Qté', 'Prix unit.', 'Total', 'Fournisseur', 'Priorité'], 8)
 + table('Matériel pédagogique et jeux', 'Livres, jeux éducatifs, matériel d\'art, jeux de cour…', ['Article', 'Qté', 'Prix unit.', 'Total', 'Fournisseur', 'Priorité'], 8)
 + table('Informatique, administratif, entretien, santé', 'Ordinateur, imprimante, produits, trousse de secours…', ['Article', 'Qté', 'Prix unit.', 'Total', 'Fournisseur', 'Priorité'], 8)
 + field('Total et remarques', 'Total général, achats locaux ou importés, dons possibles.', 3),
 'Liste chiffrée des équipements (intégrée au budget global).'))

A.append(axis(9, 'Organisation administrative et juridique',
 'Donner à l\'école une existence légale et des règles de fonctionnement claires.',
 ['Listez toutes les autorisations et qui doit les délivrer ; vérifiez auprès des autorités concernées.', 'Pour le ministère (DDE de l\'Ouest) : autorisation d\'ouverture, permis de fonctionner (3 ans) et permis de diriger.', 'Décidez qui prend quelles décisions (gouvernance).', 'Rédigez les grandes lignes du règlement intérieur.'],
 field('Statut juridique', 'Entreprise, fondation, association, école congréganiste… Avantages et contraintes du choix.', 4)
 + table('Autorisations et démarches', 'Ministère (MENFP), mairie, permis de construire, fiscalité…', ['Autorisation', 'Organisme', 'Documents demandés', 'Délai', 'Statut'], 7)
 + field('Gouvernance', 'Conseil d\'administration, direction, comité de parents ; qui décide quoi.', 4)
 + field('Règlement intérieur — points principaux', 'Horaires, uniforme, retards, absences, santé, discipline, paiements.', 5)
 + field('Procédures', 'Inscription, encaissement des frais, sécurité des enfants (entrées/sorties), urgences médicales.', 5),
 'Dossier juridique et manuel de fonctionnement de l\'établissement.'))

A.append(axis(10, 'Ressources humaines',
 'Définir l\'équipe, ses qualifications, ses salaires et comment la recruter et la former.',
 ['Dessinez d\'abord l\'organigramme.', 'Pour chaque poste : nombre, profil, salaire et date d\'arrivée.', 'Prévoyez la formation avant l\'ouverture.'],
 frame('Organigramme', 'Direction, enseignants, assistants, administration, entretien, sécurité.', 60)
 + table('Postes', 'Une ligne par type de poste.', ['Poste', 'Nb', 'Qualifications requises', 'Salaire mensuel', 'Date d\'embauche'], 9)
 + field('Recrutement', 'Où publier, critères, entretiens, essai en classe, contrats.', 4)
 + field('Formation', 'Formation initiale avant l\'ouverture, formation continue, partenaires.', 4),
 'Organigramme et plan de recrutement.'))

A.append(axis(11, 'Étude financière et budgétaire',
 'Chiffrer ce que coûte le projet et ce qu\'il rapporte, pour savoir s\'il tient debout.',
 ['Reprenez les chiffres des axes 4, 6, 7, 8 et 10.', 'Indiquez la monnaie utilisée (HTG ou USD) et la date des prix.', 'Calculez le nombre d\'élèves qu\'il faut pour couvrir les charges (seuil de rentabilité).'],
 table('Coût de construction', 'Selon le devis de l\'ingénieur / entrepreneur.', ['Lot', 'Montant', 'Remarques'], 8, ['40%', '25%', '35%'])
 + table('Autres investissements de départ', 'Études, autorisations, équipements, fonds de roulement…', ['Poste', 'Montant', 'Remarques'], 6, ['40%', '25%', '35%'])
 + table('Charges annuelles de fonctionnement', 'Salaires, loyer éventuel, électricité, eau, entretien, fournitures, assurance…', ['Charge', 'Par mois', 'Par an'], 8)
 + table('Recettes annuelles', 'Frais d\'inscription, scolarité, uniformes, dons…', ['Source', 'Prix', 'Nb d\'élèves', 'Total / an'], 6)
 + field('Trésorerie, seuil de rentabilité et conclusion', 'Mois difficiles (rentrée, vacances), nombre d\'élèves pour équilibrer, résultat prévu.', 5),
 'Budget global et prévisions financières sur cinq ans.'))

A.append(axis(12, 'Plan de financement',
 'Trouver l\'argent nécessaire et savoir à quelles conditions.',
 ['Le total des sources doit être égal au total des besoins de l\'axe 11.', 'Pour chaque source, notez la probabilité et la date d\'obtention.'],
 table('Sources de financement', 'Apports personnels, partenaires, investisseurs, crédit, subventions, diaspora…', ['Source', 'Montant', 'Conditions (taux, durée, contreparties)', 'Probabilité', 'Date'], 9)
 + field('Partenaires à contacter', 'Qui, comment, par qui, avec quel document.', 5)
 + field('Stratégie si le financement est incomplet', 'Construire par étapes, réduire le programme, ouvrir moins de classes…', 5),
 'Budget global et plan de financement.'))

A.append(axis(13, 'Gestion des risques et durabilité',
 'Prévoir ce qui peut mal tourner et ce que l\'on fait pour l\'éviter.',
 ['Listez les risques par catégorie : financiers, techniques, naturels (séisme, cyclone, inondation), éducatifs, sécurité.', 'Notez probabilité et impact de 1 (faible) à 3 (fort).', 'Pour les risques notés 3, désignez un responsable.'],
 table('Registre des risques', 'Une ligne par risque.', ['Risque', 'Catégorie', 'Prob. (1-3)', 'Impact (1-3)', 'Mesure de prévention', 'Responsable'], 10)
 + field('Plan d\'urgence', 'Que fait-on en cas de séisme, cyclone, inondation, accident, maladie ? Exercices prévus.', 5)
 + field('Durabilité', 'Comment l\'école reste viable et entretenue dans 10 ans (finances, bâtiment, équipe, environnement).', 5),
 'Plan de gestion des risques.'))

A.append(axis(14, 'Stratégie marketing et lancement',
 'Faire connaître l\'école et remplir les premières classes.',
 ['Définissez le message principal en une phrase.', 'Choisissez les canaux qui touchent vraiment les familles de Léogâne.', 'Fixez une date de début des préinscriptions et un objectif chiffré.'],
 field('Identité visuelle', 'Logo, couleurs, enseigne, uniforme, documents.', 4)
 + field('Message principal et arguments', 'Pourquoi les parents doivent choisir cette école.', 4)
 + field('Canaux de communication', 'Radio locale, églises, marchés, WhatsApp, Facebook, affiches, bouche-à-oreille, journée portes ouvertes…', 4)
 + field('Préinscriptions', 'Date de début, objectif (nombre d\'enfants), dossier demandé, acompte éventuel.', 4)
 + field('Relations avec les parents', 'Réunions, communication régulière, comité de parents.', 3)
 + table('Calendrier de communication', 'Quoi, quand, qui, combien.', ['Action', 'Date', 'Responsable', 'Coût'], 6),
 'Plan marketing et commercial.'))

A.append(axis(15, 'Plan d\'exécution et de suivi',
 'Organiser qui fait quoi et quand, et comment on vérifie que le projet avance.',
 ['Remplissez le tableau des phases avec des dates réalistes.', 'Choisissez 5 à 8 indicateurs simples à suivre.', 'Fixez le rythme des réunions de suivi.'],
 prefilled('Phases du projet', 'Complétez dates et responsables.', ['Phase', 'Début', 'Fin', 'Responsable', 'Condition pour passer à la suivante'],
   [['1. Études et cadrage', '', '', '', ''], ['2. Conception', '', '', '', ''], ['3. Budgétisation et financement', '', '', '', ''], ['4. Autorisations et construction', '', '', '', ''],
    ['5. Équipement et organisation', '', '', '', ''], ['6. Communication et inscriptions', '', '', '', ''], ['7. Ouverture et exploitation', '', '', '', '']])
 + table('Indicateurs de suivi', 'Exemples : % du budget trouvé, avancement du chantier, nombre de préinscrits, postes pourvus.', ['Indicateur', 'Valeur cible', 'Date', 'Valeur atteinte'], 7)
 + field('Comité de suivi et rythme des réunions', 'Membres, fréquence, compte rendu, prise de décision.', 4),
 'Calendrier général d\'exécution (Gantt).'))

# ---------------------------------------------------------------- pages d'ouverture et de fin
cover = '''<section class="cover">
<div class="kicker">Cahier de planification · Formulaire de travail</div>
<h1>Création, construction et lancement<br>d'une école à Léogâne</h1>
<div class="sub">15 axes · 12 documents finaux · 7 phases</div>
<div class="logic">concevoir → étudier → chiffrer → financer → autoriser → construire → équiper → recruter → inscrire → ouvrir</div>
<table class="form idt"><tr><th style="width:35%">Nom provisoire de l'école</th><td></td></tr><tr><th>Porteur(s) du projet</th><td></td></tr>
<tr><th>Téléphone / courriel</th><td></td></tr><tr><th>Date de la première séance</th><td></td></tr><tr><th>Version du cahier</th><td></td></tr></table>
</section>'''

howto = '''<section><h2>Comment utiliser ce cahier</h2>
<div class="instr"><ol>
<li><b>Une séance = un ou deux axes.</b> Ne cherchez pas à tout remplir en une fois. Comptez 1 h 30 à 2 h par axe.</li>
<li><b>Avant la séance</b>, chacun lit l'axe du jour et rassemble les informations utiles (chiffres, devis, contacts).</li>
<li><b>Pendant la séance</b>, une personne anime, une autre écrit. Suivez les instructions en haut de chaque axe, puis remplissez les champs dans l'ordre.</li>
<li><b>Écrivez lisiblement et concrètement</b> : des chiffres, des noms, des dates. Si vous ne savez pas, écrivez « à vérifier » plutôt que d'inventer.</li>
<li><b>À la fin de chaque axe</b>, remplissez toujours le bilan : décisions, questions ouvertes, actions avec un responsable et une date.</li>
<li><b>Remplissez une fiche de séance</b> (pages suivantes ; photocopiez-en autant que nécessaire).</li>
<li><b>Quand un axe est terminé</b>, cochez « Validé » et passez au document final correspondant (tableau en fin de cahier).</li>
</ol></div>
<h3>Ordre conseillé des séances</h3>
<table class="form pre"><tr><th>Séance</th><th>Axes</th><th>Avec qui</th></tr>
<tr><td>1</td><td>1. Présentation générale · 2. Vision et identité</td><td>Porteurs du projet</td></tr>
<tr><td>2</td><td>3. Étude de marché (préparer l'enquête)</td><td>Porteurs + enquêteurs</td></tr>
<tr><td>3</td><td>4. Effectifs · 5. Projet pédagogique</td><td>+ futur(e) directeur(trice) pédagogique</td></tr>
<tr><td>4</td><td>6. Conception architecturale</td><td>+ architecte / dessinateur</td></tr>
<tr><td>5</td><td>7. Études techniques</td><td>+ ingénieur</td></tr>
<tr><td>6</td><td>8. Équipements · 10. Ressources humaines</td><td>Porteurs</td></tr>
<tr><td>7</td><td>9. Administratif et juridique</td><td>+ conseiller juridique / comptable</td></tr>
<tr><td>8</td><td>11. Étude financière · 12. Plan de financement</td><td>+ comptable</td></tr>
<tr><td>9</td><td>13. Risques · 14. Marketing</td><td>Porteurs</td></tr>
<tr><td>10</td><td>15. Plan d'exécution et de suivi — synthèse générale</td><td>Toute l'équipe</td></tr></table>
<h3>Sommaire</h3><div class="toc">''' + ''.join(f'<div>{i}. {t}</div>' for i, t in enumerate([
 'Présentation générale du projet', 'Vision et identité institutionnelle', 'Étude de marché et faisabilité', 'Planification des effectifs scolaires', 'Projet pédagogique',
 'Conception architecturale', 'Études techniques et construction', 'Équipements et aménagement', 'Organisation administrative et juridique', 'Ressources humaines',
 'Étude financière et budgétaire', 'Plan de financement', 'Gestion des risques et durabilité', 'Stratégie marketing et lancement', 'Plan d\'exécution et de suivi'], 1)) + '''
<div>Annexes : fiches de séance · documents finaux · phases · notes</div></div></section>'''

def session_sheet(n):
    return f'''<section><h2>Fiche de séance n° ______</h2>
<table class="form idt"><tr><th style="width:25%">Date</th><td></td><th style="width:20%">Lieu</th><td></td></tr>
<tr><th>Heure début / fin</th><td></td><th>Animateur</th><td></td></tr><tr><th>Axes traités</th><td colspan="3"></td></tr></table>
{table('Participants', 'Nom, rôle, téléphone.', ['Nom', 'Rôle', 'Téléphone', 'Signature'], 5)}
{field('Résumé des échanges', 'Les idées importantes, les désaccords, les propositions.', 6)}
{field('Décisions de la séance', '', 3)}
{field('Prochaine séance', 'Date, axes à traiter, ce que chacun doit préparer.', 3)}</section>'''

docs = [('Dossier complet de présentation du projet', '1, 2, synthèse de tous'), ('Étude de marché et de faisabilité', '3'), ('Projet pédagogique et institutionnel', '2, 5'),
        ('Plans architecturaux et techniques', '6, 7'), ('Devis quantitatif et estimatif de construction', '7'), ('Budget global et plan de financement', '8, 11, 12'),
        ('Prévisions financières sur cinq ans', '4, 11'), ('Organigramme et plan de recrutement', '10'), ('Plan marketing et commercial', '14'),
        ('Calendrier général d\'exécution (Gantt)', '15'), ('Plan de gestion des risques', '13'), ('Manuel de fonctionnement de l\'établissement', '9, 10')]
finals = '<section><h2>Suivi des 12 documents finaux</h2><div class="instr">Chaque document se rédige à partir des axes indiqués. Cochez l\'avancement au fur et à mesure.</div><table class="form pre docs"><tr><th>Document</th><th>Axes sources</th><th>Rédacteur</th><th>Date prévue</th><th>Brouillon</th><th>Validé</th></tr>' + ''.join(
    f'<tr><td>{e(d)}</td><td>{a}</td><td></td><td></td><td class="c">☐</td><td class="c">☐</td></tr>' for d, a in docs) + '</table>'
phases = [('1. Études et cadrage', 'Définir précisément le projet et vérifier sa faisabilité.'), ('2. Conception', 'Élaborer les concepts pédagogiques, architecturaux et institutionnels.'),
          ('3. Budgétisation et financement', 'Chiffrer les besoins et sécuriser les ressources.'), ('4. Autorisations et construction', 'Obtenir les autorisations et réaliser les travaux.'),
          ('5. Équipement et organisation', 'Aménager les locaux et recruter le personnel.'), ('6. Communication et inscriptions', 'Faire connaître l\'école et constituer les premières classes.'),
          ('7. Ouverture et exploitation', 'Accueillir les enfants, suivre les résultats et améliorer les services.')]
finals += '</section><section><h2>Les 7 grandes phases — vue d\'ensemble</h2><table class="form pre docs"><tr><th style="width:24%">Phase</th><th style="width:34%">But</th><th>Début</th><th>Fin</th><th>Fait ☐</th></tr>' + ''.join(
    f'<tr><td><b>{e(p)}</b></td><td>{e(b)}</td><td></td><td></td><td class="c">☐</td></tr>' for p, b in phases) + '</table></section>'
notes = f'<section><h2>Notes libres</h2>{lines(31)}</section>'

CSS = '''
@page { size: A4; margin: 14mm 14mm 16mm; }
* { box-sizing: border-box; }
body { font-family: "DejaVu Sans", Arial, sans-serif; color: #1f2933; font-size: 9.5pt; margin: 0; }
section { page-break-after: always; } section:last-child { page-break-after: auto; }
h1 { font-size: 26pt; line-height: 1.2; margin: 6mm 0; } h2 { font-size: 16pt; margin: 0 0 3mm; } h3 { font-size: 11.5pt; margin: 5mm 0 2mm; color: #b45309; }
.cover { padding-top: 30mm; } .kicker { text-transform: uppercase; letter-spacing: .12em; color: #b45309; font-weight: bold; }
.sub { font-size: 13pt; color: #52606d; margin-bottom: 8mm; } .logic { border: 2px solid #b45309; border-radius: 3mm; padding: 4mm; font-size: 11pt; margin-bottom: 14mm; text-align: center; }
.axhead { display: flex; gap: 4mm; align-items: center; border-bottom: 3px solid #b45309; padding-bottom: 2mm; margin-bottom: 3mm; }
.num { background: #b45309; color: #fff; font-size: 20pt; font-weight: bold; width: 15mm; height: 15mm; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex: none; }
.goal { color: #52606d; font-style: italic; }
.instr { background: #fff7ed; border-left: 4px solid #b45309; padding: 2.5mm 4mm; margin-bottom: 4mm; } .instr ol { margin: 1mm 0 0; padding-left: 5mm; } .instr li { margin-bottom: 1mm; }
.field { margin-bottom: 4.5mm; break-inside: avoid; } .lab { font-weight: bold; font-size: 10.5pt; } .hint { color: #6b7280; font-size: 8.5pt; margin: .5mm 0 1.2mm; }
.lines { border: 1px solid #cbd2d9; border-radius: 1.5mm; } .ln { height: 8mm; border-bottom: 0.3mm solid #d5dbe1; } .ln:last-child { border-bottom: none; }
.frame { border: 1px solid #cbd2d9; border-radius: 1.5mm; background-image: radial-gradient(#cfd5db 0.6px, transparent 0.6px); background-size: 5mm 5mm; }
table.form { width: 100%; border-collapse: collapse; } table.form th, table.form td { border: 1px solid #b8c0c8; padding: 1.5mm 2mm; text-align: left; vertical-align: top; }
table.form th { background: #f3f4f6; font-size: 8.8pt; } table.form td { height: 10mm; } table.pre td { height: 9mm; } table.docs td { height: 11mm; } td.c { text-align: center; font-size: 13pt; }
table.idt th { background: #fff7ed; } table.idt td { height: 12mm; }
.close { break-before: page; } .close > .lab { font-size: 14pt; color: #b45309; border-bottom: 2px solid #b45309; padding-bottom: 1mm; margin-bottom: 1mm; }
.livr { background: #ecfdf5; border-left: 4px solid #047857; padding: 2.5mm 4mm; margin: 4mm 0 3mm; }
.status { border: 1.5px solid #1f2933; border-radius: 2mm; padding: 3mm; font-weight: bold; } .status span { margin-left: 4mm; font-weight: normal; }
.toc { columns: 2; font-size: 10pt; } .toc div { margin-bottom: 1.2mm; }
'''

doc = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Cahier de planification — Projet d’école à Léogâne</title><style>{CSS}</style></head><body>' \
      f'{cover}{howto}{session_sheet(1)}{session_sheet(2)}{"".join(A)}{finals}{notes}</body></html>'
open(f'{HERE}/7-Cahier-des-15-axes.html', 'w').write(doc)
print('ok')
