import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from sklearn.datasets import load_diabetes
OUT=sys.argv[1]
B,O,G,R,GR,P='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c','#7a3fb0'
plt.rcParams.update({'svg.fonttype':'path','font.size':11,'mathtext.fontset':'dejavusans'})
def save(fig,name):
    fig.savefig(f'{OUT}/{name}.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/{name}.png',dpi=130,bbox_inches='tight'); plt.close(fig)
def rbox(ax,x,y,w,h,fc,ec,lw=1.6,r=0.15):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0.02,rounding_size={r}',fc=fc,ec=ec,lw=lw))
def arr(ax,p,q,c=G,lw=1.5,ms=13,rad=0):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw,connectionstyle=f'arc3,rad={rad}'))
d=load_diabetes(); X=d.data; Y=d.target; x=X[:,2]

# G1 roadmap
fig,ax=plt.subplots(figsize=(12,4.2)); ax.set_xlim(0,24); ax.set_ylim(0,8.4); ax.axis('off')
steps=[('① 데이터 준비','당뇨병 환자 442명 불러오기','코드 1-1 ~ 1-8',B),('② 한 명으로 고쳐 보기','예측 → 오차 → w, b 고치기','코드 1-9 ~ 1-14',O),('③ 모두에게 반복','환자 442명 한 바퀴','코드 1-15',O),
       ('④ 여러 바퀴: 에포크','100바퀴 돌고 예측하기','코드 1-16 ~ 1-18',R),('⑤ 손실로 확인','얼마나 틀렸는지 점수 매기기','코드 1-19 ~ 1-20',P),('⑥ Neuron 클래스','지금까지를 클래스 하나로','코드 1-21 ~ 1-25',GR)]
pos=[(0.3,4.6),(8.3,4.6),(16.3,4.6),(16.3,0.4),(8.3,0.4),(0.3,0.4)]
for (t,s,c,col),(px,py) in zip(steps,pos):
    rbox(ax,px,py,7.2,3.2,col+'18',col,2)
    ax.text(px+3.6,py+2.35,t,ha='center',fontsize=13,color=col,fontweight='bold')
    ax.text(px+3.6,py+1.45,s,ha='center',fontsize=10.5,color=G)
    ax.text(px+3.6,py+0.6,c,ha='center',fontsize=9.5,color='#777777')
arr(ax,(7.6,6.2),(8.2,6.2)); arr(ax,(15.6,6.2),(16.2,6.2)); arr(ax,(19.9,4.5),(19.9,3.7)); arr(ax,(16.2,2.0),(15.6,2.0)); arr(ax,(8.2,2.0),(7.6,2.0))
save(fig,'1-00-roadmap')

# G2 data table
fig,ax=plt.subplots(figsize=(13,5.0)); ax.set_xlim(0,26); ax.set_ylim(3.7,10.6); ax.axis('off')
cols=d.feature_names; cw,ch=1.45,0.62; x0,ytop=2.6,8.6
rows=[0,1,2,None,441]
ax.text(x0+5*cw,ytop+1.35,'diabetes.data  (442, 10)',ha='center',fontsize=13,color=G,fontweight='bold')
for j,cn in enumerate(cols):
    ax.text(x0+j*cw+cw/2,ytop+0.25,cn,ha='center',fontsize=10,color=O if j==2 else G,fontweight='bold' if j==2 else 'normal')
for i,r in enumerate(rows):
    yy=ytop-(i+1)*ch
    ax.text(x0-0.15,yy+ch/2,'⋮' if r is None else f'환자 {r+1}',ha='right',va='center',fontsize=10,color=G)
    for j in range(10):
        fc=O+'40' if j==2 else ('#eef2fb' if i==0 else '#f6f6f6')
        ax.add_patch(Rectangle((x0+j*cw,yy),cw,ch,fc=fc,ec='white',lw=2))
        if r is not None: ax.text(x0+j*cw+cw/2,yy+ch/2,f'{X[r,j]:.3f}',ha='center',va='center',fontsize=8.5,color=G)
        else: ax.text(x0+j*cw+cw/2,yy+ch/2,'⋮',ha='center',va='center',fontsize=10,color='#999999')
