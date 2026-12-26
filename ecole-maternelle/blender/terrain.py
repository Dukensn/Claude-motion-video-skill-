from core import *
import core as C, json
org(0,0);grp('site')
cj=json.load(open(f'{HERE}/cour.json'))
# sols
box('herbe',.2,.2,-.05,29.8,21.8,.0)
mat('cour','cour',1,rough=.9)
nt=MATS['cour'].node_tree;q=nt.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(f'{HERE}/A/tex/rubberized_track_nor.jpg');q.image.colorspace_settings.name='Non-Color'
uvn=nt.nodes.new('ShaderNodeUVMap');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs[3].default_value=(14,9,1);nt.links.new(uvn.outputs[0],mp.inputs[0]);nt.links.new(mp.outputs[0],q.inputs[0])
nm=nt.nodes.new('ShaderNodeNormalMap');nm.inputs[0].default_value=.5;nt.links.new(q.outputs[0],nm.inputs[1]);nt.links.new(nm.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
def flat(m,pts,z,uv=None):
    quadmesh(m,[(x,y,z) for x,y in pts],[tuple(range(len(pts)))],[uv] if uv else None)
def curve(ps,n=8):
    o=[];N=len(ps)
    for i in range(N-1):
        p0,p1,p2,p3=ps[max(i-1,0)],ps[i],ps[i+1],ps[min(i+2,N-1)]
        for k in range(n):
            t=k/n;o.append(tuple(.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t**3) for j in(0,1)))
    return o+[ps[-1]]
flat('paves',[(8.4,.2),(29.8,.2),(29.8,11.6),(8.4,11.6)],.02)
edge=curve([(17.2,.3),(18.2,1.5),(18.0,2.5),(17.5,3.0),(17.9,2.95),(18.4,2.3),(18.6,1.6),(20.0,1.3),(24,1.15),(28.6,1.05)][:2]+[(18.6,2.6),(19.4,2.7),(19.6,1.9),(20.6,1.45),(24,1.2),(28.6,1.05)])
ie=next(i for i,p in enumerate(edge) if p[0]>18.4)
court=[(12.6,3.5),(18.3,3.0)]+edge[ie:]+[(28.6,9.5),(16.0,9.5),(15.8,6.3),(12.6,6.1)]
flat('cour',court,.032,[((x-10)/20,y/12) for x,y in court])
# massif avant droit, massif droit
flat('terre',[(16.9,.2)]+edge+[(29.8,1.05),(29.8,.2)],.05)
for a,b in zip(edge,edge[1:]):beam('beton',(*a,.07),(*b,.07),.14,.2)
YP=4.2 if __import__('os').environ.get('VERS','etage')=='etage' else 11.0
box('terre',28.7,1.05,0,29.8,YP,.06);box('beton',28.56,1.05,0,28.7,YP,.17);box('beton',28.56,YP,0,29.8,YP+.14,.17)
flat('terre',[(.2,.2),(8.0,.2),(8.0,3.0),(.2,3.0)],.03)
def bed(x0,y0,x1,y1,h=.32):
    t=.14;box('beton',x0,y0,0,x1,y0+t,h);box('beton',x0,y1-t,0,x1,y1,h);box('beton',x0,y0+t,0,x0+t,y1-t,h);box('beton',x1-t,y0+t,0,x1,y1-t,h);box('terre',x0+t,y0+t,0,x1-t,y1-t,h-.06)
bed(10.9,6.45,12.1,8.0);bed(11.0,9.0,13.35,11.3);bed(15.2,10.2,23.6,11.3)
# jardiniere ronde de l'arbre
ax,ay=21.4,8.55
for i in range(40):
    a,b=2*pi*i/40,2*pi*(i+1)/40;beam('beton',(ax+1.15*cos(a),ay+.95*sin(a),.15),(ax+1.15*cos(b),ay+.95*sin(b),.15),.15,.3)
flat('terre',[(ax+1.1*cos(2*pi*i/40),ay+.9*sin(2*pi*i/40)) for i in range(40)],.24)
# cloture
def mur(x0,y0,x1,y1):
    box('stucco',x0,y0,-.1,x1,y1,2.0);e=.04;box('beton',x0-e,y0-e,2.0,x1+e,y1+e,2.08)
