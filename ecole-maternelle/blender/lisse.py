UP=1
import json,numpy as np,time
from scipy.spatial import cKDTree
t0=time.time();import sys;VV=sys.argv[1];h=json.load(open(f'web_{VV}.json'));b=bytearray(open(f'web_{VV}.bin','rb').read())
for d in h['m']:
    if d['m'] in('verre','led','fascia') or d['g'].startswith('coupe'):continue
    n=d['n'];P=np.frombuffer(b,'<u2',n*4,d['p']).reshape(-1,4)[:,:3]/65535*np.array(d['sc'])+np.array(d['lo'])
    N=np.frombuffer(b,'i1',n*4,d['nr']).reshape(-1,4)[:,:3]/127.;L=np.frombuffer(b,'u1',n*4,d['l']).reshape(-1,4)[:,:3].astype(float)
    L=(L/255)**2.2*4;out=L.copy();key=np.round(N*8).astype(int);uk,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel()
    big=d['m'] in('stucco','plafond','carrelage','dalle','beton','fondbois','trottoir','asphalte','herbe','cour','paves','bardage')
    sg=.95 if d['m'] in('stucco','plafond') else .6 if big else .7
    if d['m'] in('asphalte','trottoir'):sg=1.6
    sg0=sg
    for k in range(len(uk)):
        sg=1.5 if not big and abs(uk[k]).max()>=7.5 and abs(uk[k][UP])>=7.5 else sg0   # plateaux : lumiere de la piece, pas d'un seul coin
        ix=np.where(inv==k)[0];nn=uk[k]/8.;nn=nn/max(1e-6,np.linalg.norm(nn));pl=P[ix]@nn;Q=P[ix]-np.outer(pl,nn)+np.outer(pl*30,nn)   # plans separes
        # regroupe les points identiques (moyenne ponderee)
        _,f,iv=np.unique(np.round(Q,3),axis=0,return_index=True,return_inverse=True);iv=iv.ravel();m=len(f);w=np.bincount(iv,minlength=m).astype(float)
        V=np.stack([np.bincount(iv,L[ix][:,c],m)/w for c in range(3)],1);R=Q[f]
        T=cKDTree(R);lum=V.mean(1)
        if sg==1.5:   # plateaux et assises : un coin cache sous un autre objet prend la lumiere des voisins
            for _ in range(2):
                vs=T.query_ball_point(R,1.3);ref_=np.array([np.percentile(lum[v],70) for v in vs]);bas=lum<.75*ref_
                if bas.any() and (~bas).any():
                    j=np.where(~bas)[0][cKDTree(R[~bas]).query(R[bas])[1]];V[bas]=V[j];lum=V.mean(1)
        for it in range(2):
            pr=T.sparse_distance_matrix(T,sg*2.2,output_type='coo_matrix').tocsr() if it==0 else pr
            if it==0:
                pr.data=np.exp(-(pr.data/sg)**2);from_=pr;import scipy.sparse as sp;pr=pr.tolil() if 0 else pr
                pr=pr+sp.eye(m)
                med=(pr@lum)/np.asarray(pr.sum(1)).ravel();ok=(lum>.3*med).astype(float);V=V*np.minimum(1,1.7*med/np.maximum(lum,1e-6))[:,None]  # sommets caches dans un mur : ignores
                pr=pr@sp.diags(w*ok+1e-6)
            s=np.asarray(pr.sum(1)).ravel();V=(pr@V)/s[:,None]
        g=V.mean(1,keepdims=True);V=g+(V-g)*(.45 if d['m'] in('stucco','plafond','carrelage') else .8)
        out[ix]=V[iv]
    noir=out.mean(1)<.025;ref=np.median(out[~noir],0) if (~noir).any() else np.array([.25]*3);out[noir]=ref   # faces cachees
    e=np.round((out/4).clip(0,1)**(1/2.2)*255).astype('u1');full=np.c_[e,np.full(n,255,'u1')];b[d['l']:d['l']+n*4]=full.tobytes()
open(f'lis_{VV}.bin','wb').write(b);print(time.time()-t0)
