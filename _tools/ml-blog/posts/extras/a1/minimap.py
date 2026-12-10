import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
OUT=sys.argv[1]
O,G,R,L='#e8772e','#444444','#d64545','#c8c8c8'
plt.rcParams.update({'svg.fonttype':'path','font.size':11,'mathtext.fontset':'dejavusans'})
nodes=[('X','$X$','(m, 30)','입력 (특성)'),('Z1','$Z_1$','(m, 10)','은닉층 점수'),('A1','$A_1$','(m, 10)','은닉층 출력'),
       ('Z2','$Z_2$','(m, 1)','출력층 점수'),('A2','$A_2$','(m, 1)','예측 확률'),('L','$L$','숫자 1개','손실')]
edges=[('X','Z1','$\\cdot W_1 + b_1$'),('Z1','A1','시그모이드'),('A1','Z2','$\\cdot W_2 + b_2$'),('Z2','A2','시그모이드'),('A2','L','Y와 비교')]
W,GAP=1.8,4.3
def draw(name,title,hl,back=(),notes=()):
    fig,ax=plt.subplots(figsize=(12.5,3.0)); ax.set_xlim(0,25.6); ax.set_ylim(-1.7,3.6); ax.axis('off')
    pos={}
    for i,(k,lab,shape,desc) in enumerate(nodes):
        x=0.3+i*GAP; pos[k]=x; on=k in hl; col=hl.get(k,L)
        ax.add_patch(FancyBboxPatch((x,0.7),W,1.1,boxstyle='round,pad=0.04,rounding_size=0.2',fc=(col+'22') if on else 'white',ec=col,lw=2.2 if on else 1.2))
        ax.text(x+W/2,1.25,lab,ha='center',va='center',fontsize=17,color=col if on else '#a0a0a0')
        ax.text(x+W/2,1.95,shape,ha='center',va='bottom',fontsize=9.5,color=G if on else '#a0a0a0')
        ax.text(x+W/2,0.5,desc,ha='center',va='top',fontsize=9.5,color=G if on else '#a0a0a0')
    for a,b,lab in edges:
        on=(a in hl and b in hl)
        ax.add_patch(FancyArrowPatch((pos[a]+W+0.08,1.25),(pos[b]-0.08,1.25),arrowstyle='-|>',mutation_scale=12,color=G if on else L,lw=1.4))
        ax.text((pos[a]+W+pos[b])/2,1.42,lab,ha='center',va='bottom',fontsize=9,color=G if on else '#b0b0b0')
    for a,b in back:
        ax.add_patch(FancyArrowPatch((pos[a]+W/2,-0.15),(pos[b]+W/2,-0.15),arrowstyle='-|>',mutation_scale=13,color=R,lw=2,connectionstyle='arc3,rad=-0.15'))
    for (x,y,t,c) in notes: ax.text(x,y,t,fontsize=10,color=c,ha='center')
    ax.text(0.1,3.15,title,fontsize=12.5,color=G,fontweight='bold')
    fig.savefig(f'{OUT}/{name}.png',dpi=160,bbox_inches='tight'); plt.close(fig)
draw('mm-6-2','지금 보는 곳: 6-2 출력층의 가중치 $W_2$',{'A1':O,'Z2':R,'A2':R,'L':G},back=[('L','Z2')],
     notes=[(19.6,-1.45,'① 오차 $-(Y - A_2)$ 가 $Z_2$ 까지 거꾸로 와요','#d64545'),(11.0,2.75,'$W_2$ 를 바꾸면 $Z_2$ 는 $A_1$ 만큼 변해요','#e8772e')])
