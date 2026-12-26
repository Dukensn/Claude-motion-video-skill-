"""Outils communs aux pages du site : menu, tableaux, champs. Voir pages.py."""
import os,re,html,unicodedata
ICI=os.path.dirname(os.path.abspath(__file__));RAC=os.path.join(ICI,'..');PUB=os.path.join(RAC,'public')
MENU=[('/','Accueil',''),('/plans.html','Plans','bleu'),('/visite/index.html','Visite 3D','vert'),('/formulaire.html','Formulaire','rouge'),('/calculateur.html','Calculateur','jaune'),('/estimation.html','Coût','jaune'),('/financer.html','Financer','jaune'),('/argent.html','Argent','jaune'),('/ecole.html','École','vert'),('/construction.html','Construction','bois'),('/documents.html','Documents','')]
esc=lambda x:html.escape(re.sub('<[^>]+>','',x),quote=True)
slug=lambda x:re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFD',re.sub('<[^>]+>','',x).lower()).encode('ascii','ignore').decode()).strip('-')[:40]
def page(url,titre,desc,corps,suite=None,etroit=True,js=(),tete=''):
    m=''.join(f'<a href="{u}"{" class="+c if c else ""}{" aria-current=page" if u==url else ""}>{n}</a>' for u,n,c in MENU)
    s=f'<nav class="suite" aria-label="Suite"><a class="bouton clair" href="/">Accueil</a><a class="bouton" href="{suite[0]}">{suite[1]}</a></nav>' if suite else ''
    h=f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ffffff">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://ecole-maternelle-3d.vercel.app/photos/avec-etage-1-vue-exterieure.jpg">