mur(0,0,8.0,.2);mur(9.15,0,10.2,.3);mur(15.4,0,30,.2);mur(0,.2,.2,22);mur(29.8,.2,30,22);mur(.2,21.8,29.8,22)
# portillon + auvent
def gate(x0,x1,y,plein=.75,hmax=1.95):
    n=round((x1-x0)/1.25);
    for a,b,r,s in((x0,x0+.06,0.06,hmax),(x1-.06,x1,.06,hmax),(x0,x1,hmax-.06,hmax),(x0,x1,.06,.12),(x0,x1,plein,plein+.05)):box('alu',a,y-.03,r,b,y+.03,s)
    box('alu',x0,y-.012,.1,x1,y+.012,plein)
    for i in range(1,n):k=x0+(x1-x0)*i/n;box('alu',k-.03,y-.03,.06,k+.03,y+.03,plein)
    k=int((x1-x0)/.12)
    for i in range(1,k):q=x0+(x1-x0)*i/k;box('alu',q-.014,y-.014,plein,q+.014,y+.014,hmax-.05)
gate(8.0,9.15,.1);gate(10.2,15.4,.12)
k=(10.2+15.4)/2;box('alu',k-.05,.05,.05,k+.05,.17,1.98);box('alu',10.2,.02,.0,15.4,.2,.03)
box('beton',7.55,-.05,2.08,7.9,.25,2.42);box('beton',9.3,-.05,2.08,9.65,.25,2.42);box('beton',7.0,-.65,2.42,10.1,.95,2.6)
box('inox',9.35,-.02,1.25,9.47,0,1.45)
# trottoir, rue
box('trottoir',-60,-2.0,-.12,90,0,.0);box('beton',-60,-2.16,-.3,90,-2.0,.0)
box('asphalte',-60,-9.2,-.4,90,-2.16,-.15);box('beton',-60,-9.36,-.3,90,-9.2,.0);box('trottoir',-60,-11,-.12,90,-9.36,0)
for i in range(-10,18):box('ligne',i*5,-5.74,-.15,i*5+2.2,-5.62,-.146)
# jeux
def structure(x,y,a):
    c,s=cos(a),sin(a);T=lambda u,v,z:(x+u*c-v*s,y+u*s+v*c,z)
    for u in(-.6,.6):
        for v in(-.5,.5):cyl('boisjeu',T(u,v,0),T(u,v,2.15),.06,.055,10)
    quad=lambda m,u0,v0,u1,v1,z0,z1:beam(m,T((u0+u1)/2,v0,(z0+z1)/2),T((u0+u1)/2,v1,(z0+z1)/2),u1-u0,z1-z0)
    quad('boisjeu',-.62,-.52,.62,.52,1.05,1.12)
    for v in(-.5,.5):
        # arches jaunes
        for i in range(12):
            t0,t1=pi*i/12,pi*(i+1)/12;beam('jaune',T(.45*cos(t0),v,1.55+.45*sin(t0)),T(.45*cos(t1),v,1.55+.45*sin(t1)),.16,.06,up=(-s,c,0))
        for u in(-.5,.5):beam('jaune',T(u,v,1.12),T(u,v,1.6),.16,.05)
        beam('jaune',T(-.6,v,2.0),T(.6,v,2.0),.05,.12)
    # toboggan inox vers -v
    N=14;pr=None
    for i in range(N+1):
        t=i/N;z=1.1*(1-t)**1.05*(1 if t<.85 else 1)+.14;v=-.5-2.0*t
        if t>.85:z=max(.16,z)
        cur=(v,z)
        if pr:
            beam('inox',T(0,pr[0],pr[1]),T(0,cur[0],cur[1]),.46,.02)
            for e in(-.25,.25):beam('inox',T(e,pr[0],pr[1]+.07),T(e,cur[0],cur[1]+.07),.035,.18)
        pr=cur
    # escalier a droite, rampe a gauche
    for i in range(5):quad('boisjeu',.68+i*.25,-.42,.93+i*.25,.42,.9-i*.2,.95-i*.2)
    for v in(-.46,.46):
        beam('boisjeu',T(.6,v,.95),T(1.95,v,.05),.05,.16);beam('boisjeu',T(.6,v,1.85),T(1.95,v,.95),.05,.09);cyl('boisjeu',T(1.95,v,0),T(1.95,v,1.1),.05,.05,8)
        for i in range(1,8):u=.6+1.35*i/8;beam('boisjeu',T(u,v,.95-.9*i/8),T(u,v,1.85-.9*i/8),.07,.03,up=(c,s,0))
    beam('jaune',T(-.6,0,1.05),T(-2.0,0,.08),.7,.06)
    for v in(-.36,.36):beam('jaune',T(-.6,v,1.13),T(-2.0,v,.16),.05,.2)
