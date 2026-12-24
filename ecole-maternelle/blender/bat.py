from core import *
import core as C
# repere batiment : x 0-22.8, y 4-22 ; decale de (1.2,-1.0) sur le terrain
P0,F0,F1=.15,.15,3.65;C0,C1=3.35,6.75;TOP=7.05
import os
ET=os.environ.get('VERS','etage')=='etage'   # version a etage (9 classes) ou plain-pied (3 classes + preau)
XE=28.95 if ET else 21.8   # bout de l'aile arriere
NB=4 if ET else 3
org(.5,-1.0)
def levels(z,g,up):
    grp(g);H=(C1 if up else C0)
    wz=(z+.9,z+2.6);W='stucco'
    # aile gauche
    ow=[(1.0,2.9,*wz),(4.5,6.5,*wz)]
    wall(W,'x',4,4.25,0,7.5,z,H,ow)
    for o in ow:window('x',4.02,4.2,*o)
    ow=[(5.0,6.9,*wz),(8.7,10.6,*wz),(12.3,13.7,z+1.7,z+2.45),(16.0,17.9,*wz),(19.0,20.9,*wz)]
    wall(W,'y',0,.25,4.25,22.33,z,H,ow)
    for o in ow:window('y',.03,.2,*o)
    # mur cote cour de l'aile gauche
    if up: ds=[(7.7,9.0),(9.95,11.25)];ws=[];gd=[]   # 2 portes de 1,20 m par classe
    else: ds=[(8.2,9.15)];ws=[(9.7,11.2,z+1.7,z+2.45)];gd=[(5.1,7.4,z,z+2.85)]
    ops=[(a,b,z,z+2.6) for a,b in ds]+ws+gd+[(11.95,14.3,z,z+2.75)]
    wall(W,'y',7.25,7.5,4.25,14.5,z,H,ops)
    for a,b in ds:door('y',7.27,7.48,a,b,z,plein=not up)
    for o in ws:window('y',7.3,7.46,*o,n=2)
    for a,b,_,_ in gd:
        c=7.4;t=.06;zt=z+2.85;zz=z+2.3
        for p,q,r,s in ((a,a+t,z,zt),(b-t,b,z,zt),(a,b,zt-t,zt),(a,b,zz,zz+.06),(a+.45,a+.45+t,z,zz),(b-.45-t,b-.45,z,zz),((a+b)/2-.05,(a+b)/2+.05,z,zz),(a,b,z,z+.08)):bx('alu','y',c-.05,c+.05,p,q,r,s)
        bx('verre','y',c-.006,c+.006,a+t,b-t,z+.05,zt-t)
        for e in(-.12,.12):beam('inox',(c+.1,(a+b)/2+e,z+.85),(c+.1,(a+b)/2+e,z+1.5),.03)
    # aile arriere
    ds=[(5.4,6.7)]+[(q+a,q+a+1.3) for q in(7.4,14.55,21.7)[:NB-1] for a in(.35,5.35)];ws=[(q+2.2,q+4.8,*wz) for q in(7.4,14.55,21.7)[:NB-1]]
    ops=[(a,b,z,z+2.6) for a,b in ds]+ws
    wall(W,'x',14.5,14.75,.25,XE-.25,z,H,ops)
    for a,b in ds:door('x',14.52,14.73,a,b,z)
    for o in ws:window('x',14.55,14.7,*o)
    ow=[(q+a,q+a+2.6,*wz) for q in(.25,7.4,14.55,21.7)[:NB] for a in(.6,3.8)]
    wall(W,'x',22.08,22.33,.25,XE-.25,z,H,ow)
    for o in ow:window('x',22.12,22.29,*o)
    ow=[(17.0,18.9,*wz)]
    wall(W,'y',XE-.25,XE,14.5,22.33,z,H,ow)
    for o in ow:window('y',XE-.2,XE-.03,*o)
    # cloisons
    # 2e sortie de la classe du coin : porte vers la classe voisine
    for x in(7.25,14.40,21.55)[:NB-1]:wall(W,'y',x,x+.15,14.75,22.08,z,H,[(20.4,21.7,z,z+2.15)] if x==7.25 else [])
    door('y',7.25,7.40,20.4,21.7,z,top=0)
    wall(W,'x',11.58,11.73,.25,7.25,z,H)
    wall(W,'y',5.10,5.25,11.73,14.5,z,H,[(12.2,13.2,z,z+2.15)])
    wall(W,'y',2.05,2.15,11.73,14.5,z,H,[(12.2,13.1,z,z+2.15)]);door('y',2.05,2.15,12.2,13.1,z,top=0,plein=True)   # espace garcons
    if not up:
        wall(W,'x',7.90,8.05,.25,7.25,z,H,[(3.9,4.8,z,z+2.15)]);door('x',7.9,8.05,3.9,4.8,z,top=0)
        wall(W,'y',3.65,3.80,4.25,7.90,z,H,[(6.6,7.5,z,z+2.15)]);door('y',3.65,3.8,6.6,7.5,z,top=0)
        wall(W,'y',4.90,5.05,8.05,11.58,z,H)
    # sols interieurs
    for a in((.25,4.25,7.25,11.58),(.25,11.73,7.25,14.5),*[(q,14.75,q+7.0,22.08) for q in(.25,7.4,14.55,21.7)[:NB]]):
        box('carrelage',a[0],a[1],z-.005,a[2],a[3],z+.012)