ax.add_patch(Rectangle((x0,ytop-ch),10*cw,ch,fc='none',ec=B,lw=2))
ax.text(x0+10*cw+0.25,ytop-ch/2,'← 가로 한 줄 = 환자 한 명 = 샘플',va='center',fontsize=10.5,color=B)
# target column
tx=x0+10*cw+7.0
ax.text(tx+0.8,ytop+1.35,'diabetes.target  (442,)',ha='center',fontsize=13,color=G,fontweight='bold')
for i,r in enumerate(rows):
    yy=ytop-(i+1)*ch
    ax.add_patch(Rectangle((tx,yy),1.6,ch,fc=GR+'40',ec='white',lw=2))
    ax.text(tx+0.8,yy+ch/2,'⋮' if r is None else f'{Y[r]:.0f}',ha='center',va='center',fontsize=10,color=G)
ax.annotate('',xy=(tx-0.05,ytop-3*ch),xytext=(x0+10*cw+0.1,ytop-3*ch),arrowprops=dict(arrowstyle='<->',color=GR,lw=1.4))
ax.text((tx+x0+10*cw)/2+0.05,ytop-3*ch-0.45,'환자마다 정답 1개',ha='center',fontsize=10,color=GR)
by=ytop-len(rows)*ch-0.5
ax.text(x0+2*cw+cw/2,by,'↑ 세로 한 줄 = 특성 하나 (BMI)',ha='center',va='top',fontsize=10.5,color=O)
ax.text(x0+2*cw+cw/2,by-0.7,'x = diabetes.data[:, 2]',ha='center',va='top',fontsize=11,color=O,family=['DejaVu Sans Mono','NanumGothic'])
ax.text(tx+0.8,by,'↑ 타깃 (정답)',ha='center',va='top',fontsize=10.5,color=GR)
ax.text(tx+0.8,by-0.7,'y = diabetes.target',ha='center',va='top',fontsize=11,color=GR,family=['DejaVu Sans Mono','NanumGothic'])
save(fig,'1-01-data-table')

# G3 slicing
fig,axs=plt.subplots(1,2,figsize=(11,3.6))
for ax,title,mode in [(axs[0],'diabetes.data[0:3]','rows'),(axs[1],'diabetes.data[:, 2]','col')]:
    ax.set_xlim(-1.6,11); ax.set_ylim(-0.6,7.4); ax.axis('off'); ax.set_aspect('equal')
    for i in range(6):
        for j in range(10):
            on=(mode=='rows' and i<3) or (mode=='col' and j==2)
            ax.add_patch(Rectangle((j,5-i),1,1,fc=(B if mode=='rows' else O)+'66' if on else '#f2f2f2',ec='white',lw=1.5))
    for i,t in enumerate(['0','1','2','3','⋮','441']): ax.text(-0.25,5-i+0.5,t,ha='right',va='center',fontsize=9,color=G)
    for j in range(10): ax.text(j+0.5,6.2,str(j),ha='center',fontsize=9,color=G)
    ax.text(5,6.85,title,ha='center',fontsize=12.5,color=G,family=['DejaVu Sans Mono','NanumGothic'],fontweight='bold')
    ax.text(5,-0.45,'0, 1, 2번 행 (3번은 포함 안 됨), 모든 열 → (3, 10)' if mode=='rows' else '모든 행, 2번 열(bmi) → (442,)',ha='center',fontsize=10,color=B if mode=='rows' else O)
save(fig,'1-02-slicing')

# G4 update steps
states=[(1.0,1.0,0,'처음: w = 1.0, b = 1.0'),(10.25,150.94,1,'1번 환자로 고친 뒤: w = 10.25, b = 150.94'),(14.13,75.53,None,'2번 환자로 고친 뒤: w = 14.13, b = 75.53')]
fig,axs=plt.subplots(1,3,figsize=(14,4.4),sharey=True)
xl=np.array([-0.1,0.17])
for k,(ax,(w,b,nxt,title)) in enumerate(zip(axs,states)):
    ax.scatter(x,Y,color='#d9d9d9',s=12)
    ax.plot(xl,w*xl+b,color=O,lw=2.5)
    if k>0:
        pi=k-1; ax.scatter([x[pi]],[Y[pi]],color=GR,s=70,zorder=5); ax.text(x[pi]+0.006,Y[pi]+12,f'{pi+1}번 환자 (정답 {Y[pi]:.0f})',fontsize=9.5,color=GR)
    if nxt is not None:
        yh=x[nxt]*w+b; ax.scatter([x[nxt]],[Y[nxt]],color=R,s=70,zorder=5)
        ax.plot([x[nxt],x[nxt]],[yh,Y[nxt]],color=R,lw=2,ls='--')
        ax.text(x[nxt]+0.006,(yh+Y[nxt])/2,f'오차 {Y[nxt]-yh:+.1f}',fontsize=10,color=R,va='center')
        ax.text(x[nxt]+0.006,Y[nxt]+(12 if nxt==0 else -22),f'다음: {nxt+1}번 환자 (정답 {Y[nxt]:.0f})',fontsize=9.5,color=R)
    ax.set_title(title,fontsize=11,color=G); ax.set_xlabel('x (BMI)')
    for s in ['top','right']: ax.spines[s].set_visible(False)
