# turns finished renders into game files: a picture, a menu picture, and a map of which spot is which object
import sys,json,collections
import numpy as np
from PIL import Image,ImageFilter
O='/home/claude/jonniejett.github.io/seek-and-spot/rooms/'; data=json.load(open(O+'rooms.json')) if len(sys.argv)>2 and sys.argv[2]=='add' else {}
for name in sys.argv[1].split(','):
    im=Image.open(f'{name}.png').convert('RGB').filter(ImageFilter.UnsharpMask(1.2,45,2)); key=name.split('_')[1]; im.save(O+key+'.webp',quality=84,method=6)
    import os
    if True: im.resize((800,600),Image.LANCZOS).save(O+key[:-1]+'-s.webp',quality=80,method=6)
    a=np.array(Image.open(f'{name}_id.png').convert('RGB')).astype(int); q=np.maximum(0,np.rint((a-8)/16)).astype(int); ids=np.where(a[...,:2].max(-1)==0,0,q[...,2]*256+q[...,1]*16+q[...,0]); ids[(a[...,:2].max(-1)>0)&(a[...,0]<4)]=0
    meta=json.load(open(f'{name}.json')); assert ids.max()<=len(meta),(ids.max(),len(meta))
    cnt=np.bincount(ids.ravel(),minlength=len(meta)+1); by=collections.defaultdict(list)
    for i,m in enumerate(meta): by[m[1]].append(cnt[i+1])
    items=[];remap=np.zeros(len(meta)+1,int)
    for i,(lab,fn,x0,y0,x1,y1) in enumerate(meta):
        n=int(cnt[i+1])
        if not lab or n<45: continue
        full=max(np.percentile(by[fn],80),1); ys,xs=np.nonzero(ids==i+1); inside=xs.min()>3 and ys.min()>3 and xs.max()<956 and ys.max()<716
        k=int(np.argmin((xs-xs.mean())**2+(ys-ys.mean())**2)); remap[i+1]=len(items)+1
        items.append([lab,round(float(xs[k])/960,4),round(float(ys[k])/720,4),n,int(inside and n>=.42*full and n>=95),[round(float(v),4) for v in (xs.min()/960,ys.min()/720,xs.max()/960,ys.max()/720)]])
    
    s=remap[ids][::3,::3] if False else remap[ids][1::3,1::3]; s=remap[ids]
    s=s[::2,::2]; f=s.ravel(); ch=np.flatnonzero(np.diff(f))+1; st=np.r_[0,ch]; ln=np.diff(np.r_[st,len(f)]); out=bytearray()
    for v,l in zip(f[st],ln):
        while l>0: c=min(65535,int(l)); out+=int(v).to_bytes(2,'little')+c.to_bytes(2,'little'); l-=c
    open(O+key+'.bin','wb').write(out); data[key]=items; ok=[i for i in items if i[4]]; c=collections.Counter(i[0] for i in items)
    print(key,'objects',len(items),'findable',len(ok),'names',len({i[0] for i in ok}),'one-offs',sum(c[n]==1 for n in {i[0] for i in ok}),'map',len(out)//1024,'KB')
json.dump(data,open(O+'rooms.json','w'),separators=(',',':'))
