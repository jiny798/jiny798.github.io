exec(open(__file__.replace('figs_b.py','figs_a.py')).read().split('# ---------- c01')[0])
from matplotlib.patches import Polygon
# ---------- c07 2D cross-correlation
X=np.array([[1,2,3],[4,5,6],[7,8,9]]); Wk=np.array([[2,0],[0,0]])
fig,ax=plt.subplots(figsize=(13.5,7.4)); ax.set_xlim(-0.5,28); ax.set_ylim(-1.6,14.2); ax.axis('off')
ax.text(1.5,13.4,'x2 (3×3)',ha='center',fontsize=12,color=B,fontweight='bold'); grid(ax,0,9.6,X,fc=B+'14',ec=B)
ax.text(5.6,13.4,'w2 (2×2)',ha='center',fontsize=12,color=O,fontweight='bold'); grid(ax,4.6,10.6,Wk,fc=O+'22',ec=O)
ax.text(8.4,11.6,'w2를 왼쪽 위부터 오른쪽으로, 끝에 닿으면 한 줄 아래로 옮기면서\n겹친 4칸끼리 곱해서 더해요. 뒤집지 않으니 교차 상관이에요.',ha='left',va='center',fontsize=10.5,color=G,linespacing=1.5)
pos=[(0,0),(0,1),(1,0),(1,1)]; res=[]
for n_,(r,c) in enumerate(pos):
    x0=n_*5.2; y0=3.6
    cm=lambda i,j,r=r,c=c: (O+'55' if r<=i<r+2 and c<=j<c+2 else '#f4f4f4')
    grid(ax,x0,y0,X,cmap=cm,ec='#999999',fs=11)
    v=int(np.sum(X[r:r+2,c:c+2]*Wk)); res.append(v)
    ax.add_patch(Rectangle((x0+c,y0+(1-r)),2,2,fc='none',ec=O,lw=2.4))
    ax.text(x0+1.5,y0+3.35,f'{n_+1}번째',ha='center',fontsize=10,color=LG)
    a,b,c2,d=X[r:r+2,c:c+2].ravel()
    ax.text(x0+1.5,y0-0.45,f'{a}×2 + {b}×0\n+ {c2}×0 + {d}×0 = {v}',ha='center',va='top',fontsize=9.5,color=G,family=M,linespacing=1.4)
x0=21.6; ax.text(x0+1,7.4,'결과 (2×2)',ha='center',fontsize=12,color=GR,fontweight='bold')
grid(ax,x0,4.1,np.array(res).reshape(2,2),fc=GR+'30',ec=GR,fs=13)
ax.text(x0+1,3.6,"mode='valid'",ha='center',va='top',fontsize=10,color=G,family=M)
arr(ax,(20.0,5.1),(21.4,5.1),G,1.5)
ax.text(13.5,-1.2,'w2는 왼쪽 위 칸만 2이고 나머지는 0이라서, 결과는 "창의 왼쪽 위 값 × 2"가 돼요.',ha='center',fontsize=10.5,color=G)
save(fig,'6-c07-conv2d')

# ---------- c08 same padding 2D
fig,ax=plt.subplots(figsize=(11,3.8)); ax.set_xlim(-0.5,22); ax.set_ylim(0.2,6.0); ax.axis('off')
XP=np.zeros((4,4),dtype=int); XP[:3,:3]=X
cm=lambda i,j: '#ffffff' if (i==3 or j==3) else B+'14'
grid(ax,0,0.6,XP,cmap=cm,ec='#999999',fs=12)
for i in range(4):
    for j in range(4):
        if i==3 or j==3:
            yy=0.6+(3-i); ax.add_patch(Rectangle((j,yy),1,1,fc='white',ec='#bbbbbb',ls='--',lw=1.1)); ax.text(j+0.5,yy+0.5,'0',ha='center',va='center',fontsize=12,color='#aaaaaa')
