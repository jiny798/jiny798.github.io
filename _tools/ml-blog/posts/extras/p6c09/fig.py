# [코드 6-12]와 같은 값으로 그리는 "채널이 여러 개인 합성곱" 그림
import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle, FancyArrowPatch, FancyBboxPatch
OUT=sys.argv[1]
B,O,G,LG='#2f6fdb','#e8772e','#444444','#888888'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
np.random.seed(42)
x_rgb = np.random.randint(0, 5, size=(2, 3, 3, 3)).astype(float)
w_rgb = np.random.randint(0, 3, size=(2, 2, 3, 5)).astype(float)
c_rgb = np.zeros((2, 2, 2, 5))
for n in range(2):
    for i in range(2):
        for j in range(2):
            for k in range(5):
                c_rgb[n,i,j,k] = np.sum(x_rgb[n,i:i+2,j:j+2,:]*w_rgb[:,:,:,k])
assert c_rgb[0,0,0,0]==40
X=x_rgb[0].astype(int); W=w_rgb.astype(int); C=c_rgb[0].astype(int)
CH=[('채널 0 (빨강)','#c62828','#f6c6c6','#fbe6e6'),('채널 1 (초록)','#2e7d32','#c8e6c9','#e9f5ea'),('채널 2 (파랑)','#1565c0','#c6dcf6','#e8f1fc')]
X0,X1,Y0,Y1=-0.15,14.2,-18.0,0.55; u=0.46
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
def grid(x0,ytop,a,s,fcf,fs,hl=None,ec='white'):
    h,w=a.shape
    for i in range(h):
        for j in range(w):
            ax.add_patch(Rectangle((x0+j*s,ytop-(i+1)*s),s,s,fc=fcf(i,j),ec=ec,lw=1.5))
            ax.text(x0+(j+0.5)*s,ytop-(i+0.5)*s,str(a[i,j]),ha='center',va='center',fontsize=fs,color=G,family=M)
    if hl: ax.add_patch(Rectangle((x0,ytop-hl*s),hl*s,hl*s,fc='none',ec=O,lw=2.3,zorder=5))
# ---- ①
ax.text(0.0,0.05,'① 0번 샘플의 왼쪽 위 칸: 커널 0번과 채널마다 곱하고, 모두 더해요',ha='left',va='center',fontsize=12.5,color=G,fontweight='bold')
cxs=[3.3,7.55,11.8]; s=0.62; ks=0.62
ax.text(0.75,-2.35,'입력\n0번 샘플',ha='center',va='center',fontsize=10.5,color=B,fontweight='bold',linespacing=1.35)
ax.text(0.75,-4.55,'커널\n0번',ha='center',va='center',fontsize=10.5,color=O,fontweight='bold',linespacing=1.35)
sums=[]
for c,(lab,dc,lc,vl) in enumerate(CH):
    cx=cxs[c]
    ax.text(cx,-0.95,lab,ha='center',va='center',fontsize=11,color=dc,fontweight='bold')
    grid(cx-1.5*s,-1.4,X[:,:,c],s,lambda i,j,lc=lc,vl=vl: lc if (i<2 and j<2) else vl,10.5,hl=2)
    grid(cx-ks,-3.9,W[:,:,c,0],ks,lambda i,j,lc=lc: lc,10.5)
    xs=X[0:2,0:2,c].ravel(); ws=W[:,:,c,0].ravel(); v=int(np.sum(xs*ws)); sums.append(v)
    ax.text(cx,-5.55,' + '.join(f'{a}×{b}' for a,b in zip(xs,ws)),ha='center',va='center',fontsize=9.6,color=G,family=M)
    ax.text(cx,-6.15,f'= {v}',ha='center',va='center',fontsize=12,color=dc,family=M,fontweight='bold')
for k in range(2):
    ax.text((cxs[k]+cxs[k+1])/2,-6.15,'+',ha='center',va='center',fontsize=16,color=G)
assert sum(sums)==C[0,0,0]
ax.add_patch(FancyBboxPatch((2.2,-7.55),10.6,0.85,boxstyle='round,pad=0.02,rounding_size=0.15',fc='#fdf0e6',ec=O,lw=1.3))
ax.text(4.45,-7.12,f'{sums[0]} + {sums[1]} + {sums[2]} = {C[0,0,0]}',ha='center',va='center',fontsize=12.5,color=O,family=M,fontweight='bold')
ax.text(6.75,-7.12,'→ 출력 채널 0의 왼쪽 위 칸 (숫자 1개)',ha='left',va='center',fontsize=11,color=O)
# ---- ②
yb=-8.6
ax.text(0.0,yb,'② 커널 5개를 모두 쓰면 출력도 5장 = 출력 채널 5개 (0번 샘플)',ha='left',va='center',fontsize=12.5,color=G,fontweight='bold')
KC=['#e57373','#81c784','#64b5f6']
for k in range(5):
    cx=1.5+k*2.8
    ax.text(cx,yb-0.85,f'커널 {k}번',ha='center',va='center',fontsize=11,color=O if k==0 else G,fontweight='bold')
    ss=0.42; d=0.2; bx=cx-ss-d; by=yb-2.75
    for c in range(2,-1,-1):
        for i in range(2):
            for j in range(2):
                ax.add_patch(Rectangle((bx+c*d+j*ss,by+c*d+(1-i)*ss),ss,ss,fc=KC[c],ec='white',lw=1.0))
    ax.text(cx,by-0.3,'2×2×3',ha='center',va='center',fontsize=9.5,color=LG,family=M)
    ax.add_patch(FancyArrowPatch((cx,by-0.6),(cx,by-1.35),arrowstyle='-|>',mutation_scale=13,color=G,lw=1.4))
    os_=0.62
    grid(cx-os_,by-1.5,C[:,:,k],os_,lambda i,j: '#fde0c4',10.5,hl=(1 if k==0 else None))
    ax.text(cx,by-2.95,f'출력 채널 {k}',ha='center',va='top',fontsize=10,color=G)
ax.text(0.0,-15.1,'0번 샘플의 출력은 2×2 특성 맵 5장이라 (2, 2, 5)예요. 1번 샘플도 같은 커널 5개로 똑같이 계산해요.',ha='left',va='center',fontsize=10.5,color=G)
# ---- 모양 정리
ax.add_patch(FancyBboxPatch((0.0,-17.85),14.0,2.15,boxstyle='round,pad=0.02,rounding_size=0.15',fc='#f6f6f6',ec='#cccccc',lw=1.1))
rows=[('입력 x_rgb','(2, 3, 3, 3)','(샘플 수, 높이, 너비, 채널 수)'),
      ('커널 w_rgb','(2, 2, 3, 5)','(높이, 너비, 입력 채널 수, 커널 수)'),
      ('출력 c_rgb','(2, 2, 2, 5)','(샘플 수, 높이, 너비, 커널 수)')]
for r,(a,b,c) in enumerate(rows):
    y=-16.12-r*0.62
    ax.text(0.35,y,a.split()[0],ha='left',va='center',fontsize=10.5,color=G)
    ax.text(1.25,y,a.split()[1],ha='left',va='center',fontsize=10.5,color=G,family=M)
    ax.text(3.15,y,b,ha='left',va='center',fontsize=10.5,color=B,family=M,fontweight='bold')
    ax.text(5.85,y,'= '+c,ha='left',va='center',fontsize=10.5,color=G)
fig.savefig(f'{OUT}/6-c09-channels.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c09-channels.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok', sums, C[:,:,0].tolist())
