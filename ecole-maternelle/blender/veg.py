from core import *
import glob
PL={}
def lib(k,names,rename=None):
    with bpy.data.libraries.load(f'{HERE}/A/{k}/{k}.blend') as (a,b): b.objects=[n for n in a.objects if n in names]
    for o in b.objects:
        o.location=(0,0,0);o.modifiers.clear() if k!='x' else 0;PL[o.name]=o.data
lib('tree_small_02',['tree_small_02_LOD0'])
lib('jacaranda_tree',['jacaranda_tree_LOD1'])
lib('island_tree_02',['island_tree_02_LOD1'])
lib('searsia_lucida',[f'searsia_lucida_{c}_LOD2' for c in'abcdef'])
lib('didelta_spinosa',[f'didelta_spinosa_{c}_LOD2' for c in('small','medium','large')])
lib('shrub_04',[f'shrub_04_{c}_LOD0' for c in'abcd'])
lib('fern_02',['fern_02_a','fern_02_b','fern_02_c'])
lib('anthurium_botany_01',['anthurium_botany_01_a','anthurium_botany_01_b','anthurium_botany_01_c'])
lib('calathea_orbifolia_01',['calathea_orbifolia_01_a','calathea_orbifolia_01_b'])
lib('periwinkle_plant',['periwinkle_plant_01_LOD1','periwinkle_plant_02_LOD1'])
lib('pachira_aquatica_01',['pachira_aquatica_01_leaves_c','pachira_aquatica_01_leaves_d'])
lib('grass_medium_01',[f'grass_medium_01_{c}_LOD1' for c in('large_a','large_b','mid_a','mid_b','tall_a')])
from mathutils import Matrix as _M
for _n,_m in PL.items():
    if 'didelta' in _n and len(_m.vertices):
        _a=sum(p.co.x for p in _m.vertices)/len(_m.vertices);_b=sum(p.co.y for p in _m.vertices)/len(_m.vertices);_m.transform(_M.Translation((-_a,-_b,0)))
def put(n,x,y,z,s,a=None,g='veg',tilt=0,sz=1):
    o=bpy.data.objects.new(n,PL[n]);o.location=(x,y,z);o.rotation_euler=(R.uniform(-tilt,tilt),R.uniform(-tilt,tilt),R.uniform(0,2*pi) if a is None else a);o.scale=(s,s,s*sz);col(g).objects.link(o);return o
# reglage des couleurs : verts plus francs et lumineux
def tune(m,h,sat,val,tint=None):
    m=bpy.data.materials.get(m)
    if not m:return
    nt=m.node_tree;p=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if not p or not p.inputs['Base Color'].links:return
    l=p.inputs['Base Color'].links[0].from_socket;n=nt.nodes.new('ShaderNodeHueSaturation');n.inputs['Hue'].default_value=h;n.inputs['Saturation'].default_value=sat;n.inputs['Value'].default_value=val
    nt.links.new(l,n.inputs['Color']);nt.links.new(n.outputs[0],p.inputs['Base Color'])
for m,h,s,v in(('tree_small_02_leaves',.485,1.15,1.7),('jacaranda_tree_leaves',.48,1.1,1.35),('searsia_lucida_leaves',.48,1.15,1.9),('didelta_spinosa',.5,1.0,1.1),('shrub_04',.49,1.1,1.5),('fern_02',.49,1.1,1.6),('anthurium_botany_01',.49,1.05,1.8),('calathea_orbifolia_01',.5,1.1,1.6),('pachira_aquatica_01_leaves',.49,1.1,1.8),('grass_medium_01',.485,1.05,1.4),('island_tree_02_leaves',.49,1.1,1.5)):tune(m,h,s,v)
def leafmat(n,c1,c2):
    m=mat(n,col=c1,rough=.45);nt=m.node_tree;p=nt.nodes['Principled BSDF'];ns=nt.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=1.3;r=nt.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.68
    for e,c in zip(r.color_ramp.elements,(c1,c2)):e.color=(*[k**2.2 for k in c],1)
    nt.links.new(ns.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],p.inputs['Base Color'])
    t=nt.nodes.new('ShaderNodeBsdfTranslucent');mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.3;nt.links.new(r.outputs[0],t.inputs[0]);nt.links.new(p.outputs[0],mx.inputs[1]);nt.links.new(t.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0]);return m
leafmat('palme',(.34,.45,.16),(.50,.56,.24));leafmat('banane',(.36,.56,.18),(.52,.70,.28));mat('stipe',col=(.50,.44,.36),rough=.95);mat('sec',col=(.52,.42,.26),rough=.95)
def store(n,sets):
    vs=[];fs=[];mi=[]
    for k,(V,F) in enumerate(sets.values()):
        b=len(vs);vs+=V;fs+=[[b+i for i in f] for f in F];mi+=[k]*len(F)
    me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs)
    for m in sets:me.materials.append(MATS[m])
    me.polygons.foreach_set('material_index',mi);me.polygons.foreach_set('use_smooth',[True]*len(fs));me.update();PL[n]=me
