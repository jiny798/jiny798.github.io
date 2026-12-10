import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from sklearn.datasets import load_breast_cancer
OUT=sys.argv[1]
B,O,G,R,GR,P='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c','#7a3fb0'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':11,'mathtext.fontset':'dejavusans'})
def save(fig,name):
    fig.savefig(f'{OUT}/{name}.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/{name}.png',dpi=130,bbox_inches='tight'); plt.close(fig)
def rbox(ax,x,y,w,h,fc,ec,lw=1.6,r=0.15):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0.02,rounding_size={r}',fc=fc,ec=ec,lw=lw))
def arr(ax,p,q,c=G,lw=1.5,ms=13,rad=0):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw,connectionstyle=f'arc3,rad={rad}'))
c=load_breast_cancer(); X=c.data; Y=c.target

# roadmap
fig,ax=plt.subplots(figsize=(12,4.2)); ax.set_xlim(0,24); ax.set_ylim(0,8.4); ax.axis('off')
steps=[('① 시그모이드와 손실','확률로 바꾸고, 틀린 정도 재기','코드 2-1 ~ 2-7',B),('② 데이터 준비','종양 569건 불러와 살펴보기','코드 2-8 ~ 2-14',O),('③ 훈련/테스트 나누기','공부용과 시험용으로 나누기','코드 2-15 ~ 2-16',O),
       ('④ LogisticNeuron','분류하는 뉴런 만들고 평가','코드 2-17 ~ 2-22',R),('⑤ SingleLayer','손실 기록, 섞기, score()','코드 2-23 ~ 2-26',P),('⑥ 사이킷런, 직접 해 보기','SGDClassifier와 실험','코드 2-27 ~ 2-31',GR)]
pos=[(0.3,4.6),(8.3,4.6),(16.3,4.6),(16.3,0.4),(8.3,0.4),(0.3,0.4)]
for (t,s,cc,col),(px,py) in zip(steps,pos):
    rbox(ax,px,py,7.2,3.2,col+'18',col,2)
    ax.text(px+3.6,py+2.35,t,ha='center',fontsize=13,color=col,fontweight='bold')
    ax.text(px+3.6,py+1.45,s,ha='center',fontsize=10.5,color=G)
    ax.text(px+3.6,py+0.6,cc,ha='center',fontsize=9.5,color='#777777')
arr(ax,(7.6,6.2),(8.2,6.2)); arr(ax,(15.6,6.2),(16.2,6.2)); arr(ax,(19.9,4.5),(19.9,3.7)); arr(ax,(16.2,2.0),(15.6,2.0)); arr(ax,(8.2,2.0),(7.6,2.0))
save(fig,'2-c00-roadmap')

# three steps z -> a -> yhat with examples
sig=lambda z:1/(1+np.exp(-z))
fig,ax=plt.subplots(figsize=(12,4.6)); ax.set_xlim(0,24); ax.set_ylim(0,9.2); ax.axis('off')
heads=[('① 점수 계산','z = b + Σ w·x','어떤 숫자든 나와요',B),('② 확률로 바꾸기','a = 시그모이드(z)','0 ~ 1 사이',O),('③ 기준으로 자르기','a > 0.5 이면 1','0 또는 1',GR)]
for k,(t,f,r,col) in enumerate(heads):
    px=0.6+k*8.0
    rbox(ax,px,6.0,6.6,2.6,col+'18',col,2)
    ax.text(px+3.3,7.85,t,ha='center',fontsize=13,color=col,fontweight='bold')
    ax.text(px+3.3,7.05,f,ha='center',fontsize=11,color=G)
    ax.text(px+3.3,6.4,r,ha='center',fontsize=9.5,color='#777777')
    if k<2: arr(ax,(px+6.7,7.3),(px+7.9,7.3),G,1.8)