levels(F0,'rdc',0)
if ET:levels(F1,'r1',1)
grp('rdc')
# soubassement et galerie
box('dalle',-.02,3.98,0,7.52,22.35,.15);box('dalle',7.52,14.48,0,XE+.02,22.35,.15)
box('dalle',7.5,4.0,0,9.5,14.5,.15);box('dalle',9.5,12.5,0,XE,14.5,.15)
box('dalle',7.5,3.3,0,9.85,4.0,.15);box('dalle',9.5,4,0,9.85,7.3,.15);box('dalle',7.3,2.95,0,10.2,3.3,.075);box('dalle',9.85,4.65,0,10.2,7.3,.075)
prism('dalle',[(9.85,0),(9.85,.15),(11.75,.004),(11.75,0)],'y',3.3,4.6)   # rampe d'acces, pente 8 %
# poteaux
cols=[(9.2,7.5),(9.2,12.5),(14.3,12.5),(21.45,12.5)]+([(28.65,12.5)] if ET else [])
for x,y in cols:
    grp('rdc');box('beton',x,y,.15,x+.3,y+.3,C0)
    if ET:grp('r1');box('beton',x,y,F1,x+.3,y+.3,C1)
# dalle d'etage + auvent
if ET:
    grp('dalle1');box('beton',-.3,3.55,C0,9.55,14.5,F1-.006);box('beton',-.02,14.5,C0,XE+.02,22.35,F1-.006);box('beton',9.55,12.45,C0,XE+.05,14.5,F1-.006)
    box('plafond',.25,4.25,C0-.012,7.25,14.5,C0);box('plafond',.25,14.75,C0-.012,XE-.25,22.08,C0)
# cadre beton et bardage bois etage
ZB,ZC=(F1,C1) if ET else (.15,C0)
grp('r1' if ET else 'rdc')
box('beton',-.3,3.56,ZB-.006 if ET else 0,0.0,4.3,ZC)
zb,zt=ZB,ZC;YB=7.5 if ET else 5.04
def slats(ax,f,a0,a1,holes):
    n=int((a1-a0)/.088);st=(a1-a0)/n
    for i in range(n):
        a=a0+st*i+.012;b=a+.052;segs=[(zb,zt)]
        for h0,h1,z0,z1 in holes:
            if b>h0 and a<h1: segs=[(zb,z0),(z1,zt)]
        for r,s in segs: bx('bardage',ax,*( (f-.06,f) if ax=='x' else (f,f+.06)),a,b,r,s)