def tube(V,F,ps,rs,n=9):
    b=len(V)
    for i,p in enumerate(ps):
        d=(ps[min(i+1,len(ps)-1)]-ps[max(i-1,0)]).normalized();u=d.cross(Vector((0,1,.01))).normalized();w=d.cross(u)
        V+=[p+(u*cos(2*pi*k/n)+w*sin(2*pi*k/n))*rs[i] for k in range(n)]
    for i in range(len(ps)-1):
        for k in range(n):F.append([b+i*n+k,b+i*n+(k+1)%n,b+(i+1)*n+(k+1)%n,b+(i+1)*n+k])
def palm(n,H,fr,Lf,trunk=True,low=False):
    st={'stipe':([],[]),'palme':([],[]),'sec':([],[])}
    lean=R.uniform(.03,.12)*H;N=26
    ps=[Vector((lean*(i/N)**1.7,0,H*i/N)) for i in range(N+1)]
    if trunk:tube(*st['stipe'],ps,[.17-.06*(i/N)+(.10*(1-i/N)**8)+(.012 if i%2 else 0) for i in range(N+1)])
    top=ps[-1]
    for f in range(fr):
        az=2.4*f+R.uniform(-.2,.2);q=f/fr;el=radians(78-95*q if not low else 80-55*q)+R.uniform(-.08,.08);L_=Lf*R.uniform(.85,1.08);m='sec' if (q>.9 and not low) else 'palme'
        V,F=st[m];p=top.copy();K=22;pts=[p.copy()];dirs=[];e=el
        for i in range(K):
            d=Vector((cos(az)*cos(e),sin(az)*cos(e),sin(e)));dirs.append(d);p=p+d*L_/K;pts.append(p.copy());e-=(1.5 if not low else 1.25)/K*(.5+1.2*i/K)
        tube(V,F,pts,[.03*(1-i/K)+.006 for i in range(K+1)],5)
        for i in range(2,K):
            for h in(0,.5):
                o=pts[i]+(pts[i+1]-pts[i])*h;d=dirs[i];sd=d.cross(Vector((0,0,1))).normalized();up=sd.cross(d)
                t=(i+h)/K;ll=L_*.23*sin(pi*min(1,.12+t*.93))**.6+.05
                for s in(-1,1):
                    a=(sd*s*.86+d*.5+up*R.uniform(.05,.3)).normalized();wd=d*.022*(1.2 if low else 1);b=len(V)
                    m1=o+a*ll*.5;m2=o+a*ll-Vector((0,0,1))*ll*R.uniform(.22,.42)
                    V+=[o-wd*.6,o+wd*.6,m1+wd,m1-wd,m2];F+=[[b,b+1,b+2,b+3],[b+3,b+2,b+4]]
    store(n,{k:v for k,v in st.items() if v[0]})
def banana(n,H,nl):
    st={'stipe':([],[]),'banane':([],[])};tube(*st['banane'],[Vector((0,0,H*i/6)) for i in range(7)],[.13-.06*i/6 for i in range(7)])
    for f in range(nl):
        az=2.4*f+R.uniform(-.25,.25);e=radians(82-62*f/nl);L_=R.uniform(1.8,2.5);V,F=st['banane'];p=Vector((0,0,H));K=16;b=len(V);w=R.uniform(.26,.36)
        for i in range(K+1):
            t=i/K;d=Vector((cos(az)*cos(e),sin(az)*cos(e),sin(e)));sd=Vector((-sin(az),cos(az),0));up=sd.cross(d);
            if up.z<0:up=-up
            ww=.025 if t<.2 else w*sin(pi*min(1,(t-.2)/.8*.94+.06))**.55
            r=R.uniform(-.05,.05)*(t>.3)
            V+=[p-sd*ww+up*ww*(.35+r)-Vector((0,0,1))*ww*.25,p-sd*ww*.5+up*ww*.3,p,p+sd*ww*.5+up*ww*.3,p+sd*ww+up*ww*(.35-r)-Vector((0,0,1))*ww*.25]
            p=p+d*L_/K;e-=1.35/K*(.4+1.4*t)
        for i in range(K):
            for k in range(4):F.append([b+i*5+k,b+i*5+k+1,b+i*5+k+6,b+i*5+k+5])
    store(n,st)
