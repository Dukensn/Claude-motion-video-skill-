from PIL import Image,ImageDraw,ImageFont
import sys
F='/usr/share/fonts/opentype/inter/Inter-%s.otf';f=lambda n,s:ImageFont.truetype(F%n,s)
K=56.0;MX,MT,MB=150,215,120;K0=1360*1.4/34
def portes(up,nb):
    D=[('x',14.625,5.4,6.7,1)]+[('x',14.625,q+a,q+a+1.3,1) for q in(7.4,14.55,21.7)[:nb-1] for a in(.35,5.35)]+[('y',7.325,20.4,21.7,-1),('y',2.1,12.2,13.1,0),('y',5.175,12.2,13.2,0),('y',7.375,11.95,14.3,0)]
    D+=[('y',7.375,7.7,9.0,-1),('y',7.375,9.95,11.25,-1)] if up else [('y',7.375,8.2,9.15,-1),('y',7.375,5.1,7.4,2),('x',7.975,3.9,4.8,1),('y',3.725,6.6,7.5,-1)]
    F=[('x',22.2,q+a,q+a+2.6) for q in(.25,7.4,14.55,21.7)[:nb] for a in(.6,3.8)]+[('x',14.625,q+2.2,q+4.8) for q in(7.4,14.55,21.7)[:nb-1]]+([] if up else [('y',7.375,9.7,11.2)])+[('x',4.125,1,2.9),('x',4.125,4.5,6.5)]+[('y',.125,a,b) for a,b in((5,6.9),(8.7,10.6),(12.3,13.7),(16,17.9),(19,20.9))]+[('y',(28.95 if nb==4 else 21.8)-.125,17,18.9)]
    return D,F
def plan(src,out,titre,sous,L,cotes,up=0,nb=4):
    im=Image.open(f'hd/{src}.png').convert('RGB');k0=im.width/34
    # recadre le terrain (30 x 22 m) avec une bande de trottoir
    x0,y0=im.width/2-15*k0,im.height/2-11*k0
    c=im.crop((int(x0-.1*k0),int(y0-.1*k0),int(x0+30.1*k0),int(y0+23.6*k0))).resize((int(30.2*K),int(23.7*K)),3)
    W=int(30.2*K)+2*MX;H=int(23.7*K)+MT+MB;I=Image.new('RGB',(W,H),'white');I.paste(c,(MX,MT));d=ImageDraw.Draw(I)
    X=lambda x:MX+(x+.1)*K
    Y=lambda y:MT+(22.1-y)*K
    d.text((W/2,42),titre,font=f('Bold',46),fill='#1b1b1b',anchor='mm');d.text((W/2,94),sous,font=f('Regular',28),fill='#444',anchor='mm')
    D,Fe=portes(up,nb);bx=lambda x:X(x+.5);by=lambda y:Y(y-1)
    def r4(a,b,c_,e,col):d.rectangle([min(bx(a),bx(c_)),min(by(b),by(e)),max(bx(a),bx(c_)),max(by(b),by(e))],fill=col)
    for ax,f0,a,b in Fe:
        if ax=='x':r4(a,f0-.13,b,f0+.13,'#d8ecf5');d.line([(bx(a),by(f0)),(bx(b),by(f0))],fill='#3a7ea6',width=3)
        else:r4(f0-.13,a,f0+.13,b,'#d8ecf5');d.line([(bx(f0),by(a)),(bx(f0),by(b))],fill='#3a7ea6',width=3)
    for ax,f0,a,b,s_ in D:
        e=.13 if abs(f0-round(f0,2))<1 and f0 in(14.625,7.375) else .08
        if ax=='x':r4(a,f0-e,b,f0+e,'#f4f1ec')
        else:r4(f0-e,a,f0+e,b,'#f4f1ec')
        if s_==0:continue
        R=(b-a)*K;col='#a5602a'
        if s_==2:
            m=(a+b)/2;d.line([(bx(f0),by(a)),(bx(f0),by(b))],fill='#3a7ea6',width=4);continue
        if ax=='x':
            h=(bx(a),by(f0+e));d.line([h,(h[0],h[1]-R)],fill=col,width=6);d.arc([h[0]-R,h[1]-R,h[0]+R,h[1]+R],270,360,fill=col,width=3)
        else:
            h=(bx(f0-e),by(b));d.line([h,(h[0]-R,h[1])],fill=col,width=6);d.arc([h[0]-R,h[1]-R,h[0]+R,h[1]+R],90,180,fill=col,width=3)
    for n,a,x,y in L:
        ls=a.split('|');fb=f('Bold',25);fr=f('Regular',21);w=max([d.textlength(n,font=fb)]+[d.textlength(l,font=fr) for l in ls])+22;h=36+26*len(ls)
        d.rounded_rectangle([X(x)-w/2,Y(y)-h/2,X(x)+w/2,Y(y)+h/2],8,fill='white',outline='#1b1b1b',width=2)
        d.text((X(x),Y(y)-h/2+19),n,font=fb,fill='#1b1b1b',anchor='mm')
        for i,l in enumerate(ls):d.text((X(x),Y(y)-h/2+45+26*i),l,font=fr,fill='#333',anchor='mm')
    def fl(a,b,t,v=0):
        d.line([a,b],fill='#a5602a',width=3)
        for p in(a,b):
            q=((p[0]-9,p[1]+9),(p[0]+9,p[1]-9));d.line(q,fill='#a5602a',width=4)
        m=((a[0]+b[0])/2,(a[1]+b[1])/2);T=f('Bold',24);w=d.textlength(t,font=T)
        if v:
            z=Image.new('RGB',(int(w)+12,32),'white');ImageDraw.Draw(z).text((6,16),t,font=T,fill='#a5602a',anchor='lm');z=z.rotate(90,expand=True);I.paste(z,(int(m[0]-16),int(m[1]-z.height/2)))
        else:d.rectangle([m[0]-w/2-6,m[1]-16,m[0]+w/2+6,m[1]+16],fill='white');d.text(m,t,font=T,fill='#a5602a',anchor='mm')
    for a,b,t in cotes['h']:fl((X(a),MT-24),(X(b),MT-24),t)
    fl((X(0),MT-66),(X(30),MT-66),'Terrain : 30 m')
    for a,b,t in cotes['v']:fl((MX-26,Y(a)),(MX-26,Y(b)),t,1)
    fl((MX-86,Y(0)),(MX-86,Y(22)),'Terrain : 22 m',1)
    d.text((W/2,H-MB/2-22),'RUE',font=f('Bold',30),fill='#1b1b1b',anchor='mm');d.text((W/2,H-MB/2+20),'Terrain 660 m² · marron : portes · bleu : fenêtres · à valider par un ingénieur',font=f('Regular',22),fill='#555',anchor='mm')
    I.save(out,quality=92)
