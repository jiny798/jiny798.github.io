import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle, FancyArrowPatch
OUT=sys.argv[1]
B,O,G,R,GR,P='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c','#7a3fb0'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':10.5})
np.random.seed(42); w1=np.random.normal(0,1,(30,10))
fig=plt.figure(figsize=(14,6.4))
# left: bell curve with first 10 draws
ax=fig.add_axes([0.03,0.18,0.30,0.62])
xs=np.linspace(-4,4,300); ys=np.exp(-xs**2/2)/np.sqrt(2*np.pi)
ax.fill_between(xs,ys,color=B,alpha=0.12); ax.plot(xs,ys,color=B,lw=2)
ax.axvspan(-2,2,color=GR,alpha=0.06,lw=0)
first=w1.ravel()[:10]
for k,v in enumerate(first):
    ax.plot([v],[0.012+0.028*k],'o',color=O,ms=6)
    ax.text(v+0.12,0.012+0.028*k,f'{k+1}번째: {v:.2f}',fontsize=8.5,va='center',color=G)
ax.set_yticks([]); ax.set_xticks([-3,-2,-1,0,1,2,3])
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.set_title('① normal(0, 1): 평균 0, 표준 편차 1인\n종 모양에서 숫자를 하나씩 뽑아요',fontsize=11,color=G)
ax.text(0,-0.09,'0 근처가 가장 잘 뽑히고, 약 95%는 -2 ~ 2 사이예요',ha='center',fontsize=9.5,color=GR,transform=ax.transData)
# arrow
fig.patches.append(FancyArrowPatch((0.345,0.5),(0.405,0.5),transform=fig.transFigure,arrowstyle='-|>',mutation_scale=18,color=G,lw=1.8))
fig.text(0.375,0.56,'300개\n뽑기',ha='center',fontsize=10,color=G)
# right: grid
ax2=fig.add_axes([0.42,0.06,0.57,0.84]); ax2.set_xlim(-2.4,10.4); ax2.set_ylim(-1.6,8.4); ax2.axis('off')
rows=[0,1,2,None,29]
cw,ch=1.0,1.0
for i,r in enumerate(rows):
    yy=6-i
    for j in range(10):
        if r is None:
            ax2.add_patch(Rectangle((j,yy),cw,ch,fc='#f6f6f6',ec='white',lw=2)); ax2.text(j+0.5,yy+0.5,'⋮',ha='center',va='center',color='#999999')
            continue
        v=w1[r,j]; col=R if v>0 else B
        ax2.add_patch(Rectangle((j,yy),cw,ch,fc=col,alpha=min(0.75,abs(v)/2.5)+0.08,ec='white',lw=2))
        ax2.text(j+0.5,yy+0.5,f'{v:.2f}',ha='center',va='center',fontsize=9,color=G)
    ax2.text(-0.15,yy+0.5,'⋮' if r is None else f'특성 {r+1}',ha='right',va='center',fontsize=9.5,color=G)
for j in range(10): ax2.text(j+0.5,7.25,f'뉴런{j+1}',ha='center',fontsize=8.5,color=G)
ax2.text(5,8.05,'② (30, 10) 표에 왼쪽 위부터 한 줄씩 채워요 → self.w1',ha='center',fontsize=11.5,color=G,fontweight='bold')
# reading order arrow on first row
ax2.annotate('',xy=(9.8,7.0),xytext=(0.2,7.0),arrowprops=dict(arrowstyle='->',color=O,lw=1.4))
ax2.text(5,-0.55,'③ 열 하나 = 뉴런 하나의 가중치 30개. 열마다 숫자가 달라서 뉴런마다 다르게 출발해요',ha='center',fontsize=10,color=P)
ax2.text(5,-1.25,'빨강: 양수   파랑: 음수   진할수록 0에서 멀어요',ha='center',fontsize=9,color='#777777')
fig.savefig(f'{OUT}/4-c07-normal-fill.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/4-c07-normal-fill.png',dpi=130,bbox_inches='tight')
