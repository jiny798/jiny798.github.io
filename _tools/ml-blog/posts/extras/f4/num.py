import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle
OUT=sys.argv[1]
B,O,G,P,GR='#2f6fdb','#e8772e','#444444','#7a3fb0','#2a9d5c'
plt.rcParams.update({'svg.fonttype':'path','font.size':11})
X=np.array([[1.,2,0],[0,1,3],[2,0,1]]);W1=np.array([[.5,-.3],[.2,.4],[-.1,.6]]);b1=np.array([0.,0.]);W2=np.array([[1.],[-1]]);b2=0.
s=lambda z:1/(1+np.exp(-z));Z1=X@W1+b1;A1=s(Z1);Z2=A1@W2+b2;A2=s(Z2);Yh=(A2>0.5).astype(int)
cw,ch=1.3,0.62
fig,ax=plt.subplots(figsize=(17,5.6)); ax.set_xlim(0,36); ax.set_ylim(2.6,12.4); ax.axis('off'); ax.set_aspect('equal')
def grid(x,ytop,M,name,shape,fmt='{:.3g}',rowhl=None,colhl=None,rowlab=None,collab=None,namecol=G):
    r,c=M.shape
    for i in range(r):
        for j in range(c):
            fc='#f4f6fb'
            if rowhl is not None and i==rowhl and colhl is not None and j==colhl: fc='#c9b2e0'
            elif rowhl is not None and i==rowhl: fc='#f8d7bf'
            elif colhl is not None and j==colhl: fc='#cfdcf7'
            ax.add_patch(Rectangle((x+j*cw,ytop-(i+1)*ch),cw,ch,fc=fc,ec='white',lw=2))
            ax.text(x+j*cw+cw/2,ytop-(i+0.5)*ch,fmt.format(M[i,j]).replace('\u2212','-'),ha='center',va='center',fontsize=9.5,color=G)
    ax.add_patch(Rectangle((x,ytop-r*ch),c*cw,r*ch,fc='none',ec=G,lw=1.1))
    ax.text(x+c*cw/2,ytop+0.62 if collab else ytop+0.25,name,ha='center',fontsize=12.5,color=namecol,fontweight='bold')
    ax.text(x+c*cw/2,ytop-r*ch-0.35,shape,ha='center',va='top',fontsize=9.5,color=G)
    if collab:
        for j,t in enumerate(collab): ax.text(x+j*cw+cw/2,ytop+0.2,t,ha='center',fontsize=8,color=G)
    if rowlab:
        for i,t in enumerate(rowlab): ax.text(x-0.12,ytop-(i+0.5)*ch,t,ha='right',va='center',fontsize=8.5,color=O if i==rowhl else G)
    return x+c*cw
def op(x,y,t,fs=15): ax.text(x,y,t,ha='center',va='center',fontsize=fs,color=G)
samp=['샘플 1','샘플 2','샘플 3']
# Row 1: hidden layer
yt=10.6; ym=yt-1.5*ch
ax.text(0.1,12.0,'① 은닉층  X · W1 + b1 = Z1  →  시그모이드  →  A1',fontsize=13,color=G,fontweight='bold')
e=grid(1.6,yt,X,'X','(3, 3)','{:g}',rowhl=0,rowlab=samp,collab=['특성1','특성2','특성3'])
op(e+0.4,ym,'·')
e=grid(e+0.8,yt,W1,'W1','(3, 2)','{:g}',colhl=0,collab=['뉴런 A','뉴런 B'],namecol=B)
op(e+0.4,ym,'+')
e=grid(e+0.8,yt-ch,b1[None,:],'b1','(2,)','{:g}',collab=['뉴런 A','뉴런 B'])
op(e+0.4,ym,'=')
e=grid(e+0.8,yt,Z1,'Z1','(3, 2)','{:.1f}',rowhl=0,colhl=0,collab=['뉴런 A','뉴런 B'])
ax.annotate('',xy=(e+1.9,ym),xytext=(e+0.25,ym),arrowprops=dict(arrowstyle='-|>',color=G,lw=1.3))
ax.text(e+1.07,ym+0.3,'시그모이드',ha='center',fontsize=9,color=G)
e=grid(e+2.2,yt,A1,'A1','(3, 2)','{:.3f}',rowhl=0,colhl=0,collab=['뉴런 A','뉴런 B'],namecol=O)
ax.text(e+0.4,yt-0.2,'샘플 1, 뉴런 A의 계산:\n1×0.5 + 2×0.2 + 0×(-0.1) + 0 = 0.9\n시그모이드(0.9) = 0.711',fontsize=9.5,color=P,va='top',linespacing=1.5)
ax.text(e+0.4,yt-2.0,'행 = 샘플 (3개)\n열 = 은닉층 뉴런 (A, B)',fontsize=9.5,color=G,va='top',linespacing=1.5)
# Row 2: output layer
yt=5.4; ym=yt-1.5*ch
ax.text(0.1,6.8,'② 출력층  A1 · W2 + b2 = Z2  →  시그모이드  →  A2  →  0.5 기준  →  예측',fontsize=13,color=G,fontweight='bold')
e=grid(1.6,yt,A1,'A1','(3, 2)','{:.3f}',rowhl=0,rowlab=samp,collab=['뉴런 A','뉴런 B'],namecol=O)
op(e+0.4,ym,'·')
e=grid(e+0.8,yt-0.5*ch,W2,'W2','(2, 1)','{:g}',collab=['출력'],namecol=B)
op(e+0.4,ym,'+')
e=grid(e+0.8,yt-ch,np.array([[b2]]),'b2','숫자 1개','{:g}')
op(e+0.4,ym,'=')
e=grid(e+0.8,yt,Z2,'Z2','(3, 1)','{:.3f}',rowhl=0)
ax.annotate('',xy=(e+1.9,ym),xytext=(e+0.25,ym),arrowprops=dict(arrowstyle='-|>',color=G,lw=1.3))
ax.text(e+1.07,ym+0.3,'시그모이드',ha='center',fontsize=9,color=G)
e=grid(e+2.2,yt,A2,'A2','(3, 1)','{:.3f}',rowhl=0,namecol=GR)
ax.annotate('',xy=(e+1.9,ym),xytext=(e+0.25,ym),arrowprops=dict(arrowstyle='-|>',color=G,lw=1.3))
ax.text(e+1.07,ym+0.3,'0.5 기준',ha='center',fontsize=9,color=G)
e=grid(e+2.2,yt,Yh.astype(float),'예측','(3, 1)','{:g}',rowhl=0)
ax.text(e+0.4,yt-0.2,'샘플 1의 계산:\n0.711×1 + 0.622×(-1) + 0 = 0.088\n시그모이드(0.088) = 0.522 → 1',fontsize=9.5,color=O,va='top',linespacing=1.5)
ax.text(e+0.4,yt-2.0,'행 = 샘플 (3개)\n열 = 출력층 뉴런 (1개)',fontsize=9.5,color=G,va='top',linespacing=1.5)
fig.savefig(f'{OUT}/4-17-forward-numbers.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/4-17-forward-numbers.png',dpi=180,bbox_inches='tight')
