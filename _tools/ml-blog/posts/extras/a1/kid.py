import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
OUT=sys.argv[1]
B,O,G,P,GR,R='#2f6fdb','#e8772e','#444444','#7a3fb0','#2a9d5c','#d64545'
plt.rcParams.update({'svg.fonttype':'path','font.size':11})
fig,ax=plt.subplots(figsize=(13,6.6)); ax.set_xlim(0,26); ax.set_ylim(-1.2,12.2); ax.axis('off'); ax.set_aspect('equal')
def node(x,y,r,fc,ec,t1,t2='',t3=''):
    ax.add_patch(Circle((x,y),r,fc=fc,ec=ec,lw=1.6))
    ax.text(x,y+0.25,t1,ha='center',va='center',fontsize=11,fontweight='bold',color=G)
    if t2: ax.text(x,y-0.35,t2,ha='center',va='center',fontsize=9.5,color=G)
    if t3: ax.text(x,y-r-0.35,t3,ha='center',va='top',fontsize=9.5,color=G,linespacing=1.4)
def arrow(p,q,col,lw=1.3,ls='-',rad=0.0):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=12,color=col,lw=lw,ls=ls,connectionstyle=f'arc3,rad={rad}'))
ins=[(2.2,8.6,'단서 1','값 1'),(2.2,5.6,'단서 2','값 2'),(2.2,2.6,'단서 3','값 0')]
hid=[(10.0,8.0,'심사위원 A','점수 0.9','확신 0.71'),(10.0,3.2,'심사위원 B','점수 0.5','확신 0.62')]
for x,y,t,v in ins: node(x,y,0.95,'#f4f6fb',G,t,v)
for x,y,t,v,c in hid: node(x,y,1.25,'#fdf1e8',O,t,v,c)
node(18.0,5.6,1.35,'#e8f5ee',GR,'심사위원장','점수 0.09','확신 0.52\n= "양성일 확률 52%"')
wA=[0.5,0.2,-0.1]; wB=[-0.3,0.4,0.6]
for (x,y,_,_),wa,wb in zip(ins,wA,wB):
    arrow((x+0.95,y),(10.0-1.25,8.0),B); arrow((x+0.95,y),(10.0-1.25,3.2),B)
arrow((11.25,8.0),(18.0-1.35,6.1),B); arrow((11.25,3.2),(18.0-1.35,5.1),B)
ax.text(14.1,7.75,'믿는 정도 (W2) +1',fontsize=9.5,color=B,ha='center',rotation=-19); ax.text(14.1,3.15,'믿는 정도 (W2) -1',fontsize=9.5,color=B,ha='center',rotation=19)
arrow((19.35,5.6),(22.0,5.6),G)
ax.add_patch(FancyBboxPatch((22.1,4.7),3.4,1.8,boxstyle='round,pad=0.1',fc='#fbe3e3',ec=R))
ax.text(23.8,6.05,'정답: 양성(1)',ha='center',fontsize=10,color=G); ax.text(23.8,5.2,'오차 = 0.52 - 1\n= -0.48',ha='center',va='center',fontsize=10,color=R,linespacing=1.3)
ax.text(2.2,11.0,'입력층\n(특성 X)',ha='center',fontsize=11.5,color=G,fontweight='bold',linespacing=1.3)
ax.text(10.0,11.0,'은닉층\n(W1, A1)',ha='center',fontsize=11.5,color=O,fontweight='bold',linespacing=1.3)
ax.text(18.0,11.0,'출력층\n(W2, A2)',ha='center',fontsize=11.5,color=GR,fontweight='bold',linespacing=1.3)
ax.text(10.0,10.0,'A가 보는 단서 중요도 (W1): +0.5, +0.2, -0.1',fontsize=9.5,color=B,ha='center')
ax.text(10.0,0.55,'B가 보는 단서 중요도 (W1): -0.3, +0.4, +0.6',fontsize=9.5,color=B,ha='center')
ax.text(13,-0.6,'고칠 때는 빨간 오차가 오른쪽 → 왼쪽으로 거꾸로 전달돼요 (역전파)',fontsize=10.5,color=R,ha='center')
arrow((22.0,4.3),(19.0,4.3),R,1.6,'--',0.0)
arrow((16.6,5.75),(11.3,7.45),R,1.6,'--',0.0); arrow((16.6,5.45),(11.3,3.75),R,1.6,'--',0.0)
fig.savefig(f'{OUT}/kid-net.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/kid-net.png',dpi=180,bbox_inches='tight')