for row,(z,lab) in enumerate([(2.0,'종양 A'),(-1.5,'종양 B')]):
    yy=3.8-row*2.3; a=sig(z); yh=int(a>0.5)
    ax.text(0.1,yy+0.45,lab,fontsize=11,color=G,va='center',fontweight='bold')
    vals=[f'z = {z:+.1f}',f'a = {a:.3f}',f'ŷ = {yh}  ({"양성 종양 쪽" if yh else "악성 쪽"})']
    for k,v in enumerate(vals):
        px=0.6+k*8.0
        rbox(ax,px+1.4,yy,4.6,0.9,'white','#9aa7bd',1.2)
        ax.text(px+3.7,yy+0.45,v.replace('ŷ','$\\hat{y}$'),ha='center',va='center',fontsize=11,color=G)
        if k<2: arr(ax,(px+6.1,yy+0.45),(px+8.5,yy+0.45),'#999999',1.2)
save(fig,'2-c01-three-steps')

# data table
fig,ax=plt.subplots(figsize=(13,5.0)); ax.set_xlim(0,26); ax.set_ylim(3.4,10.8); ax.axis('off')
cols=[0,1,2,3,None,29]; names=['mean\nradius','mean\ntexture','mean\nperimeter','mean\narea','…','worst fractal\ndimension']
cw,ch=2.3,0.62; x0,ytop=2.8,8.6; rows=[0,1,2,None,568]
ax.text(x0+3*cw,ytop+1.7,'cancer.data  (569, 30)',ha='center',fontsize=13,color=G,fontweight='bold')
for j,n in enumerate(names): ax.text(x0+j*cw+cw/2,ytop+0.15,n,ha='center',va='bottom',fontsize=9.5,color=O if j==3 else G,fontweight='bold' if j==3 else 'normal',linespacing=1.2)
for i,r in enumerate(rows):
    yy=ytop-(i+1)*ch
    ax.text(x0-0.15,yy+ch/2,'⋮' if r is None else f'종양 {r+1}',ha='right',va='center',fontsize=10,color=G)
    for j,cj in enumerate(cols):
        fc=O+'40' if j==3 else ('#eef2fb' if i==0 else '#f6f6f6')
        ax.add_patch(Rectangle((x0+j*cw,yy),cw,ch,fc=fc,ec='white',lw=2))
        t='⋮' if (r is None or cj is None) else f'{X[r,cj]:.4g}'
        if cj is None and r is not None: t='…'
        ax.text(x0+j*cw+cw/2,yy+ch/2,t,ha='center',va='center',fontsize=9,color=G)
ax.add_patch(Rectangle((x0,ytop-ch),6*cw,ch,fc='none',ec=B,lw=2))
ax.text(x0+6*cw+0.25,ytop-ch/2,'← 가로 한 줄 = 종양 하나 = 샘플',va='center',fontsize=10.5,color=B)
tx=x0+6*cw+6.4
ax.text(tx+0.9,ytop+1.7,'cancer.target  (569,)',ha='center',fontsize=13,color=G,fontweight='bold')
for i,r in enumerate(rows):
    yy=ytop-(i+1)*ch; v='⋮' if r is None else str(Y[r])
    col=GR if (r is not None and Y[r]==1) else (O if r is not None else '#cccccc')
    ax.add_patch(Rectangle((tx,yy),1.8,ch,fc=col+'40',ec='white',lw=2)); ax.text(tx+0.9,yy+ch/2,v,ha='center',va='center',fontsize=10,color=G)
ax.text(tx+2.1,ytop-1.5*ch,'0 = 악성 (malignant)',va='center',fontsize=10,color=O)
ax.text(tx+2.1,ytop-2.5*ch,'1 = 양성 종양 (benign)',va='center',fontsize=10,color=GR)
by=ytop-len(rows)*ch-0.35
ax.text(x0+3*cw+cw/2,by,'↑ 넓이 특성은 값이 수백~수천이에요',ha='center',va='top',fontsize=10.5,color=O)
ax.text(x0+2.5*cw,by-0.75,'특성 30개 = 10가지 항목 × (평균, 표준 오차, 최댓값)',ha='center',va='top',fontsize=10.5,color=G)
save(fig,'2-c02-data-table')

