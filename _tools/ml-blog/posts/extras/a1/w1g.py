import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle
OUT=sys.argv[1]
B,O,G,P,GR,R='#2f6fdb','#e8772e','#444444','#7a3fb0','#2a9d5c','#d64545'
plt.rcParams.update({'svg.fonttype':'path','font.size':11})
X=np.array([[1.,2,0],[0,1,3],[2,0,1]]);Y=np.array([[1.],[0],[1]]);W1=np.array([[.5,-.3],[.2,.4],[-.1,.6]]);W2=np.array([[1.],[-1]])
s=lambda z:1/(1+np.exp(-z));A1=s(X@W1);A2=s(A1@W2);E=-(Y-A2)
EW=E@W2.T;D=A1*(1-A1);H=EW*D;Gd=X.T@H
cw,ch=1.3,0.62
fig,ax=plt.subplots(figsize=(17,9.2)); ax.set_xlim(0,36); ax.set_ylim(0.9,19.2); ax.axis('off'); ax.set_aspect('equal')
def grid(x,ytop,M,name,shape,fmt='{:.3f}',hl=None,hlc='#f8d7bf',rowlab=None,collab=None,namecol=G,fc0='#f4f6fb'):
    r,c=M.shape
    for i in range(r):
        for j in range(c):
            on = hl is not None and ((hl[0] is None or hl[0]==i) and (hl[1] is None or hl[1]==j))
            ax.add_patch(Rectangle((x+j*cw,ytop-(i+1)*ch),cw,ch,fc=hlc if on else fc0,ec='white',lw=2))
            ax.text(x+j*cw+cw/2,ytop-(i+0.5)*ch,fmt.format(M[i,j]),ha='center',va='center',fontsize=9.5,color=G)
    ax.add_patch(Rectangle((x,ytop-r*ch),c*cw,r*ch,fc='none',ec=G,lw=1.1))
    ax.text(x+c*cw/2,ytop+(0.62 if collab else 0.25),name,ha='center',fontsize=12.5,color=namecol,fontweight='bold')
    ax.text(x+c*cw/2,ytop-r*ch-0.35,shape,ha='center',va='top',fontsize=9.5,color=G,linespacing=1.4)
    if collab:
        for j,t in enumerate(collab): ax.text(x+j*cw+cw/2,ytop+0.2,t,ha='center',fontsize=8,color=G)
    if rowlab:
        for i,t in enumerate(rowlab): ax.text(x-0.12,ytop-(i+0.5)*ch,t,ha='right',va='center',fontsize=8.5,color=G)
    return x+c*cw
def op(x,y,t,fs=15): ax.text(x,y,t,ha='center',va='center',fontsize=fs,color=G)
def title(y,t): ax.text(0.1,y,t,fontsize=13,color=G,fontweight='bold')
def note(x,y,t,col=G): ax.text(x,y,t,fontsize=9.5,color=col,va='top',linespacing=1.5)
samp=['샘플 1','샘플 2','샘플 3']; nn=['뉴런1','뉴런2']
# step 1
title(18.8,'① 오차를 은닉 뉴런에게 나눠 주기:  오차 · W2$^T$')
yt=17.4; ym=yt-1.5*ch
e=grid(1.6,yt,E,'오차','(3, 1)\n출력층에서 구한 값','{:+.3f}',rowlab=samp,namecol=R,fc0='#fbe3e3',hl=(0,None))
op(e+0.6,ym,'·')
e=grid(e+1.2,yt-ch,W2.T,'W2$^T$','(1, 2)\nW2를 눕힌 것','{:+g}',collab=nn,namecol=B)
op(e+0.6,ym,'=')
e=grid(e+1.2,yt,EW,'오차 · W2$^T$','(3, 2)\n행=샘플, 열=뉴런','{:+.3f}',collab=nn,hl=(0,None))
note(e+0.6,yt-0.05,'샘플 1:  뉴런1 몫 = -0.478 × (+1) = -0.478\n            뉴런2 몫 = -0.478 × (-1) = +0.478  (부호가 뒤집혀요)\n→ 출력층 오차를 뉴런마다 W2만큼 나눠 줘요')
# step 2
title(13.0,'② 시그모이드를 거꾸로 통과하기:  ⊙ A1 ⊙ (1 - A1)')
yt=11.6; ym=yt-1.5*ch
e=grid(1.6,yt,EW,'오차 · W2$^T$','(3, 2)','{:+.3f}',rowlab=samp,collab=nn,hl=(0,None))
op(e+0.6,ym,'⊙')
e=grid(e+1.2,yt,D,'A1 ⊙ (1 - A1)','(3, 2)\n시그모이드 기울기\n(최대 0.25)','{:.3f}',collab=nn,hl=(0,None))
op(e+0.6,ym,'=')
e=grid(e+1.2,yt,H,'err_to_hidden','(3, 2)\n은닉 뉴런에\n도착한 오차','{:+.3f}',collab=nn,namecol=O,fc0='#fdf1e8',hl=(0,None))
note(e+0.6,yt-0.05,'⊙ = 같은 자리끼리 곱하기 (넘파이 *)\n샘플 1, 뉴런1:  -0.478 × 0.206 = -0.098\n샘플 1, 뉴런2:  +0.478 × 0.235 = +0.112\n예: 뉴런1 출력 0.711 → 0.711 × (1 - 0.711) = 0.206')
# step 3
title(7.2,'③ W1의 그레이디언트:  X$^T$ · err_to_hidden')
yt=5.4; ym=yt-1.5*ch
e=grid(1.6,yt,X,'X','(3, 3)\n입력 (행=샘플)','{:g}',rowlab=samp,collab=['특성1','특성2','특성3'])
ax.annotate('',xy=(e+2.0,ym),xytext=(e+0.25,ym),arrowprops=dict(arrowstyle='-|>',color=G,lw=1.3))
ax.text(e+1.12,ym+0.3,'눕히기 (T)',ha='center',fontsize=9,color=G)
e=grid(e+3.3,yt,X.T,'X$^T$','(3, 3)\n행=특성, 열=샘플','{:g}',rowlab=['특성1','특성2','특성3'],collab=samp,hl=(0,None),hlc='#cfdcf7')
op(e+0.6,ym,'·')
e=grid(e+1.2,yt,H,'err_to_hidden','(3, 2)','{:+.3f}',collab=nn,namecol=O,fc0='#fdf1e8',hl=(None,0),hlc='#f8d7bf')
op(e+0.6,ym,'=')
e=grid(e+1.2,yt,Gd,'∂L/∂W1','(3, 2)\nW1과 같은 크기','{:+.3f}',collab=nn,namecol=P,hl=(0,0),hlc='#c9b2e0')
note(e+0.6,yt-0.05,'(특성1, 뉴런1) 칸\n= 1×(-0.098) + 0×(+0.099) + 2×(-0.092) = -0.282\n→ 샘플마다 (특성값 × 은닉 뉴런에 도착한 오차)를\n   구해서 더한 값')
fig.savefig(f'{OUT}/w1grad-m3.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/w1grad-m3.png',dpi=180,bbox_inches='tight')
