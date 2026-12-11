import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyArrowPatch, Rectangle, FancyBboxPatch
OUT=sys.argv[1]
B,O,G,GR,P,LG='#2f6fdb','#e8772e','#444444','#2a9d5c','#7a3fb0','#888888'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
w=np.array([2,1,5,3]); x=np.array([1,0,2]); y=np.convolve(x,w); assert list(y)==[2,1,9,5,10,6]
X0,X1,Y0,Y1=-0.3,17.6,-14.0,1.2; u=0.45
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
c=1.15; gx=7.2
def cell(i,yy,v,fc,tc=G,bold=False,fs=14):
    ax.add_patch(Rectangle((gx+i*c,yy-c*0.85),c,c*0.85,fc=fc,ec='white',lw=2))
    ax.text(gx+(i+0.5)*c,yy-c*0.425,str(v),ha='center',va='center',fontsize=fs,color=tc,family=M,fontweight='bold' if bold else 'normal')
ax.text(0.0,0.6,'① 도장 찍기: x의 값마다 그 자리에서 w를 값만큼 곱해 찍어요',ha='left',va='center',fontsize=13.5,color=G,fontweight='bold')
ax.text(0.0,-0.25,'w = [2, 1, 5, 3]이 도장이에요',ha='left',va='center',fontsize=12,color=LG)
for i in range(6): ax.text(gx+(i+0.5)*c,-0.35,str(i),ha='center',va='center',fontsize=11,color=LG,family=M)
ax.text(gx-0.3,-0.35,'자리',ha='right',va='center',fontsize=11,color=LG)
# highlight column 2
yb=-0.75
ax.add_patch(Rectangle((gx+2*c-0.06,-6.65),c+0.12,yb+6.65+0.05,fc='none',ec=P,lw=2.4,ls=(0,(4,3)),zorder=6))
rows=[('x',[(i,int(x[i])) for i in range(3)],'#e8eefb',None),
      ('x[0] = 1  →  1 × w',[(0+k,1*int(w[k])) for k in range(4)],'#fbe4d4','x[0]'),
      ('x[1] = 0  →  0 × w',[(1+k,0) for k in range(4)],'#f2f2f2','x[1]'),
      ('x[2] = 2  →  2 × w',[(2+k,2*int(w[k])) for k in range(4)],'#d9ecf9','x[2]')]
yy=yb
for k,(lab,vals,fc,_) in enumerate(rows):
    ax.text(gx-0.3,yy-c*0.425,lab,ha='right',va='center',fontsize=12.5,color=G,family=M if k else M,fontweight='bold' if k==0 else 'normal')
    for i,v in vals: cell(i,yy,v,fc,G if v or k==0 else '#aaaaaa',k==0)
    yy-=c*0.95
    if k==0:
        ax.plot([gx-4.2,gx+6*c],[yy+0.02,yy+0.02],color='#cccccc',lw=1); yy-=0.15
ax.plot([gx,gx+6*c],[yy+0.05,yy+0.05],color=G,lw=1.6)
ax.text(gx-0.3,yy-0.2-c*0.425,'겹친 곳을 더하면',ha='right',va='center',fontsize=12.5,color=O,fontweight='bold')
for i,v in enumerate(y): cell(i,yy-0.2,int(v),'#f6c9a6' if i!=2 else O,'white' if i==2 else G,True)
ax.text(gx+6*c+0.2,yy-0.2-c*0.425,'= 합성곱 결과',ha='left',va='center',fontsize=12,color=O)
# panel 2
y2=-8.3
ax.text(0.0,y2,'② 결과 9 한 칸만 보면: 왼쪽 입력일수록 w의 뒤쪽 값과 곱해져요',ha='left',va='center',fontsize=13.5,color=G,fontweight='bold')
c3=1.5; px=4.6; py=y2-0.9
labs=['x[0]','x[1]','x[2]']; xs=[1,0,2]; ws=[5,1,2]; wl=['w[2]','w[1]','w[0]']
for i in range(3):
    ax.text(px+(i+0.5)*c3,py-0.05,labs[i],ha='center',va='bottom',fontsize=11,color=LG,family=M)
    ax.add_patch(Rectangle((px+i*c3,py-1.0),c3,0.95,fc='#e8eefb',ec='white',lw=2))
    ax.text(px+(i+0.5)*c3,py-0.52,str(xs[i]),ha='center',va='center',fontsize=14,color=G,family=M,fontweight='bold')
    ax.text(px+(i+0.5)*c3,py-1.4,'×',ha='center',va='center',fontsize=14,color=G)
    ax.add_patch(Rectangle((px+i*c3,py-2.85),c3,0.95,fc='#fbe4d4',ec='white',lw=2))
    ax.text(px+(i+0.5)*c3,py-2.37,str(ws[i]),ha='center',va='center',fontsize=14,color=G,family=M,fontweight='bold')
    ax.text(px+(i+0.5)*c3,py-3.2,wl[i],ha='center',va='top',fontsize=11,color=O,family=M)
ax.text(px-0.3,py-0.52,'입력',ha='right',va='center',fontsize=12.5,color=G)
ax.text(px-0.3,py-2.37,'짝이 되는 w',ha='right',va='center',fontsize=12.5,color=O)
ax.text(px+3*c3+0.5,py-0.52,'1×5 + 0×1 + 2×2 = 9',ha='left',va='center',fontsize=13,color=G,family=M,fontweight='bold')
ax.text(px+3*c3+0.5,py-1.75,'뒤집은 w = [3, 5, 1, 2]와 같은 순서',ha='left',va='center',fontsize=12.5,color=O)
ax.text(px+3*c3+0.5,py-2.45,'(3은 x[0] 앞 빈자리와 짝이에요)',ha='left',va='center',fontsize=12.5,color=O)
ax.text(0.0,py-4.35,'그래서 출력 한 칸씩 계산할 때는 "w를 뒤집어서 밀면서 곱하고 더하기"가 돼요.',ha='left',va='center',fontsize=12.5,color=G)
fig.savefig(f'{OUT}/6-c22-why-flip.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c22-why-flip.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok')
