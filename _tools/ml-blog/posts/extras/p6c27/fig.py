import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle, FancyArrowPatch
OUT=sys.argv[1]
B,O,G,LG='#2f6fdb','#e8772e','#444444','#888888'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
img=np.array([[[255,0,0],[0,255,0]],[[0,0,255],[255,255,255]]])   # 본문 맛보기와 같은 이미지
PIX={(255,0,0):'#e53935',(0,255,0):'#43a047',(0,0,255):'#1e88e5',(255,255,255):'#ffffff'}
CH=[('채널 0 (빨강)','#c62828','#f4b4b4'),('채널 1 (초록)','#2e7d32','#b9e0bb'),('채널 2 (파랑)','#1565c0','#b3d4f5')]
X0,X1,Y0,Y1=-0.2,13.9,-13.3,0.6; u=0.46
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
# ---- 위: 컬러 이미지를 채널별로 나누기
ax.text(0.0,0.1,'2×2 컬러 이미지 한 장을 채널별로 나누면',ha='left',va='center',fontsize=12.5,color=G,fontweight='bold')
s=1.05; top=-1.0
for i in range(2):
    for j in range(2):
        ax.add_patch(Rectangle((0.3+j*s,top-(i+1)*s),s,s,fc=PIX[tuple(img[i,j])],ec='#bbbbbb',lw=1.2))
ax.add_patch(Rectangle((0.3,top-s),s,s,fc='none',ec=O,lw=2.4,zorder=5))
ax.text(0.3+s,top-2*s-0.35,'픽셀 4개',ha='center',va='top',fontsize=10.5,color=LG)
ax.add_patch(FancyArrowPatch((2.75,top-s),(3.75,top-s),arrowstyle='-|>',mutation_scale=16,color=G,lw=1.6))
c=0.95
for k,(lab,dc,lc) in enumerate(CH):
    x0=4.15+k*3.25
    ax.text(x0+c,top+0.3,lab,ha='center',va='center',fontsize=11,color=dc,fontweight='bold')
    for i in range(2):
        for j in range(2):
            v=img[i,j,k]
            ax.add_patch(Rectangle((x0+j*c,top-(i+1)*c),c,c,fc=lc if v else '#f4f4f4',ec='white',lw=1.5))
            ax.text(x0+(j+0.5)*c,top-(i+0.5)*c,str(v),ha='center',va='center',fontsize=10.5,color=G,family=M)
    ax.add_patch(Rectangle((x0,top-c),c,c,fc='none',ec=O,lw=2.2,zorder=5))
ax.text(4.15,top-2*c-0.45,'왼쪽 위 픽셀 하나 = 세 장의 같은 자리를 모은 숫자 3개',ha='left',va='top',fontsize=10.5,color=O)
ax.text(4.15,top-2*c-1.15,'[255, 0, 0]',ha='left',va='top',fontsize=10.5,color=O,family=M)
ax.text(6.45,top-2*c-1.12,'→ 빨강만 가득해서 빨간색',ha='left',va='top',fontsize=10.5,color=O)
# ---- 아래: 채널 수 비교
yb=-6.0
ax.text(0.0,yb,'채널 수 = 같은 크기의 2차원 배열이 몇 장 겹쳐 있나',ha='left',va='center',fontsize=12.5,color=G,fontweight='bold')
def stack(x0,y0,n,cols,d):
    s=0.5
    for k in range(n-1,-1,-1):
        ox=x0+k*d; oy=y0+k*d
        for i in range(3):
            for j in range(3):
                ax.add_patch(Rectangle((ox+j*s,oy+i*s),s,s,fc=cols[k%len(cols)],ec='white',lw=1.0))
    return x0+1.5+(n-1)*d
P=[(0.5,1,['#bdbdbd'],0.0,'흑백 이미지','밝기 1장','채널 1개','(높이, 너비, 1)'),
   (5.0,3,['#e57373','#81c784','#64b5f6'],0.22,'컬러 이미지','빨강·초록·파랑 3장','채널 3개','(높이, 너비, 3)'),
   (9.4,10,['#f7c59f','#cfe3fb','#d6eecf','#e6d9f4','#fde0c4'],0.15,'합성곱층의 출력','커널 10개 → 특성 맵 10장','채널 10개','(높이, 너비, 10)')]
for x0,n,cols,d,t1,t2,t3,t4 in P:
    y0=yb-3.35
    xr=stack(x0,y0,n,cols,d)
    cx=x0+0.75+(n-1)*d/2
    ax.text(cx,y0-0.35,t1,ha='center',va='top',fontsize=11.5,color=G,fontweight='bold')
    ax.text(cx,y0-1.0,t2,ha='center',va='top',fontsize=10,color=LG)
    ax.text(cx,y0-1.65,t3,ha='center',va='top',fontsize=11.5,color=O,fontweight='bold')
    ax.text(cx,y0-2.3,t4,ha='center',va='top',fontsize=10.5,color=G)
ax.text(0.0,-12.85,'여러 장을 한꺼번에 넣을 때는 맨 앞에 샘플 수를 붙여요:',ha='left',va='center',fontsize=11,color=G)
ax.text(7.95,-12.85,'(샘플 수, 높이, 너비, 채널 수)',ha='left',va='center',fontsize=11.5,color=B,fontweight='bold')
fig.savefig(f'{OUT}/6-c27-channels-intro.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c27-channels-intro.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok')
