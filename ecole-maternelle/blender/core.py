import bpy,bmesh,math,random
from math import *
from mathutils import Vector,Matrix
from collections import defaultdict
R=random.Random(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
MATS={}
def mat(n,tex=None,scale=1.,col=None,rough=.7,metal=0,nor=None,nstr=.5,alpha=1,trans=0,emit=0,tint=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;p=nt.nodes['Principled BSDF']
    p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    if tex:
        t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'//T/{tex}.jpg' if 0 else f'{HERE}/T/{tex}.jpg',check_existing=True)
        nt.links.new(t.outputs[0],p.inputs['Base Color'])
        if nor:
            q=nt.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(f'{HERE}/A/tex/{nor}_nor.jpg',check_existing=True);q.image.colorspace_settings.name='Non-Color'
            nm=nt.nodes.new('ShaderNodeNormalMap');nm.inputs[0].default_value=nstr;nt.links.new(q.outputs[0],nm.inputs[1]);nt.links.new(nm.outputs[0],p.inputs['Normal'])
    elif col: p.inputs['Base Color'].default_value=(*[c**2.2 for c in col],1)
    if trans: p.inputs['Transmission Weight'].default_value=trans
    if alpha<1: p.inputs['Alpha'].default_value=alpha
    m['s']=scale;MATS[n]=m;return m
import os;HERE=os.path.dirname(os.path.abspath(__file__))
mat('stucco','stucco',2.5,nor='white_stucco',rough=.85,nstr=.35)
mat('beton','beton',2.8,nor='concrete_wall_008',rough=.8,nstr=.5)
mat('dalle','dalle',3,nor='brushed_concrete',rough=.75,nstr=.25)
mat('trottoir','trottoir',3,nor='concrete_pavement_02',rough=.85)
mat('paves','paves',2.2,nor='rectangular_paving',rough=.85)
mat('asphalte','asphalte',4,nor='clean_asphalt',rough=.9)
mat('herbe','herbe',3,nor='leafy_grass',rough=.95)
mat('chene','chene',2,nor='oak_wood_planks',rough=.55,nstr=.2)
mat('bardage','bardage',2.2,nor='wood_plank_wall',rough=.6,nstr=.3)
mat('carrelage','carrelage',2,nor='large_floor_tiles_02',rough=.35,nstr=.3)
mat('alu',col=(.20,.215,.235),rough=.42,metal=.3)
mat('inox',col=(.78,.80,.82),rough=.22,metal=1)
mat('verre',col=(.75,.80,.80),rough=.02,alpha=.28)
mat('fondbois',col=(.30,.19,.11),rough=.8)
mat('blanc',col=(.93,.93,.92),rough=.4)
mat('terre',col=(.27,.20,.14),rough=1)
mat('plafond',col=(.93,.925,.91),rough=.9)
mat('ligne',col=(.88,.88,.86),rough=.8)
mat('jaune',col=(.93,.70,.15),rough=.45);mat('rouge',col=(.80,.27,.22),rough=.5);mat('bleu',col=(.17,.45,.68),rough=.5);mat('vert',col=(.32,.62,.36),rough=.5)
mat('boisjeu',col=(.66,.45,.25),rough=.65);mat('tableau',col=(.12,.33,.24),rough=.6)
m_=mat('led',col=(1,1,1));m_.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.95,.87,1);m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=9
mat('fascia',col=(.18,.19,.2),rough=.6)
mat('sol',col=(.70,.71,.66),rough=1)
acc=defaultdict(lambda:[[],[],[]])   # verts, faces, uvs(par boucle)
OX=OY=0;GRP='site'
def org(x,y):
    global OX,OY;OX,OY=x,y
def grp(g):
    global GRP;GRP=g
