from PIL import Image,ImageDraw,ImageFont
import numpy as np
from math import *
F='/usr/share/fonts/opentype/inter/Inter-%s.otf'
fb=ImageFont.truetype(F%'Bold',23);fr=ImageFont.truetype(F%'Regular',21);ft=ImageFont.truetype(F%'Bold',38);fs=ImageFont.truetype(F%'Regular',24)
W,HH=1921,1081
p=np.array((50,-33,40.));t={'ec1':np.array((15.2,8.6,1.6)),'ec0':np.array((15.2,8.6,.6))}
def pj(n,X):
    d=t[n]-p;yaw=atan2(-d[0],d[1]);pit=atan2(d[2],hypot(d[0],d[1]));cy,sy,cp,sp=cos(yaw),sin(yaw),cos(pit),sin(pit)
    f=np.array([-sy*cp,cy*cp,sp]);r=np.array([cy,sy,0]);u=np.cross(r,f);q=np.array(X)-p;z=q@f;k=1980*W/1344
    return W/2+k*(q@r)/z,HH/2-k*(q@u)/z
# x,y repere batiment -> terrain (+1.2,-1)
B=lambda x,y,z:(x+.5,y-1,z)
C='51,3 m² · 26 à 30 élèves'
Z0,Z1=3.35,6.75;cx=lambda i:3.75+7.15*i
def rdc(NM,preau):
    L=[('Direction','12,4 m²',B(1.9,6.1,Z0),(30,300)),('Attente de la direction','12,6 m² · porte vitrée',B(5.5,6.1,Z0),(30,390)),('Réunion / professeurs','16,4 m²',B(2.5,9.8,Z0),(30,205)),('WC des professeurs','7,8 m² · porte sur la galerie',B(6.1,9.8,Z0),(200,105)),('Toilettes enfants','13,4 m² · 5 WC, 5 lavabos',B(2.7,13.1,Z0),(440,20)),('Cour de récréation','sol souple',(20.5,3.2,0),(1330,960))]
    P=[(960,20),(1270,75),(1500,165),(1600,265)]
    for i,n in enumerate(NM):L.append((n,C,B(cx(i),18.4,Z0),P[i]))
    if preau:L.append(('Préau couvert','67 m² · jeux à l’ombre, repas',B(25.5,17,3.4),(1540,265)))
    return L
ET=[('2e année fondamentale',C,B(3.75,7.9,Z1),(30,70)),('Toilettes enfants','13,4 m² · 5 WC, 5 lavabos',B(2.7,13.1,Z1),(300,-10)),('3e année',C,B(cx(0),18.4,Z1),(1010,-20+15)),('4e année',C,B(cx(1),18.4,Z1),(1290,50)),('5e année',C,B(cx(2),18.4,Z1),(1500,140)),('6e année',C,B(cx(3),18.4,Z1),(1600,240)),('Coursive','2 m de large',B(17,13.5,3.7),(1640,430)),('Escalier principal','1,50 m de large',B(13,9.6,1.0),(420,900)),('2e escalier (secours)','1,40 m de large',B(27.9,7.5,1.3),(1580,820))]
def go(n,L,title,out):
    im=Image.open(f'hd/{n}.png').convert('RGB').resize((W,HH));pad=110;c=Image.new('RGB',(W,HH+pad),'white');c.paste(im,(0,pad));d=ImageDraw.Draw(c)
    d.text((W/2,38),title[0],font=ft,fill='#1b1b1b',anchor='mm');d.text((W/2,82),title[1],font=fs,fill='#444',anchor='mm')
    for a,b,X,(x,y) in L:
        q=pj(n[-3:],X);q=(q[0],q[1]+pad);y+=pad;w=max(d.textlength(a,font=fb),d.textlength(b,font=fr))+28;h=66
        e=(min(max(q[0],x+12),x+w-12),y+h if q[1]>y+h else y)
        d.line([e,q],fill='#1b1b1b',width=3);d.ellipse([q[0]-7,q[1]-7,q[0]+7,q[1]+7],fill='#1b1b1b',outline='white',width=2)
        d.rounded_rectangle([x,y,x+w,y+h],8,fill='white',outline='#1b1b1b',width=2);d.text((x+14,y+7),a,font=fb,fill='#1b1b1b');d.text((x+14,y+35),b,font=fr,fill='#444')
    c.save(out,quality=92)
import sys
O='../nouveau/'
M=['Maternelle 1','Maternelle 2','Maternelle 3']
SOL='solo'
if 'plain' in sys.argv:go('plain_ec0',rdc(M,1),('Sans étage','3 classes de maternelle · 78 à 90 élèves · préau couvert'),O+'sans-etage-2-coupe-3D.jpg')
if 'etage' in sys.argv:
    go('etage_ec0',rdc(M+['1re année fondamentale'],0),('Avec étage : rez-de-chaussée','3 classes de maternelle + 1re année · direction, attente, réunion, toilettes'),O+'avec-etage-3-coupe-3D-rez-de-chaussee.jpg')
    go('etage_ec1',ET,('Avec étage : premier étage','2e à 6e année fondamentale · toilettes enfants'),O+'avec-etage-5-coupe-3D-etage.jpg')
