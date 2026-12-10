import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
OUT=sys.argv[1]
B,O,G,R,GR='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c'
plt.rcParams.update({'svg.fonttype':'path','font.size':10.5})
c=load_breast_cancer(); x,y=c.data,c.target
xa,xt,ya,yt=train_test_split(x,y,stratify=y,test_size=0.2,random_state=1)
x_train,x_val,y_train,y_val=train_test_split(xa,ya,stratify=ya,test_size=0.2,random_state=1)
sc=StandardScaler().fit(x_train); X=sc.transform(x_train)
sig=lambda z:1/(1+np.exp(-z))
W_ones=np.ones((30,10))
np.random.seed(42); W_rand=np.random.normal(0,1,(30,10)); w2_rand=np.random.normal(0,1,(10,1))
A_ones=sig(X@W_ones); A_rand=sig(X@W_rand)
print('W_rand range',W_rand.min().round(2),W_rand.max().round(2),'within2',np.mean(np.abs(W_rand)<=2))
print('A_ones first rows',np.round(A_ones[:3,:3],3)); print('A_rand first rows',np.round(A_rand[:3,:3],2))
print('Z ones sample', np.round((X@W_ones)[:5,0],1))

div=LinearSegmentedColormap.from_list('d',[B,'#ffffff',R])
seq=LinearSegmentedColormap.from_list('s',['#ffffff',GR])
fig,axs=plt.subplots(2,2,figsize=(12,8.6),gridspec_kw={'height_ratios':[1.7,1],'hspace':0.45,'wspace':0.25})
for ax,W,title in [(axs[0,0],W_ones,'DualLayer: np.ones()로 시작\n300칸이 모두 1 → 10개 열(뉴런)이 똑같아요'),(axs[0,1],W_rand,'RandomInitNetwork: np.random.normal(0, 1)로 시작\n칸마다 다른 값 → 뉴런마다 보는 특성이 달라요')]:
    im=ax.imshow(W,cmap=div,norm=TwoSlopeNorm(0,-2.5,2.5),aspect='auto')
    ax.set_title(title,fontsize=11.5,color=G,pad=8)
    ax.set_xticks(range(10),[f'{j+1}' for j in range(10)]); ax.set_yticks([0,9,19,29],['특성 1','특성 10','특성 20','특성 30'])
    ax.set_xlabel('은닉 뉴런 (W1의 열)')
    for s in ax.spines.values(): s.set_visible(False)
cb=fig.colorbar(im,ax=axs[0,:],shrink=0.8,pad=0.02); cb.set_label('가중치 값')
k=8
for ax,A,title in [(axs[1,0],A_ones,'처음 은닉층 출력 A1 (앞 샘플 8개)\n모든 뉴런이 같은 값, 그것도 0이나 1에 딱 붙어요'),(axs[1,1],A_rand,'처음 은닉층 출력 A1 (앞 샘플 8개)\n뉴런마다 다른 값, 0과 1 사이에 고루 퍼져요')]:
    sub=A[:k]; ax.imshow(sub,cmap=seq,vmin=0,vmax=1,aspect='auto')
    for i in range(k):
        for j in range(10):
            v=sub[i,j]; ax.text(j,i,f'{v:.2f}',ha='center',va='center',fontsize=7.8,color='white' if v>0.6 else G)
    ax.set_title(title,fontsize=11,color=G,pad=6)
    ax.set_xticks(range(10),[f'{j+1}' for j in range(10)]); ax.set_yticks(range(k),[f'샘플 {i+1}' for i in range(k)],fontsize=9)
    ax.set_xlabel('은닉 뉴런')
    for s in ax.spines.values(): s.set_visible(False)
fig.savefig(f'{OUT}/4-c05-random-init.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/4-c05-random-init.png',dpi=130,bbox_inches='tight'); plt.close(fig)

# histogram of initial random weights
fig,ax=plt.subplots(figsize=(7.5,3.6))
ax.hist(W_rand.ravel(),bins=24,color=B,edgecolor='white')
ax.axvspan(-2,2,color=GR,alpha=0.08,lw=0)
ax.set_xlabel('처음 가중치 값'); ax.set_ylabel('개수')
ax.set_title(f'W1의 처음 가중치 300개: 평균 0, 표준 편차 1 근처 ({np.mean(np.abs(W_rand)<=2)*100:.0f}%가 -2~2 사이)',fontsize=10.5,color=G)
for s in ['top','right']: ax.spines[s].set_visible(False)
fig.savefig(f'{OUT}/4-c06-random-hist.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/4-c06-random-hist.png',dpi=130,bbox_inches='tight'); plt.close(fig)
