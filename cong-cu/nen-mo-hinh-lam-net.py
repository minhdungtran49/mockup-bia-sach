import zipfile,pickle,numpy as np,base64,json,collections
class St: pass
class U(pickle.Unpickler):
    def __init__(s,z,f): super().__init__(f); s.z=z
    def find_class(s,m,n):
        if (m,n)==('collections','OrderedDict'): return collections.OrderedDict
        if n=='_rebuild_tensor_v2': return lambda st,off,size,stride,*a: np.lib.stride_tricks.as_strided(st[off:],size,[x*4 for x in stride]).copy()
        if m=='torch' and n=='FloatStorage': return 'f'
        raise Exception((m,n))
    def persistent_load(s,p):
        assert p[1]=='f'; return np.frombuffer(s.z.read('archive/data/'+p[2]),'<f4')
def load(f):
    z=zipfile.ZipFile(f); d=U(z,z.open('archive/data.pkl')).load(); return d.get('params',d)
a,b=load('sr/g.pth'),load('sr/wdn.pth'); K=list(a); print(len(K),K[:4],K[-2:],a[K[0]].shape,a[K[-2]].shape)
out=[];sh=[]
for i,k in enumerate(K):
    w=(a[k]*.5+b[k]*.5)
    if w.ndim==1 and k==K[-1] or k==K[-2]:
        p=[c*16+q for q in range(16) for c in range(3)]; w=w[p]
    if w.ndim==4: w=w.transpose(2,3,1,0)
    sh.append(list(w.shape)); out.append(w.astype('<f2').ravel())
o=np.concatenate(out); print(o.size,abs(o).max())
json.dump({'note':'Real-ESRGAN realesr-general-x4v3 (BSD-3-Clause, (c) 2021 Xintao Wang), float16','shapes':sh,'data':base64.b64encode(o.tobytes()).decode()},open('out/lam-net.json','w'))
