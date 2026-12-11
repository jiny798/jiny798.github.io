import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyArrowPatch, Rectangle, FancyBboxPatch
from scipy.signal import correlate2d
OUT=sys.argv[1]
B,O,G,GR,P,LG,NV='#2f6fdb','#e8772e','#444444','#2a9d5c','#7a3fb0','#888888','#27406b'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
def arr(ax,p,q,c=G,lw=1.7,ms=15):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw,zorder=5))
K=np.array([[-1,2,-1]]*3)
def pool(f): return f.reshape(3,2,3,2).max(axis=(1,3))
def vcol(v):
    if v>=6: return O,'white',True
    if v>0: return '#f6c9a6',G,False
    if v<0: return '#d6e4fb',G,False
    return '#f2f2f2','#999999',False
def grid_vals(ax,x,y,c,A,fs=11.5,thick=None):
    n,m=A.shape
    for i in range(n):
        for j in range(m):
            fc,tc,b=vcol(int(A[i,j]))
            ax.add_patch(Rectangle((x+j*c,y-(i+1)*c),c,c,fc=fc,ec='white',lw=1.6))
            ax.text(x+j*c+c/2,y-(i+0.5)*c,str(int(A[i,j])),ha='center',va='center',fontsize=fs,color=tc,family=M,fontweight='bold' if b else 'normal')
    if thick:
        for k in range(0,n+1,thick): ax.plot([x,x+m*c],[y-k*c,y-k*c],color=G,lw=2.2,zorder=6)
        for k in range(0,m+1,thick): ax.plot([x+k*c,x+k*c],[y,y-n*c],color=G,lw=2.2,zorder=6)
def img_grid(ax,x,y,c,A):
    n,m=A.shape
    for i in range(n):
        for j in range(m):
            ax.add_patch(Rectangle((x+j*c,y-(i+1)*c),c,c,fc=NV if A[i,j] else 'white',ec='#bbbbbb',lw=1))
# ---------------- figure 1: small shift -> same pooled result
X0,X1,Y0,Y1=-0.3,19.0,-13.2,1.9; u=0.44
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
c1,c2,c3=0.52,0.8,0.9
xi,xf,xp=0.0,6.3,14.4
ax.text(xi+4*c1,1.35,'이미지 (8×8)',ha='center',va='center',fontsize=13,color=G,fontweight='bold')
ax.text(xf+3*c2,1.35,'특성 맵 (6×6)',ha='center',va='center',fontsize=13,color=G,fontweight='bold')
ax.text(xp+1.5*c3,1.35,'풀링 결과 (3×3)',ha='center',va='center',fontsize=13,color=G,fontweight='bold')
rows=[(2,'A. 원래 이미지',0.0),(1,'B. 세로줄을 왼쪽으로 한 칸 옮긴 이미지',-6.4)]
res=[]
for col,title,y0 in rows:
    img=np.zeros((8,8),int); img[1:7,col]=1
    F=correlate2d(img,K,mode='valid'); Pm=pool(F); res.append(Pm)
    ax.text(xi,y0+0.35,title,ha='left',va='center',fontsize=12.5,color=B,fontweight='bold')
    yt=y0-0.25
    img_grid(ax,xi,yt-(6*c2-8*c1)/2,c1,img)
    grid_vals(ax,xf,yt,c2,F,11.5,thick=2)
    arr(ax,(xi+8*c1+0.2,yt-3*c2),(xf-0.2,yt-3*c2))
    ax.text((xi+8*c1+xf)/2,yt-3*c2+0.35,'합성곱',ha='center',va='bottom',fontsize=11.5,color=G)
    arr(ax,(xf+6*c2+0.2,yt-3*c2),(xp-0.2,yt-3*c2))
    ax.text((xf+6*c2+xp)/2,yt-3*c2+0.35,'2×2 최대 풀링',ha='center',va='bottom',fontsize=11.5,color=G)
    grid_vals(ax,xp,yt-(6*c2-3*c3)/2,c3,Pm,13)
assert np.array_equal(res[0],res[1])
ax.text(xp+1.5*c3,-5.75,'=',ha='center',va='center',fontsize=26,color=GR,fontweight='bold')
ax.text(xp+1.5*c3+0.55,-5.75,'똑같아요',ha='left',va='center',fontsize=13,color=GR,fontweight='bold')
ax.text(xf+3*c2,-12.45,'6이 있는 열이 한 칸 달라도, 같은 2×2 칸(굵은 선) 안에 있으면 풀링 결과는 같아요',ha='center',va='center',fontsize=12,color=G)
fig.savefig(f'{OUT}/6-c19-pool-shift.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c19-pool-shift.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
plt.close(fig)
# ---------------- figure 2: size and weights
n_before,n_after=28*28*10,14*14*10; w_before,w_after=n_before*100,n_after*100
X0,X1,Y0,Y1=-0.3,18.4,-7.4,6.4; u=0.44
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
def stack(x,y,s,n=10,dx=0.16,fc='#fbe4d4',ec=O):
    for k in range(n-1,-1,-1):
        ax.add_patch(Rectangle((x+k*dx,y+k*dx),s,s,fc=fc,ec=ec,lw=1.3))
stack(0.6,0.6,4.0); stack(10.6,1.6,2.0)
ax.text(3.3,-0.1,'합성곱층 출력',ha='center',va='top',fontsize=12.5,color=G,fontweight='bold')
ax.text(3.3,-0.75,'28×28×10 = 7,840개',ha='center',va='top',fontsize=12.5,color=G,family=M)
ax.text(12.3,-0.1,'풀링 후',ha='center',va='top',fontsize=12.5,color=G,fontweight='bold')
ax.text(12.3,-0.75,'14×14×10 = 1,960개',ha='center',va='top',fontsize=12.5,color=G,family=M)
arr(ax,(6.9,3.2),(9.9,3.2),G,2,17)
ax.text(8.4,3.55,'2×2 최대 풀링',ha='center',va='bottom',fontsize=12,color=G)
ax.text(8.4,2.85,'가로 ½, 세로 ½',ha='center',va='top',fontsize=11.5,color=LG)
ax.text(0.0,-2.4,'펼쳐서 은닉층(뉴런 100개)과 이으면 필요한 가중치',ha='left',va='center',fontsize=12.5,color=G,fontweight='bold')
L=13.5
for k,(lab,w,fc) in enumerate([('풀링 없이',w_before,'#bbbbbb'),('풀링 후',w_after,O)]):
    yy=-3.6-k*1.35
    ax.text(0.0,yy,lab,ha='left',va='center',fontsize=12.5,color=G)
    ax.add_patch(Rectangle((2.3,yy-0.38),L*w/w_before,0.76,fc=fc,ec='none'))
    ax.text(2.3+L*w/w_before+0.2,yy,f'{w:,}개',ha='left',va='center',fontsize=12.5,color=G,family=M,fontweight='bold')
ax.text(0.0,-6.9,f'{n_before:,} × 100 = {w_before:,}   →   {n_after:,} × 100 = {w_after:,}  (4분의 1)',ha='left',va='center',fontsize=11.5,color=LG,family=M)
fig.savefig(f'{OUT}/6-c20-pool-size.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c20-pool-size.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok')
