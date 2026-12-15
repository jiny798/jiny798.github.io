import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle, FancyArrowPatch
OUT=sys.argv[1]
B,O,G,LG='#2f6fdb','#e8772e','#444444','#888888'
M=['DejaVu Sans Mono','NanumGothic']
CK=['#cfe3fb','#d6eecf','#fde0c4','#e6d9f4']     # w[0]~w[3] 색
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
w=np.array([2,1,5,3]); x=np.array([1,0,2]); T=2
assert list(np.convolve(x,w))==[2,1,9,5,10,6]
X0,X1,Y0,Y1=-0.1,12.6,-10.75,0.8; u=0.47
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
c=1.4; h=1.15; gx=3.85; ytop=-0.25; rh=1.38
for t in range(6):
    ax.text(gx+(t+0.5)*c,0.25,f'{t}초',ha='center',va='center',fontsize=12,color=O if t==T else LG,fontweight='bold' if t==T else 'normal')
for i in range(3):
    y=ytop-i*rh
    ax.text(gx-0.2,y-h/2,f'{i}초 박수 (세기 {x[i]})',ha='right',va='center',fontsize=11.5,color=B)
    for k in range(4):
        t=i+k
        ax.add_patch(Rectangle((gx+t*c+0.04,y-h),c-0.08,h,fc=CK[k],ec='white',lw=1.5,alpha=1 if x[i] else 0.55))
        ax.text(gx+(t+0.5)*c,y-h*0.38,f'w[{k}]',ha='center',va='center',fontsize=12.5,color=G,family=M)
        ax.text(gx+(t+0.5)*c,y-h*0.78,f'{x[i]}×{w[k]}',ha='center',va='center',fontsize=9.5,color=LG,family=M)
ax.add_patch(Rectangle((gx+T*c-0.02,ytop-2*rh-h-0.12),c+0.04,2*rh+h+0.24,fc='none',ec=O,lw=2.2,zorder=5))
ax.text(gx+(T+0.5)*c,ytop-2*rh-h-0.45,'↓ 위에서부터',ha='center',va='top',fontsize=10.5,color=O)
ax.text(gx+3.5*c+0.3,ytop-2*rh-h-0.45,'(박수마다 한 칸씩 오른쪽으로 밀려서 계단 모양)',ha='left',va='top',fontsize=10.5,color=LG)
# 아래: 2초 세로줄을 눕히기
yb=-6.25
ax.text(0.1,yb+0.55,'2초 세로줄을 위에서부터 차례로 옆으로 눕히면',ha='left',va='center',fontsize=12.5,color=G,fontweight='bold')
bx=3.0; bc=1.3
for k in range(3):
    ax.text(bx+(k+0.5)*bc,yb-0.2,f'{k}초 박수',ha='center',va='center',fontsize=10.5,color=B)
    ax.add_patch(Rectangle((bx+k*bc+0.04,yb-1.4),bc-0.08,1.0,fc='#c9d8f5',ec='white'))
    ax.text(bx+(k+0.5)*bc,yb-0.9,str(x[k]),ha='center',va='center',fontsize=14,color=G,family=M,fontweight='bold')
    wk=T-k
    ax.add_patch(Rectangle((bx+k*bc+0.04,yb-2.7),bc-0.08,1.0,fc=CK[wk],ec='white'))
    ax.text(bx+(k+0.5)*bc,yb-2.2,str(w[wk]),ha='center',va='center',fontsize=14,color=G,family=M,fontweight='bold')
    ax.text(bx+(k+0.5)*bc,yb-3.05,f'w[{wk}]',ha='center',va='center',fontsize=12,color=G,family=M)
ax.text(bx-0.2,yb-0.9,'x',ha='right',va='center',fontsize=13,color=B,family=M,fontweight='bold')
ax.text(bx-0.2,yb-2.2,'w',ha='right',va='center',fontsize=13,color=O,family=M,fontweight='bold')
ax.add_patch(FancyArrowPatch((bx+0.5*bc-0.15,yb-3.55),(bx+2.5*bc+0.15,yb-3.55),arrowstyle='-|>',mutation_scale=14,color=O,lw=1.6))
ax.text(bx+1.5*bc,yb-4.0,'w 번호가 2 → 1 → 0으로 줄어요',ha='center',va='top',fontsize=11.5,color=O,fontweight='bold')
ax.text(bx+3*bc+0.55,yb-1.55,'1×5 + 0×1 + 2×2',ha='left',va='center',fontsize=12.5,color=G,family=M)
ax.text(bx+3*bc+0.55,yb-2.45,'= 9',ha='left',va='center',fontsize=14,color=O,family=M,fontweight='bold')
ax.text(bx+3*bc+0.55,yb-3.35,'x는 앞에서부터,\nw는 번호를 거꾸로 읽어요',ha='left',va='center',fontsize=11,color=G,linespacing=1.4)
fig.savefig(f'{OUT}/6-c26-read-column.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c26-read-column.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok')