axs[0].set_ylabel('y')
fig.tight_layout(); save(fig,'1-03-update-steps')

# G5 zip
fig,ax=plt.subplots(figsize=(11,3.8)); ax.set_xlim(0,22); ax.set_ylim(0,7.6); ax.axis('off')
xv=['0.062','-0.051','0.044','…','-0.073']; yv=['151','75','141','…','57']
for i,(a,b_) in enumerate(zip(xv,yv)):
    px=4+i*2.4
    for yy,v,col in [(6.0,a,O),(4.6,b_,GR)]:
        ax.add_patch(Rectangle((px,yy),2.0,0.9,fc=col+'33',ec='white',lw=2)); ax.text(px+1,yy+0.45,v,ha='center',va='center',fontsize=10.5,color=G)
    if v!='…' and a!='…':
        rbox(ax,px-0.1,1.4,2.2,1.6,'#f4f6fb',B,1.4)
        ax.text(px+1,2.45,f'({a},',ha='center',fontsize=9.5,color=O); ax.text(px+1,1.85,f' {b_})',ha='center',fontsize=9.5,color=GR)
        arr(ax,(px+1,4.5),(px+1,3.1),B,1.2)
        ax.text(px+1,0.8,['1바퀴','2바퀴','3바퀴','','442바퀴'][i],ha='center',fontsize=9.5,color=B)
ax.text(3.6,6.45,'x',ha='right',va='center',fontsize=13,color=O,family=['DejaVu Sans Mono','NanumGothic']); ax.text(3.6,5.05,'y',ha='right',va='center',fontsize=13,color=GR,family=['DejaVu Sans Mono','NanumGothic'])
ax.text(3.6,2.2,'zip(x, y)',ha='right',va='center',fontsize=12,color=B,family=['DejaVu Sans Mono','NanumGothic'])
ax.text(15.8,6.45,'← 환자 442명의 BMI',va='center',fontsize=10,color=O); ax.text(15.8,5.05,'← 환자 442명의 정답',va='center',fontsize=10,color=GR)
ax.text(15.8,2.2,'같은 번호끼리 짝지어\n하나씩 (x_i, y_i)로 꺼내요',va='center',fontsize=10,color=B,linespacing=1.5)
save(fig,'1-04-zip')

# G6 nested loop
fig,ax=plt.subplots(figsize=(10.5,5.2)); ax.set_xlim(0,21); ax.set_ylim(0,10.4); ax.axis('off')
rbox(ax,0.3,0.3,20.4,9.8,R+'10',R,2)
ax.text(0.8,9.35,'for epoch in range(100):',fontsize=11.5,color=R,family=['DejaVu Sans Mono','NanumGothic']); ax.text(9.0,9.35,'← 바깥 반복: 100바퀴 (에포크)',fontsize=11,color=R)
rbox(ax,1.2,1.0,18.6,7.7,O+'10',O,2)
ax.text(1.7,7.95,'for x_i, y_i in zip(x, y):',fontsize=11.5,color=O,family=['DejaVu Sans Mono','NanumGothic']); ax.text(10.6,7.95,'← 안쪽 반복: 환자 442명',fontsize=11,color=O)
st=[('① 예측','y_hat = x_i * w + b'),('② 오차','err = y_i - y_hat'),('③ w 고치기','w = w + x_i * err'),('④ b 고치기','b = b + 1 * err')]
for k,(t,c) in enumerate(st):
    px=1.7+k*4.55
    rbox(ax,px,2.6,4.25,3.9,'white',B,1.6)
    ax.text(px+2.125,5.6,t,ha='center',fontsize=12,color=B,fontweight='bold')
    ax.text(px+2.125,4.2,c,ha='center',fontsize=8.6,color=G,family=['DejaVu Sans Mono','NanumGothic'])
    if k<3: arr(ax,(px+4.27,3.2),(px+4.53,3.2),G,1.2,9)