structure(*(24.9,4.9),radians(14))
def grimp(x,y,a):
    c,s=cos(a),sin(a);T=lambda u,v,z:(x+u*c-v*s,y+u*s+v*c,z)
    for u,v,h in((-1,-.5,1.75),(-.1,-.5,2.0),(-.1,.5,2.0),(.9,.5,1.95),(.9,-.4,.95),(1.5,-.4,.8)):cyl('boisjeu',T(u,v,0),T(u,v,h),.06,.055,10)
    beam('jaune',T(-.95,-.5,1.3),T(-.15,-.5,1.3),.04,.75);cyl('rouge',T(-.55,-.55,1.3),T(-.55,-.45,1.3),.24,n=20);cyl('bleu',T(-.55,-.56,1.3),T(-.55,-.44,1.3),.14,n=20)
    beam('bleu',T(-.95,-.5,.45),T(-.15,-.5,.45),.04,.35)
    for z in(1.9,1.75):beam('boisjeu',T(-.1,.5,z),T(.9,.5,z),.05)
    for i in range(6):beam('ligne',T(0+.15*i,.5,.3),T(0+.15*i,.5,1.75),.02)
    for i in range(5):beam('ligne',T(-.1,.5,.4+.28*i),T(.9,.5,.4+.28*i),.02)
    beam('bleu',T(-.1,0,1.0),T(.9,0,1.0),.9,.05);beam('bleu',T(.9,0,1.0),T(2.0,-.2,.1),.5,.05)
    beam('boisjeu',T(.9,-.4,.6),T(1.5,-.4,.5),.05)
grimp(19.5,6.7,radians(8))
def ressort(x,y):
    p=None
    for i in range(41):
        a=i/40*2*pi*4;q=(x+.09*cos(a),y+.09*sin(a),.04+.36*i/40)
        if p:beam('inox',p,q,.025)
        p=q
    beam('jaune',(x-.5,y,.55),(x+.45,y,.55),.26,.3);beam('jaune',(x+.3,y,.7),(x+.55,y,.95),.2,.22)
    beam('bleu',(x-.45,y,.73),(x+.1,y,.73),.3,.05);beam('rouge',(x+.2,y-.25,.95),(x+.2,y+.25,.95),.035)
    for e in(-.35,.3):
        for v in(-.16,.16):cyl('fascia',(x+e,y+v-.02,.42),(x+e,y+v+.02,.42),.11,n=16)
ressort(26.3,7.6)
# mobilier
def table(x,y,z,m,l=1.2,w=.7,h=.52,seats=6,g='rdc'):
    grp(g);box(m,x-l/2,y-w/2,z+h-.03,x+l/2,y+w/2,z+h)
    for a in(-1,1):
        for b in(-1,1):cyl('blanc',(x+a*(l/2-.08),y+b*(w/2-.08),z),(x+a*(l/2-.08),y+b*(w/2-.08),z+h-.03),.02,n=8)
def chair(x,y,z,a,m,g='rdc',k=1.):
    grp(g);r=(a,x,y);s=.15*k;h=.30*k
    box(m,x-s,y-s,z+h,x+s,y+s,z+h+.025,r);box(m,x-s,y+s-.02,z+h+.1,x+s,y+s+.005,z+h+.3,r)
    for u in(-1,1):
        for v in(-1,1):box('blanc',x+u*(s-.02)-.011,y+v*(s-.02)-.011,z,x+u*(s-.02)+.011,y+v*(s-.02)+.011,z+(h if v<0 else h+.3),r)
