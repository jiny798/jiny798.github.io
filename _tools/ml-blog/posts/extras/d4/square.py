import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle
OUT=sys.argv[1]
B,O,G,R='#2f6fdb','#e8772e','#444444','#d64545'
plt.rcParams.update({'svg.fonttype':'path','font.size':11,'mathtext.fontset':'dejavusans'})
fig,ax=plt.subplots(figsize=(9,5.2)); ax.set_xlim(-1.2,13.2); ax.set_ylim(-1.3,7.0); ax.axis('off'); ax.set_aspect('equal')
x,h=4.5,1.1
ax.add_patch(Rectangle((0,0),x,x,fc=B+'33',ec=B,lw=2))
ax.add_patch(Rectangle((x,0),h,x,fc=O+'40',ec=O,lw=2))
ax.add_patch(Rectangle((0,x),x,h,fc=O+'40',ec=O,lw=2))
ax.add_patch(Rectangle((x,x),h,h,fc=R+'55',ec=R,lw=2))
ax.text(x/2,x/2,'원래 넓이\n$x^2$',ha='center',va='center',fontsize=14,color=B,linespacing=1.5)
ax.text(x+h/2,x/2,'$x \\times h$',ha='center',va='center',fontsize=12,color=O,rotation=90)
ax.text(x/2,x+h/2,'$x \\times h$',ha='center',va='center',fontsize=12,color=O)
ax.text(x+h/2,x+h/2,'$h^2$',ha='center',va='center',fontsize=11,color=R)
ax.text(x/2,-0.45,'$x$',ha='center',va='top',fontsize=13,color=G); ax.text(x+h/2,-0.45,'$h$',ha='center',va='top',fontsize=13,color=G)
ax.text(-0.35,x/2,'$x$',ha='right',va='center',fontsize=13,color=G); ax.text(-0.35,x+h/2,'$h$',ha='right',va='center',fontsize=13,color=G)
tx=7.0
ax.text(tx,6.2,'한 변을 $x$에서 $x + h$로 늘리면',fontsize=11.5,color=G)
ax.text(tx,5.3,'늘어난 넓이 = 주황 2개 + 빨강 1개',fontsize=11.5,color=G)
ax.text(tx,4.45,'= $2xh + h^2$',fontsize=13,color=G)
ax.text(tx,3.4,'늘어난 넓이 ÷ 늘린 길이 $h$',fontsize=11.5,color=G)
ax.text(tx,2.55,'= $2x + h$',fontsize=13,color=G)
ax.text(tx,1.45,'$h$를 아주 작게 하면 빨간 조각은 사라지고',fontsize=11.5,color=R)
ax.text(tx,0.55,'$2x$만 남아요',fontsize=13,color=R,fontweight='bold')
fig.savefig(f'{OUT}/ex4-07-square.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/ex4-07-square.png',dpi=150,bbox_inches='tight')
