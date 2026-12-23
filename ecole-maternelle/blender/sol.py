# dessine le sol souple de la cour a partir des positions relevees sur l'image de reference
import numpy as np,json
from math import *
from PIL import Image,ImageDraw,ImageFilter
import fit
P=np.load('cam.npy')
def un(px,py):
    cy,sy=cos(P[3]),sin(P[3]);cp,sp=cos(P[4]),sin(P[4])
    f=np.array([-sy*cp,cy*cp,sp]);r=np.array([cy,sy,0]);u=np.cross(r,f)
    d=f+r*(px-672)/P[5]-u*(py-378)/P[5];t=-P[2]/d[2];p=P[:3]+d*t
    return p[0],p[1]
# repere image -> terrain reel : x 9.25..30.26 -> 10.7..29.8 ; y 0..25.47 -> 0..11.5
def mp(p):
    x,y=p;return 10.7+(x-9.25)*(19.1/21.0), y*(11.5/25.47)
if __name__=='__main__':
    X0,Y0,X1,Y1=10,0,30,12;K=170
    im=Image.new('RGB',((X1-X0)*K,(Y1-Y0)*K));d=ImageDraw.Draw(im)
    B=(214,176,122);G=(112,160,118);RR=(190,98,86);BL=(84,124,152)
    q=lambda x,y:((x-X0)*K,(Y1-y)*K)
    d.rectangle([0,0,*im.size],fill=B)
    info={}
    def pt(px,py):return mp(un(px,py))
    d.polygon([q(*pt(*p)) for p in [(812,464),(770,500),(800,520),(790,548),(860,566),(1000,590),(1150,604),(1240,560),(1215,520),(1205,480),(1100,470),(1000,470)]],fill=G)
    for name,px,py,rx,c in [('r1',716,470,35,RR),('v1',732,479,20,G),('r2',680,492,31,RR),('g',681,481,8,(150,140,120)),('b1',810,502,41,BL),('b2',1010,474,58,BL),('b2b',900,458,42,BL),('rg',903,485,72,RR),('be1',982,502,22,B),('b4',1000,508,18,BL),('be2',1130,505,45,B),('b3',1205,527,26,BL),('be3',1055,540,100,B),('rs',1095,565,122,RR),('be4',937,570,46,B),('b5',1185,592,18,BL)]:
        a=pt(px-rx,py);b=pt(px+rx,py);cx,cy=pt(px,py);rad=hypot(b[0]-a[0],0)/2
        o={'r1':(14.6,5.2),'v1':(15.4,4.75),'r2':(14.1,4.25),'g':(13.4,5.0)}.get(name);cx,cy=o or (cx,cy);info[name]=(cx,cy,rad);x,y=q(cx,cy);R=rad*K*.93;d.ellipse([x-R*1.05,y-R*.88,x+R*1.05,y+R*.88],fill=c)
    # marelle
    hx,hy=pt(890,530);W=(236,236,226)
    M=Image.new('RGBA',(int(4.2*K),int(1.5*K)),(0,0,0,0));e=ImageDraw.Draw(M);s=.52*K;m=.75*K;x=6
    cols=[(112,160,118),RR,RR,(222,170,80),BL,BL,(112,160,118),(222,170,80),RR,(112,160,118)]
    seq=[1,2,1,2,1,2,1];i=0
    for k,nn in enumerate(seq):
        for j in range(nn):
            y0=m-s/2 if nn==1 else m-s+j*s
            bb=[x,y0,x+s,y0+s]
            if k in(0,len(seq)-1): e.ellipse(bb,fill=cols[i%10],outline=W,width=9)
            else:e.rectangle(bb,fill=cols[i%10],outline=W,width=9)
            i+=1
        x+=s
    M=M.rotate(28,expand=True,resample=3);x,y=q(hx,hy);im.paste(M,(int(x-M.width/2),int(y-M.height/2)),M)
    rng=np.random.default_rng(1);a=np.asarray(im.filter(ImageFilter.GaussianBlur(1))).astype(float)
    n=rng.normal(0,1,a.shape[:2]);n=n*9;lo=np.asarray(Image.fromarray(rng.normal(128,40,(24,40)).clip(0,255).astype('uint8')).resize(im.size,3)).astype(float)-128
    a=a+n[...,None]+lo[...,None]*.09;Image.fromarray(a.clip(0,255).astype('uint8')).save('T/cour.jpg',quality=93)
    for n_,p in {'arbre':(985,455),'grimp':(890,484),'tobog':(1080,555),'ressort':(1130,495),'plantA':(790,548)}.items():info[n_]=pt(*p)
    json.dump(info,open('cour.json','w'));print({k:tuple(round(v,1) for v in w) for k,w in info.items()})