ax.text(10.5,1.55,'안쪽 4단계가 442 × 100 = 44,200번 실행돼요',ha='center',fontsize=11,color=G)
save(fig,'1-05-loops')

# G7 class
fig,ax=plt.subplots(figsize=(13,5.4)); ax.set_xlim(0,26); ax.set_ylim(0,10.8); ax.axis('off')
rbox(ax,0.4,0.6,10.4,9.4,'#f4f6fb',B,2)
ax.text(5.0,9.2,'class Neuron',ha='right',fontsize=13,color=B,fontweight='bold',family=['DejaVu Sans Mono','NanumGothic']); ax.text(5.3,9.2,'(설계도)',ha='left',fontsize=13,color=B,fontweight='bold')
ax.text(1.0,8.1,'속성 (데이터)',fontsize=10.5,color=G,fontweight='bold')
ax.text(1.4,7.35,'self.w   가중치',fontsize=10.5,color=G,family=['DejaVu Sans Mono','NanumGothic']); ax.text(1.4,6.7,'self.b   절편',fontsize=10.5,color=G,family=['DejaVu Sans Mono','NanumGothic'])
ax.text(1.0,5.6,'메서드 (동작)',fontsize=10.5,color=G,fontweight='bold')
for k,(m,t) in enumerate([('__init__()','처음 만들 때 w, b를 1.0으로'),('forpass(x)','예측 $\hat{y}$ = w·x + b'),('backprop(x, err)','그레이디언트 계산'),('fit(x, y)','훈련: 위 둘을 반복 호출')]):
    ax.text(1.4,4.85-k*1.0,m,fontsize=10.5,color=P,family=['DejaVu Sans Mono','NanumGothic']); ax.text(5.6,4.85-k*1.0,t,fontsize=9.5,color=G)
arr(ax,(11.0,5.3),(13.3,5.3),G,1.8)
ax.text(12.15,5.75,'Neuron()',ha='center',fontsize=10.5,color=G,family=['DejaVu Sans Mono','NanumGothic'])
ax.text(12.15,4.55,'객체 만들기',ha='center',fontsize=10,color=G)
rbox(ax,13.5,3.4,4.6,3.8,GR+'14',GR,2)
ax.text(15.8,6.4,'neuron (객체)',ha='center',fontsize=12,color=GR,fontweight='bold')
ax.text(15.8,5.35,'w = 1.0',ha='center',fontsize=11,color=G,family=['DejaVu Sans Mono','NanumGothic']); ax.text(15.8,4.6,'b = 1.0',ha='center',fontsize=11,color=G,family=['DejaVu Sans Mono','NanumGothic'])
ax.text(15.8,3.75,'만든 직후',ha='center',fontsize=9.5,color='#777777')
arr(ax,(18.3,5.3),(20.6,5.3),G,1.8); ax.text(19.45,5.75,'fit(x, y)',ha='center',fontsize=10.5,color=G,family=['DejaVu Sans Mono','NanumGothic'])
rbox(ax,20.8,3.4,4.8,3.8,GR+'30',GR,2)
ax.text(23.2,6.4,'neuron (객체)',ha='center',fontsize=12,color=GR,fontweight='bold')
ax.text(23.2,5.35,'w = 913.6',ha='center',fontsize=11,color=G,family=['DejaVu Sans Mono','NanumGothic']); ax.text(23.2,4.6,'b = 123.4',ha='center',fontsize=11,color=G,family=['DejaVu Sans Mono','NanumGothic'])
ax.text(23.2,3.75,'훈련한 뒤',ha='center',fontsize=9.5,color='#777777')
ax.text(19.6,1.6,'붕어빵 틀(클래스) 하나로 붕어빵(객체)을 여러 개 찍어낼 수 있고,\n객체마다 자기 w, b를 따로 가져요',ha='center',fontsize=10.5,color=G,linespacing=1.6)
save(fig,'1-06-neuron-class')
