import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle
OUT=sys.argv[1]
B,O,G,GR,P,LG='#2f6fdb','#e8772e','#444444','#2a9d5c','#7a3fb0','#888888'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
w=np.array([2,1,5,3]); w_r=np.flip(w); x=np.array([1,0,2]); xp=np.pad(x,3)
res=[int(np.dot(xp[i:i+4],w_r)) for i in range(6)]; assert res==[2,1,9,5,10,6]
X0,X1,Y0,Y1=-0.3,19.2,-8.5,2.0; u=0.44
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
c=0.82; gx=3.0; yt=0.9; rh=1.12
# shade real x columns
ax.add_patch(Rectangle((gx+3*c,yt-0.05-7*rh),3*c,7*rh+0.1,fc='#e8eefb',ec='none',zorder=0))
ax.text(gx-0.25,yt-c/2,'x (0 붙임)',ha='right',va='center',fontsize=12.5,color=B,fontweight='bold')
for j,v in enumerate(xp):
    real=3<=j<=5
    ax.add_patch(Rectangle((gx+j*c,yt-c),c,c,fc='#c9d8f5' if real else 'white',ec='#9fb6e6' if real else '#bbbbbb',lw=1.3,ls='-' if real else (0,(3,2))))
    ax.text(gx+(j+0.5)*c,yt-c/2,str(v),ha='center',va='center',fontsize=13,color=G if real else '#aaaaaa',family=M,fontweight='bold' if real else 'normal')
ax.text(gx+4.5*c,yt+0.35,'x = [1, 0, 2]',ha='center',va='bottom',fontsize=11.5,color=B,family=M)
ax.text(gx+1.5*c,yt+0.35,'빈칸 = 0',ha='center',va='bottom',fontsize=11,color=LG)
ax.text(gx+7.5*c,yt+0.35,'빈칸 = 0',ha='center',va='bottom',fontsize=11,color=LG)
ax.text(gx+9*c+0.6,yt-c/2,'곱하고 더하기',ha='left',va='center',fontsize=12.5,color=G,fontweight='bold')
ax.text(18.9,yt-c/2,'결과',ha='right',va='center',fontsize=12.5,color=O,fontweight='bold')
for i in range(6):
    y=yt-c-0.25-i*rh
    hl=(i==2)
    if hl: ax.add_patch(Rectangle((0.0,y-c-0.12),19.0,c+0.24,fc='#fdf1e8',ec=O,lw=1.6,zorder=0.5))
    ax.text(gx-0.25,y-c/2,f'{i}초',ha='right',va='center',fontsize=12.5,color=O if hl else G,fontweight='bold' if hl else 'normal')
    for k,v in enumerate(w_r):
        ax.add_patch(Rectangle((gx+(i+k)*c,y-c),c,c,fc='#f6c9a6' if hl else '#fbe4d4',ec='white',lw=1.8,zorder=2))
        ax.text(gx+(i+k+0.5)*c,y-c/2,str(v),ha='center',va='center',fontsize=13,color=G,family=M,zorder=3)
    terms=' + '.join(f'{xp[i+k]}×{w_r[k]}' for k in range(4))
    ax.text(gx+9*c+0.6,y-c/2,terms,ha='left',va='center',fontsize=12,color=G,family=M)
    ax.text(18.9,y-c/2,f'= {res[i]}',ha='right',va='center',fontsize=13.5,color=O if hl else G,family=M,fontweight='bold')
ax.text(0.0,yt-c-0.25-6*rh-0.2,'w_r = [3, 5, 1, 2]를 한 칸씩 오른쪽으로 밀어요. 처음 두 번(0초, 1초)은 x 왼쪽으로 삐져나온 자리예요.',ha='left',va='top',fontsize=12,color=G)
fig.savefig(f'{OUT}/6-c24-flip-slide.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c24-flip-slide.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok')
