# prepare la version navigable : maillages + lumiere cuite par Cycles dans les sommets
import os
VV=os.environ['VERS']
import bpy,bmesh,numpy as np,json,sys,time,random,base64
from math import *
from mathutils import Vector
t0=time.time();R=random.Random(3)
bpy.ops.wm.open_mainfile(filepath=VV+'.blend');S=bpy.context.scene
G=['fond','site','rdc','dalle1','r1','toit','preau','coupe0','coupe1']
G=[g for g in G if g in bpy.data.collections]
obs=[o for g in G for o in bpy.data.collections[g].objects]
STEP={'fascia':9,'verre':9,'led':9,'inox':9,'bardage':.9,'pre':60,'cour':.5,'paves':.5}
for o in obs:
    mn=o.data.materials[0].name;st=STEP.get(mn,.55 if mn in('stucco','plafond','carrelage','dalle','beton','fondbois') else 1.2)
    bm=bmesh.new();bm.from_mesh(o.data)
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4])
    for _ in range(7):
        e=[x for x in bm.edges if x.calc_length()>st*1.5]
        if not e:break
        bmesh.ops.subdivide_edges(bm,edges=e,cuts=1,use_grid_fill=True)
    bmesh.ops.triangulate(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
    if o.data.color_attributes.get('L') is None:o.data.color_attributes.new('L','FLOAT_COLOR','CORNER')
    o.data.color_attributes.active_color=o.data.color_attributes['L']
print('coins',sum(len(o.data.loops) for o in obs),time.time()-t0,flush=True)
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.max_bounces=6;c.sample_clamp_indirect=4;c.use_denoising=False
S.render.bake.target='VERTEX_COLORS';S.render.bake.use_clear=True;S.render.bake.margin=0
nt=S.world.node_tree
for l in list(nt.links):
    if l.to_node.type=='OUTPUT_WORLD':nt.links.remove(l)
nt.links.new(nt.nodes['CIEL'].outputs[0],nt.nodes['World Output'].inputs[0])
nt.nodes['CIEL'].inputs[1].default_value=1.5
bk=[o for o in obs if o.data.materials[0].name not in('verre','led','fascia') and not o.name.startswith('coupe')]
bpy.ops.object.select_all(action='DESELECT')
for o in bk:o.select_set(True)
bpy.context.view_layer.objects.active=bk[0]
S.render.threads_mode='FIXED';S.render.threads=4
for q in[k for k in('coupe0','coupe1') if k in G]:bpy.data.collections[q].hide_render=True
def read(o):
    a=np.empty(len(o.data.loops)*4,np.float32);o.data.color_attributes['L'].data.foreach_get('color',a);return a.reshape(-1,4)[:,:3].copy()
c.samples=int(sys.argv[1]);bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'});A={o.name:read(o) for o in bk};print('ciel',time.time()-t0,flush=True)
nt.nodes['CIEL'].inputs[1].default_value=0
for m in('led',):bpy.data.materials[m].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
l=bpy.data.lights.new('s','SUN');l.energy=4.2;l.color=(1,.90,.76);so=bpy.data.objects.new('s',l);S.collection.objects.link(so);a=radians(8);e=radians(45);so.rotation_euler=Vector((cos(a)*cos(e),sin(a)*cos(e),sin(e))).to_track_quat('Z','Y').to_euler()
bpy.ops.object.bake(type='DIFFUSE',pass_filter={'INDIRECT'})
for o in bk:A[o.name]+=read(o)
print('soleil',time.time()-t0,flush=True)
blob=bytearray();H={'m':[],'veg':[]}
def push(x):
    while len(blob)%4:blob.append(0)
    k=len(blob);blob.extend(x.tobytes());return k
def pack(P,N,U,L):
    lo=P.min(0);hi=P.max(0);sc=np.maximum(hi-lo,1e-5)
    q=np.round((P-lo)/sc*65535).astype('<u2');q=np.c_[q,np.zeros(len(q),'<u2')]
    n=np.c_[np.round(N*127).clip(-127,127).astype('i1'),np.zeros(len(N),'i1')]
    arr=[q.view('u1').reshape(len(q),-1),n.view('u1').reshape(len(q),-1)]
    u=np.asarray(U,'<f4');arr.append(np.ascontiguousarray(u).view('u1').reshape(len(q),-1))
    if L is not None:
        l=np.c_[np.round((L/4).clip(0,1)**(1/2.2)*255).astype('u1'),np.full(len(L),255,'u1')];arr.append(l)
    M=np.ascontiguousarray(np.concatenate(arr,1));_,ix,inv=np.unique(M.view([('',M.dtype,M.shape[1])]).ravel(),return_index=True,return_inverse=True)
    d={'n':len(ix),'lo':lo.tolist(),'sc':sc.tolist(),'p':push(q[ix]),'nr':push(n[ix]),'uv':push(np.asarray(U[ix],'<f4')),'ni':len(inv)}
    if L is not None:d['l']=push(l[ix])
    d['i32']=len(ix)>65535;d['i']=push(inv.astype('<u4' if d['i32'] else '<u2'));return d
def geo(me):
    n=len(me.loops);vi=np.empty(n,int);me.loops.foreach_get('vertex_index',vi);P=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',P);P=P.reshape(-1,3)[vi]
    U=np.zeros(n*2,np.float32);uv=me.uv_layers.active
    if uv:uv.data.foreach_get('uv',U)
    return P,U.reshape(-1,2),vi
ax=lambda P:np.c_[P[:,0]-15,P[:,2],11-P[:,1]]
for o in obs:
    P,U,_=geo(o.data);N=np.repeat(np.array([p.normal for p in o.data.polygons],np.float32),3,0)
    L=A.get(o.name);L=L if L is not None else np.full((len(P),3),.9,np.float32)
    d=pack(ax(P),np.c_[N[:,0],N[:,2],-N[:,1]],U,L);g,m=o.name.split('_',1);d.update(g=g,m=m.split('.')[0]);H['m'].append(d)
print('bati',len(blob)//1024,'Ko',flush=True)
H['doors']=json.load(open(f'doors_{VV}.json'))
json.dump(H,open(f'web_{VV}.json','w'));open(f'web_{VV}.bin','wb').write(blob);print('fini',time.time()-t0)
