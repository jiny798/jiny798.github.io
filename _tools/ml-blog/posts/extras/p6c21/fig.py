import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyArrowPatch, Rectangle, FancyBboxPatch
OUT=sys.argv[1]
B,O,G,GR,P,LG,NV='#2f6fdb','#e8772e','#444444','#2a9d5c','#7a3fb0','#888888','#27406b'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
def arr(ax,p,q,c=G,lw=2,ms=17):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw,zorder=7))
x=np.array([2,8,3,7,1,2,0,4,5]); w_r=np.array([3,5,1,2]); s0=int(np.dot(x[:4],w_r)); assert s0==63
X0,X1,Y0,Y1=-0.4,18.6,-16.2,1.4; u=0.44
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
TX=10.6
# panel 1
ax.add_patch(FancyBboxPatch((-0.2,-5.3),18.6,6.3,boxstyle='round,pad=0.02,rounding_size=0.2',fc='#f7f9fe',ec='#c9d7f3',lw=1.4))
ax.text(0.2,0.45,'파트 2~4: 1차원으로 계산 규칙 연습하기',ha='left',va='center',fontsize=14,color=B,fontweight='bold')
c=0.9; x0=1.4; y=-1.35
arr(ax,(x0+4*c+0.1,y+0.4),(x0+7*c,y+0.4),O)
ax.text(x0+4*c+0.1,y+0.55,'한 방향(→)으로만 밀어요',ha='left',va='bottom',fontsize=11.5,color=O)
for j,v in enumerate(x):
    ax.add_patch(Rectangle((x0+j*c,y-c),c,c,fc='#f2f2f2',ec='white',lw=2))
    ax.text(x0+j*c+c/2,y-c/2,str(v),ha='center',va='center',fontsize=13.5,color=G,family=M)
ax.add_patch(Rectangle((x0,y-c),4*c,c,fc='none',ec=O,lw=3,zorder=6))
ax.text(x0-0.2,y-c/2,'x',ha='right',va='center',fontsize=13,color=G,family=M)
yw=y-c-0.35
for j,v in enumerate(w_r):
    ax.add_patch(Rectangle((x0+j*c,yw-c),c,c,fc='#fbe4d4',ec='white',lw=2))
    ax.text(x0+j*c+c/2,yw-c/2,str(v),ha='center',va='center',fontsize=13.5,color=G,family=M)
ax.text(x0-0.2,yw-c/2,'w_r',ha='right',va='center',fontsize=13,color=O,family=M)
ax.text(x0,yw-c-0.6,f'2×3 + 8×5 + 3×1 + 7×2 = {s0}',ha='left',va='center',fontsize=12,color=G,family=M)
ax.text(TX,-1.0,'이미지를 펼친 게 아니라\n그냥 숫자 한 줄이에요.',ha='left',va='top',fontsize=12.5,color=G,fontweight='bold',linespacing=1.45)
ax.text(TX,-2.5,'"겹친 칸끼리 곱해서 모두 더하기"를\n손으로 따라가기 쉽게 1차원으로\n먼저 연습하는 거예요.',ha='left',va='top',fontsize=12,color=G,linespacing=1.45)
# panel 2
yt=-6.1
ax.add_patch(FancyBboxPatch((-0.2,yt-9.9),18.6,9.8,boxstyle='round,pad=0.02,rounding_size=0.2',fc='#fffaf5',ec='#f1cfb3',lw=1.4))
ax.text(0.2,yt-0.55,'파트 5부터: 실제 이미지는 2차원 그대로 계산해요',ha='left',va='center',fontsize=14,color=O,fontweight='bold')
c2=0.95; gx=1.4; gy=yt-2.0
img=np.zeros((7,7),int); img[:,3]=1
for i in range(7):
    for j in range(7):
        ax.add_patch(Rectangle((gx+j*c2,gy-(i+1)*c2),c2,c2,fc=NV if img[i,j] else 'white',ec='#bbbbbb',lw=1))
wi,wj=1,2
ax.add_patch(Rectangle((gx+wj*c2,gy-(wi+3)*c2),3*c2,3*c2,fc=O,alpha=0.18,ec='none',zorder=5))
ax.add_patch(Rectangle((gx+wj*c2,gy-(wi+3)*c2),3*c2,3*c2,fc='none',ec=O,lw=3,zorder=6))
cx=gx+(wj+1.5)*c2
for k,t in enumerate(['위','중심','아래']):
    ax.text(cx,gy-(wi+0.5+k)*c2,t,ha='center',va='center',fontsize=10.5 if t=='중심' else 11,color='white',fontweight='bold',zorder=8)
arr(ax,(gx+wj*c2,gy+0.35),(gx+7*c2,gy+0.35),O)
arr(ax,(gx-0.35,gy-wi*c2),(gx-0.35,gy-7*c2),O)
ax.text(gx,gy-7*c2-0.5,'오른쪽(→)으로 밀고, 끝에 닿으면 한 줄 내려요(↓)',ha='left',va='center',fontsize=11.5,color=O)
ax.text(TX,yt-2.2,'3×3 창 안에 위, 아래, 옆 이웃\n9칸이 한꺼번에 들어와요.',ha='left',va='top',fontsize=12.5,color=G,fontweight='bold',linespacing=1.45)
ax.text(TX,yt-3.8,'이미지를 펼치지 않으니\n위아래 정보가 그대로 살아 있어요.',ha='left',va='top',fontsize=12,color=G,linespacing=1.45)
ax.text(TX,yt-5.4,'계산 규칙은 1차원과 같아요.\n겹친 9칸끼리 곱해서 모두 더하면\n결과 1칸이 나와요.',ha='left',va='top',fontsize=12,color=G,linespacing=1.45)
fig.savefig(f'{OUT}/6-c21-1d-vs-2d.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c21-1d-vs-2d.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok')
