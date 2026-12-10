import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
OUT=sys.argv[1]
B,O,G,R,GR,P='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c','#7a3fb0'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':11,'mathtext.fontset':'dejavusans'})
def save(fig,name):
    fig.savefig(f'{OUT}/{name}.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/{name}.png',dpi=120,bbox_inches='tight'); plt.close(fig)
def rbox(ax,x,y,w,h,fc,ec,lw=1.6,r=0.15):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0.02,rounding_size={r}',fc=fc,ec=ec,lw=lw))
def arr(ax,p,q,c=G,lw=1.5,ms=13,rad=0):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw,connectionstyle=f'arc3,rad={rad}'))

# roadmap 3x3 snake
steps=[('① 데이터 준비','나누고 표준화하기','코드 4-1 ~ 4-2',B),('② 벡터화','점 곱, 행렬 곱셈, 전치','코드 4-3 ~ 4-9',B),('③ 배치 SingleLayer','for문 하나 없애기','코드 4-10 ~ 4-13',O),
       ('⑥ DualLayer','2층 신경망 클래스','코드 4-21 ~ 4-24',R),('⑤ 역전파 숫자로','오차를 거꾸로 전달하기','코드 4-16 ~ 4-20',R),('④ 2층 신경망','은닉층의 정방향 계산','코드 4-14 ~ 4-15',R),
       ('⑦ 무작위 초기화','대칭 문제 해결','코드 4-25 ~ 4-27',P),('⑧ 미니 배치','작은 묶음으로 나눠 학습','코드 4-28 ~ 4-33',P),('⑨ MLPClassifier','사이킷런으로 한 번에','코드 4-34 ~ 4-36',GR)]
fig,ax=plt.subplots(figsize=(12,6.0)); ax.set_xlim(0,24); ax.set_ylim(0,12.4); ax.axis('off')
pos=[(0.3,8.6),(8.3,8.6),(16.3,8.6),(0.3,4.5),(8.3,4.5),(16.3,4.5),(0.3,0.4),(8.3,0.4),(16.3,0.4)]
for (t,s,c,col),(px,py) in zip(steps,pos):
    rbox(ax,px,py,7.2,3.2,col+'18',col,2)
    ax.text(px+3.6,py+2.35,t,ha='center',fontsize=13,color=col,fontweight='bold')
    ax.text(px+3.6,py+1.45,s,ha='center',fontsize=10.5,color=G)
    ax.text(px+3.6,py+0.6,c,ha='center',fontsize=9.5,color='#777777')
arr(ax,(7.6,10.2),(8.2,10.2)); arr(ax,(15.6,10.2),(16.2,10.2)); arr(ax,(19.9,8.5),(19.9,7.8))
arr(ax,(16.2,6.1),(15.6,6.1)); arr(ax,(8.2,6.1),(7.6,6.1)); arr(ax,(3.9,4.4),(3.9,3.7))
arr(ax,(7.6,2.0),(8.2,2.0)); arr(ax,(15.6,2.0),(16.2,2.0))
save(fig,'4-c01-roadmap')

# broadcasting trap with 4 samples
fig,axs=plt.subplots(1,2,figsize=(12,4.6))
yv=[1,0,1,1]; cw=1.0
def cells(ax,x0,y0,vals,shape,col,label):
    r,c=shape
    for i in range(r):
        for j in range(c):
            v=vals[i][j]; ax.add_patch(Rectangle((x0+j*cw,y0-(i+1)*cw),cw,cw,fc=col+'30',ec='white',lw=2))
            ax.text(x0+j*cw+cw/2,y0-(i+0.5)*cw,f'{v:g}',ha='center',va='center',fontsize=11,color=G)
    ax.text(x0+c*cw/2,y0+0.25,label,ha='center',fontsize=10.5,color=G,family=M)
for ax in axs: ax.set_xlim(0,12); ax.set_ylim(-5.3,2.6); ax.axis('off'); ax.set_aspect('equal')
ax=axs[0]; ax.text(6,2.15,'y_train - a  (잘못된 경우)',ha='center',fontsize=12.5,color=R,fontweight='bold')
cells(ax,0.2,0.6,[yv],(1,4),B,'y: (4,)'); ax.text(4.6,0.1,'-',fontsize=16,ha='center',va='center',color=G)
cells(ax,5.1,0.6,[[0],[0],[0],[0]],(4,1),O,'a: (4, 1)'); ax.text(6.6,-1.4,'=',fontsize=16,ha='center',va='center',color=G)
cells(ax,7.3,0.6,[[1,0,1,1]]*4,(4,4),R,'(4, 4)')
ax.text(6,-4.6,'가로(1차원)와 세로(열 벡터)를 서로 늘려서\n4 × 4 표가 돼 버려요. 오류도 안 나요!',ha='center',fontsize=10.5,color=R,linespacing=1.5)
ax=axs[1]; ax.text(6,2.15,'y_train.reshape(-1, 1) - a  (올바른 경우)',ha='center',fontsize=12.5,color=GR,fontweight='bold')
cells(ax,1.6,0.6,[[1],[0],[1],[1]],(4,1),B,'y: (4, 1)'); ax.text(3.6,-1.4,'-',fontsize=16,ha='center',va='center',color=G)
cells(ax,4.6,0.6,[[0],[0],[0],[0]],(4,1),O,'a: (4, 1)'); ax.text(6.6,-1.4,'=',fontsize=16,ha='center',va='center',color=G)
cells(ax,7.6,0.6,[[1],[0],[1],[1]],(4,1),GR,'(4, 1)')
ax.text(6,-4.6,'둘 다 세로로 맞추면 샘플끼리\n한 칸씩 짝지어 빼져요',ha='center',fontsize=10.5,color=GR,linespacing=1.5)
save(fig,'4-c02-broadcast-trap')

