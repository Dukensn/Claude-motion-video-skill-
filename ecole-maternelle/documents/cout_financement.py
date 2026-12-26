"""Document 8 : le cout estime et le financement."""
import re
from commun import *
import cout as C, finance_texte as T
kd=lambda x:fr(round(x/C.DOLLAR/1000)*1000);kg=lambda x:fr(x/1e6,1)
S=lambda L,p,f:' à '.join(f(sum(p[i][h] for i in L)) for h in (0,1))
M={m[0]:C.mode(m[0]) for m in C.MODES};A24=range(24)
mid=lambda p:sum(x[0]+x[1] for x in p)/2
cols=['']+[m[1] for m in C.MODES]
W=['34%','22%','22%','22%']
h='<section><h1>Combien coûte l’école, et comment la payer ?</h1><div class="sub">Une estimation pour réfléchir et négocier. Ce n’est pas un devis.</div>'
h+=t(cols,[['Classes et places']+[f'{m[4]} classes, {m[3]} places' for m in C.MODES],['Coût probable, en dollars']+[S(A24,M[m[0]],kd) for m in C.MODES],['Coût probable, en millions de gourdes']+[S(A24,M[m[0]],kg) for m in C.MODES],['À chercher, avec la marge de 1,5']+[f'<b>{kd(mid(M[m[0]])*1.5)} dollars</b>' for m in C.MODES]],w=W)
h+='<p class="petit">La marge de 1,5 est calculée sur le milieu de l’estimation. 1 dollar = 130,80 gourdes. Le rez-de-chaussée seul a déjà les fondations et les escaliers pour l’étage.</p>'
h+='<h2>Combien pour chaque étape ?</h2><p>En milliers de dollars.</p>'+t(['Étape']+cols[1:],[[f'{i+1}. {n}']+[S(L,M[m[0]],lambda x:fr(x/C.DOLLAR/1000)) for m in C.MODES] for i,(n,L) in enumerate(C.ETAPES)]+[['Total']+[S(A24,M[m[0]],lambda x:fr(x/C.DOLLAR/1000)) for m in C.MODES]],tot=True,w=W)
r0,s0=mid(M['rdc']),mid(M['sans'])
h+=note(f'<p><b>À remarquer.</b> Le rez-de-chaussée de la version avec étage coûte environ {round((r0/s0-1)*100)} % de plus que l’école sans étage. Il donne une classe de plus et permet de monter un étage plus tard. L’école sans étage demande moins d’argent au départ, mais elle reste à 3 classes. Qu’est-ce qui compte le plus pour vous ?</p><div class="ln"></div><div class="ln"></div>')+'</section>'
h+='<section><h2>Chaque dépense</h2><p>En dollars. Cherchez les plus grandes : c’est là qu’il faut négocier.</p>'
c1=lambda x:fr(round(x/C.DOLLAR/100)*100)
h+=t(['Dépense']+cols[1:],[[n]+[S([i],M[m[0]],c1) if M[m[0]][i][1] else 'aucun' for m in C.MODES] for i,n in enumerate(C.POSTES[:-1])],w=W).replace('<table class=""','<table style="font-size:9.3pt"')+'<p class="petit">La réserve des premiers mois n’est pas comptée : elle dépend de vos salaires. Le calculateur la calcule.</p></section>'
h+='<section><h2>Est-ce réaliste ?</h2><p>'+T.REALISTE+'</p>'+t(['Projet réel ou source','Coût par classe'],T.REPERES,w=['70%','30%'])
h+='<h3>D’où viennent les prix ?</h3><ul>'+''.join(f'<li>{x}</li>' for x in T.ORIGINE)+'</ul></section>'
h+=f'<section><h2>Les vrais prix à relever à Léogâne</h2><p>Photocopiez cette page. Commencez par {T.PREMIERS} : ils changent le plus le total. Prix en gourdes.</p>'
h+=t(['Prix','Notre estimation','Origine','Prix vu','Où et quand ?'],[[f'{v[0]}, par {v[1]}' if v[1]!='%' else v[0]+', en %',f'{fr(v[2])} à {fr(v[3])}',C.ORIG[v[5]],'',''] for v in C.PRIX.values()],cls='rempl',w=['36%','18%','11%','14%','21%']).replace('<table','<table style="font-size:9pt"')
h+='</section><section><h2>Trouver l’argent sans trop de risque</h2><p>'+T.CHAPO+'</p>'+note(f'<p><b>Pourquoi pas tout avec un prêt ?</b> {T.EXEMPLE}</p>')
h+='<h3>L’ordre proposé</h3>'+t(['Ordre et moyen','Risque','Pour payer quoi'],T.ORDRE,w=['40%','25%','35%'])+q('Que changeriez-vous dans cet ordre ?',2)
h+='<h3>Sept règles pour ne pas tomber</h3><ol>'+''.join(f'<li>{x}</li>' for x in T.REGLES)+'</ol></section>'
h+='<section><h2>Les caisses populaires de Léogâne</h2><div class="duo">'+''.join(f'<div><h3 style="margin-top:0">{n}</h3><ul>'+''.join(f'<li>{x}</li>' for x in l)+'</ul></div>' for n,l in T.CAISSES)+f'</div><p>{T.CONDITIONS}</p>'
h+='<h3>Les questions à poser</h3>'+vide(['Question','CLEF','KEPOMEK','Autre'],T.QUESTIONS,w=['40%','20%','20%','20%'])
h+='<h3>Ce que coûte un prêt de 1 000 000 de gourdes sur 24 mois</h3>'+t(['Intérêt','Par mois','Prix du prêt'],T.PRETS,w=['56%','22%','22%'])+f'<p>{T.PRETS_DIT}</p></section>'
h+='<section><h2>Les dons et les aides</h2><p>'+T.AIDES_DIT+'</p>'+''.join(f'<div style="break-inside:avoid"><h3>{n}</h3><ul>'+''.join(f'<li>{x}</li>' for x in l)+'</ul></div>' for n,l in T.AIDES)+'</section>'
h+='<section><h2>Par quoi commencer</h2>'+vide(['Action','Qui ?','Pour quand ?'],T.ACTIONS,w=['60%','20%','20%'])
h+='<h3>Sources</h3><p class="petit">Consultées en décembre 2026, à travers des résumés de recherche. À vérifier avant de décider.</p><ul class="petit">'+''.join(f'<li>{n}{" : "+x if x else ""}. {re.sub("^https?://(www.)?","",u).split("/")[0]}</li>' for n,u,x in T.SRC_COUT+T.SRC_FIN)+'</ul></section>'
ecrire('8-Cout-et-financement','Projet d’école à Léogâne · Coût et financement',h)
