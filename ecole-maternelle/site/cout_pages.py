"""Pages « Combien ça coûte ? » et « Trouver l'argent ». Appele par pages.py."""
import sys,json
from base import *
sys.path.insert(0,os.path.join(RAC,'documents'))
import cout as C, finance_texte as T
DOC='/documents/'
src=lambda L:'<ul class="petit">'+''.join(f'<li><a href="{u}" rel="noopener">{n}</a>{" : "+x if x else ""}</li>' for n,u,x in L)+'</ul>'
data=json.dumps(C.donnees(),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
js=f'<script type="application/json" id="cout-data">{data}</script>'
rad=lambda k,l,op:f'<fieldset class="q"><legend>{l}</legend><div class="opts">'+''.join(f'<label><input type="radio" name="{k}" value="{v}"{" checked" if i==0 else ""}>{o}</label>' for i,(v,o) in enumerate(op))+'</div></fieldset>'
def prix(fam):
    h=''
    for k,(l,u,a,b,f,o) in C.PRIX.items():
        if f in fam:h+=f'<div class="ligne"><span><b style="font-weight:600">{l}</b><small>par {u} · {"de" if u!="%" else ""} {C.fr(a)} à {C.fr(b)} · {C.ORIG[o]}</small></span><input type="text" inputmode="decimal" data-n name="x.{k}" aria-label="{esc(l)}, votre prix" placeholder="Votre prix" autocomplete="off"></div>'.replace('par % · ','en % · ')
    return h
f1=rad('m','Que construit-on ?',[(m[0],m[1]) for m in C.MODES])+rad('d','Quelle monnaie ?',[('d','Dollars'),('g','Gourdes')])
f1+='<div id="cout" aria-live="polite"></div>'
f1+='<h2>Mettre les vrais prix de Léogâne</h2><p>Écrivez en gourdes les prix que vous trouvez à la quincaillerie ou auprès d’un boss. L’estimation change tout de suite.</p>'
f1+=note(f'<p><b>Commencez par ceux-ci :</b> {T.PREMIERS}. Ce sont eux qui changent le plus le total.</p>')
f1+=bloc('Les matériaux',prix(('mat',)))+bloc('Les ouvriers et l’entrepreneur',prix(('main','entr')))+bloc('Le matériel de chantier',prix(('outil',)))
page('/estimation.html','Combien ça coûte ? · Projet d’école, Léogâne','Une estimation du coût de l’école, avec les matériaux, la main-d’œuvre et le matériel.',f'''<h1>Combien ça coûte ?</h1>
<p class="chapo">Une estimation pour réfléchir et négocier. Ce n’est pas un devis.</p>
{js}<form data-cle="cout" data-titre="Projet d’école : estimation du coût" autocomplete="off"><div data-hors>{f1}</div></form>
<h2>Est-ce réaliste ?</h2><p>{T.REALISTE}</p>{t(['Projet réel ou source','Coût par classe'],T.REPERES)}
<h2>D’où viennent les prix ?</h2>{ul(*T.ORIGINE)}
{envoi('Envoyer l’estimation','WhatsApp s’ouvre avec l’estimation déjà écrite. Avant cela, rien ne quitte votre téléphone.')}
<p class="rang"><a class="bouton clair" href="{DOC}8-Estimation-du-cout.xlsx" download>Télécharger l’estimation Excel</a><a class="bouton clair" href="{DOC}8-Cout-et-financement.pdf" download>Version papier (PDF)</a></p>
<h3>Sources</h3>{src(T.SRC_COUT)}<p class="petit">Consultées en décembre 2026, à travers des résumés de recherche. À vérifier avant de décider.</p>''',('/financer.html','Trouver l’argent'),js=['cout.js'])
# ---------------------------------------------------------------- financer
b='';sec('Les caisses de Léogâne')
b+='<h2 id="ordre">L’ordre proposé</h2>'+t(['Ordre et moyen','Risque','Pour payer quoi'],T.ORDRE)+q('Êtes-vous d’accord avec cet ordre ? Que changeriez-vous ?',lignes=2)
b+='<h2>Les caisses de Léogâne</h2>'+''.join(f'<h3>{n}</h3>{ul(*l)}' for n,l in T.CAISSES)+f'<p>{T.CONDITIONS}</p>'
b+=bloc('Comparer les caisses','<p>Posez les mêmes questions partout. Demandez les réponses par écrit.</p>'+vide(['Question','CLEF','KEPOMEK','Autre'],T.QUESTIONS,mini=110))
sec('Calculer un prêt')
b+='<h2 id="pret">Calculer un prêt</h2><p>Écrivez ce que la caisse vous propose.</p><div data-hors>'+''.join(f'<div class="ligne"><label for="{k}">{l}<small>{a}</small></label><input type="text" id="{k}" name="{k}" inputmode="decimal" data-n placeholder="{p}" autocomplete="off"></div>' for k,l,a,p in [('pm','Somme empruntée','En gourdes','Exemple : 1 000 000'),('pt','Intérêt par mois, en %','Demandez s’il est dégressif','Exemple : 2,5'),('pn','Nombre de mois','','Exemple : 24'),('pe','Élèves qui paient','','Exemple : 60')])+'<div id="pret-r" aria-live="polite"></div></div>'
b+='<h3>Exemple : 1 000 000 de gourdes sur 24 mois</h3>'+t(['Intérêt','Par mois','Prix du prêt'],T.PRETS)+f'<p>{T.PRETS_DIT}</p>'
b+='<h2>Les dons et les aides</h2><p>'+T.AIDES_DIT+'</p>'+''.join(bloc(n,ul(*l)) for n,l in T.AIDES)
sec('Nos limites')
b+='<h2 id="regles">Sept règles pour ne pas tomber</h2><ol>'+''.join(f'<li>{x}</li>' for x in T.REGLES)+'</ol>'
b+=q('Quelle somme pouvons-nous perdre sans mettre la famille en danger ?')+q('Quelle est la plus grande somme que l’école peut rembourser par mois ?')
sec('Par quoi commencer')
b+='<h2>Par quoi commencer</h2>'+vide(['Action','Qui ?','Pour quand ?'],T.ACTIONS)
page('/financer.html','Trouver l’argent · Projet d’école, Léogâne','Financer l’école sans trop de risque : épargne, diaspora, dons, caisses populaires de Léogâne.',f'''<h1>Trouver l’argent sans trop de risque</h1>
<p class="chapo">{T.CHAPO}</p>{note(f'<p><b>Pourquoi pas tout avec un prêt ?</b> {T.EXEMPLE}</p>')}'''+form('financer','Projet d’école : trouver l’argent',b)+envoi()+f'<p class="rang"><a class="bouton clair" href="{DOC}8-Cout-et-financement.pdf" download>Version papier (PDF)</a></p><h3>Sources</h3>{src(T.SRC_FIN)}<p class="petit">Consultées en décembre 2026, à travers des résumés de recherche. Les adresses, les numéros et les conditions peuvent avoir changé.</p>',('/calculateur.html','Ouvrir le calculateur'),js=['cout.js'])