C='7,00 × 7,33 m|51,3 m²';cx=lambda i:.5+3.75+7.15*i;O='../nouveau/'
H=lambda n:{'h':[(.75+7.15*i,7.75+7.15*i,'7,00 m') for i in range(n)],'v':[(21.08,13.75,'7,33 m'),(13.5,3.25,'10,25 m')]}
B0=[('Direction','12,4 m²',2.35,5.3),('Attente','12,6 m²',6.0,5.3),('Réunion','16,4 m²',3.0,9.7),('WC profs','7,8 m²',6.62,9.85),('Garçons','toilettes',1.68,12.2),('Filles','toilettes',4.1,12.2),('Entrée','portail et portillon',12.6,.95),('Rampe','8 %',10.8,3.95),('Cour de récréation','sol souple',21,4.2),('Galerie','2 m',11.2,12.5)]
M=['Maternelle 1','Maternelle 2','Maternelle 3']
if 'etage' in sys.argv:
    E=[('Escalier 1','1,50 m',13.5,8.6),('Escalier 2','1,40 m',28.3,8.0)]
    plan('etage_pl0',O+'avec-etage-2-plan-rez-de-chaussee.jpg','Avec étage : plan du rez-de-chaussée','3 maternelles + 1re année · 101 à 105 places à ce niveau',[(n,C,cx(i),17.6) for i,n in enumerate(M+['1re année'])]+B0+E,H(4))
    plan('etage_pl1',O+'avec-etage-4-plan-etage.jpg','Avec étage : plan du premier étage','2e à 6e année · 130 à 150 places à ce niveau',[(n,C,cx(i),17.6) for i,n in enumerate(['3e année','4e année','5e année','6e année'])]+[('2e année','7,00 × 7,33 m|51,3 m²',4.25,6.9),('Garçons','toilettes',1.68,12.2),('Filles','toilettes',4.1,12.2),('Coursive','2 m',18.5,12.5),('Cour','en contrebas',21,4.2)]+E,H(4),1)
if 'plain' in sys.argv:
    plan('plain_pl0',O+'sans-etage-3-plan.jpg','Sans étage : plan','3 maternelles · 75 places',[(n,C,cx(i),17.6) for i,n in enumerate(M)]+B0+[('Préau couvert','environ 67 m²',26,17)],H(3),0,3)
