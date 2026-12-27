import subprocess, numpy as np
from PIL import Image
def raw(**k):
    k={**dict(yaw=-.16,wx=-.80,wy=.72,wz=.40,lx=.80,ly=.72,lz=.40,ht=0,hx=.03),**k}
    subprocess.run(['./t3d2','g.rgba','512']+[f'{a}={v:.4f}' for a,v in k.items()],check=True)
    a=np.frombuffer(open('g.rgba','rb').read(),np.uint8).reshape(512,512,4).astype(np.float32)
    al=a[...,3:]/255; b=lambda z:z.reshape(128,4,128,4,-1).mean((1,3)); A=b(al); C=b(a[...,:3]*al)/np.maximum(A,1e-4)
    return np.dstack([C,(A[...,0]>.5)*255]).astype(np.uint8)