<link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
{tete}<link rel="stylesheet" href="/site.css">
</head>
<body>
<header class="haut"><div><a class="nom" href="/">Projet d’école</a><button id="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav" aria-label="Pages">{m}</nav></div></header>
<main{' class="etroit"' if etroit else ''}>
{corps}
{s}
</main>
<footer class="bas-page"><p>Projet d’école à Léogâne, terrain de 30 × 22 m (660 m²). Images de synthèse : un ingénieur doit vérifier les plans et la structure avant les travaux.</p></footer>
<script src="/site.js"></script>{''.join(f'<script src="/{j}"></script>' for j in js)}
</body>
</html>
'''
    open(os.path.join(RAC if url=='/' else PUB,'index.html' if url=='/' else url[1:]),'w').write(h)
# ---------------------------------------------------------------- champs
SEC=[''];VU={}
def sec(t):SEC[0]=t
def nom(*a):
    n='.'.join(slug(x) for x in (SEC[0],)+a if x);VU[n]=VU.get(n,0)+1
    return n if VU[n]==1 else f'{n}.{VU[n]}'
def at(r,c='',num=''):return f' data-s="{esc(SEC[0])}" data-r="{esc(r)}"'+(f' data-c="{esc(c)}"' if c else '')+(f' data-num="{num}"' if num else '')
def champ(r,c='',n=False,choix=None,num=''):
    a=f'name="{nom(r,c)}"{at(r,c,num)} aria-label="{esc(r+(", "+c if c else ""))}"'
    if choix:return f'<select {a}><option value=""></option>'+''.join(f'<option>{x}</option>' for x in choix)+'</select>'
    return f'<input type="text" {a}'+(' inputmode="decimal" data-n' if n else '')+' autocomplete="off">'
def coche(r,c,mot='Oui'):return f'<label class="coche"><input type="checkbox" name="{nom(r,c)}"{at(r,c)} data-v="{mot.lower()}">{mot}</label>'
def q(t,aide='',choix=(),lignes=1,multi=False,num='',court=False,label=None):
    r=label or t;i=f' <i>{aide}</i>' if aide else '';o=''
    if choix:
        n=nom(r);o='<div class="opts">'+''.join(f'<label><input type="{"checkbox" if multi else "radio"}" name="{n+"."+slug(c) if multi else n}"{at(r,"",num)} '+(f'data-v="{esc(c)}"' if multi else f'value="{esc(c)}"')+f'>{c}</label>' for c in choix)+'</div>'
        z=f'<textarea rows="{lignes}" name="{nom(r,"texte")}"{at(r,"",num)} aria-label="{esc(r)}, votre réponse" placeholder="Vous pouvez écrire ici"></textarea>' if lignes else ''
        return f'<fieldset class="q"><legend>{t}{i}</legend>{o}{z}</fieldset>'
    n=nom(r);d='q-'+n.replace('.','-')
    z=f'<input type="text" id="{d}" name="{n}"{at(r,"",num)}>' if court else f'<textarea id="{d}" rows="{lignes}" name="{n}"{at(r,"",num)}></textarea>'
    return f'<div class="q"><label class="t" for="{d}">{t}{i}</label>{z}</div>'
def t(cols,rows):
    c=lambda i,x:f'<td{f""" data-l="{esc(cols[i])}" """.rstrip() if i and cols[i] else ""}>{x}</td>'
    return '<table class="fiche"><tr>'+''.join(f'<th scope="col">{x}</th>' for x in cols)+'</tr>'+''.join('<tr>'+''.join(c(i,x) for i,x in enumerate(r))+'</tr>' for r in rows)+'</table>'
def vide(cols,rows,num=(),sel={},oui=(),mini=140,tot=None,tcols=(),extra=()):
    """Tableau a remplir : '' = champ ; premiere colonne = libelle (ou champ si vide)."""
    h=f'<table class="fiche rempl{"" if mini else " serre"}" style="--min:{mini}px"'+(f' data-tot="{tot[0]}"' if tot else '')+'><tr>'+''.join(f'<th scope="col">{x}</th>' for x in cols)+'</tr>'
    for k,l in enumerate(rows):
        l=list(l) if isinstance(l,(list,tuple)) else [l];lib=l[0] or f'{cols[0]} {k+1}';h+='<tr>'
        for i,col in enumerate(cols):
            v=l[i] if i<len(l) else ''
            if v and i in oui:v=''
            if not v:v=coche(lib,col) if i in oui else champ(lib,'' if i==0 else col,i in num,sel.get(i))
            h+=f'<td{f""" data-l="{esc(col)}" """.rstrip() if i else ""}>{v}</td>'
        h+='</tr>'
    for f,lab in (tot[1] if tot else ()):
        h+='<tr class="tot"><td>'+lab+'</td>'+''.join(f'<td data-l="{esc(c)}">'+(f'<output data-col="{i}" data-f="{f}"></output>' if i in tcols else '')+'</td>' for i,c in enumerate(cols) if i)+'</tr>'
    return h+'</table>'
note=lambda x:f'<div class="note">{x}</div>'
ul=lambda *a:'<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def bloc(titre,corps,ouvert=False,i=None):return f'<details class="bloc" id="{i or slug(titre)}"{" open" if ouvert else ""}><summary>{titre}</summary><div>{corps}</div></details>'
def envoi(titre='Envoyer vos réponses',txt='Vos réponses restent sur cet appareil. Personne ne les voit tant que vous ne les envoyez pas.'):
    return f'<section class="envoi"><h2>{titre}</h2><p>{txt}</p><div class="rang"><button class="bouton" type="button" id="wa">Envoyer par WhatsApp</button><button class="bouton clair" type="button" id="copier">Copier le texte</button><button class="bouton clair" type="button" id="imprimer">Imprimer ou garder en PDF</button></div><p class="dit" role="status"></p><button class="lien" type="button" id="effacer">Effacer mes réponses</button></section>'
form=lambda cle,titre,corps:f'<form data-cle="{cle}" data-titre="{esc(titre)}" autocomplete="off">{corps}</form>'
def taille(n):
    from PIL import Image
    with Image.open(os.path.join(PUB,'photos',n)) as i:return i.size
def vue(n,titre,sous='',alt=None,tot=True):
    w,h=taille(n+'.jpg');p=f'/photos/petit/{n}.jpg'
    return f'<a class="vue" href="/photos/{n}.jpg" data-t="{esc(titre)}"><img {"loading=lazy " if tot else ""}src="{p}" width="{w}" height="{h}" alt="{esc(alt or titre)}">{titre}{f"<span>{sous}</span>" if sous else ""}</a>'
