import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
OUT=sys.argv[1]
B,O,G,R,GR='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c'
plt.rcParams.update({'svg.fonttype':'path','font.size':11,'mathtext.fontset':'dejavusans'})
fig,ax=plt.subplots(figsize=(13,7.4)); ax.set_xlim(0,26); ax.set_ylim(-3.4,11.4); ax.axis('off'); ax.set_aspect('equal')
def circ(x,y,r,ec,fc,t,fs=15,lw=2.4):
    ax.add_patch(Circle((x,y),r,fc=fc,ec=ec,lw=lw)); ax.text(x,y,t,ha='center',va='center',fontsize=fs,color=ec)
def arr(p,q,c,lw=1.8,ms=14):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw))
# inputs
ins=[(1.6,8.4,'$x_1$'),(1.6,5.4,'$x_2$'),(1.6,2.4,'$x_3$')]
for x,y,t in ins: circ(x,y,0.9,B,'white',t,17)
# hidden neurons
HA,HB=(9.2,7.4),(9.2,3.4)
for (hx,hy),c,fc,name in [(HA,O,'#fdf1e8','A'),(HB,GR,'#e8f5ee','B')]:
    circ(hx,hy,1.05,c,'white','$\\Sigma$',17)
    ax.text(hx+1.25,hy+1.15,f'뉴런 {name}',ha='left',fontsize=12,color=c,fontweight='bold')
    circ(hx+2.6,hy,0.62,c,fc,'σ',13,1.6)
    arr((hx+1.08,hy),(hx+2.6-0.65,hy),c)
    ax.text(hx+1.55,hy+0.28,f'$z_{name}$',ha='center',fontsize=14,color=c)
    ax.text(hx+3.75,hy+(0.55 if name=='A' else -0.95),f'$a_{name}$',ha='center',fontsize=14,color=c)
    for x,y,_ in ins: arr((x+0.92,y),(hx-1.1,hy+(y-hy)*0.12),c,1.4)
# bias
arr((9.2,10.0),(9.2,7.4+1.1),O,1.6); ax.text(9.2,10.15,'$b_A$',ha='center',va='bottom',fontsize=14,color=O)
arr((9.2,0.8),(9.2,3.4-1.1),GR,1.6); ax.text(9.2,0.65,'$b_B$',ha='center',va='top',fontsize=14,color=GR)
# weight lists
ax.text(4.9,10.55,'뉴런 A의 가중치: $w_{1A},\\ w_{2A},\\ w_{3A}$',ha='center',fontsize=11,color=O)
ax.text(4.9,0.0,'뉴런 B의 가중치: $w_{1B},\\ w_{2B},\\ w_{3B}$',ha='center',fontsize=11,color=GR)
# output neuron
OX,OY=17.6,5.4
circ(OX,OY,1.15,R,'white','$\\Sigma$',17)
ax.text(OX,OY-1.45,'출력 뉴런',ha='center',va='top',fontsize=12,color=R,fontweight='bold')
arr((HA[0]+3.25,HA[1]-0.25),(OX-1.15,OY+0.35),G,1.6); arr((HB[0]+3.25,HB[1]+0.25),(OX-1.15,OY-0.35),G,1.6)
ax.text(14.6,7.0,'$w_A$',fontsize=14,color=G,ha='center'); ax.text(14.6,3.55,'$w_B$',fontsize=14,color=G,ha='center')
arr((OX,9.0),(OX,OY+1.2),R,1.6); ax.text(OX,9.15,'$b_2$',ha='center',va='bottom',fontsize=14,color=R)
arr((OX+1.2,OY),(OX+3.0,OY),R)
ax.text(OX+3.2,OY,'$z$ → σ → 예측',va='center',fontsize=13,color=R)
# layer brackets
def br(x1,x2,y,c,t1,t2):
    ax.plot([x1,x1,x2,x2],[y+0.25,y,y,y+0.25],color=c,lw=1.8)
    ax.text((x1+x2)/2,y-0.3,t1,ha='center',va='top',fontsize=12,color=c,fontweight='bold')
    ax.text((x1+x2)/2,y-1.05,t2,ha='center',va='top',fontsize=11,color=c)
br(0.6,2.6,-1.0,B,'입력층','특성 3개')
br(7.9,12.7,-1.0,O,'은닉층 = 1번째 층','모으면 $W_1,\\ b_1 \\rightarrow Z_1 \\rightarrow A_1$')
br(16.2,22.8,-1.0,R,'출력층 = 2번째 층','모으면 $W_2,\\ b_2 \\rightarrow Z_2 \\rightarrow A_2$')
ax.add_patch(FancyBboxPatch((18.2,9.6),7.5,1.4,boxstyle='round,pad=0.12',fc='#f4f6fb',ec='#9aa7bd'))
ax.text(21.95,10.62,'알파벳 (A, B) = 뉴런 이름',ha='center',va='center',fontsize=11,color=G)
ax.text(21.95,9.98,'숫자 (1, 2) = 층 번호',ha='center',va='center',fontsize=11,color=G)
fig.savefig(f'{OUT}/4-06-hidden-net.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/4-06-hidden-net.png',dpi=150,bbox_inches='tight')
