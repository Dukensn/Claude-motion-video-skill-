# prepare la version navigable : maillages + lumiere cuite par Cycles dans les sommets
import bpy,bmesh,numpy as np,json,sys,time,random,base64
from math import *
from mathutils import Vector
t0=time.time();R=random.Random(3)
bpy.ops.wm.open_mainfile(filepath=__import__('os').environ['VERS']+'.blend');S=bpy.context.scene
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
# plantes : on garde une partie des feuilles, agrandies
from collections import defaultdict
inst=defaultdict(list)
for o in bpy.data.collections['veg'].objects:inst[o.data.name].append(o)
TX={}
def alb(m):
    p=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    def up(s,dep=0):
        if dep>8:return None
        for l in s.links:
            n=l.from_node
            if n.type=='TEX_IMAGE':return n.image
            for i in n.inputs:
                r=up(i,dep+1)
                if r:return r
    if not p:return None,None
    return up(p.inputs['Base Color']),up(p.inputs['Alpha'])
tot=0
for name,L in [(l[0].name,l) for l in inst.values()]:
    me=L[0].data;me=me.copy();bm=bmesh.new();bm.from_mesh(me);bmesh.ops.triangulate(bm,faces=bm.faces);nf=len(bm.faces)
    big=name.startswith('tree');cib=52000 if big else (4200 if name.startswith('cycas') else 260 if 'grass' in name or 'periwinkle' in name else 900)
    lim=3
    if big:L=L[:2]
    keep=min(1,cib/nf)
    # ilots
    bm.faces.ensure_lookup_table();seen=set();isl=[]
    for f in bm.faces:
        if f.index in seen:continue
        st=[f];seen.add(f.index);I=[]
        while st:
            q=st.pop();I.append(q)
            for v in q.verts:
                for h in v.link_faces:
                    if h.index not in seen and h.material_index==f.material_index:seen.add(h.index);st.append(h)
        isl.append(I)
    if big:
        bmesh.ops.split(bm,geom=[f for f in bm.faces if 'leaves' in me.materials[f.material_index].name])
        bm.faces.ensure_lookup_table();bm.faces.index_update();seen=set();isl=[]
        for f in bm.faces:
            if f.index in seen:continue
            st=[f];seen.add(f.index);I=[]
            while st:
                q=st.pop();I.append(q)
                for vv in q.verts:
                    for h in vv.link_faces:
                        if h.index not in seen:seen.add(h.index);st.append(h)
            isl.append(I)
        print('ilots',len(isl),{me.materials[i].name:sum(1 for f in bm.faces if f.material_index==i) for i in range(len(me.materials))})
        lf=[I for I in isl if 'leaves' in me.materials[I[0].material_index].name];nl=sum(map(len,lf));bo=[I for I in isl if 'leaves' not in me.materials[I[0].material_index].name]
        k2=60000/nl;rm=[]
        for I in lf:
            if R.random()>k2:rm+=I
            else:
                vs={v for f in I for v in f.verts};cc=sum((v.co for v in vs),Vector())/len(vs);s=min(4.2,k2**-.42)
                for v in vs:v.co=cc+(v.co-cc)*s
        ln=lambda I:max((max(v.co[a] for f in I for v in f.verts)-min(v.co[a] for f in I for v in f.verts)) for a in range(3))
        for I in bo:
            if ln(I)<.28:rm+=I
        bmesh.ops.delete(bm,geom=rm,context='FACES')
        # bois : maille a part, simplifiee
        bw=bm.copy();bmesh.ops.delete(bw,geom=[f for f in bw.faces if 'leaves' in me.materials[f.material_index].name],context='FACES');bmesh.ops.delete(bm,geom=[f for f in bm.faces if 'leaves' not in me.materials[f.material_index].name],context='FACES')
        mw=me.copy();bw.to_mesh(mw);bw.free();ow=bpy.data.objects.new('w',mw);S.collection.objects.link(ow);print('arbre bois',len(mw.polygons),'feuilles',len(bm.faces));md=ow.modifiers.new('d','DECIMATE');md.ratio=min(1,14000/len(mw.polygons));mw=bpy.data.meshes.new_from_object(ow.evaluated_get(bpy.context.evaluated_depsgraph_get()));bm.from_mesh(mw)
    elif keep<1 and len(isl)>30:
        rm=[];gros=sum(len(I) for I in isl if len(I)>nf*.04);k2=max(.03,(cib-gros)/max(1,nf-gros)) if gros<cib*.7 else .1
        for I in isl:
            if len(I)>nf*.04:continue
            if R.random()>k2:rm+=I
            else:
                vs={v for f in I for v in f.verts};cc=sum((v.co for v in vs),Vector())/len(vs);s=min(1.9,k2**-.38)
                for v in vs:v.co=cc+(v.co-cc)*s
        bmesh.ops.delete(bm,geom=rm,context='FACES')
    bm.to_mesh(me);bm.free()
    if not big and len(me.polygons)>cib*1.4:
        o=bpy.data.objects.new('t',me);S.collection.objects.link(o);md=o.modifiers.new('d','DECIMATE');md.ratio=cib/len(me.polygons);me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    P,U,vi=geo(me);mi=np.empty(len(me.polygons),int);me.polygons.foreach_get('material_index',mi);mi=np.repeat(mi,3)
    VN=np.array([v.normal for v in me.vertices],np.float32)[vi]
    mats=[]
    for o in L:
        m=o.matrix_basis if o.matrix_world.translation.length==0 else o.matrix_world
        from mathutils import Matrix
        m=Matrix.LocRotScale(o.location,o.rotation_euler,o.scale);C=Matrix(((1,0,0,-15),(0,0,1,0),(0,-1,0,11),(0,0,0,1)));Ci=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)));w=C@m@Ci
        mats.append([round(w[r][c_],4) for c_ in range(4) for r in range(4)])
    for k,m in enumerate(me.materials):
        s=mi==k
        if s.sum()<3:continue
        Q=P[s];n=VN[s];d=pack(np.c_[Q[:,0],Q[:,2],-Q[:,1]],np.c_[n[:,0],n[:,2],-n[:,1]],U[s],None);mm=m.name.split('.')[0];d.update(m=mm,x=mats);H['veg'].append(d);tot+=s.sum()//3*len(mats)
        if mm not in TX:
            a,b=alb(m);TX[mm]=[bpy.path.abspath(i.filepath) if i else None for i in(a,b)]
print('plantes tris',tot,'taille',len(blob)//1024,'Ko')
H['tex']=TX;
H.pop('m');json.dump(H,open('veg_'+__import__('os').environ['VERS']+'.json','w'));open('veg_'+__import__('os').environ['VERS']+'.bin','wb').write(blob);print({k:v for k,v in TX.items()},time.time()-t0)