def shelf(x0,y0,x1,y1,z,h,g):
    grp(g);box('chene',x0,y0,z,x1,y1,z+.04);box('chene',x0,y0,z+h-.03,x1,y1,z+h)
    lx=x1-x0>y1-y0;n=max(2,round(max(x1-x0,y1-y0)/.5))
    for i in range(n+1):
        k=i/n
        if lx:q=x0+(x1-x0-.025)*k;box('chene',q,y0,z,q+.025,y1,z+h)
        else:q=y0+(y1-y0-.025)*k;box('chene',x0,q,z,x1,q+.025,z+h)
    mid=max(1,round(h/.4))
    for i in range(1,mid):box('chene',x0,y0,z+h*i/mid,x1,y1,z+h*i/mid+.02)
    for i in range(n):
        for j in range(mid):
            if R.random()<.8:
                m=R.choice(['rouge','jaune','bleu','vert','blanc']);z0=z+h*j/mid+.03;hh=R.uniform(.12,.24)
                if lx:q=x0+(x1-x0)*i/n+.06;box(m,q,y0+.04,z0,q+R.uniform(.2,.34),y1-.04,z0+hh)
                else:q=y0+(y1-y0)*i/n+.06;box(m,x0+.04,q,z0,x1-.04,q+R.uniform(.2,.34),z0+hh)
def classe(x0,y0,x1,y1,z,g,n=26,vide=False,est=False,dy=2.2):
    """salle 7.33 x 7.00 : 5 tables de 6 places max"""
    grp(g)
    if vide:
        shelf(x0+.05,y0+3.0,x0+.42,y0+5.0,z,.8,g);return
    # tableau sur le mur plein, rangements bas en face
    e=1 if not est else -1;w=x0 if not est else x1;o=x1 if not est else x0;b0=y0+(dy if est else 2.2);b1=b0+2.8
    box('tableau',w+e*.01,b0,z+.75,w+e*.035,b1,z+1.85)
    for a,b,c,d in((b0-.05,b0,z+.7,z+1.9),(b1,b1+.05,z+.7,z+1.9),(b0-.05,b1+.05,z+.7,z+.75),(b0-.05,b1+.05,z+1.85,z+1.9)):box('chene',w+e*.01,a,c,w+e*.05,b,d)
    for u,v in((1.2,3.6),(4.0,6.2)):
        p,q=sorted((o-e*.4,o-e*.04));shelf(p,y0+u,q,y0+v,z,.85,g)
    cx=['jaune','rouge','bleu','vert','jaune'];k=0
    P=[(x0+2.6,y0+2.0),(x0+4.7,y0+2.0),(x0+2.6,y0+4.0),(x0+4.7,y0+4.0),(x0+4.7,y0+5.9)]
    for i,(a,b) in enumerate(P):
        table(a,b,z,cx[i],g=g)
        for s,ro in((-1,pi),(1,0)):
            for t in(-.38,0,.38):
                if k<n:chair(a+t,b+s*.52,z,ro,cx[i],g);k+=1
    grp(g)
    flat(R.choice(['bleu','vert']),[(OXY(x0+1.5+1.0*cos(2*pi*i/32)),y0+5.8+.85*sin(2*pi*i/32)) for i in range(32)],z+.018)
OXY=lambda v:v
import bat
org(.5,-1.0)
NV=((.15,'rdc'),(3.65,'r1')) if bat.ET else ((.15,'rdc'),)
for z,g in NV:
    for i in range(bat.NB):x=.25+7.15*i;classe(x,14.75,x+7.0,22.08,z+.012,g,26,est=(i==0))
if bat.ET:classe(.25,4.25,7.25,11.58,3.662,'r1',26,est=True,dy=.35)
def wc(x,y,z,g):
    grp(g);cyl('blanc',(x,y,z),(x,y,z+.27),.12,.16,20);cyl('blanc',(x,y,z+.27),(x,y,z+.31),.19,.19,24);box('blanc',x-.17,y+.12,z+.05,x+.17,y+.28,z+.62)
