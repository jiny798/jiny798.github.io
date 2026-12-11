import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
OUT=sys.argv[1]
B,O,G,GR,P,LG='#2f6fdb','#e8772e','#444444','#2a9d5c','#7a3fb0','#999999'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
def rbox(ax,cx,cy,w,h,fc,ec,txt,fs=12,fam=None,col=G,bold=False):
    ax.add_patch(FancyBboxPatch((cx-w/2,cy-h/2),w,h,boxstyle='round,pad=0.02,rounding_size=0.15',fc=fc,ec=ec,lw=1.6,zorder=3))
    ax.text(cx,cy,txt,ha='center',va='center',fontsize=fs,color=col,family=fam or 'NanumGothic',fontweight='bold' if bold else 'normal',zorder=4,linespacing=1.35)
def box2(ax,cx,cy,w,h,fc,ec,top,code,col=G):
    ax.add_patch(FancyBboxPatch((cx-w/2,cy-h/2),w,h,boxstyle='round,pad=0.02,rounding_size=0.15',fc=fc,ec=ec,lw=1.6,zorder=3))
    ax.text(cx,cy+0.24,top,ha='center',va='center',fontsize=11.5,color=col,zorder=4)
    ax.text(cx,cy-0.25,code,ha='center',va='center',fontsize=12,color=col,family=M,zorder=4)
def arr(ax,p,q,c=G,lw=1.7,ms=15,ls='-'):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw,linestyle=ls,zorder=2))
def pause(ax,x,y):
    ax.add_patch(Rectangle((x,y-0.28),0.12,0.56,fc=O,ec='none',zorder=4)); ax.add_patch(Rectangle((x+0.25,y-0.28),0.12,0.56,fc=O,ec='none',zorder=4))
X0,X1,Y0,Y1=-0.6,17.6,-17.6,1.6; u=0.47
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
LF,LG_=3.0,12.6
rbox(ax,LF,0.7,5.4,1.1,'#e8f0fd',B,'for문 (받는 쪽)',13,bold=True,col=B)
rbox(ax,LG_,0.7,7.4,1.1,'#fdf1e8',O,'gen_small_batch (주는 쪽)',13,bold=True,col=O)
for x in (LF,LG_): ax.plot([x,x],[0.1,-15.6],color='#cccccc',lw=1.4,ls=(0,(4,4)),zorder=1)
y=-0.6
rounds=[(0,'[0, 1, 2, 3]','처음부터 실행'),(4,'[4, 5, 6, 7]','멈춘 곳부터 이어서'),(8,'[8, 9]','멈춘 곳부터 이어서')]
def ask(y):
    arr(ax,(LF+0.2,y-0.25),(LG_-0.2,y-0.25),B)
    ax.text((LF+LG_)/2,y-0.1,'다음 묶음 줘',ha='center',va='bottom',fontsize=11.5,color=B)
for k,(i,val,how) in enumerate(rounds):
    ask(y)
    box2(ax,LG_,y-1.35,7.4,1.2,'white',O,how,f'i={i}: yield {val}')
    arr(ax,(LG_-0.2,y-2.65),(LF+0.2,y-2.65),O)
    ax.text((LF+LG_)/2,y-2.5,val,ha='center',va='bottom',fontsize=12,color=O,family=M,fontweight='bold')
    pause(ax,LG_+0.6,y-3.3); ax.text(LG_+1.15,y-3.3,'yield 줄에서 멈춤',ha='left',va='center',fontsize=11.5,color=O)
    rbox(ax,LF,y-3.3,5.8,0.9,'white',B,f'받은 묶음 {val} 출력',11.5)
    y-=4.1
ask(y)
rbox(ax,LG_,y-1.35,7.4,1.2,'#f2f2f2','#888888','멈춘 곳부터 이어서\n반복이 끝나서 함수도 끝',11.5)
arr(ax,(LG_-0.2,y-2.65),(LF+0.2,y-2.65),LG,ls='--')
ax.text((LF+LG_)/2,y-2.5,'더 줄 게 없어요',ha='center',va='bottom',fontsize=11.5,color='#777777')
rbox(ax,LF,y-3.3,5.8,0.9,'#f2f2f2','#888888','for문도 끝',11.5)
fig.savefig(f'{OUT}/4-c09-yield-flow.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/4-c09-yield-flow.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok',fig.get_size_inches(), y)
