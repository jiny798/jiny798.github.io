import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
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

# roadmap
fig,ax=plt.subplots(figsize=(12,4.2)); ax.set_xlim(0,24); ax.set_ylim(0,8.4); ax.axis('off')
steps=[('① 소프트맥스 직접 계산','출력을 확률로 바꾸기','코드 5-1 ~ 5-5',B),('② 크로스 엔트로피','손실과 미분을 숫자로 확인','코드 5-6 ~ 5-9',O),('③ MultiClassNetwork','다중 분류 신경망 클래스','코드 5-10 ~ 5-11',O),
       ('④ 의류 이미지 준비','불러오기, 나누기, 펼치기, 원-핫','코드 5-12 ~ 5-21',R),('⑤ 직접 만든 신경망 훈련','정확도와 클래스별 성능','코드 5-22 ~ 5-26',P),('⑥ 텐서플로와 케라스','같은 신경망을 몇 줄로','코드 5-27 ~ 5-38',GR)]
pos=[(0.3,4.6),(8.3,4.6),(16.3,4.6),(16.3,0.4),(8.3,0.4),(0.3,0.4)]
for (t,s,c,col),(px,py) in zip(steps,pos):
    rbox(ax,px,py,7.2,3.2,col+'18',col,2)
    ax.text(px+3.6,py+2.35,t,ha='center',fontsize=13,color=col,fontweight='bold')
    ax.text(px+3.6,py+1.45,s,ha='center',fontsize=10.5,color=G)
    ax.text(px+3.6,py+0.6,c,ha='center',fontsize=9.5,color='#777777')
arr(ax,(7.6,6.2),(8.2,6.2)); arr(ax,(15.6,6.2),(16.2,6.2)); arr(ax,(19.9,4.5),(19.9,3.7)); arr(ax,(16.2,2.0),(15.6,2.0)); arr(ax,(8.2,2.0),(7.6,2.0))
save(fig,'5-c01-roadmap')

# network shapes
fig,ax=plt.subplots(figsize=(13.5,4.6)); ax.set_xlim(0,27); ax.set_ylim(-2.4,5.6); ax.axis('off')
nodes=[('X','(m, 784)','이미지 펼친 것',B),('Z1','(m, 100)','은닉층 점수',O),('A1','(m, 100)','은닉층 출력',O),('Z2','(m, 10)','출력층 점수',R),('A2','(m, 10)','클래스별 확률',R)]
xs=[0.3+i*4.6 for i in range(5)]; W,H=2.1,1.2
for x,(lab,sh,desc,col) in zip(xs,nodes):
    rbox(ax,x,1.6,W,H,col+'1f',col,2)
    ax.text(x+W/2,2.2,f'${lab[0]}_{{{lab[1:]}}}$' if len(lab)>1 else f'${lab}$',ha='center',va='center',fontsize=17,color=col)
    ax.text(x+W/2,1.4,sh,ha='center',va='top',fontsize=10,color=G); ax.text(x+W/2,0.9,desc,ha='center',va='top',fontsize=9.5,color=G)
labs=['$\\cdot W_1 + b_1$\n(784, 100)','시그모이드','$\\cdot W_2 + b_2$\n(100, 10)','소프트맥스\n(행마다 합 1)']
for i,l in enumerate(labs):
    arr(ax,(xs[i]+W+0.08,2.2),(xs[i+1]-0.08,2.2)); ax.text((xs[i]+W+xs[i+1])/2,2.45,l,ha='center',va='bottom',fontsize=9.5,color=G,linespacing=1.3)
# target and error
yx=xs[4]+W+0.9
rbox(ax,yx,3.6,2.4,1.2,GR+'1f',GR,2); ax.text(yx+1.2,4.2,'$Y$ (원-핫)',ha='center',va='center',fontsize=13,color=GR); ax.text(yx+1.2,5.0,'(m, 10)',ha='center',fontsize=10,color=G)
rbox(ax,yx,-0.6,2.4,1.2,P+'1f',P,2); ax.text(yx+1.2,0.0,'err',ha='center',va='center',fontsize=14,color=P,family=M); ax.text(yx+1.2,-0.95,'(m, 10)',ha='center',va='top',fontsize=10,color=G)
arr(ax,(xs[4]+W+0.05,2.0),(yx+0.1,0.6),P,1.4); arr(ax,(yx+1.2,3.55),(yx+1.2,0.65),P,1.4)
ax.text(yx+1.45,2.1,'A2 - Y\n= -(Y - A2)',ha='left',va='center',fontsize=10,color=P,linespacing=1.4)
ax.text(13.5,-1.9,'4편과 달라진 곳: 출력층 뉴런 1개 → 10개, 시그모이드 → 소프트맥스, 정답 y → 원-핫 Y (m, 10)',ha='center',fontsize=10.5,color=G)
save(fig,'5-c02-shapes')

# data pipeline
fig,ax=plt.subplots(figsize=(13.5,4.4)); ax.set_xlim(0,27); ax.set_ylim(-0.6,8.2); ax.axis('off')
def node(x,y,t,sh,col,w=3.6):
    rbox(ax,x,y,w,1.5,col+'18',col,1.8); ax.text(x+w/2,y+0.98,t,ha='center',fontsize=11,color=col,family=M); ax.text(x+w/2,y+0.38,sh,ha='center',fontsize=10,color=G)
row1=[('x_train_all','(60000, 28, 28)'),('x_train','(48000, 28, 28)'),('x_train / 255','값 0 ~ 1'),('x_train','(48000, 784)')]
row2=[('y_train_all','(60000,)'),('y_train','(48000,)'),('y_train_encoded','(48000, 10)')]
op1=['train_test_split\n(8:2, stratify)','/ 255\n정규화','reshape(-1, 784)\n펼치기']
op2=['train_test_split\n(같이 나눠져요)','to_categorical()\n원-핫 인코딩']
for i,(t,sh) in enumerate(row1):
    x=0.3+i*6.8; node(x,5.6,t,sh,B)
    if i<3: arr(ax,(x+3.7,6.35),(x+6.7,6.35),G); ax.text(x+5.2,6.55,op1[i],ha='center',va='bottom',fontsize=9.3,color=G,linespacing=1.3)
for i,(t,sh) in enumerate(row2):
    x=0.3+i*6.8 if i<2 else 0.3+3*6.8; node(x,1.6,t,sh,GR,4.0 if i==2 else 3.6)
for i in range(2):
    x0=0.3+i*6.8; x1=0.3+(i+1)*6.8 if i==0 else 0.3+3*6.8
    arr(ax,(x0+3.7,2.35),(x1-0.1,2.35),G); ax.text((x0+3.7+x1)/2,2.55,op2[i],ha='center',va='bottom',fontsize=9.3,color=G,linespacing=1.3)
ax.text(0.3,7.7,'입력 (이미지)',fontsize=11.5,color=B,fontweight='bold'); ax.text(0.3,3.7,'타깃 (정답 번호)',fontsize=11.5,color=GR,fontweight='bold')
ax.text(13.5,-0.4,'검증 세트(x_val, y_val)도 똑같은 과정을 거쳐 (12000, 784), (12000, 10)이 돼요',ha='center',fontsize=10.5,color=G)
save(fig,'5-c03-data-pipeline')