# class inheritance tree
fig,ax=plt.subplots(figsize=(12.5,6.2)); ax.set_xlim(0,25); ax.set_ylim(0,12.4); ax.axis('off')
cls=[('SingleLayer','4-10',B,['__init__()','forpass()','backprop()','activation()','fit()','predict()','score()','reg_loss()','update_val_loss()'],[],'단일층 (배치)'),
     ('DualLayer','4-21',R,['__init__()','forpass()','backprop()','fit()','reg_loss()'],['init_weights()','training()'],'은닉층 추가'),
     ('RandomInitNetwork','4-25',P,['init_weights()'],[],'무작위 초기화'),
     ('MinibatchNetwork','4-28',GR,['__init__()','fit()'],['gen_batch()'],'미니 배치')]
xs=[0.3,6.5,12.7,18.9]
for (name,code,col,over,new,desc),x0 in zip(cls,xs):
    rbox(ax,x0,1.2,5.8,9.6,col+'12',col,2)
    ax.text(x0+2.9,10.05,name,ha='center',fontsize=12.5,color=col,fontweight='bold',family=M)
    ax.text(x0+2.9,9.35,f'[코드 {code}]  {desc}',ha='center',fontsize=9,color=G)
    y=8.4
    if name=='SingleLayer':
        ax.text(x0+0.35,y,'처음 만든 메서드',fontsize=9.5,color=G,fontweight='bold'); y-=0.65
        for mname in over: ax.text(x0+0.6,y,mname,fontsize=10,color=col,family=M); y-=0.62
    else:
        ax.text(x0+0.35,y,'다시 만든 메서드 (재정의)',fontsize=9.5,color=G,fontweight='bold'); y-=0.65
        for mname in over: ax.text(x0+0.6,y,mname,fontsize=10,color=col,family=M); y-=0.62
        if new:
            y-=0.2; ax.text(x0+0.35,y,'새로 만든 메서드',fontsize=9.5,color=G,fontweight='bold'); y-=0.65
            for mname in new: ax.text(x0+0.6,y,mname,fontsize=10,color=col,family=M); y-=0.62
        y-=0.2; ax.text(x0+0.35,y,'나머지는 부모에게서 물려받아요',fontsize=9,color='#888888')
for i in range(3):
    arr(ax,(xs[i]+5.82,6.0),(xs[i+1]-0.02,6.0),G,1.8)
ax.text(12.5,0.45,'화살표 = 상속. 오른쪽 클래스는 왼쪽 클래스를 물려받고, 바꾸고 싶은 메서드만 다시 만들어요',ha='center',fontsize=10.5,color=G)
save(fig,'4-c03-class-tree')

# minibatch slicing
fig,ax=plt.subplots(figsize=(12,4.4)); ax.set_xlim(-0.6,25); ax.set_ylim(-0.4,8.6); ax.axis('off')
rng=np.random.default_rng(3); colors=plt.cm.tab20(np.linspace(0,1,12))
ax.text(-0.4,7.9,'① 훈련 샘플 364개의 순서를 섞어요  (np.random.permutation)',fontsize=11,color=G)
for i in range(52):
    ax.add_patch(Rectangle((i*0.46,6.4),0.42,0.9,fc='#d9d9d9',ec='white',lw=0.8))
ax.text(24.1,6.85,'… 364개',fontsize=10,color=G,va='center')
ax.text(-0.4,5.4,'② 앞에서부터 batch_size(32)개씩 잘라서 하나씩 건네요  (yield)',fontsize=11,color=G)
widths=[32]*11+[12]; scale=24.0/364; x=0
for k,wd in enumerate(widths):
    ax.add_patch(Rectangle((x,3.6),wd*scale-0.08,1.2,fc=colors[k],ec='white',lw=1))
    if k<3 or k>=10:
        ax.text(x+wd*scale/2,4.2,f'{wd}개',ha='center',va='center',fontsize=9,color='white' if k%2==0 else G)
        ax.text(x+wd*scale/2,3.2,f'{k+1}번째',ha='center',va='top',fontsize=9,color=G)
    x+=wd*scale
ax.text(10.5,3.2,'…',ha='center',va='top',fontsize=11,color=G)
ax.text(-0.4,1.6,'③ 미니 배치를 받을 때마다 training()으로 가중치를 고쳐요  →  1 에포크에 12번 업데이트',fontsize=11,color=B)
ax.text(-0.4,0.5,'364 ÷ 32 = 11 묶음, 나머지 12개가 마지막 묶음이 돼요. 다음 에포크에서는 다시 섞어서 나눠요.',fontsize=10,color=G)
save(fig,'4-c04-minibatch')
