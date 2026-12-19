import cv2,numpy as np
from PIL import Image
src=r'C:/Users/Luke Ahern/demos/cbl/img/cbl-logo.png'
im=Image.open(src).convert('RGBA'); a=np.array(im).astype(int)
print('size',im.size,'alpha min',a[...,3].min(), 'corner',a[0,0])
S=4
H,W=a.shape[:2]
big=cv2.resize(a.astype(np.uint8),(W*S,H*S),interpolation=cv2.INTER_CUBIC).astype(int)
r,g,b,al=[big[...,i] for i in range(4)]
# composite on white
r=(r*al+255*(255-al))//255; g=(g*al+255*(255-al))//255; b=(b*al+255*(255-al))//255
lum=.299*r+.587*g+.114*b
green=((g-r)>35)&((g-b)>35)
black=(lum<110)&~green
white=~green&~black
# outside background = white connected to border
wm=white.astype(np.uint8)
n,lab=cv2.connectedComponents(wm,connectivity=4)
border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))
inner=white&~np.isin(lab,list(border))
def clean(m,k=3):
  m=m.astype(np.uint8)*255
  m=cv2.GaussianBlur(m,(0,0),1.6); return (m>127).astype(np.uint8)
def path(m,eps=1.1,minarea=40):
  cs,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
  out=[]
  for c in cs:
    if cv2.contourArea(c)<minarea: continue
    c=cv2.approxPolyDP(c,eps,True).reshape(-1,2)/S
    out.append('M'+' '.join(f'{x:.2f} {y:.2f}' for x,y in c)+'Z')
  return ''.join(out)
G=clean(green); K=clean(black); Wt=clean(inner)
# silhouette (everything non-background) for the halo/backing
sil=clean(green|black|inner)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><path id="g" fill="#367d21" fill-rule="evenodd" d="{path(G)}"/><path id="k" fill="#0b0d0a" fill-rule="evenodd" d="{path(K)}"/><path id="w" fill="#fff" fill-rule="evenodd" d="{path(Wt)}"/></svg>'''
open('logo.svg','w').write(svg)
open('sil.txt','w').write(path(sil,eps=2))
print(len(svg))
