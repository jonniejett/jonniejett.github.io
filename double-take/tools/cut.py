# turns each pair of renders (normal, everything changed) into one picture plus 15 small feathered patches
import sys,json,os
import numpy as np
from PIL import Image,ImageFilter
from sets_labels import L
O=sys.argv[1]; pre=sys.argv[2]; os.makedirs(O,exist_ok=True); NM=dict(street=('main','Main Street, Nyack'),river=('river','Hudson at sunset'),station=('fire','Fire station 24'),picnic=('picnic','Bear Mountain picnic'),holiday=('holiday','Holiday living room'),studio=('studio','The podcast studio'))
out=[]
for s in sys.argv[3].split(','):
    A=Image.open(f'{pre}_{s}0.png').convert('RGB'); B=Image.open(f'{pre}_{s}1.png').convert('RGB'); W,H=A.size; k=W/800; ja,jb=json.load(open(f'{pre}_{s}0.json')),json.load(open(f'{pre}_{s}1.json')); key,name=NM[s]
    bl=lambda im:np.asarray(im.filter(ImageFilter.GaussianBlur(1.2*k/1.8)),dtype=np.float32); df=np.abs(bl(A)-bl(B)).max(-1)
    ids=list(L[s]); yy,xx=np.mgrid[0:H,0:W]; dist=[]
    for i in ids:
        q=[[b[0],.5+(b[1]-.5)*.75,b[2],.5+(b[3]-.5)*.75] for b in(ja.get(i),jb.get(i)) if b]; x0=min(b[0] for b in q)*W; y0=min(b[1] for b in q)*H; x1=max(b[2] for b in q)*W; y1=max(b[3] for b in q)*H
        dx=np.maximum(np.maximum(x0-xx,0),xx-x1); dy=np.maximum(np.maximum(y0-yy,0),yy-y1); ctr=np.hypot((xx-(x0+x1)/2)/max(8,(x1-x0)/2),(yy-(y0+y1)/2)/max(8,(y1-y0)/2)); dist.append(np.hypot(dx,dy)+np.minimum(ctr,3)*.6)
    dist=np.stack(dist); own=dist.argmin(0); near=dist.min(0)<70*k; own0,near0,df0,B0=own,near,df,B
    A.save(f'{O}/{key}.webp',quality=86,method=6); A.resize((640,480),Image.LANCZOS).save(f'{O}/{key}-s.webp',quality=82,method=6); lab={};hit={};pat={}
    for n,i in enumerate(ids):
        own,near,df,B=own0,near0,df0,B0
        if os.path.exists(f'o_{s}_{i}.png'):
            b=json.load(open(f'o_{s}_{i}.json')); B=Image.open(f'o_{s}_{i}.png').convert('RGB'); T=A.copy(); bx=[int(b[0]*W)+3,int(b[1]*H)+3,int(b[2]*W)-3,int(b[3]*H)-3]; T.paste(B.crop(bx),bx[:2]); B=T; df=np.abs(bl(A)-bl(B)).max(-1); own=np.full_like(own0,n); near=np.zeros_like(near0,bool)|(dist[n]<70*k)
        m=(own==n)&near&(df>7); strong=(own==n)&(dist[n]<9*k)&(df>24)
        if i=='sq': m&=xx<.29*W; strong&=xx<.29*W          # its acorn rolled off behind the basket; ignore that
        if strong.sum()<120*k*k/3: print('  WEAK',key,i,int(strong.sum()))
        if not strong.any(): continue
        def big(mask,tol=.004):
            c=mask.sum(0).cumsum()/mask.sum(); r=mask.sum(1).cumsum()/mask.sum(); return np.searchsorted(c,tol),np.searchsorted(r,tol),np.searchsorted(c,1-tol)+1,np.searchsorted(r,1-tol)+1
        h=big(strong); M=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(int(2*round(4*k)//2*2+1))).filter(ImageFilter.GaussianBlur(2.2*k)); a=np.asarray(M,dtype=np.float32)/255; a=np.clip(a*1.5,0,1)
        for j in range(len(ids)):                       # never bleed into a neighbour's own spot
            if j!=n and own is own0: a[(own==j)&(df>24)&(dist[j]<4*k)]=0
        ys,xs=np.nonzero(a>.01); x0,y0,x1,y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
        P=B.crop((x0,y0,x1,y1)).convert('RGBA'); P.putalpha(Image.fromarray((a[y0:y1,x0:x1]*255).astype('uint8'))); P.save(f'{O}/{key}-{i}.webp',quality=86,method=6,exact=False)
        lab[i]=L[s][i]; hit[i]=[round(float(v)/k,1) for v in(h[0],h[1],h[2]-h[0],h[3]-h[1])]; pat[i]=[round(float(v)/k,2) for v in(x0,y0,x1-x0,y1-y0)]
    out.append(dict(id=key,name=name,labels=lab,hits=hit,patch=pat)); mx=max(p[2]*p[3] for p in pat.values())/4800
    print(key,len(lab),'biggest patch %d%%'%mx,'left over',int(((df>24)&~near).sum()),[i for i in pat if pat[i][2]*pat[i][3]>48000])
open(O+'/../scenes.js','w').write('// Double Take pictures: one normal picture each, plus a small patch for every difference. Boxes are [x, y, width, height] in an 800 x 600 picture.\nexport const SCENES='+json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('},{"id"','},\n{"id"')+';\n')