for i in range(4):palm(f'palm{i}',R.uniform(8,11.5),24,3.6)
for i in range(3):palm(f'cycas{i}',.15,20,1.15,False,True)
for i in range(3):banana(f'ban{i}',R.uniform(1.6,2.6),8)
def pick(l):return R.choice(l)
SH=['didelta_spinosa_medium_LOD2','didelta_spinosa_small_LOD2','searsia_lucida_c_LOD2','searsia_lucida_d_LOD2','searsia_lucida_e_LOD2']
def massif(x0,y0,x1,y1,z,d,hmax=.9,ok=lambda x,y:True,big=1):
    n=int((x1-x0)*(y1-y0)*d)
    for i in range(n):
        x,y=R.uniform(x0,x1),R.uniform(y0,y1)
        if not ok(x,y):continue
        q=R.random()
        if q<.30:n_=pick(SH);dz=PL[n_].vertices and max(1,0);h={'m':1.29,'s':.94}.get(n_.split('_')[2][0],1.4) if 'didelta' in n_ else {'c':1.68,'d':1.43,'e':1.02}[n_[15]];put(n_,x,y,z-.05,hmax*R.uniform(.6,1)/h*big)
        elif q<.5:put(pick(['anthurium_botany_01_a','anthurium_botany_01_b']),x,y,z,R.uniform(.9,1.4))
        elif q<.68:put(pick(['fern_02_b','fern_02_c','fern_02_a']),x,y,z,R.uniform(.8,1.3))
        elif q<.8:put(pick(['calathea_orbifolia_01_a','calathea_orbifolia_01_b']),x,y,z,R.uniform(1,1.5))
        elif q<.9:put(pick(['pachira_aquatica_01_leaves_c']),x,y,z-.15,R.uniform(.7,.95))
        else:put('shrub_04_%s_LOD0'%pick('abcd'),x,y,z,R.uniform(1.6,2.6))
    for i in range(int(n*.5)):
        x,y=R.uniform(x0,x1),R.uniform(y0,y1)
        if ok(x,y):put(pick(['periwinkle_plant_01_LOD1','periwinkle_plant_02_LOD1']) if R.random()<.35 else 'grass_medium_01_%s_LOD1'%pick(['large_a','mid_a','tall_a']),x,y,z,R.uniform(1,1.7))
massif(11.1,6.65,11.95,7.85,.26,9,.7);massif(11.25,9.2,13.2,10.3,.26,9,.75);massif(15.4,10.4,23.4,11.15,.26,9,.7)
ETG=__import__('os').environ.get('VERS','etage')=='etage'
massif(29.0,1.3,29.4,3.9 if ETG else 10.6,.06,5 if ETG else 14,.75);massif(19.4,.85,28.4,1.05,.05,18,.5)
E_=lambda x,y:y<1.9-.25*(x-18) if x>18 else y<1.5
massif(17.3,.7,19.4,2.2,.05,9,.9,lambda x,y:y<2.2 and (x<18.3 or y<1.6))
massif(.5,1.6,8.4,2.7,.03,5.5,.9);massif(.7,.7,8.0,1.5,.03,2.5,.6)
massif(20.75,8.05,22.05,9.05,.24,14,.45,lambda x,y:hypot((x-21.4)/.9,(y-8.55)/.7)<1 and hypot(x-21.4,y-8.55)>.25)
for x,y,s,z in((12.2,10.0,1.15,.27),(18.0,1.8,1.05,.05),(28.6,1.5,1.2,.05),(1.5,2.1,1.0,.05),(3.0,1.6,.8,.05),*([] if ETG else [(29.1,9.4,.7,.06),(29.1,6.8,.65,.06)]),(11.5,6.9,.6,.27)):put(pick(['cycas0','cycas1','cycas2']),x,y,z,s)
for i in range(2600):
    x,y=R.uniform(.3,29.7),R.uniform(.3,21.7)
    if (x<1.15) or (y<2.9 and x<8.3) or y>21.05 or(x>29.35 and y>11.3) or (17<x<19.2 and y<1.8) or (y<1 and x>19):put('grass_medium_01_%s_LOD1'%pick(['large_a','large_b','mid_a','mid_b']),x,y,.0,R.uniform(.7,1.2))
# arbre de la cour
put('tree_small_02_LOD0',21.4,8.55,.2,1.36,a=2.2,sz=.92);put('tree_small_02_LOD0',21.4,8.55,.2,1.3,a=4.3,sz=.9);put('tree_small_02_LOD0',21.42,8.55,.2,1.22,a=.3,sz=1.0)
# environnement neutre : aucune plante hors du terrain
mat('pre','pre',5,nor='leafy_grass',rough=1);grp('fond');flat2=lambda z,a,b,c,d:quadmesh('pre',[(a,b,z),(c,b,z),(c,d,z),(a,d,z)],[(0,1,2,3)])
flat2(-.13,-400,.0,430,700);flat2(-.13,-400,-300,430,-11)
