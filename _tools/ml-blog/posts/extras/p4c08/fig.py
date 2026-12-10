import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyArrowPatch, Rectangle
OUT=sys.argv[1]
O,G,GR,P,LG='#e8772e','#444444','#2a9d5c','#7a3fb0','#888888'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
def arr(ax,p,q,c=G,lw=1.6,ms=14):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw))
data=[[-1.19,-0.49,-1.18,-1.00],[-1.47,-0.91,-1.43,-1.15],[-0.67,-0.51,-0.69,-0.64],[-1.19,-0.00,-1.13,-0.99]]
means=['2.35e-15','-1.63e-15','1.59e-15','-2.75e-16']
X0,X1,Y0,Y1=-3.0,14.6,-4.75,14.2; u=0.47
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
cw,ch=2.4,1.0; ytop=10.6
ax.text(5.8,13.6,'x_train_scaled  모양 (364, 30)',ha='center',va='center',fontsize=14,color=G,fontweight='bold',family=M)
ax.text(5.8,12.8,'행 = 샘플 364개,  열 = 특성 30개',ha='center',va='center',fontsize=12.5,color=G)
names=['0\nmean\nradius','1\nmean\ntexture','2\nmean\nperimeter','3\nmean\narea','⋯','29']
cols=[0,1,2,3,'dots',29]
for j,nm in enumerate(names):
    hl=j<3
    ax.text(j*cw+cw/2,ytop+0.12,nm,ha='center',va='bottom',fontsize=11.5,color=O if hl else LG,linespacing=1.1,fontweight='bold' if hl else 'normal')
rows=[0,1,2,3,'dots',363]
for i,rw in enumerate(rows):
    y=ytop-(i+1)*ch
    ax.text(-0.25,y+ch/2,'⋮' if rw=='dots' else f'샘플 {rw}',ha='right',va='center',fontsize=12,color=LG)
    for j,c in enumerate(cols):
        hl=j<3
        ax.add_patch(Rectangle((j*cw,y),cw,ch,fc=('#fbe4d4' if hl else '#f2f2f2'),ec='white',lw=1.8))
        if rw=='dots': t='⋮' if c!='dots' else '⋯'
        elif c=='dots': t='⋯'
        elif rw==363 or c==29: t='…'
        else: t=f'{data[rw][c]:.2f}'
        ax.text(j*cw+cw/2,y+ch/2,t,ha='center',va='center',fontsize=12.5,color=G,family=M)
ybot=ytop-len(rows)*ch
ax.text(-2.9,ybot-0.65,'① .mean(axis=0)',ha='left',va='center',fontsize=13.5,color=O,fontweight='bold',family=M)
ax.text(1.4,ybot-0.65,'→ 열(특성)마다 샘플 364개를 세로로 평균',ha='left',va='center',fontsize=12.5,color=G)
for j in range(6):
    if j==4: continue
    arr(ax,(j*cw+cw/2,ybot-1.15),(j*cw+cw/2,ybot-2.05),O if j<3 else LG)
ym=ybot-3.1
ax.text(-0.25,ym+ch/2,'평균 30개',ha='right',va='center',fontsize=12,color=O,fontweight='bold')
for j in range(6):
    hl=j<3
    t=means[j] if j<4 else ('⋯' if j==4 else '…')
    ax.add_patch(Rectangle((j*cw,ym),cw,ch,fc=('#f6c9a6' if hl else '#f2f2f2'),ec='white',lw=1.8))
    ax.text(j*cw+cw/2,ym+ch/2,t,ha='center',va='center',fontsize=12,color=G,family=M)
yb=ym-0.15
ax.plot([0.05,0.05,3*cw-0.05,3*cw-0.05],[yb,yb-0.35,yb-0.35,yb],color=P,lw=2.2)
ax.text(-2.9,yb-1.0,'② [:3]',ha='left',va='center',fontsize=13.5,color=P,fontweight='bold',family=M)
ax.text(0.2,yb-1.0,'→ 인덱스 0, 1, 2 (앞에서 3개, 끝 번호 3은 빼요)',ha='left',va='center',fontsize=12.5,color=G)
y3=yb-2.6
for j in range(3):
    ax.add_patch(Rectangle((j*cw,y3),cw,ch,fc='#e6d8f2',ec='white',lw=1.8))
    ax.text(j*cw+cw/2,y3+ch/2,means[j],ha='center',va='center',fontsize=12,color=G,family=M)
ax.text(-0.25,y3+ch/2,'앞 3개',ha='right',va='center',fontsize=12,color=P,fontweight='bold')
ax.text(-2.9,y3-0.75,'③ np.round(…, 3)',ha='left',va='center',fontsize=13.5,color=GR,fontweight='bold',family=M)
ax.text(1.6,y3-0.75,'→ 소수 셋째 자리까지 반올림',ha='left',va='center',fontsize=12.5,color=G)
for j in range(3):
    arr(ax,(j*cw+cw/2,y3-1.25),(j*cw+cw/2,y3-2.05),GR)
y4=y3-3.1
for j,t in enumerate(['0.','-0.','0.']):
    ax.add_patch(Rectangle((j*cw,y4),cw,ch,fc='#d3efdf',ec='white',lw=1.8))
    ax.text(j*cw+cw/2,y4+ch/2,t,ha='center',va='center',fontsize=13,color=G,family=M)
ax.text(-0.25,y4+ch/2,'출력',ha='right',va='center',fontsize=12,color=GR,fontweight='bold')
ax.text(3*cw+0.4,y4+ch/2,'-0.은 아주 작은 음수가\n반올림된 거예요 (사실상 0)',ha='left',va='center',fontsize=12,color=G,linespacing=1.4)
fig.savefig(f'{OUT}/4-c08-mean-axis0.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/4-c08-mean-axis0.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok', fig.get_size_inches())
