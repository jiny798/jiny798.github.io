import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle
OUT=sys.argv[1]
B,O,G,P,GR,R='#2f6fdb','#e8772e','#444444','#7a3fb0','#2a9d5c','#d64545'
plt.rcParams.update({'svg.fonttype':'path','font.size':11})
X=np.array([[1.,2,0],[0,1,3],[2,0,1]]);Y=np.array([[1.],[0],[1]]);W1=np.array([[.5,-.3],[.2,.4],[-.1,.6]]);W2=np.array([[1.],[-1]])
s=lambda z:1/(1+np.exp(-z));A1=s(X@W1);A2=s(A1@W2);E=-(Y-A2);Gd=A1.T@E;W2n=W2-0.1*Gd/3
print(np.round(Gd.ravel(),3), np.round(W2n.ravel(),4))
cw,ch=1.3,0.62
fig,ax=plt.subplots(figsize=(17,6.2)); ax.set_xlim(0,36); ax.set_ylim(-0.2,12.4); ax.axis('off'); ax.set_aspect('equal')
def grid(x,ytop,M,name,shape,fmt='{:.3f}',rowhl=None,rowlab=None,collab=None,namecol=G,fc0='#f4f6fb',hl='#f8d7bf'):
    r,c=M.shape
    for i in range(r):
        for j in range(c):
            fc=hl if (rowhl is not None and i==rowhl) else fc0
            ax.add_patch(Rectangle((x+j*cw,ytop-(i+1)*ch),cw,ch,fc=fc,ec='white',lw=2))
            ax.text(x+j*cw+cw/2,ytop-(i+0.5)*ch,fmt.format(M[i,j]).replace('-','−').replace('−','-'),ha='center',va='center',fontsize=9.5,color=G)
    ax.add_patch(Rectangle((x,ytop-r*ch),c*cw,r*ch,fc='none',ec=G,lw=1.1))
    ax.text(x+c*cw/2,ytop+(0.62 if collab else 0.25),name,ha='center',fontsize=12.5,color=namecol,fontweight='bold')
    ax.text(x+c*cw/2,ytop-r*ch-0.35,shape,ha='center',va='top',fontsize=9.5,color=G,linespacing=1.4)
    if collab:
        for j,t in enumerate(collab): ax.text(x+j*cw+cw/2,ytop+0.2,t,ha='center',fontsize=8,color=G)
    if rowlab:
        for i,t in enumerate(rowlab): ax.text(x-0.12,ytop-(i+0.5)*ch,t,ha='right',va='center',fontsize=8.5,color=G)
    return x+c*cw
def op(x,y,t,fs=15): ax.text(x,y,t,ha='center',va='center',fontsize=fs,color=G)
samp=['샘플 1','샘플 2','샘플 3']
yt=10.6; ym=yt-1.5*ch
ax.text(0.1,12.0,'① 오차 구하기:  -(Y - A2)',fontsize=13,color=G,fontweight='bold')
e=grid(1.6,yt,Y,'Y','(3, 1)\n정답\n(1=양성, 0=악성)','{:g}',rowlab=samp,namecol=B)
op(e+0.9,ym,'-')
e=grid(e+1.8,yt,A2,'A2','(3, 1)\n모델이 낸\n확률','{:.3f}',namecol=GR)
op(e+0.9,ym,'=')
e=grid(e+1.8,yt,Y-A2,'Y - A2','(3, 1)\n정답 - 확률','{:+.3f}')
ax.annotate('',xy=(e+2.0,ym),xytext=(e+0.25,ym),arrowprops=dict(arrowstyle='-|>',color=G,lw=1.3))
ax.text(e+1.12,ym+0.3,'부호 뒤집기',ha='center',fontsize=9,color=G)
e=grid(e+2.3,yt,E,'-(Y - A2)','(3, 1)\n오차 (코드의 err)','{:+.3f}',namecol=R,fc0='#fbe3e3')
ax.text(e+0.5,yt-0.1,'음수: 정답이 1인데 확률을 너무 낮게 냈어요\n        → 확률을 올려야 해요\n양수: 정답이 0인데 확률을 너무 높게 냈어요\n        → 확률을 내려야 해요',fontsize=9.5,color=R,va='top',linespacing=1.5)
yt=4.3; ym=yt-1.5*ch
ax.text(0.1,5.9,'② W2의 그레이디언트:  A1ᵀ · 오차'.replace('ᵀ','$^T$'),fontsize=13,color=G,fontweight='bold')
e=grid(1.6,yt,A1,'A1','(3, 2)\n은닉층 출력','{:.3f}',rowlab=samp,collab=['뉴런1','뉴런2'],namecol=O)
ax.annotate('',xy=(e+2.0,ym),xytext=(e+0.25,ym),arrowprops=dict(arrowstyle='-|>',color=G,lw=1.3))
ax.text(e+1.12,ym+0.3,'눕히기 (T)',ha='center',fontsize=9,color=G)
e=grid(e+3.3,yt-0.5*ch,A1.T,'A1$^T$','(2, 3)\n행=뉴런, 열=샘플','{:.3f}',rowlab=['뉴런1','뉴런2'],collab=samp,rowhl=0,hl='#cfdcf7',namecol=O)
op(e+0.45,ym,'·')
e=grid(e+0.9,yt,E,'오차','(3, 1)','{:+.3f}',namecol=R,fc0='#fbe3e3')
op(e+0.45,ym,'=')
e=grid(e+0.9,yt-0.5*ch,Gd,'∂L/∂W2','(2, 1)\nW2와 같은 크기','{:+.3f}',rowhl=0,hl='#cfdcf7',namecol=P)
ax.text(e+0.5,yt-0.1,'뉴런1 칸 = 0.711×(-0.478) + 0.475×0.395 + 0.711×(-0.447)\n             = -0.470\n→ 샘플마다 (뉴런1 출력 × 오차)를 구해서 더한 값',fontsize=9.5,color=B,va='top',linespacing=1.5)
ax.text(e+0.5,yt-3.0,'W2 고치기:  W2 - 학습률 × (그레이디언트 ÷ 샘플 수)\n뉴런1:  1 - 0.1 × (-0.470 ÷ 3) = 1.016  (커져요)',fontsize=9.5,color=G,va='top',linespacing=1.5)
fig.savefig(f'{OUT}/w2grad-m3.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/w2grad-m3.png',dpi=180,bbox_inches='tight')
