import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap
D, OUT = sys.argv[1], sys.argv[2]
B,O,G,L='#2f6fdb','#e8772e','#444444','#9a9a9a'
plt.rcParams.update({'svg.fonttype':'path','font.size':11})
def save(fig,name): fig.savefig(f'{OUT}/{name}.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/{name}.png',dpi=180,bbox_inches='tight'); plt.close(fig)

# ---------- Figure 1: how A1 is made ----------
fig, ax = plt.subplots(figsize=(10,4.6)); ax.set_xlim(0,20); ax.set_ylim(-1.6,6.2); ax.axis('off')
def mat(x,y,w,h,label,shape,sub):
    ax.add_patch(Rectangle((x,y),w,h,fc='#f4f6fb',ec=G,lw=1.2))
    ax.text(x+w/2,y+h+0.55,label,ha='center',fontsize=14,color=G,fontweight='bold')
    ax.text(x+w/2,y+h+0.15,shape,ha='center',fontsize=10,color=G)
    ax.text(x+w/2,y-0.4,sub,ha='center',va='top',fontsize=9.5,color=G,linespacing=1.4)
rh=0.32; ry=4.0-1.2
# X
mat(0.3,0,3.6,4,'X','(364, 30)','행: 샘플 364개\n열: 특성 30개')
ax.add_patch(Rectangle((0.3,ry),3.6,rh,fc=O,alpha=0.45,ec=O))
ax.text(4.3,2.0,'·',fontsize=26,ha='center',va='center',color=G)
# W1
mat(4.8,0.6,1.8,2.8,'W1','(30, 10)','행: 특성 30개\n열: 뉴런 10개')
cj=4.8+1.8*0.3; cw=1.8/10
ax.add_patch(Rectangle((cj,0.6),cw,2.8,fc=B,alpha=0.45,ec=B))
ax.text(7.05,2.0,'+',fontsize=18,ha='center',va='center',color=G)
mat(7.5,1.85,1.8,0.3,'b1','(10,)','뉴런마다\n절편 1개')
ax.text(9.75,2.0,'=',fontsize=18,ha='center',va='center',color=G)
# Z1
mat(10.2,0,1.8,4,'Z1','(364, 10)','선형 계산 결과')
ax.add_patch(Rectangle((10.2,ry),1.8,rh,fc=O,alpha=0.25,ec='none'))
ax.add_patch(Rectangle((10.2+1.8*0.3,0),cw,4,fc=B,alpha=0.25,ec='none'))
ax.add_patch(Rectangle((10.2+1.8*0.3,ry),cw,rh,fc='#7a3fb0',alpha=0.8,ec='none'))
ax.add_patch(FancyArrowPatch((12.3,2.0),(14.0,2.0),arrowstyle='-|>',mutation_scale=16,color=G,lw=1.4))
ax.text(13.15,2.3,'시그모이드',ha='center',fontsize=10,color=G); ax.text(13.15,1.45,'칸마다 따로\n적용',ha='center',va='top',fontsize=9,color=G)
# A1
mat(14.3,0,1.8,4,'A1','(364, 10)','은닉층의\n활성화 출력')
ax.add_patch(Rectangle((14.3,ry),1.8,rh,fc=O,alpha=0.25,ec='none'))
ax.add_patch(Rectangle((14.3+1.8*0.3,0),cw,4,fc=B,alpha=0.25,ec='none'))
ax.add_patch(Rectangle((14.3+1.8*0.3,ry),cw,rh,fc='#7a3fb0',alpha=0.8,ec='none'))
# callouts
ax.annotate('한 행 = 샘플 1개가\n뉴런 10개에서 받은 값',xy=(16.1,ry+rh/2),xytext=(16.7,4.6),fontsize=9.5,color=O,va='center',
            arrowprops=dict(arrowstyle='->',color=O,lw=1))
ax.annotate('한 열 = 뉴런 1개가\n샘플 364개에 낸 값',xy=(14.3+1.8*0.35,0.5),xytext=(16.7,0.9),fontsize=9.5,color=B,va='center',
            arrowprops=dict(arrowstyle='->',color=B,lw=1))
ax.annotate('한 칸 = 샘플 i의\n뉴런 j 출력 (0~1)',xy=(14.3+1.8*0.35,ry+rh/2),xytext=(16.7,2.75),fontsize=9.5,color='#7a3fb0',va='center',
            arrowprops=dict(arrowstyle='->',color='#7a3fb0',lw=1))
save(fig,'a1-01-shape')

# ---------- Figure 2: real A1 values ----------
A=np.load(f'{D}/A_rand.npy'); Ad=np.load(f'{D}/A_dual.npy'); y=np.load(f'{D}/y.npy'); w2=np.load(f'{D}/w2.npy').ravel()
k=6; cm=LinearSegmentedColormap.from_list('b',['#ffffff',B])
fig,axs=plt.subplots(1,2,figsize=(12,4.4),gridspec_kw={'width_ratios':[1,1],'wspace':0.35})
for ax,M,title in [(axs[0],A,'무작위 초기화 (RandomInitNetwork, 500 에포크)'),(axs[1],Ad,'모두 1로 초기화 (DualLayer, 20,000 에포크)')]:
    sub=M[:k]; ax.imshow(sub,cmap=cm,vmin=0,vmax=1,aspect='auto')
    for i in range(k):
        for j in range(10):
            v=sub[i,j]; ax.text(j,i,f'{v:.2f}',ha='center',va='center',fontsize=9,color='white' if v>0.6 else G)
    ax.set_xticks(range(10),[f'뉴런\n{j+1}' for j in range(10)],fontsize=8.5,color=G)
    ax.set_yticks(range(k),[f'샘플 {i+1} ({"양성" if y[i]==1 else "악성"})' for i in range(k)],fontsize=9.5,color=G)
    ax.set_xticks(np.arange(-.5,10,1),minor=True); ax.set_yticks(np.arange(-.5,k,1),minor=True)
    ax.grid(which='minor',color='white',lw=2); ax.tick_params(which='both',length=0)
    for s in ax.spines.values(): s.set_visible(False)
    ax.xaxis.tick_top(); ax.set_title(title,fontsize=11.5,color=G,pad=36)
for j,v in enumerate(w2):
    axs[0].text(j,k-0.5+0.95,f'{v:+.2f}',ha='center',va='center',fontsize=8.5,color=O if v>0 else '#d64545')
axs[0].text(-0.62,k-0.5+0.95,'W2 →',ha='right',va='center',fontsize=9.5,color=G)
axs[0].set_ylim(k-0.5+1.3,-0.5)
axs[1].set_ylim(k-0.5+1.3,-0.5)
axs[1].text(4.5,k-0.5+0.95,'10개 열이 모두 같아요 → 사실상 뉴런 1개',ha='center',va='center',fontsize=9.5,color='#d64545')
save(fig,'a1-02-values')
