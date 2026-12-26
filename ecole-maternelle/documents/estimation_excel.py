"""Estimation du cout dans Excel, avec formules : changer un prix change tout."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
import cout as C, finance_texte as T
OUT=os.environ['SORTIE']+'/8-Estimation-du-cout.xlsx';F='Arial';N='#,##0;-#,##0;"-"'
J=PatternFill('solid',fgColor='FFFF99');G=PatternFill('solid',fgColor='F4EFE8');li=Side(style='thin',color='D6CFC6');bk=Side(style='medium',color='1D1A17')
wb=Workbook();wb.remove(wb.active)
def sheet(n,w):
    s=wb.create_sheet(n);s.sheet_view.showGridLines=False
    for i,x in enumerate(w):s.column_dimensions[L(i+1)].width=x
    s.page_setup.orientation='landscape';s.page_setup.paperSize=9;s.page_setup.fitToWidth=1;s.page_setup.fitToHeight=0;s.sheet_properties.pageSetUpPr.fitToPage=True;return s
def c(s,a,v,b=0,sz=11,col='1D1A17',nf=None,fill=None,al=None,wrap=False):
    x=s[a];x.value=v;x.font=Font(name=F,bold=bool(b),size=sz,color=col)
    if nf:x.number_format=nf
    if fill:x.fill=fill
    x.alignment=Alignment(horizontal=al,vertical='center',wrap_text=wrap);return x
def inp(s,a,v=None,nf='#,##0.##'):x=c(s,a,v,col='0000FF',nf=nf,fill=J,al='right');x.border=Border(li,li,li,li)
def head(s,r,cols):
    for i,v in enumerate(cols):x=c(s,f'{L(i+1)}{r}',v,1,al='left' if i==0 else 'center',wrap=True);x.border=Border(bottom=bk)
def tot(s,r,n):
    for i in range(1,n+1):x=s.cell(r,i);x.font=Font(name=F,bold=True,size=11);x.border=Border(top=bk);x.fill=G
K=list(C.PRIX);R1=6;pr={k:R1+i for i,k in enumerate(K)}
s1=sheet('1 Résultat',[42,17,17,17,17,17,17]);s2=sheet('2 Prix',[44,16,14,14,16,14,14,14]);s3=sheet('3 Détail',[34,38,11,10,10,10,14,14]+[13]*6);s4=sheet('4 Recettes',[38]+[11]*len(K));s5=sheet('5 Prêt',[46,20,46])
# prix
c(s2,'A1','Les prix, en gourdes',1,16);c(s2,'A2','Écrivez le vrai prix dans la case jaune. S’il est vide, le calcul utilise la fourchette.',col='5F5850')
c(s2,'A3','Exemple (inventé) : ciment à 1 600 gourdes le sac, tapez 1600.',col='5F5850')
head(s2,5,['Prix','Unité','Bas','Haut','Votre prix','Origine','Utilisé, bas','Utilisé, haut'])
for k,r in pr.items():
    l,u,a,b,f,o=C.PRIX[k];c(s2,f'A{r}',l);c(s2,f'B{r}',u)
    for col,v in zip('CD',(a,b)):c(s2,f'{col}{r}',v,col='0000FF',nf=N,al='right')
    inp(s2,f'E{r}');c(s2,f'F{r}',C.ORIG[o],al='center')
    for col,z in zip('GH','CD'):c(s2,f'{col}{r}',f'=IF(E{r}="",{z}{r},E{r})',nf=N,al='right')
r=R1+len(K)+1;c(s2,f'A{r}','Gourdes pour 1 dollar',1);inp(s2,f'E{r}',C.DOLLAR);c(s2,f'F{r}','BRH, déc. 2026',col='5F5850');DOL=f"'2 Prix'!$E${r}";r+=1
c(s2,f'A{r}','Marge de sécurité',1);inp(s2,f'E{r}',1.5);c(s2,f'F{r}','votre choix',col='5F5850');MAR=f"'2 Prix'!$E${r}"
for x in T.ORIGINE:
    import re;r+=1
    if x==T.ORIGINE[0]:r+=1
    c(s2,f'A{r}',re.sub('<[^>]+>','',x),wrap=True,col='5F5850');s2.merge_cells(f'A{r}:H{r}');s2.row_dimensions[r].height=46
# recettes
nk=len(K);A1,Z1=L(2),L(1+nk);c(s4,'A1','Ce qu’il faut pour une unité de chaque ouvrage',1,16);c(s4,'A2','Moyennes de calcul, à corriger par l’ingénieur.',col='5F5850')
head(s4,5,['Ouvrage']+[C.PRIX[k][0].split(',')[0].split(' (')[0] for k in K]);s4.row_dimensions[5].height=62
for q,(rr,z) in enumerate(((3,'G'),(4,'H'))):
    c(s4,f'A{rr}','Prix utilisé, '+('bas' if q==0 else 'haut'))
    for i,k in enumerate(K):c(s4,f'{L(2+i)}{rr}',f"='2 Prix'!{z}{pr[k]}" if k!='frais' else 0,nf=N,al='right',col='008000')
# detail
c(s3,'A1','Le détail du calcul, en gourdes',1,16);c(s3,'A2','Quantités du plan × prix d’une unité, frais de l’entrepreneur compris dans la construction.',col='5F5850')
head(s3,5,['Dépense','Ouvrage','Unité','Quantité, rez-de-ch.','Quantité, étage','Quantité, sans étage','Prix unité, bas','Prix unité, haut','Rez-de-ch., bas','Rez-de-ch., haut','Étage, bas','Étage, haut','Sans étage, bas','Sans étage, haut']);s3.row_dimensions[5].height=48
FR={'G':f"'2 Prix'!$G${pr['frais']}",'H':f"'2 Prix'!$H${pr['frais']}"}
for i,(po,l,u,qq,rec) in enumerate(C.O):
    r=6+i;c(s3,f'A{r}',C.POSTES[po]);c(s3,f'B{r}',l);c(s3,f'C{r}',u);c(s4,f'A{r}',l)
    for col,v in zip('DEF',qq):c(s3,f'{col}{r}',v,col='0000FF',nf='#,##0.0;-#,##0.0;"-"',al='right')
    if isinstance(rec,dict):
        for k,n in rec.items():c(s4,f'{L(2+K.index(k))}{r}',n,col='0000FF',nf='0.00',al='right')
    for h,(col,rr) in enumerate((('G',3),('H',4))):
        base=f"SUMPRODUCT('4 Recettes'!${A1}{r}:${Z1}{r},'4 Recettes'!${A1}${rr}:${Z1}${rr})" if isinstance(rec,dict) else str(rec[h])
        c(s3,f'{col}{r}',f'={base}'+('' if po in C.HORS else f'*(1+{FR[col]}/100)'),nf=N,al='right')
    for j,qc in enumerate('DEF'):
        for h,uc in enumerate('GH'):c(s3,f'{L(9+2*j+h)}{r}',f'=${qc}{r}*${uc}{r}',nf=N,al='right')
E3=5+len(C.O);s3.freeze_panes='C6';s4.freeze_panes='B6';s2.freeze_panes='A6'
# resultat
c(s1,'A1','Combien coûte l’école ?',1,16);c(s1,'A2','Estimation pour réfléchir et négocier. Ce n’est pas un devis. Changez les prix dans la feuille 2.',col='5F5850')
c(s1,'A3','Monnaie');inp(s1,'B3','Dollars','@');dv=DataValidation(type='list',formula1='"Dollars,Gourdes"',allow_blank=False);s1.add_data_validation(dv);dv.add('B3')
head(s1,5,['Dépense','Sans étage, bas','Sans étage, haut','Rez-de-ch. seul, bas','Rez-de-ch. seul, haut','Avec étage complet, bas','Avec étage complet, haut']);s1.row_dimensions[5].height=48
SR={'B':'M','C':'N','D':'I','E':'J','F':'I,K','G':'J,L'};DV=f'IF($B$3="Dollars",{DOL},1)'
for i,n in enumerate(C.POSTES[:-1]):
    r=6+i;c(s1,f'A{r}',n)
    for col,z in SR.items():c(s1,f'{col}{r}','=('+'+'.join(f"SUMIFS('3 Détail'!${y}$6:${y}${E3},'3 Détail'!$A$6:$A${E3},$A{r})" for y in z.split(','))+f')/{DV}',nf=N,al='right')
e=5+len(C.POSTES)-1;r=e+1;c(s1,f'A{r}','Total')
for col in SR:c(s1,f'{col}{r}',f'=SUM({col}6:{col}{e})',nf=N,al='right')
tot(s1,r,7);c(s1,f'A{r+1}','À chercher : milieu × marge')
for a,b in ('BC','DE','FG'):c(s1,f'{b}{r+1}',f'=({a}{r}+{b}{r})/2*{MAR}',nf=N,al='right')
tot(s1,r+1,7);c(s1,f'A{r+2}','Coût d’une place')
for (a,b),m in zip(('BC','DE','FG'),C.MODES):
    for col in (a,b):c(s1,f'{col}{r+2}',f'={col}{r}/{m[3]}',nf=N,al='right')
c(s1,f'A{r+3}','Places comptées : 75 sans étage, 101 au rez-de-chaussée, 231 en tout. Réserve des premiers mois non comprise.',col='5F5850');s1.freeze_panes='B6'
# pret
c(s5,'A1','Calculer un prêt',1,16);c(s5,'A2','Écrivez l’offre de la caisse dans les cases jaunes. Intérêt dégressif.',col='5F5850')
for r,(l,v,nf,x) in enumerate([('Somme empruntée, en gourdes',1000000,N,'Exemple à remplacer'),('Intérêt par mois',.025,'0.00%','2,5 % : cité pour les caisses en 2012, à remplacer'),('Nombre de mois',24,N,'Exemple à remplacer'),('Élèves qui paient',None,N,'')],4):c(s5,f'A{r}',l);inp(s5,f'B{r}',v,nf);c(s5,f'C{r}',x,col='5F5850')
for r,(l,f) in enumerate([('À payer par mois','=IF(OR(B4="",B6=""),0,IF(N(B5)=0,B4/B6,-PMT(B5,B6,B4)))'),('Total rendu','=B9*B6'),('Prix du prêt','=B10-B4'),('Par élève et par mois','=IF(N(B7)=0,0,B9/B7)'),('Par élève, avec la moitié des élèves','=IF(N(B7)=0,0,B9/(B7/2))')],9):c(s5,f'A{r}',l,1);c(s5,f'B{r}',f,1,nf=N,al='right',fill=G)
wb.save(OUT)