ax.add_patch(Rectangle((2,0.6),2,2,fc='none',ec=O,lw=2.4,ls=(0,(4,2))))
ax.text(2,5.3,'오른쪽과 아래에 0을 붙인 x2',ha='center',fontsize=11.5,color=G,fontweight='bold')
ax.text(5.0,1.6,'마지막 자리:\n9×2 + 0 + 0 + 0 = 18',ha='left',va='center',fontsize=9.8,color=O,linespacing=1.4)
arr(ax,(9.8,2.6),(11.6,2.6),G,1.5)
grid(ax,12.0,1.1,X*2,fc=GR+'30',ec=GR,fs=12)
ax.text(13.5,5.3,"결과 (3×3)  mode='same'",ha='center',fontsize=11.5,color=GR,fontweight='bold')
ax.text(16.0,2.6,'입력과 같은 3×3이 나와요.\n2×2 커널은 가운데가 없어서\n0을 한쪽(오른쪽, 아래)에만\n붙여요.',ha='left',va='center',fontsize=10,color=G,linespacing=1.5)
save(fig,'6-c08-same2d')

# ---------- c09 channels
def block(ax,x0,y0,h,w,d,cols,s=0.8,dx=0.35,dy=0.35,labels=None):
    for k in range(d-1,-1,-1):
        ox=x0+k*dx; oy=y0+k*dy
        for i in range(h):
            for j in range(w):
                ax.add_patch(Rectangle((ox+j*s,oy+(h-1-i)*s),s,s,fc=cols[k%len(cols)],ec='white',lw=1.2))
fig,ax=plt.subplots(figsize=(13.5,6.8)); ax.set_xlim(-0.5,27.5); ax.set_ylim(-2.6,11.0); ax.axis('off')
RGB=['#e57373','#81c784','#64b5f6']
block(ax,0.3,3.0,3,3,3,RGB,s=1.0,dx=0.55,dy=0.55)
ax.text(2.3,8.6,'입력 이미지 1장',ha='center',fontsize=12,color=G,fontweight='bold'); ax.text(2.3,7.8,'3×3, 채널 3개 (빨강·초록·파랑)',ha='center',fontsize=9.8,color=G)
ax.text(5.8,4.6,'⊛',ha='center',va='center',fontsize=24,color=G,family=['DejaVu Sans'])
block(ax,7.0,3.5,2,2,3,['#c62828','#2e7d32','#1565c0'],s=1.0,dx=0.55,dy=0.55)
ax.text(8.6,8.6,'커널 1개',ha='center',fontsize=12,color=O,fontweight='bold'); ax.text(8.6,7.8,'2×2, 깊이 3 (채널 수와 같아요)',ha='center',fontsize=9.8,color=G)
arr(ax,(10.8,4.6),(12.6,4.6),G,1.6)
for i in range(2):
    for j in range(2):
        ax.add_patch(Rectangle((13.0+j,3.6+(1-i)),1,1,fc=O+'55',ec='white',lw=1.2))
ax.text(14.0,8.6,'출력 1장',ha='center',fontsize=12,color=O,fontweight='bold'); ax.text(14.0,7.8,'2×2, 채널 1개',ha='center',fontsize=9.8,color=G)
ax.text(14.0,2.9,'채널 3개의 곱을\n모두 더해 숫자 1개',ha='center',va='top',fontsize=9.5,color=G,linespacing=1.4)
# many kernels
ax.text(19.0,4.6,'커널 5개라면',ha='center',va='center',fontsize=11,color=P,fontweight='bold')
arr(ax,(20.5,4.6),(21.6,4.6),G,1.6)
block(ax,22.0,3.4,2,2,5,['#fbd3ad','#f8bd85','#f4a660','#ee8f43','#e8772e'],s=1.0,dx=0.5,dy=0.5)
ax.text(24.0,8.6,'특성 맵',ha='center',fontsize=12,color=P,fontweight='bold'); ax.text(24.0,7.8,'2×2, 채널 5개',ha='center',fontsize=9.8,color=G)
# shape strip
rbox(ax,0.2,-2.4,27.0,3.4,'#f6f6f6','#cccccc',1.2)
ax.text(0.8,0.3,'텐서플로가 쓰는 4차원 배열의 모양 ([코드 6-12])',ha='left',fontsize=11,color=G,fontweight='bold')
ax.text(0.8,-0.6,'입력 x_rgb   (2, 3, 3, 3)  = (샘플 수, 높이, 너비, 채널 수)',ha='left',fontsize=10.5,color=G,family=M)
ax.text(0.8,-1.35,'커널 w_rgb  (2, 2, 3, 5)  = (높이, 너비, 입력 채널 수, 커널 수)',ha='left',fontsize=10.5,color=G,family=M)
ax.text(0.8,-2.1,'출력 c_rgb  (2, 2, 2, 5)  = (샘플 수, 높이, 너비, 커널 수)',ha='left',fontsize=10.5,color=G,family=M)
save(fig,'6-c09-channels')