# split flow
fig,ax=plt.subplots(figsize=(12,4.4)); ax.set_xlim(0,24); ax.set_ylim(0,8.6); ax.axis('off')
rbox(ax,0.4,2.4,4.2,3.8,'#f6f6f6',G,1.8); ax.text(2.5,5.4,'전체',ha='center',fontsize=12,color=G,fontweight='bold'); ax.text(2.5,4.4,'569개',ha='center',fontsize=12,color=G); ax.text(2.5,3.3,'악성 212\n양성 종양 357',ha='center',fontsize=9.5,color='#666666',linespacing=1.4)
arr(ax,(4.8,4.3),(8.0,4.3),G,1.8); ax.text(6.4,5.1,'train_test_split',ha='center',fontsize=8.8,color=G,family=M); ax.text(6.4,3.3,'섞은 뒤 8 : 2로\n비율 유지 (stratify)',ha='center',fontsize=9.5,color='#666666',linespacing=1.4)
rbox(ax,8.2,4.6,6.2,3.0,B+'18',B,2); ax.text(11.3,6.8,'훈련 세트  455개',ha='center',fontsize=12,color=B,fontweight='bold'); ax.text(11.3,5.9,'x_train, y_train',ha='center',fontsize=10.5,color=G,family=M); ax.text(11.3,5.05,'공부용 문제집',ha='center',fontsize=10,color='#666666')
rbox(ax,8.2,0.6,6.2,3.0,R+'18',R,2); ax.text(11.3,2.8,'테스트 세트  114개',ha='center',fontsize=12,color=R,fontweight='bold'); ax.text(11.3,1.9,'x_test, y_test',ha='center',fontsize=10.5,color=G,family=M); ax.text(11.3,1.05,'처음 보는 시험지',ha='center',fontsize=10,color='#666666')
arr(ax,(14.6,6.1),(17.4,6.1),B,1.8); ax.text(16.0,6.5,'fit()',ha='center',fontsize=10.5,color=B,family=M)
arr(ax,(14.6,2.1),(17.4,2.1),R,1.8); ax.text(16.0,2.5,'score()',ha='center',fontsize=10.5,color=R,family=M)
rbox(ax,17.6,4.6,6.0,3.0,'white',B,1.6); ax.text(20.6,6.4,'모델을 학습시켜요',ha='center',fontsize=11,color=G); ax.text(20.6,5.4,'훈련 세트만 사용',ha='center',fontsize=10,color='#666666')
rbox(ax,17.6,0.6,6.0,3.0,'white',R,1.6); ax.text(20.6,2.4,'실력(정확도)을 재요',ha='center',fontsize=11,color=G); ax.text(20.6,1.4,'평가에만 사용',ha='center',fontsize=10,color='#666666')
save(fig,'2-c03-split-flow')

# weighted sum
fig,ax=plt.subplots(figsize=(12,4.6)); ax.set_xlim(0,24); ax.set_ylim(0,9.4); ax.axis('off')
xv=['17.99','10.38','122.8','1001','…','0.1189']; wv=['1','1','1','1','…','1']; pv=['17.99','10.38','122.8','1001','…','0.1189']
cw=2.4; x0=3.5
for row,(lab,vals,col,yy) in enumerate([('x  (샘플 하나, 30개)',xv,B,7.6),('w  (가중치, 30개)',wv,O,5.9),('x * w',pv,P,3.6)]):
    ax.text(x0-0.3,yy+0.45,lab,ha='right',va='center',fontsize=10.5,color=col,family=M)
    for j,v in enumerate(vals):
        ax.add_patch(Rectangle((x0+j*cw,yy),cw-0.15,0.9,fc=col+'30',ec='white',lw=2)); ax.text(x0+j*cw+(cw-0.15)/2,yy+0.45,v,ha='center',va='center',fontsize=10,color=G)
ax.text(x0+3*cw,6.95,'×  같은 자리끼리 곱하기',ha='center',fontsize=10.5,color=G)
for j in range(6):
    if j!=4: arr(ax,(x0+j*cw+1.1,5.8),(x0+j*cw+1.1,4.6),'#999999',1.0,9)
