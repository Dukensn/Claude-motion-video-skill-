"""Donnees et mise en page communes aux documents du projet d'ecole."""
import os
ICI=os.path.dirname(os.path.abspath(__file__));PUB=os.path.join(ICI,'..','public')
OUT=os.environ.get('SORTIE',os.path.join(ICI,'sortie'));os.makedirs(OUT,exist_ok=True)
photo=lambda n:'file://'+os.path.abspath(os.path.join(PUB,'photos',n+'.jpg'))
A,S='avec-etage-','sans-etage-'
CSS='''@font-face{font-family:Ar;src:url(file://%s);font-weight:400 800}
*{box-sizing:border-box}body{font:11pt/1.45 Ar,Arial,sans-serif;color:#1d1a17;margin:0}
h1{font-size:25pt;line-height:1.08;font-weight:800;margin:0 0 3mm}h2{font-size:15.5pt;line-height:1.15;font-weight:800;margin:0 0 2.5mm}h3{font-size:11.5pt;font-weight:700;margin:5mm 0 1.5mm}
p{margin:0 0 2.2mm}ul,ol{margin:0 0 2mm;padding-left:5mm}li{margin-bottom:1mm}.sub{color:#5f5850;font-size:11.5pt;margin-bottom:5mm}.gris{color:#5f5850}.petit{font-size:8.8pt;color:#5f5850}
section{break-before:page}section:first-of-type{break-before:auto}
table{width:100%%;border-collapse:collapse;margin:1.5mm 0 3mm;font-size:10pt}th{text-align:left;font-weight:700;border-bottom:.5mm solid #1d1a17;padding:1.5mm 2mm 1.5mm 0;vertical-align:bottom}td{border-bottom:.2mm solid #d6cfc6;padding:1.6mm 2mm 1.6mm 0;vertical-align:top}tr{break-inside:avoid}
.n{text-align:right;padding-right:3mm;white-space:nowrap}th.n{white-space:normal}.tot td{font-weight:700;border-top:.4mm solid #1d1a17}.rempl td{height:8.4mm;vertical-align:middle}.rempl td+td{border-left:.2mm solid #d6cfc6;padding-left:2mm}.rempl th+th{padding-left:2mm}
.note{background:#f4efe8;border-radius:2mm;padding:3mm 4mm;margin:3mm 0;break-inside:avoid}.note p:last-child{margin:0}
.ln{height:8mm;border-bottom:.25mm solid #b9b0a5}.box{display:inline-block;margin:0 6mm 1mm 0}.box:before{content:"";display:inline-block;width:3.5mm;height:3.5mm;border:.35mm solid #1d1a17;border-radius:.6mm;margin-right:1.6mm;vertical-align:-.5mm}
.q{margin-bottom:4.5mm;break-inside:avoid}.q b{display:block;margin-bottom:1mm}.q i{font-style:normal;font-weight:400;color:#5f5850}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:6mm}figure{margin:0}img{display:block;max-width:100%%}figcaption{font-size:9pt;color:#5f5850;margin-top:1.2mm}.duo img{border-radius:1.5mm}
'''%os.path.abspath(os.path.join(PUB,'fonts','archivo.woff2'))
def t(cols,rows,num=(),cls='',tot=False,w=None):
    c=lambda i:' class="n"' if i in num else ''
    st=lambda i:f' style="width:{w[i]}"' if w and w[i] else ''
    h=''.join(f'<th{c(i)}{st(i)}>{x}</th>' for i,x in enumerate(cols))
    b=''.join(f'<tr{" class=tot" if tot and k==len(rows)-1 else ""}>'+''.join(f'<td{c(i)}>{x}</td>' for i,x in enumerate(r))+'</tr>' for k,r in enumerate(rows))
    return f'<table class="{cls}"><tr>{h}</tr>{b}</table>'
def vide(cols,labels,tot=None,w=None,num=()):
    n=len(cols)-1;r=[(l if isinstance(l,(list,tuple)) else [l]) for l in labels]
    if tot:r.append([tot])
    return t(cols,[list(x)+['']*(len(cols)-len(x)) for x in r],num,'rempl',bool(tot),w)
def q(titre,n=1,aide='',choix=()):
    return f'<div class="q"><b>{titre} <i>{aide}</i></b>'+''.join(f'<span class="box">{c}</span>' for c in choix)+'<div class="ln"></div>'*n+'</div>'
note=lambda x:f'<div class="note">{x}</div>'
def ecrire(nom,titre,corps,page='A4;margin:15mm 16mm 17mm',css=''):
    open(os.path.join(OUT,nom+'.html'),'w').write(f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>{titre}</title><style>@page{{size:{page}}}{CSS}{css}</style><body>{corps}</body></html>')
fr=lambda x,d=0:f'{x:,.{d}f}'.replace(',',' ').replace('.',',')
# ouverture des classes, version avec etage
NIV=['Maternelle 1 (3 ans)','Maternelle 2 (4 ans)','Maternelle 3 (5 ans)','1re année','2e année','3e année','4e année','5e année','6e année']
OUV=[1,1,1,1,2,3,4,5,6];CLASSES=[sum(o<=a for o in OUV) for a in range(1,7)]