# ---------- c10 pooling
XP=np.arange(1,17).reshape(4,4)
qc={(0,0):B,(0,1):O,(1,0):GR,(1,1):P}
cm=lambda i,j: qc[(i//2,j//2)]+'33'
fig,ax=plt.subplots(figsize=(14.5,5.0)); ax.set_xlim(-0.5,29.5); ax.set_ylim(-1.6,7.0); ax.axis('off')
grid(ax,0,0.4,XP,cmap=cm,ec='white',fs=12,lw=2)
ax.text(2,5.0,'입력 (4×4)',ha='center',fontsize=12,color=G,fontweight='bold')
arr(ax,(4.5,3.2),(7.0,4.2),G,1.5); arr(ax,(4.5,1.6),(7.0,0.9),G,1.5)
ax.text(5.6,4.4,'2×2 칸마다\n가장 큰 값',ha='center',va='bottom',fontsize=9.5,color=G,linespacing=1.3)
ax.text(5.6,0.3,'2×2 칸마다\n평균',ha='center',va='top',fontsize=9.5,color=G,linespacing=1.3)
mx=XP.reshape(2,2,2,2).max(axis=(1,3)); av=XP.reshape(2,2,2,2).mean(axis=(1,3))
cm2=lambda i,j: qc[(i,j)]+'55'
grid(ax,7.4,3.4,mx,cmap=cm2,ec='white',fs=12,lw=2,s=1.2); ax.text(8.6,6.3,'최대 풀링',ha='center',fontsize=12,color=G,fontweight='bold')
grid(ax,7.4,-1.3,av,cmap=cm2,ec='white',fs=11,lw=2,s=1.2); ax.text(11.0,0.0,'평균 풀링',ha='left',fontsize=12,color=G,fontweight='bold')
ax.text(11.0,4.6,'max_pool2d(..., ksize=2, strides=2)',ha='left',fontsize=10,color=G,family=M)
ax.text(11.0,-0.8,'avg_pool2d(..., ksize=2, strides=2)',ha='left',fontsize=10,color=G,family=M)
rbox(ax,20.6,-1.3,8.6,6.6,'#fbfbfb','#cccccc',1.2)
ax.text(21.0,4.6,'풀링의 특징',ha='left',fontsize=11.5,color=G,fontweight='bold')
for k,t in enumerate(['• 높이와 너비가 절반이 돼요 (4×4 → 2×2)','• 학습할 가중치가 없어요','• 채널마다 따로 적용해서\n   채널 수는 그대로예요','• 위치가 조금 달라도 같은 값이\n   남아서 작은 이동에 덜 민감해요']):
    ax.text(21.0,3.8-k*1.25,t,ha='left',va='top',fontsize=9.8,color=G,linespacing=1.35)
save(fig,'6-c10-pooling')

# ---------- c11 relu & derivatives
fig,axs=plt.subplots(1,2,figsize=(11.5,4.2))
z=np.linspace(-5,5,401)
axs[0].plot(z,np.maximum(z,0),color=B,lw=2.4,label='렐루  max(z, 0)')
axs[0].plot(z,1/(1+np.exp(-z)),color=O,lw=2,ls='--',label='시그모이드')
axs[0].set_title('활성화 함수',fontsize=12); axs[0].legend(fontsize=9.5,loc='upper left'); axs[0].set_xlabel('z'); axs[0].grid(alpha=0.3); axs[0].set_ylim(-0.4,5.2)
sg=1/(1+np.exp(-z))
axs[1].plot(z,(z>0).astype(float),color=B,lw=2.4,label='렐루의 미분: 0 또는 1')
axs[1].plot(z,sg*(1-sg),color=O,lw=2,ls='--',label='시그모이드의 미분: 최대 0.25')
axs[1].set_title('미분 (그레이디언트에 곱해지는 값)',fontsize=12); axs[1].legend(fontsize=9.5,loc='upper left'); axs[1].set_xlabel('z'); axs[1].grid(alpha=0.3); axs[1].set_ylim(-0.1,1.35)
axs[1].annotate('층마다 최대 0.25배씩\n작아져요',xy=(0,0.25),xytext=(1.2,0.5),fontsize=9.5,color=O,linespacing=1.5,arrowprops=dict(arrowstyle='->',color=O))
fig.tight_layout(); save(fig,'6-c11-relu')
print('b ok')
