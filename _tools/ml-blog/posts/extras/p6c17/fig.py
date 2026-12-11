import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyArrowPatch, Rectangle, FancyBboxPatch
from scipy.signal import correlate2d
OUT=sys.argv[1]
B,O,G,GR,P,LG,NV='#2f6fdb','#e8772e','#444444','#2a9d5c','#7a3fb0','#888888','#27406b'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
def arr(ax,p,q,c=G,lw=1.6,ms=14,cs='arc3'):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw,connectionstyle=cs,zorder=5))
K=np.array([[-1,2,-1]]*3)
def kgrid(ax,x,y,c,fs=14):
    for i in range(3):
        for j in range(3):
            v=K[i,j]; fc='#f6c9a6' if v>0 else '#d6e4fb'
            ax.add_patch(Rectangle((x+j*c,y-(i+1)*c),c,c,fc=fc,ec='white',lw=2))
            ax.text(x+j*c+c/2,y-(i+0.5)*c,str(v),ha='center',va='center',fontsize=fs,color=G,family=M,fontweight='bold')
def pgrid(ax,x,y,c,Pm,fs=13):
    for i in range(Pm.shape[0]):
        for j in range(Pm.shape[1]):
            v=Pm[i,j]
            ax.add_patch(Rectangle((x+j*c,y-(i+1)*c),c,c,fc=NV if v else 'white',ec='#bbbbbb',lw=1.2))
            if fs: ax.text(x+j*c+c/2,y-(i+0.5)*c,str(v),ha='center',va='center',fontsize=fs,color='white' if v else '#aaaaaa',family=M)
def prod(ax,x,y,c,Q,fs=13):
    for i in range(3):
        for j in range(3):
            v=Q[i,j]; fc='#f6c9a6' if v>0 else ('#d6e4fb' if v<0 else '#f2f2f2')
            ax.add_patch(Rectangle((x+j*c,y-(i+1)*c),c,c,fc=fc,ec='white',lw=2))
            ax.text(x+j*c+c/2,y-(i+0.5)*c,str(v),ha='center',va='center',fontsize=fs,color=G,family=M)
# ---------- figure 1: multiply-add = similarity score
X0,X1,Y0,Y1=-0.6,18.6,-13.4,3.4; u=0.45
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
c=1.0
kgrid(ax,6.0,2.9,c,15)
ax.text(9.5,2.15,'커널: 세로줄 무늬',ha='left',va='center',fontsize=14,color=G,fontweight='bold')
ax.text(9.5,1.35,'가운데 줄은 +2 (밝으면 점수 올림)',ha='left',va='center',fontsize=12,color=O)
ax.text(9.5,0.65,'양옆 줄은 -1 (밝으면 점수 깎음)',ha='left',va='center',fontsize=12,color=B)
cases=[('① 세로줄',np.array([[0,1,0]]*3),'많이 닮았어요',O),
       ('② 가로줄',np.array([[0,0,0],[1,1,1],[0,0,0]]),'안 닮았어요',LG),
       ('③ 전부 밝음',np.ones((3,3),int),'안 닮았어요',LG)]
xs=[0.4,6.7,13.0]; c2=1.05
for (t,Pm,verdict,vc),x in zip(cases,xs):
    ax.text(x+1.5*c2,-0.9,t,ha='center',va='center',fontsize=14,color=G,fontweight='bold')
    ax.text(x+1.5*c2,-1.6,'겹친 이미지 부분',ha='center',va='center',fontsize=11.5,color=LG)
    pgrid(ax,x,-2.0,c2,Pm)
    arr(ax,(x+1.5*c2,-5.35),(x+1.5*c2,-6.25),G)
    ax.text(x+1.5*c2+0.25,-5.8,'칸끼리 곱하기',ha='left',va='center',fontsize=11.5,color=G)
    Q=Pm*K; prod(ax,x,-6.45,c2,Q)
    s=int(Q.sum())
    arr(ax,(x+1.5*c2,-9.8),(x+1.5*c2,-10.7),G)
    ax.text(x+1.5*c2+0.25,-10.25,'모두 더하기',ha='left',va='center',fontsize=11.5,color=G)
    ax.add_patch(FancyBboxPatch((x+0.1,-12.05),3*c2-0.2,1.1,boxstyle='round,pad=0.02,rounding_size=0.15',fc='#fdf1e8' if s>0 else '#f4f4f4',ec=vc,lw=1.8))
    ax.text(x+1.5*c2,-11.5,f'점수 {s}',ha='center',va='center',fontsize=15,color=vc if s>0 else G,fontweight='bold')
    ax.text(x+1.5*c2,-12.65,verdict,ha='center',va='center',fontsize=12.5,color=vc if s>0 else G)