def quadmesh(m,vs,fs,uvs=None,raw=False):
    V,F,U=acc[(GRP,m)];b=len(V);s=MATS[m]['s']
    P=[Vector(v) if raw else Vector((v[0]+OX,v[1]+OY,v[2])) for v in vs]
    V+=P
    for i,f in enumerate(fs):
        F.append([b+k for k in f])
        if uvs: U.append(uvs[i]);continue
        n=Vector((0,0,0))
        for k in range(1,len(f)-1): n+=(P[f[k]]-P[f[0]]).cross(P[f[k+1]]-P[f[0]])
        if m in('bardage','chene') and abs(n[2])<.5*n.length:
            hz=1 if abs(n[0])>abs(n[1]) else 0
            U.append([(P[k].z/s,P[k][hz]/s) for k in f]);continue
        ax=max(range(3),key=lambda k:abs(n[k]))
        U.append([((p.y,p.z) if ax==0 else (p.x,p.z) if ax==1 else (p.x,p.y)) and tuple(c/s for c in ((p.y,p.z) if ax==0 else (p.x,p.z) if ax==1 else (p.x,p.y))) for p in (P[k] for k in f)])
def box(m,x0,y0,z0,x1,y1,z1,rot=None):
    if x1<x0:x0,x1=x1,x0
    if y1<y0:y0,y1=y1,y0
    if z1<z0:z0,z1=z1,z0
    v=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    if rot:
        a,cx,cy=rot;v=[(cx+(x-cx)*cos(a)-(y-cy)*sin(a),cy+(x-cx)*sin(a)+(y-cy)*cos(a),z) for x,y,z in v]
    quadmesh(m,v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
def beam(m,a,b,w,h=None,up=(0,0,1)):
    a,b=Vector(a),Vector(b);h=h or w;d=(b-a).normalized();u=Vector(up)
    if abs(d.dot(u))>.99:u=Vector((0,1,0))
    r=d.cross(u).normalized()*w/2;t=r.cross(d).normalized()*h/2
    v=[a-r-t,a+r-t,a+r+t,a-r+t,b-r-t,b+r-t,b+r+t,b-r+t]
    quadmesh(m,v,[(0,1,2,3),(7,6,5,4),(1,0,4,5),(2,1,5,6),(3,2,6,7),(0,3,7,4)])
def prism(m,pts,ax,a0,a1):
    # polygone (u,v) extrude sur l'axe ax ('x' ou 'y' ou 'z')
    f={'x':lambda u,v,t:(t,u,v),'y':lambda u,v,t:(u,t,v),'z':lambda u,v,t:(u,v,t)}[ax];n=len(pts)
    ar=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n))
    if (ar>0)==(ax=='y'):pts=pts[::-1]
    v=[f(*p,a0) for p in pts]+[f(*p,a1) for p in pts]
    quadmesh(m,v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
def cyl(m,a,b,r0,r1=None,n=16):
    a,b=Vector(a),Vector(b);r1=r0 if r1 is None else r1;d=(b-a).normalized();u=d.cross(Vector((0,0,1)) if abs(d.z)<.9 else Vector((0,1,0))).normalized();w=d.cross(u)
    v=[a+(u*cos(2*pi*i/n)+w*sin(2*pi*i/n))*r0 for i in range(n)]+[b+(u*cos(2*pi*i/n)+w*sin(2*pi*i/n))*r1 for i in range(n)]
    quadmesh(m,v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))])
def wall(m,ax,f0,f1,a0,a1,z0,z1,ops=()):
    """mur sur l'axe ax ('x' : s'etend en x, epaisseur y f0-f1), ops=[(a,b,zb,zt)]"""
    def b(p,q,r,s):
        if q-p<1e-4 or s-r<1e-4:return
        box(m,p,f0,r,q,f1,s) if ax=='x' else box(m,f0,p,r,f1,q,s)
    if z1 in(3.35,6.75) and (z1>4 or 1):
        g=GRP;grp('coupe0' if z1<4 else 'coupe1');bx('fascia',ax,f0-.004,f1+.004,a0-.004,a1+.004,z1,z1+.02);grp(g)
    c=a0
    for (p,q,r,s) in sorted(o[:4] for o in ops):
        b(c,p,z0,z1);b(p,q,z0,r);b(p,q,s,z1);c=q
    b(c,a1,z0,z1)