def lav(x,y,z,g,h=.55):
    grp(g);box('blanc',x-.2,y-.17,z+h-.13,x+.2,y+.17,z+h);cyl('inox',(x,y-.1,z+h),(x,y-.1,z+h+.16),.013,n=8);cyl('blanc',(x,y,z),(x,y,z+h-.1),.05,n=10)
for z,g in [(a+.012,n) for a,n in NV]:
    for i in range(5):
        # garcons : 2 cabines dans leur salle ; filles : 3 cabines fermees donnant sur les lavabos
        x=(.70,1.60,2.64,3.62,4.61)[i];l=.45 if i<2 else .49;t=1.6 if i<2 else 2.15;wc(x,14.18,z,g)
        if i in(1,3,4):grp(g);box('bleu' if i<2 else 'blanc',x-l-.02,13.35,z+(.12 if i<2 else .01),x-l+.02,14.5,z+t)
        grp(g);box('bleu' if i<2 else 'jaune',x-l+.02,13.33,z+(.12 if i<2 else .01),x+l-.02,13.36,z+t)
        if i>1:box('inox',x+l-.14,13.30,z+.8,x+l-.10,13.33,z+.95)
    for x in(.55,1.1,1.65):grp(g);box('blanc',x-.15,11.735,z+.3,x+.15,11.99,z+.85);box('bleu',x+.25,11.735,z+.3,x+.28,12.1,z+1.1)
    for x in(2.5,3.15,3.8,4.45,5.75,6.4):lav(x,11.93,z,g)
    grp(g);box('inox',2.3,11.735,z+.9,4.7,11.745,z+1.5);box('inox',5.5,11.735,z+.9,6.65,11.745,z+1.5)
# direction, attente, reunion, wc profs
z=.162;grp('rdc')
def desk(x,y,l,w,g='rdc'):
    grp(g);box('chene',x-l/2,y-w/2,z+.71,x+l/2,y+w/2,z+.75);box('blanc',x-l/2+.05,y-w/2+.05,z,x-l/2+.09,y+w/2-.05,z+.71);box('blanc',x+l/2-.09,y-w/2+.05,z,x+l/2-.05,y+w/2-.05,z+.71)
desk(1.9,6.3,1.5,.75);box('fascia',1.7,6.3,z+.75,2.2,6.33,z+1.1)
chair(1.9,5.55,z,pi,'fascia',k=1.45);chair(1.5,7.05,z,0,'bleu',k=1.45);chair(2.3,7.05,z,0,'bleu',k=1.45);shelf(.27,7.4,2.2,7.8,z,1.6,'rdc')
for i in range(4):chair(4.3+i*.6,4.62,z,pi,'bleu',k=1.45)
for i in range(3):chair(4.05,5.4+i*.55,z,pi/2,'bleu',k=1.45)
desk(6.1,7.2,1.3,.55)
grp('rdc');box('chene',1.3,9.3,z+.71,3.9,10.4,z+.75);[box('blanc',a,b,z,a+.06,b+.06,z+.71) for a in(1.4,3.74) for b in(9.4,10.24)]
for i in range(4):chair(1.65+i*.63,9.0,z,pi,'fascia',k=1.45);chair(1.65+i*.63,10.7,z,0,'fascia',k=1.45)
shelf(4.5,8.9,4.88,11.3,z,1.6,'rdc')
# WC profs : 2 cabines au fond, lavabo pres de la porte
wc(5.6,11.2,z,'rdc');wc(6.7,11.2,z,'rdc');lav(5.35,8.6,z,'rdc',.8);grp('rdc');box('blanc',6.13,10.1,z+.1,6.17,11.58,z+2.05)
for u,v in((5.05,5.3),(6.0,6.3),(7.0,7.25)):box('blanc',u,10.08,z+.1,v,10.12,z+2.05)
box('chene',5.3,10.085,z+.12,6.0,10.115,z+2.0);box('chene',6.3,10.085,z+.12,7.0,10.115,z+2.0)
org(0,0)