fig.savefig(f'{OUT}/6-c17-pattern-score.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c17-pattern-score.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
plt.close(fig)
# ---------- figure 2: sliding -> feature map
img=np.zeros((7,7),int); img[:,2]=1; img[4,4:7]=1
F=correlate2d(img,K,mode='valid'); print(F)
X0,X1,Y0,Y1=-1.2,17.6,-7.4,2.6; u=0.45
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
c=0.95; yt=0.0
ax.text(3.5*c,1.3,'입력 이미지 (7×7)',ha='center',va='center',fontsize=14,color=G,fontweight='bold')
ax.text(3.5*c,0.6,'세로줄 하나, 가로줄 하나',ha='center',va='center',fontsize=11.5,color=LG)
pgrid(ax,0,yt,c,img,fs=0)
# window at output (1,1): rows 1..3, cols 1..3
wi,wj=0,1
ax.add_patch(Rectangle((wj*c,yt-(wi+3)*c),3*c,3*c,fc='none',ec=O,lw=3.2,zorder=6))
ox=10.2
ax.text(ox+2.5*c,1.3,'특성 맵 (5×5)',ha='center',va='center',fontsize=14,color=G,fontweight='bold')
ax.text(ox+2.5*c,0.6,'자리마다 매긴 점수',ha='center',va='center',fontsize=11.5,color=LG)
for i in range(5):
    for j in range(5):
        v=int(F[i,j]); fc=O if v>=5 else ('#fbe4d4' if v>0 else ('#d6e4fb' if v<0 else '#f2f2f2'))
        ax.add_patch(Rectangle((ox+j*c,yt-(i+1)*c),c,c,fc=fc,ec='white',lw=2))
        ax.text(ox+j*c+c/2,yt-(i+0.5)*c,str(v),ha='center',va='center',fontsize=13,color='white' if v>=5 else G,family=M,fontweight='bold' if v>=5 else 'normal')
ax.add_patch(Rectangle((ox+wj*c,yt-(wi+1)*c),c,c,fc='none',ec=NV,lw=3.2,zorder=6))
arr(ax,((wj+3)*c+0.1,yt-(wi+1.5)*c),(ox+wj*c+c/2,yt+0.08),O,2,16,'arc3,rad=-0.35')
ax.text(7.3,1.75,'곱하고 더하기',ha='center',va='center',fontsize=12.5,color=O,fontweight='bold')
ax.text(7.3,-2.6,'한 칸씩 밀면서\n모든 자리에서 반복',ha='center',va='center',fontsize=12.5,color=G,linespacing=1.4)
ly=yt-5*c-0.75
for k,(fc,t) in enumerate([(O,'세로줄이 있는 곳: 점수 6 (많이 닮음)'),('#fbe4d4','가로줄이 있는 곳: 점수 0~1'),('#d6e4fb','세로줄 바로 옆: 음수 (전혀 안 닮음)')]):
    yy=ly-k*0.72
    ax.add_patch(Rectangle((ox-0.15,yy-0.22),0.44,0.44,fc=fc,ec='none'))
    ax.text(ox+0.45,yy,t,ha='left',va='center',fontsize=12,color=G)
fig.savefig(f'{OUT}/6-c18-feature-map.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c18-feature-map.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok')