ho=[(.93,2.97,ZB+.83,ZB+2.67),(4.43,6.57,ZB+.83,ZB+2.67)]
wall('fondbois','x',3.96,4.0,0,7.54,zb,zt,[(h[0]+.03,h[1]-.03,h[2]+.03,h[3]-.03) for h in ho]);slats('x',3.96,0,7.58,ho)
box('fondbois',7.5,4.0,zb,7.54,YB,zt);slats('y',7.54,3.9,YB,[])
for h0,h1,z0,z1 in ho:
    for p,q,r,s in((h0,h1,z0-.03,z0+.03),(h0,h1,z1-.03,z1+.03),(h0-.03,h0+.03,z0,z1),(h1-.03,h1+.03,z0,z1)):bx('bardage','x',3.86,4.03,p,q,r,s)
if ET:
    # garde-corps
    z=F1
    rail((9.38,7.62,z),(9.38,10.95,z),1.3);rail((7.56,7.58,z),(9.38,7.58,z),1.3)
    rail((9.5,12.58,z),(27.15,12.58,z),1.3);rail((XE-.12,12.6,z),(XE-.12,14.5,z),1.3)
    # escalier : volee basse vers la rue, palier, volee haute le long de l'aile arriere
    grp('rdc');n=11;r=F1/22;g=.28;zp=n*r;xa,xb=12.3,13.8
    def flight(p0,d,z0,wa,wb,ax):
        pts=[];k=p0
        top=[(k,z0)]
        for i in range(n):
            top.append((k,z0+(i+1)*r))
            if i<n-1:k+=d*g;top.append((k,z0+(i+1)*r))
        e=k;top.append((e+d*.05,z0+n*r-.004));bot=[(e+d*.05,z0+n*r-.24),(p0+d*g*.6,max(0,z0-.02))]
        if z0==0:bot[-1]=(p0+d*g*1.1,0)
        prism('beton',top+bot,ax,wa,wb);return e
    flight(11.0-10*g,1,0,xa,xb,'x')
    box('beton',xa,11.02,zp-.2,xb,12.45,zp)
    flight(12.3,-1,zp,11.0,12.44,'y')
    box('stucco',xb-.15,8.9,0,xb-.002,12.44,.02)
    prism('stucco',[(9.0,0),(12.44,0),(12.44,zp-.2),(11.0,zp-.2),(8.95,.36)],'x',xb-.14,xb-.01)
    s0=11.0-10*g
    rail((xa+.05,s0+.05,r),(xa+.05,11.0,zp+.02),1.1);rail((xb-.05,s0+.05,r),(xb-.05,11.0,zp+.02),1.1)
    rail((xb-.05,11.0,zp),(xb-.05,12.4,zp),1.1);rail((xb-.05,12.4,zp),(xa,12.4,zp),1.1)
    rail((12.3,11.05,zp+.05),(9.5,11.05,F1),1.1);rail((12.3,12.4,zp+.05),(9.55,12.4,F1),1.1)
    # 2e escalier (secours) : bout droit de la coursive, droit, le long du mur de cloture
    ea,eb=27.2,28.6;y0=5.7;y1=y0+10*g;y2=9.7
    flight(y0,1,0,ea,eb,'x');box('beton',ea,y1+.02,zp-.2,eb,y2+.05,zp);flight(y2,1,zp,ea,eb,'x')
    for x in(ea+.01,eb-.14):prism('stucco',[(y0+.35,0),(y2+.9,0),(y2+.9,zp+.25),(y2+.25,zp-.2),(y1,zp-.2),(y0+.35,.03)],'x',x,x+.13)
    box('stucco',ea+.14,y2+.77,0,eb-.14,y2+.9,zp+.2)
    for x in(ea+.05,eb-.05):
        rail((x,y0+.05,r),(x,y1,zp+.02),1.1);rail((x,y1,zp),(x,y2,zp),1.1);rail((x,y2+.05,zp+r),(x,12.5,F1),1.1)
