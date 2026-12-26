import base64
P='/home/user/Claude-motion-video-skill-/ecole-maternelle/public/'
u=lambda n:'file://'+P+'photos/'+n+'.jpg'
A,S='avec-etage-','sans-etage-'
def grande(n,t,s):return f'<section class="g"><img src="{u(n)}"><div><h2>{t}</h2><p>{s}</p></div></section>'
def page(n,v,t,L):return f'<section class="p"><div><small>{v}</small><h2>{t}</h2>'+''.join(f'<p>{x}</p>' for x in L)+f'</div><figure><img src="{u(n)}"></figure></section>'
h=[f'''<section class="c"><h1>Projet d’école</h1><p>Léogâne, terrain de 30 × 22 m (660 m²)</p><div><figure><img src="{u(A+'1-vue-exterieure')}"><figcaption>Avec étage</figcaption></figure><figure><img src="{u(S+'1-vue-exterieure')}"><figcaption>Sans étage</figcaption></figure></div></section>''',
'''<section class="t"><h2>Deux versions, mêmes salles de classe</h2><table><tr><th></th><th>Avec étage</th><th>Sans étage</th></tr>
<tr><td>Classes de 51,3 m²</td><td><b>9</b></td><td><b>3</b></td></tr><tr><td>Niveaux</td><td>3 maternelles + 6 années fondamentales</td><td>3 maternelles</td></tr><tr><td>Places (25 par maternelle, 26 à 30 en fondamental)</td><td>231 à 255</td><td>75</td></tr><tr><td>Surface bâtie, murs compris</td><td>environ 610 m²</td><td>environ 250 m²</td></tr><tr><td>Toilettes des enfants</td><td>10 WC, 6 urinoirs, 12 lavabos</td><td>5 WC, 3 urinoirs, 6 lavabos</td></tr><tr><td>Escaliers</td><td>2</td><td>aucun</td></tr><tr><td>Préau couvert</td><td>non, galerie de 2 m</td><td>67 m²</td></tr></table>
<p>Dans les deux versions : direction, salle d’attente, salle de réunion, WC des professeurs, cour de récréation.</p></section>''',
grande(A+'1-vue-exterieure','Avec étage','9 classes, 231 à 255 places'),
page(A+'2-plan-rez-de-chaussee','Avec étage','Plan du rez‑de‑chaussée',['3 maternelles et la 1re année','Direction, attente et réunion près de l’entrée','WC des professeurs : porte sur la galerie']),
page(A+'3-coupe-3D-rez-de-chaussee','Avec étage','Rez‑de‑chaussée ouvert',['Toutes les classes donnent sur la galerie']),
page(A+'4-plan-etage','Avec étage','Plan de l’étage',['De la 2e à la 6e année','Toilettes au-dessus de celles du bas']),
page(A+'5-coupe-3D-etage','Avec étage','Étage ouvert',['Un escalier à chaque bout de la coursive']),
page(A+'6-galerie','Avec étage','Galerie',['2 m de large, à l’abri de la pluie']),
page(A+'7-deuxieme-escalier','Avec étage','Deuxième escalier',['1,40 m de large','Si l’un est bloqué, on sort par l’autre']),
page(A+'9-classe','Avec étage','Une classe',['7,00 × 7,33 m, soit 51,3 m²','2 portes de 1,20 m, 25 % de fenêtres au moins','25 enfants en maternelle, 26 à 30 en fondamental']),
grande(S+'1-vue-exterieure','Sans étage','3 classes de maternelle, 75 places'),
page(S+'2-plan','Sans étage','Plan',['3 maternelles','Mêmes bureaux et mêmes toilettes','Préau à la place de la 4e classe']),
page(S+'3-coupe-3D','Sans étage','École ouverte',['Tout est de plain-pied']),
page(S+'4-preau','Sans étage','Préau couvert',['67 m²','Jeux à l’ombre, repas, fêtes']),
page(S+'5-cour','Sans étage','Cour de récréation',['Sol souple et jeux']),
'''<section class="t f"><h2>À décider ensemble</h2><ol><li>Quelle version construire en premier ?</li><li>Combien de classes au total ? Au-delà de 6, il faut l’accord du ministère.</li><li>Faut-il des fondations prévues pour un étage plus tard ?</li></ol><p>Images de synthèse. Un ingénieur doit valider la structure, surtout contre les séismes, avant les travaux.</p><p>Visite 3D : <a href="https://ecole-maternelle-3d.vercel.app">ecole-maternelle-3d.vercel.app</a></p></section>''']
css='''@page{size:1600px 900px;margin:0}@font-face{font-family:Ar;src:url(file://%sfonts/archivo.woff2);font-weight:400 800}*{box-sizing:border-box;margin:0}body{font:30px/1.4 Ar;color:#1d1a17}
section{width:1600px;height:900px;break-after:page;overflow:hidden;position:relative;background:#fff}section:last-child{break-after:auto}img{display:block}h1{font-size:84px;line-height:1;font-weight:800}h2{font-size:46px;line-height:1.12;font-weight:800}a{color:#9a5624}
.c{padding:90px 80px}.c>p{margin:18px 0 60px;font-size:34px}.c div{display:grid;grid-template-columns:1fr 1fr;gap:40px}.c img{width:100%%;border-radius:12px}figcaption{margin-top:16px;font-weight:600}
.g img{width:1600px;height:900px;object-fit:cover;object-position:50%% 100%%}.g div{position:absolute;left:60px;top:56px;background:#fff;padding:24px 32px;border-radius:12px}
.p{display:grid;grid-template-columns:400px 1fr;gap:40px;padding:50px 50px 50px 60px;align-items:center}.p small{font-size:26px;color:#9a5624;font-weight:600}.p h2{margin:6px 0 26px}.p p{margin-top:16px;font-size:27px}.p figure{height:800px;display:grid;place-items:center}.p img{max-width:1050px;max-height:800px;border-radius:8px}
.t{padding:70px 100px}.t table{width:100%%;border-collapse:collapse;margin:36px 0 30px;font-size:28px}.t th{text-align:left;font-size:32px;padding:8px 0}.t td{border-top:2px solid #e2dcd4;padding:11px 20px 11px 0}.t td:first-child{color:#5f5850;width:34%%}.t p{font-size:26px;color:#5f5850}
.f{padding-top:150px}.f ol{margin:50px 0 70px;padding-left:44px;font-size:38px}.f li{margin-bottom:20px}.f p{margin-top:14px;max-width:1200px}'''%P
open('pres.html','w').write('<!doctype html><html lang="fr"><meta charset="utf-8"><title>Projet d’école, présentation</title><style>'+css+'</style>'+''.join(h))
