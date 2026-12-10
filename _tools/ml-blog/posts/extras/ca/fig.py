import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle, FancyArrowPatch, FancyBboxPatch
OUT=sys.argv[1]; D=sys.argv[2]
B,O,G,R,GR,P='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c','#7a3fb0'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':10.5})
names=['티셔츠','바지','스웨터','드레스','코트','샌들','셔츠','스니커즈','가방','부츠']
y=np.load(D+'/y_val.npy'); p=np.load(D+'/pred.npy'); s0=253; N=10
yy=y[s0:s0+N]; pp=p[s0:s0+N]; m=yy==6
fig,ax=plt.subplots(figsize=(13.5,8.4)); ax.set_xlim(-4.6,13.6); ax.set_ylim(-1.2,12.6); ax.axis('off')
cw,ch=1.0,0.9
def cell(x,y0,txt,fc,ec='white',tc=G,fs=10,sub=None):
    ax.add_patch(Rectangle((x,y0),cw,ch,fc=fc,ec=ec,lw=2))
    ax.text(x+cw/2,y0+ch/2+(0.12 if sub else 0),txt,ha='center',va='center',fontsize=fs,color=tc)
    if sub: ax.text(x+cw/2,y0+0.18,sub,ha='center',va='center',fontsize=7.2,color=tc)
def label(y0,code,desc,col=G):
    ax.text(-0.25,y0+ch/2+0.16,code,ha='right',va='center',fontsize=10.5,color=col,family=M)
    ax.text(-0.25,y0+ch/2-0.24,desc,ha='right',va='center',fontsize=8.8,color='#777777')
ax.text(4.5,12.1,f'셔츠(i = 6)의 정확도 구하기: 검증 샘플 {s0}~{s0+N-1}번 10개만 잘라서 보기',ha='center',fontsize=12.5,color=G,fontweight='bold')
for j in range(N): ax.text(j+0.5,11.25,f'{s0+j}',ha='center',fontsize=8.5,color='#888888')
# rows
Y1,Y2,Y3=10.1,8.9,7.4
label(Y1,'y_val','정답'); label(Y2,'pred','예측 (fc.predict)')
for j in range(N):
    cell(j,Y1,str(yy[j]),'#eef7f0' if yy[j]==6 else '#f4f4f4',sub=names[yy[j]],tc=G)
    ok=pp[j]==yy[j]
    cell(j,Y2,str(pp[j]),'#f4f4f4' if ok else '#fbe3e3',sub=names[pp[j]],tc=G if ok else R)
label(Y3,'y_val == 6','mask',O)
for j in range(N):
    cell(j,Y3,'True' if m[j] else 'False',O+'55' if m[j] else '#f7f7f7',tc=G if m[j] else '#aaaaaa',fs=9)
# pred[mask]
idx=np.where(m)[0]; Y4,Y5=5.2,3.8; x4=3.0
label(Y4,'pred[mask]','True 자리의 예측만',B)
for k,j in enumerate(idx):
    cell(x4+k*1.3,Y4,str(pp[j]),B+'33',sub=names[pp[j]])
    ax.add_patch(FancyArrowPatch((j+0.5,Y3-0.05),(x4+k*1.3+0.5,Y4+ch+0.05),arrowstyle='-|>',mutation_scale=11,color=O,lw=1.3))
label(Y5,'pred[mask] == 6','셔츠로 맞혔나?',P)
for k,j in enumerate(idx):
    ok=pp[j]==6
    cell(x4+k*1.3,Y5,'True' if ok else 'False',GR+'40' if ok else R+'30',tc=G,fs=9)
    ax.add_patch(FancyArrowPatch((x4+k*1.3+0.5,Y4-0.03),(x4+k*1.3+0.5,Y5+ch+0.03),arrowstyle='-|>',mutation_scale=10,color=G,lw=1))
# mean
ax.add_patch(FancyBboxPatch((x4-0.2,1.0),4.3,1.6,boxstyle='round,pad=0.05,rounding_size=0.2',fc=P+'14',ec=P,lw=1.8))
ax.text(x4+1.95,2.15,'np.mean(...)',ha='center',fontsize=10.5,color=P,family=M)
ax.text(x4+1.95,1.45,'(1 + 1 + 0) ÷ 3 = 0.67',ha='center',fontsize=11,color=P,fontweight='bold')
ax.add_patch(FancyArrowPatch((x4+1.95,Y5-0.05),(x4+1.95,2.65),arrowstyle='-|>',mutation_scale=11,color=P,lw=1.3))
# side notes
nx=8.2
ax.text(nx,5.7,'mask는 "정답이 셔츠인 자리"에만\nTrue를 표시한 목록이에요.\n10개 중 3개(253, 257, 262번)가 셔츠예요.',fontsize=9.6,color=O,va='top',linespacing=1.5)
ax.text(nx,3.95,'262번 셔츠는 코트(4)로 예측해서\n틀렸어요. 비슷한 윗옷끼리 헷갈려요.',fontsize=9.6,color=R,va='top',linespacing=1.5)
ax.text(nx,2.45,'True는 1, False는 0으로 계산돼서\n평균 = 맞힌 비율이 돼요.',fontsize=9.6,color=P,va='top',linespacing=1.5)
ax.text(4.5,0.1,'검증 세트 전체에서는 셔츠 1,200개 중 606개를 맞혀서 606 ÷ 1200 = 0.505 → 출력은 0.5',ha='center',fontsize=10.5,color=G)
ax.text(4.5,-0.65,'for문이 i = 0, 1, …, 9로 돌며 이 과정을 클래스마다 한 번씩 반복해요',ha='center',fontsize=10,color='#777777')
fig.savefig(f'{OUT}/5-c04-class-acc-mask.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/5-c04-class-acc-mask.png',dpi=130,bbox_inches='tight')
