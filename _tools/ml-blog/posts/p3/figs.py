import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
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
fig,ax=plt.subplots(figsize=(13,4.6)); ax.set_xlim(0,26); ax.set_ylim(0,9.0); ax.axis('off')
steps=[('① 테스트 세트로 튜닝하면?','하이퍼파라미터, 정보 누설','코드 3-1 ~ 3-4',B),('② 검증 세트','훈련 세트를 한 번 더 나누기','코드 3-5 ~ 3-7',B),
       ('③ 스케일과 학습률','가중치가 크게 흔들리는 이유','코드 3-8 ~ 3-11',O),('④ 표준화','올바른 방법과 함정 두 가지','코드 3-12 ~ 3-17',O),
       ('⑧ 교차 검증','폴드를 돌아가며 검증하기','코드 3-27 ~ 3-31',GR),('⑦ 규제','가중치가 커지지 않게 붙잡기','코드 3-21 ~ 3-26',P),
       ('⑥ 조기 종료','검증 손실로 멈출 때 찾기','코드 3-18 ~ 3-20',R),('⑤ 과대적합과 과소적합','학습 곡선으로 진단하기','그림으로 이해하기',R)]
xs=[0.3,6.8,13.3,19.8]
pos=[(xs[0],5.0),(xs[1],5.0),(xs[2],5.0),(xs[3],5.0),(xs[0],0.5),(xs[1],0.5),(xs[2],0.5),(xs[3],0.5)]
for (t,s,c,col),(px,py) in zip(steps,pos):
    rbox(ax,px,py,5.9,3.4,col+'18',col,2)
    ax.text(px+2.95,py+2.5,t,ha='center',fontsize=12,color=col,fontweight='bold')
    ax.text(px+2.95,py+1.55,s,ha='center',fontsize=10,color=G)
    ax.text(px+2.95,py+0.65,c,ha='center',fontsize=9.5,color='#777777')
for i in range(3): arr(ax,(xs[i]+6.0,6.7),(xs[i+1]-0.1,6.7))
arr(ax,(xs[3]+2.95,4.9),(xs[3]+2.95,4.0))
for i in [3,2,1]: arr(ax,(xs[i]-0.1,2.2),(xs[i-1]+6.0,2.2))
save(fig,'3-c00-roadmap')

# broadcast
fig,ax=plt.subplots(figsize=(12,4.6)); ax.set_xlim(0,24); ax.set_ylim(0,9.4); ax.axis('off')
cw,ch=0.62,0.5
def grid(x0,ytop,rows,cols,fc,labels_r=None,title=None,tcol=G,hlrow=None,hlc=None):
    for i in range(rows):
        for j in range(cols):
            f=hlc if (hlrow is not None and i==hlrow) else fc
            ax.add_patch(Rectangle((x0+j*cw,ytop-(i+1)*ch),cw,ch,fc=f,ec='white',lw=1.5))
    if title: ax.text(x0+cols*cw/2,ytop+0.35,title,ha='center',fontsize=11.5,color=tcol,family=M)
grid(0.5,8.0,10,7,'#dbe6fb',title='x_train  (364, 30)',tcol=B)
ax.text(0.5+3.5*cw,8.0-10*ch-0.45,'샘플 364개 × 특성 30개 (일부만 그렸어요)',ha='center',fontsize=9.5,color=G,va='top')
ax.text(5.4,5.5,'$-$',fontsize=26,ha='center',va='center',color=G)
grid(6.0,5.75,1,7,O+'66',title='train_mean  (30,)',tcol=O)
ax.text(6.0+3.5*cw,5.75-ch-0.35,'특성마다 평균 1개',ha='center',fontsize=9.5,color=G,va='top')
ax.text(11.2,5.5,'→',fontsize=24,ha='center',va='center',color=G)
grid(12.0,8.0,10,7,'#f4f6fb',title='넘파이가 하는 일',tcol=G)
for i in range(10):
    for j in range(7):
        ax.text(12.0+j*cw+cw/2,8.0-(i+0.5)*ch,'$-\\mu$',ha='center',va='center',fontsize=8,color=O)
ax.text(12.0+3.5*cw,8.0-10*ch-0.45,'평균 한 줄을 364줄 모두에\n똑같이 빼 줘요 (브로드캐스팅)',ha='center',fontsize=9.5,color=G,va='top',linespacing=1.4)
ax.text(18.2,6.6,'axis=0',fontsize=12,color=P,family=M,fontweight='bold')
ax.annotate('',xy=(18.6,3.4),xytext=(18.6,6.2),arrowprops=dict(arrowstyle='-|>',color=P,lw=2))
ax.text(19.0,4.8,'세로(행) 방향으로\n계산해요 →\n열(특성)마다\n평균 1개씩',fontsize=10,color=P,va='center',linespacing=1.5)
save(fig,'3-c01-broadcast')