# toiture
grp('toit');T0=ZC;TOP=T0+.30
box('beton',-.3,3.55,T0,7.85,14.5,TOP);box('beton',7.85,7.2 if ET else 3.55,T0,9.6,14.5,TOP-.03);box('beton',-.05,14.5,T0,XE,22.38,TOP);box('beton',9.6,12.4,T0,XE+.25,14.5,TOP-.03);box('beton',XE,14.5,T0,XE+.25,22.38,TOP-.03)
box('plafond',.25,4.25,T0-.012,7.25,14.5,T0);box('plafond',.25,14.75,T0-.012,XE-.25,22.08,T0)
def para(x0,y0,x1,y1):
    box('stucco',x0,y0,TOP,x1,y1,TOP+.62)
    box('beton',x0-.03,y0-.03,TOP+.62,x1+.03,y1+.03,TOP+.69)
para(0,4.0,7.5,4.2);para(0,4.2,.2,22.13);para(7.3,4.2,7.5,14.7);para(0,22.13,XE,22.33);para(7.5,14.5,XE,14.7);para(XE-.2,14.7,XE,22.13)
box('dalle',.2,4.2,TOP,7.3,22.13,TOP+.06);box('dalle',7.3,14.7,TOP,XE-.2,22.13,TOP+.06)
# preau (plain-pied) : meme trame, une classe peut y etre construite plus tard
if not ET:
    grp('preau');xa,xb,ya,yb=22.05,28.95,12.5,22.33
    box('dalle',21.8,12.5,0,xb,yb,.12)
    for x in(xb-.3,):
        for y in(12.55,17.2,yb-.3):box('beton',x,y,.12,x+.3,y+.3,3.05)
    box('beton',xa+.05,12.35,3.05,xb+.15,yb+.05,3.27)
    for a in((xa+.05,12.35,xb+.15,12.5),(xa+.05,yb-.1,xb+.15,yb+.05),(xb,12.5,xb+.15,yb-.1)):box('beton',a[0],a[1],3.27,a[2],a[3],3.42)
    box('alu',xa+.1,12.55,2.9,xb,12.65,3.05)
    for y in(14.2,18.2):
        box('chene',xb-.55,y,.5,xb-.1,y+2.2,.56)
        for k in(y+.2,y+1.9):box('alu',xb-.5,k,.12,xb-.15,k+.05,.5)
# bancs de galerie
def bench(x,y,l,ax,g='rdc',z=.15):
    grp(g)
    for i in range(3):
        o=.02+i*.12;bx('chene',ax,(y if ax=='x' else x)+o,(y if ax=='x' else x)+o+.1,(x if ax=='x' else y),(x if ax=='x' else y)+l,z+.36,z+.39)
    for k in(.1,l-.15):
        bx('chene',ax,(y if ax=='x' else x)+.02,(y if ax=='x' else x)+.36,(x if ax=='x' else y)+k,(x if ax=='x' else y)+k+.05,z,z+.36)
    b=(y if ax=='x' else x)
    for i in range(2):bx('chene',ax,b,b+.03,(x if ax=='x' else y),(x if ax=='x' else y)+l,z+.5+i*.13,z+.6+i*.13)
    for k in(.1,l-.15):bx('chene',ax,b,b+.03,(x if ax=='x' else y)+k,(x if ax=='x' else y)+k+.05,z+.36,z+.75)
bench(7.53,9.75,1.5,'y');bench(17.4,14.02,1.8,'x')

for gz,g,zz in((('dalle1',0,C0),('toit',1,C1)) if ET else (('toit',0,C0),)):
    grp(gz)
    rooms=[(.25+7.15*i,14.75,7.25+7.15*i,22.08) for i in range(NB)]+([(.25,4.25,7.25,11.58)] if g else [(.25,4.25,3.65,7.9),(3.8,4.25,7.25,7.9),(.25,8.05,4.9,11.58),(5.05,8.05,7.25,11.58)])+[(.25,11.73,5.1,14.5),(5.25,11.73,7.25,14.5)]
    for x0,y0,x1,y1 in rooms:
        nx=max(1,round((x1-x0)/3.4));ny=max(1,round((y1-y0)/3.4))
        for i in range(nx):
            for j in range(ny):
                cx=x0+(x1-x0)*(i+.5)/nx;cy=y0+(y1-y0)*(j+.5)/ny;box('led',cx-.6,cy-.15,zz-.05,cx+.6,cy+.15,zz-.013)