arr(ax,(x0+6*cw-0.05,4.05),(x0+6*cw+1.2,4.05),G,1.6)
rbox(ax,x0+6*cw+1.3,3.45,3.6,1.2,'white',P,1.6); ax.text(x0+6*cw+3.1,4.05,'np.sum(...)',ha='center',va='center',fontsize=10.5,color=P,family=M)
ax.text(x0+6*cw+3.1,2.7,'전부 더하고 + b',ha='center',fontsize=10.5,color=G)
arr(ax,(x0+6*cw+3.1,2.4),(x0+6*cw+3.1,1.5),G,1.6)
ax.text(x0+6*cw+3.1,0.9,'z = 1703.6',ha='center',fontsize=12,color=R,fontweight='bold')
ax.text(x0+2.5*cw,1.7,'z = np.sum(x * self.w) + self.b   ↔   z = b + Σ wᵢxᵢ',ha='center',fontsize=10.5,color=G,family=M)
ax.text(x0+2.5*cw,0.8,'(훈련 세트 첫 샘플, 가중치가 모두 1이고 b = 0일 때)',ha='center',fontsize=9.5,color='#777777')
save(fig,'2-c04-weighted-sum')

# shuffle index
fig,ax=plt.subplots(figsize=(12,4.6)); ax.set_xlim(0,24); ax.set_ylim(0,9.2); ax.axis('off')
np.random.seed(42); e1=np.random.permutation(455)[:6]; e2=np.random.permutation(455)[:6]
ax.text(0.3,8.4,'번호표만 섞고, 데이터는 번호표 순서대로 꺼내요',fontsize=12.5,color=G,fontweight='bold')
def rowcells(yy,lab,vals,col):
    ax.text(5.6,yy+0.4,lab,ha='right',va='center',fontsize=10.5,color=col)
    for j,v in enumerate(list(vals)+['…']):
        ax.add_patch(Rectangle((6.0+j*2.2,yy),2.0,0.8,fc=col+'30',ec='white',lw=2)); ax.text(6.0+j*2.2+1.0,yy+0.4,str(v),ha='center',va='center',fontsize=10,color=G,family=M)
rowcells(6.6,'np.arange(455)',[0,1,2,3,4,5],G)
rowcells(4.6,'1 에포크 순서',e1,B)
rowcells(2.6,'2 에포크 순서',e2,O)
arr(ax,(4.0,6.4),(4.0,5.5),B,1.4); ax.text(3.8,5.95,'permutation',ha='right',va='center',fontsize=9.5,color=B,family=M)
ax.text(6.0,1.5,f'for i in indexes:  →  x[{e1[0]}], y[{e1[0]}]  →  x[{e1[1]}], y[{e1[1]}]  →  …',fontsize=10.5,color=G,family=M)
ax.text(6.0,0.6,'에포크마다 순서가 달라서, 가중치가 매번 다른 길로 움직여요',fontsize=10,color='#666666')
save(fig,'2-c05-shuffle')

# neuron diff
fig,ax=plt.subplots(figsize=(13,6.2)); ax.set_xlim(0,26); ax.set_ylim(0,12.4); ax.axis('off')
for px,title,col,lines in [(0.4,'1편  Neuron',B,['__init__: w = 1.0, b = 1.0','forpass: z = x * w + b','backprop: x * err, 1 * err','fit: forpass → 오차 → backprop','(예측은 forpass를 직접 호출)']),
                            (13.4,'2편  LogisticNeuron',R,['① __init__: w = None (특성 수를 모름)','② forpass: np.sum(x * w) + b','   backprop: 1편과 똑같아요','③ activation: 시그모이드 추가','④ predict: z → a → a > 0.5'])]:
    rbox(ax,px,0.6,12.2,10.6,col+'10',col,2)
    ax.text(px+6.1,10.3,title,ha='center',fontsize=14,color=col,fontweight='bold')
    for k,l in enumerate(lines):
        hl = col==R and l.strip()[:1] in '①②③④'
        if hl: rbox(ax,px+0.4,8.25-k*1.8,11.4,1.25,'white',R,1.4,0.1)
        ax.text(px+0.8,8.85-k*1.8,l,fontsize=11,color=G if not hl else R,va='center',family=M)
save(fig,'2-c06-neuron-diff')
