import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyArrowPatch, Rectangle
OUT=sys.argv[1]
B,O,G,GR,P,LG='#2f6fdb','#e8772e','#444444','#2a9d5c','#7a3fb0','#888888'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
def arr(ax,p,q,c=G,lw=1.6,ms=14):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw))
# real values dumped by probe.py from fc.forpass(x_val), rows 253..257
import json, numpy as np
V=json.load(open(sys.argv[2]))
Z={int(k):[float(np.round(t,1)) for t in v] for k,v in V['z'].items()}
ZR={int(k):v for k,v in V['z'].items()}
A253=[float(np.round(t,2)) for t in V['a253']]
names=['티셔츠/윗도리','바지','스웨터','드레스','코트','샌들','셔츠','스니커즈','가방','앵클부츠']
X0,X1,Y0,Y1=-2.4,17.4,-4.1,9.0; u=0.43
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
cw,ch=1.25,0.9; ytop=6.3
ax.text(6.25,8.5,'z = self.forpass(x_val)   모양 (12000, 10)',ha='center',va='center',fontsize=13.5,color=G,fontweight='bold',family=M)
ax.text(6.25,7.75,'행 = 검증 샘플 12,000개,  열 = 클래스 10개 (0~9)',ha='center',va='center',fontsize=12.5,color=G)
for j in range(10):
    ax.text(j*cw+cw/2,ytop+0.3,str(j),ha='center',va='center',fontsize=12,color=LG,family=M)
ax.text(-0.25,ytop+0.3,'클래스',ha='right',va='center',fontsize=11.5,color=LG)
rows=[253,254,255,256,257]
pc=12.5+1.6  # pred column x center
ax.text(pc+0.3,ytop+0.3,'pred',ha='center',va='center',fontsize=13,color=O,fontweight='bold',family=M)
for i,r in enumerate(rows):
    y=ytop-(i+1)*ch
    ax.text(-0.25,y+ch/2,f'샘플 {r}',ha='right',va='center',fontsize=12,color=LG)
    k=int(np.argmax(ZR[r])); assert k==V['pred_r'][i]
    for j in range(10):
        hl=(j==k)
        ax.add_patch(Rectangle((j*cw,y),cw,ch,fc=(O if hl else '#f2f2f2'),ec='white',lw=1.8))
        ax.text(j*cw+cw/2,y+ch/2,f'{Z[r][j]:.1f}',ha='center',va='center',fontsize=11.5,color='white' if hl else G,family=M,fontweight='bold' if hl else 'normal')
    arr(ax,(10*cw+0.15,y+ch/2),(pc-0.55,y+ch/2),O,1.5,12)
    ax.add_patch(Rectangle((pc-0.45,y+0.06),0.9,ch-0.12,fc='#fbe4d4',ec='none'))
    ax.text(pc,y+ch/2,str(k),ha='center',va='center',fontsize=13,color=G,family=M,fontweight='bold')
    ax.text(pc+0.65,y+ch/2,names[k],ha='left',va='center',fontsize=11.5,color=G)
y=ytop-6*ch
for j in range(10): ax.text(j*cw+cw/2,y+ch/2,'⋮',ha='center',va='center',fontsize=12,color=LG)
ax.text(pc,y+ch/2,'⋮',ha='center',va='center',fontsize=12,color=LG)
yb=y-0.35
ax.text(-2.3,yb-0.3,'np.argmax(z, axis=1)',ha='left',va='center',fontsize=13,color=O,fontweight='bold',family=M)
ax.text(5.4,yb-0.3,'→ 행마다 가로로 10개를 비교해서',ha='left',va='center',fontsize=12.5,color=G)
ax.text(5.4,yb-1.0,'   가장 큰 값의 자리(열 번호)를 골라요',ha='left',va='center',fontsize=12.5,color=G)
ax.text(-2.3,yb-1.95,'pred 모양 (12000,)',ha='left',va='center',fontsize=13,color=O,fontweight='bold',family=M)
ax.text(5.4,yb-1.95,'→ 샘플마다 클래스 번호 하나씩, 숫자 12,000개',ha='left',va='center',fontsize=12.5,color=G)
# softmax row
ys=yb-4.4
ax.text(6.25,ys+ch+0.35,'샘플 253을 소프트맥스로 확률로 바꿔도 가장 큰 자리는 그대로 6번이에요',ha='center',va='center',fontsize=12,color=P)
ax.text(-0.25,ys+ch/2,'확률',ha='right',va='center',fontsize=12,color=P)
for j in range(10):
    hl=(j==6)
    ax.add_patch(Rectangle((j*cw,ys),cw,ch,fc=(P if hl else '#efe6f7'),ec='white',lw=1.8))
    ax.text(j*cw+cw/2,ys+ch/2,f'{A253[j]:.2f}',ha='center',va='center',fontsize=11.5,color='white' if hl else G,family=M,fontweight='bold' if hl else 'normal')
fig.savefig(f'{OUT}/5-c06-pred-argmax.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/5-c06-pred-argmax.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok',fig.get_size_inches())