def L(ax,f,a,z): return (a,f,z) if ax=='x' else (f,a,z)
def bx(m,ax,f0,f1,a0,a1,z0,z1):
    box(m,a0,f0,z0,a1,f1,z1) if ax=='x' else box(m,f0,a0,z0,f1,a1,z1)
def window(ax,f0,f1,a,b,z0,z1,n=3,sill='beton'):
    c=(f0+f1)/2;t=.055
    for p,q,r,s in ((a,a+t,z0,z1),(b-t,b,z0,z1),(a,b,z0,z0+t),(a,b,z1-t,z1)): bx('alu',ax,c-.045,c+.045,p,q,r,s)
    for i in range(1,n):
        k=a+(b-a)*i/n;bx('alu',ax,c-.04,c+.04,k-.032,k+.032,z0+t,z1-t)
    bx('verre',ax,c-.005,c+.005,a+t,b-t,z0+t,z1-t)
DOORS=[]
def door(ax,f0,f1,a,b,z0,h=2.15,top=.45,side=1,plein=False):
    DOORS.append((ax,(f0+f1)/2+(OY if ax=='x' else OX),(a+b)/2+(OX if ax=='x' else OY),z0))
    c=(f0+f1)/2;t=.05;z1=z0+h;zt=z1+top
    for p,q,r,s in ((a,a+t,z0,zt),(b-t,b,z0,zt),(a,b,zt-t,zt),(a,b,z1-.02,z1+.03)): bx('alu',ax,c-.06,c+.06,p,q,r,s)
    if top>.1:bx('verre',ax,c-.005,c+.005,a+t,b-t,z1+.03,zt-t)
    g0=a+t+.17 if side>0 else b-t-.17-.16;g1=g0+.16
    d=.022
    for p,q,r,s in ((a+t,g0,z0+.01,z1-.02),(g1,b-t,z0+.01,z1-.02),(g0,g1,z0+.01,z0+.75),(g0,g1,z1-.27,z1-.02)): bx('chene',ax,c-d,c+d,p,q,r,s)
    if plein:bx('chene',ax,c-d,c+d,g0,g1,z0+.74,z1-.26)
    else:bx('verre',ax,c-.005,c+.005,g0,g1,z0+.75,z1-.27)
    for e in(-1,1):
        k=(b-t-.09) if side>0 else (a+t+.09);bx('inox',ax,c+e*.03,c+e*.06,k-.06,k+.06,z0+1.02,z0+1.045)
def rail(p,q,h=1.05,m='alu',step=.115,posts=1.5,base=.09):
    p,q=Vector(p),Vector(q);d=q-p;Lh=Vector((d.x,d.y,0)).length;n=max(1,round(Lh/posts));up=Vector((0,0,1))
    beam(m,p+up*h,q+up*h,.05,.045);beam(m,p+up*base,q+up*base,.035,.03);beam(m,p+up*(h-.1),q+up*(h-.1),.03,.025)
    for i in range(n+1):
        k=p+d*i/n;beam(m,k,k+up*h,.045)
    k=int(Lh/step)
    for i in range(1,k):
        a=p+d*i/k;beam(m,a+up*base,a+up*(h-.1),.014)
def flush():
    out={}
    for (g,m),(V,F,U) in acc.items():
        me=bpy.data.meshes.new(f'{g}_{m}');me.from_pydata(V,[],F);uv=me.uv_layers.new(name='UVMap');i=0
        for f in U:
            for c in f: uv.data[i].uv=c;i+=1
        me.materials.append(MATS[m]);me.validate();me.update()
        o=bpy.data.objects.new(me.name,me);col(g).objects.link(o);out[(g,m)]=o
    acc.clear();return out
def col(n):
    c=bpy.data.collections.get(n)
    if not c:c=bpy.data.collections.new(n);S.collection.children.link(c)
    return c