# kfold index
fig,ax=plt.subplots(figsize=(12,4.2)); ax.set_xlim(-2.2,24); ax.set_ylim(-0.4,8.6); ax.axis('off')
L=455; bins=45; scale=20/L
def bar(y,i,label):
    s,e=i*bins,(i+1)*bins
    ax.add_patch(Rectangle((0,y),s*scale,0.8,fc='#dbe6fb',ec=B,lw=1))
    ax.add_patch(Rectangle((s*scale,y),bins*scale,0.8,fc=O,ec=O,lw=1))
    ax.add_patch(Rectangle((e*scale,y),(L-e)*scale,0.8,fc='#dbe6fb',ec=B,lw=1))
    ax.add_patch(Rectangle((450*scale,y),5*scale,0.8,fc=GR,ec=GR,lw=0.5))
    ax.text(-0.2,y+0.4,label,ha='right',va='center',fontsize=10,color=G)
bar(6.6,0,'i = 0'); bar(5.2,1,'i = 1'); bar(3.8,4,'i = 4'); bar(2.4,9,'i = 9')
ax.text(10,7.85,'x_train_all  (455개)',ha='center',fontsize=11.5,color=G,family=M)
s,e=4*bins,5*bins
ax.annotate('start = 180',xy=(s*scale,3.8),xytext=(s*scale-2.4,1.1),fontsize=10,color=O,family=M,arrowprops=dict(arrowstyle='->',color=O))
ax.annotate('end = 225',xy=(e*scale,3.8),xytext=(e*scale+0.6,1.1),fontsize=10,color=O,family=M,arrowprops=dict(arrowstyle='->',color=O))
ax.text(1.8,0.1,'range(0, start)',fontsize=10,color=B,family=M)
ax.text(13.0,0.1,'range(end, 455)',fontsize=10,color=B,family=M)
ax.text(20.6,6.95,'■ 훈련 폴드',fontsize=10,color=B); ax.text(20.6,6.15,'■ 검증 폴드 (45개)',fontsize=10,color=O)
ax.text(20.6,5.35,'■ 450~454번',fontsize=10,color=GR); ax.text(20.6,4.75,'  늘 훈련에만 쓰여요',fontsize=9.5,color=GR)
save(fig,'3-c02-kfold-index')

# pipeline
fig,ax=plt.subplots(figsize=(12.5,4.8)); ax.set_xlim(0,25); ax.set_ylim(0,9.6); ax.axis('off')
rbox(ax,0.3,3.6,4.4,2.4,'#f4f6fb',G,1.6); ax.text(2.5,5.2,'cross_validate',ha='center',fontsize=11.5,color=G,family=M,fontweight='bold'); ax.text(2.5,4.3,'폴드를 나누기만 해요',ha='center',fontsize=10,color=G)
arr(ax,(4.8,4.8),(6.0,4.8))
rbox(ax,6.1,0.4,18.5,8.8,GR+'10',GR,2); ax.text(6.5,8.5,'폴드마다 (10번 반복)',fontsize=11,color=GR,fontweight='bold')
rbox(ax,6.7,5.2,3.6,2.5,'#dbe6fb',B,1.5); ax.text(8.5,6.75,'훈련 폴드',ha='center',fontsize=11,color=B,fontweight='bold'); ax.text(8.5,5.85,'(약 410개)',ha='center',fontsize=9.5,color=G)
rbox(ax,6.7,1.2,3.6,2.5,O+'30',O,1.5); ax.text(8.5,2.75,'검증 폴드',ha='center',fontsize=11,color=O,fontweight='bold'); ax.text(8.5,1.85,'(약 45개)',ha='center',fontsize=9.5,color=G)
rbox(ax,11.6,4.9,5.4,3.1,'white',P,1.6); ax.text(14.3,7.15,'StandardScaler',ha='center',fontsize=11,color=P,family=M,fontweight='bold')
ax.text(14.3,6.25,'① 훈련 폴드로만 fit',ha='center',fontsize=10,color=G); ax.text(14.3,5.45,'(평균, 표준 편차 기억)',ha='center',fontsize=9.5,color=G)
arr(ax,(10.4,6.45),(11.5,6.45),B)
rbox(ax,11.6,1.0,5.4,3.1,'white',P,1.6); ax.text(14.3,3.25,'② 같은 평균과 표준 편차로',ha='center',fontsize=10,color=G); ax.text(14.3,2.45,'훈련 폴드와 검증 폴드를',ha='center',fontsize=10,color=G); ax.text(14.3,1.65,'transform',ha='center',fontsize=10,color=P,family=M)
arr(ax,(10.4,2.45),(11.5,2.45),O); arr(ax,(14.3,4.85),(14.3,4.15),P)
rbox(ax,18.2,4.9,5.8,3.1,'white',GR,1.6); ax.text(21.1,7.15,'SGDClassifier',ha='center',fontsize=11,color=GR,family=M,fontweight='bold'); ax.text(21.1,6.0,'③ 표준화한 훈련 폴드로 fit',ha='center',fontsize=10,color=G)
rbox(ax,18.2,1.0,5.8,3.1,'white',R,1.6); ax.text(21.1,2.95,'④ 표준화한 검증 폴드로',ha='center',fontsize=10,color=G); ax.text(21.1,2.15,'score → 점수 1개',ha='center',fontsize=10,color=R)
arr(ax,(17.1,2.6),(18.1,6.2),P,1.3,rad=-0.15); arr(ax,(21.1,4.85),(21.1,4.15),GR)
save(fig,'3-c03-pipeline')
