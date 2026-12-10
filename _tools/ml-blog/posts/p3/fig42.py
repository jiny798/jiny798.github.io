import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle, FancyBboxPatch, FancyArrowPatch
OUT=sys.argv[1]
B,O,G,R,GR,P='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c','#7a3fb0'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':11})
def save(fig,name):
    fig.savefig(f'{OUT}/{name}.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/{name}.png',dpi=130,bbox_inches='tight'); plt.close(fig)

# slicing figure
fig,axs=plt.subplots(1,2,figsize=(12,4.6))
cols=['0','1','2','3','4','…','29']; rows=['0','1','2','3','⋮','363']
for ax,title,sub,mode in [(axs[0],'x_train[:, 2:4]','모든 행, 2번과 3번 열 → (364, 2)','all'),(axs[1],'x_train[:3, 2:4]','0~2번 행, 2번과 3번 열 → (3, 2)','three')]:
    ax.set_xlim(-2.2,8.6); ax.set_ylim(-1.6,8.6); ax.axis('off'); ax.set_aspect('equal')
    for i,r in enumerate(rows):
        for j,cn in enumerate(cols):
            on = j in (2,3) and (mode=='all' or i<3)
            ax.add_patch(Rectangle((j,5-i),1,1,fc=O+'66' if on else '#f2f2f2',ec='white',lw=1.5))
        ax.text(-0.2,5-i+0.5,r,ha='right',va='center',fontsize=9.5,color=G)
    for j,cn in enumerate(cols): ax.text(j+0.5,6.25,cn,ha='center',fontsize=9.5,color=O if j in (2,3) else G,fontweight='bold' if j in (2,3) else 'normal')
    ax.text(3.5,7.0,title,ha='center',fontsize=13,color=G,family=M,fontweight='bold')
    ax.text(3.0,-0.45,'mean perimeter  mean area',ha='center',fontsize=9,color=O)
    ax.annotate('',xy=(2.0,-0.1),xytext=(2.0,-0.1))
    ax.text(3.5,-1.25,sub,ha='center',fontsize=10.5,color=O)
    ax.text(-1.9,2.5,'샘플\n(행)',ha='center',va='center',fontsize=9.5,color=G)
axs[0].text(7.4,7.0,'',fontsize=1)
save(fig,'3-c04-slice-2-4')

# standardize steps
fig,ax=plt.subplots(figsize=(12.5,4.6)); ax.set_xlim(0,26.2); ax.set_ylim(0,9.2); ax.axis('off')
def box(x,y,w,h,col,t1,t2):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.04,rounding_size=0.2',fc=col+'1c',ec=col,lw=2))
    ax.text(x+w/2,y+h*0.66,t1,ha='center',va='center',fontsize=15,color=col,fontweight='bold')
    ax.text(x+w/2,y+h*0.28,t2,ha='center',va='center',fontsize=9.5,color=G)
def arr(x1,x2,y,lab):
    ax.add_patch(FancyArrowPatch((x1,y),(x2,y),arrowstyle='-|>',mutation_scale=14,color=G,lw=1.5))
    ax.text((x1+x2)/2,y+0.35,lab,ha='center',fontsize=10,color=G)
ax.text(0.2,8.6,'첫 번째 샘플을 표준화하는 과정',fontsize=12.5,color=G,fontweight='bold')
for y0,name,col,raw,mean,dev,std,z in [(5.0,'mean perimeter (둘레)',B,'62.9','91.6','-28.7','24.4','-1.18'),(1.0,'mean area (넓이)',O,'295.4','649.6','-354.2','355.5','-1.00')]:
    ax.text(0.2,y0+2.65,name,fontsize=11,color=col,fontweight='bold')
    box(0.2,y0,4.2,2.2,col,raw,'원래 값')
    arr(4.6,8.4,y0+1.1,f'- 평균 {mean}')
    box(8.6,y0,4.2,2.2,col,dev,'평균에서 떨어진 거리')
    arr(13.0,16.8,y0+1.1,f'÷ 표준 편차 {std}')
    box(17.0,y0,4.2,2.2,col,z,'표준 편차 몇 개만큼?')
ax.text(23.7,4.6,'원래 값은\n62.9와 295.4로\n크기가 전혀 다르지만,\n\n표준화하면\n둘 다 -1 근처:\n"평균보다\n표준 편차 1개쯤\n작은 종양"',ha='center',va='center',fontsize=10,color=P,linespacing=1.45)
save(fig,'3-c05-standardize-steps')
