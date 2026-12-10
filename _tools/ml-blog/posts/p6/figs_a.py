import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
OUT=sys.argv[1]
B,O,G,R,GR,P='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c','#7a3fb0'
LG='#888888'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':11,'mathtext.fontset':'dejavusans'})
def save(fig,name):
    fig.savefig(f'{OUT}/{name}.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/{name}.png',dpi=130,bbox_inches='tight'); plt.close(fig)
def rbox(ax,x,y,w,h,fc,ec,lw=1.6,r=0.15):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0.02,rounding_size={r}',fc=fc,ec=ec,lw=lw))
def arr(ax,p,q,c=G,lw=1.5,ms=13,rad=0):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=c,lw=lw,connectionstyle=f'arc3,rad={rad}'))
def row(ax,x0,y0,vals,fc='#f4f4f4',ec='#999999',s=1.0,tc=G,fs=12,lw=1.2,hl=None,hlc=None):
    for k,v in enumerate(vals):
        f=fc
        if hl is not None and k in hl: f=hlc
        ax.add_patch(Rectangle((x0+k*s,y0),s,s,fc=f,ec=ec,lw=lw))
        ax.text(x0+k*s+s/2,y0+s/2,str(v),ha='center',va='center',fontsize=fs,color=tc)
def grid(ax,x0,y0,a,fc='#f4f4f4',ec='#999999',s=1.0,fs=12,tc=G,cmap=None,lw=1.2):
    a=np.array(a,dtype=object); h,w=a.shape
    for i in range(h):
        for j in range(w):
            f=fc if cmap is None else cmap(i,j)
            ax.add_patch(Rectangle((x0+j*s,y0+(h-1-i)*s),s,s,fc=f,ec=ec,lw=lw))
            ax.text(x0+j*s+s/2,y0+(h-1-i)*s+s/2,str(a[i,j]),ha='center',va='center',fontsize=fs,color=tc)

# ---------- c01 roadmap
fig,ax=plt.subplots(figsize=(12,4.2)); ax.set_xlim(0,24); ax.set_ylim(0,8.4); ax.axis('off')
steps=[('① 합성곱과 교차 상관','작은 배열을 밀면서 곱하고 더하기','코드 6-1 ~ 6-5',B),('② 패딩, 스트라이드, 2차원','출력 크기 조절과 이미지 합성곱','코드 6-6 ~ 6-12',O),('③ 풀링과 렐루','크기 줄이기와 새 활성화 함수','코드 6-13 ~ 6-15',R),
       ('④ 자동 미분과 초기화','GradientTape, 글로럿 초기화','코드 6-16 ~ 6-19',P),('⑤ 직접 만든 합성곱 신경망','ConvolutionNetwork 훈련','코드 6-20 ~ 6-27',GR),('⑥ 케라스와 드롭아웃','몇 줄로 만들고 과대적합 막기','코드 6-28 ~ 6-38','#1f8a99')]
pos=[(0.3,4.6),(8.3,4.6),(16.3,4.6),(16.3,0.4),(8.3,0.4),(0.3,0.4)]
for (t,s,c,col),(px,py) in zip(steps,pos):
    rbox(ax,px,py,7.2,3.2,col+'18',col,2)
    ax.text(px+3.6,py+2.35,t,ha='center',fontsize=13,color=col,fontweight='bold')
    ax.text(px+3.6,py+1.45,s,ha='center',fontsize=10.5,color=G)
    ax.text(px+3.6,py+0.6,c,ha='center',fontsize=9.5,color='#777777')
arr(ax,(7.6,6.2),(8.2,6.2)); arr(ax,(15.6,6.2),(16.2,6.2)); arr(ax,(19.9,4.5),(19.9,3.7)); arr(ax,(16.2,2.0),(15.6,2.0)); arr(ax,(8.2,2.0),(7.6,2.0))
save(fig,'6-c01-roadmap')

# ---------- c02 flatten loses neighbors
fig,ax=plt.subplots(figsize=(13.5,5.2)); ax.set_xlim(-0.5,27.5); ax.set_ylim(-3.2,7.4); ax.axis('off')
n=5; s=1.0; patch={(1,1),(1,2),(2,1),(2,2)}
for i in range(n):
    for j in range(n):
        k=i*n+j; on=(i,j) in patch
        ax.add_patch(Rectangle((j*s,(n-1-i)*s+1.2),s,s,fc=O+'66' if on else '#f4f4f4',ec='#999999',lw=1.2))
        ax.text(j*s+s/2,(n-1-i)*s+1.2+s/2,str(k),ha='center',va='center',fontsize=10,color=G)
ax.text(2.5,6.6,'이미지 (5×5로 줄여서 그림)',ha='center',fontsize=11.5,color=G,fontweight='bold')
ax.text(2.5,0.6,'주황색 4칸이 붙어 있는\n작은 무늬(예: 단추)',ha='center',va='top',fontsize=10,color=O,linespacing=1.4)
arr(ax,(5.4,3.7),(6.8,3.7),G,1.8,16); ax.text(6.1,4.05,'1줄로\n펼치기',ha='center',va='bottom',fontsize=9.5,color=G)
x0=7.2; sw=0.8
for k in range(25):
    i,j=divmod(k,n); on=(i,j) in patch
    ax.add_patch(Rectangle((x0+k*sw,3.3),sw,sw,fc=O+'66' if on else '#f4f4f4',ec='#999999',lw=1))
    ax.text(x0+k*sw+sw/2,3.3+sw/2,str(k),ha='center',va='center',fontsize=8,color=G)
ax.text(x0+12.5*sw,6.6,'완전 연결 신경망의 입력 (5편)',ha='center',fontsize=11.5,color=G,fontweight='bold')
for a,b in [(6,11),(7,12)]:
    xa=x0+a*sw+sw/2; xb=x0+b*sw+sw/2
    ax.annotate('',xy=(xb,4.2),xytext=(xa,4.2),arrowprops=dict(arrowstyle='<->',color=R,lw=1.3,connectionstyle='arc3,rad=-0.45'))
ax.text(x0+9*sw,5.55,'바로 위아래 픽셀이 5칸 떨어져요',ha='center',fontsize=10,color=R)
ax.text(x0+12.5*sw,2.6,'28×28 이미지라면 위아래 픽셀은 28칸이나 떨어져요.\n완전 연결층은 784개 입력을 모두 따로 보기 때문에 "붙어 있다"는 정보를 쓰지 못해요.',ha='center',va='top',fontsize=10,color=G,linespacing=1.5)
rbox(ax,x0-0.2,-3.0,20.4,2.1,B+'12',B,1.5)
ax.text(x0+10,-1.95,'합성곱 신경망: 이미지를 펼치지 않고 2차원 그대로 두고, 3×3 같은 작은 창(커널)을\n밀면서 붙어 있는 픽셀끼리 묶어서 봐요. 무늬가 어디에 있든 같은 커널로 찾아내요.',ha='center',va='center',fontsize=10.5,color=B,linespacing=1.5)
save(fig,'6-c02-flatten')

# ---------- c03 1D convolution ladder
x=[2,8,3,7,1,2,0,4,5]; w=[2,1,5,3]; wr=w[::-1]
fig,ax=plt.subplots(figsize=(13,8.2)); ax.set_xlim(-3.2,22.5); ax.set_ylim(-1.0,15.2); ax.axis('off')
ax.text(-0.3,14.0,'x',ha='right',va='center',fontsize=14,color=B,family=M); row(ax,0,13.5,x,fc=B+'18',ec=B)
ax.text(-0.3,12.4,'w',ha='right',va='center',fontsize=14,color=O,family=M); row(ax,0,11.9,w,fc=O+'22',ec=O)
ax.text(-0.3,10.8,'w_r',ha='right',va='center',fontsize=14,color=R,family=M); row(ax,0,10.3,wr,fc=R+'22',ec=R)
ax.annotate('',xy=(4.25,10.8),xytext=(4.25,12.4),arrowprops=dict(arrowstyle='-|>',color=R,lw=1.4,connectionstyle='arc3,rad=-0.6'))
ax.text(5.0,11.6,'① 순서를 뒤집어요 (np.flip)',ha='left',va='center',fontsize=10.5,color=R)
res=[int(np.dot(x[i:i+4],wr)) for i in range(6)]
ax.text(9.8,14.0,'② 뒤집은 w_r을 x 아래에서 한 칸씩 밀면서\n   겹친 4칸끼리 곱해서 모두 더해요 (점 곱)',ha='left',va='center',fontsize=10.5,color=G,linespacing=1.4)
for i in range(6):
    y=8.6-i*1.45
    row(ax,0,y,x,fc='#f7f7f7',ec='#cccccc',fs=10,tc='#999999',lw=0.8)
    for k in range(4):
        ax.add_patch(Rectangle((i+k,y),1,1,fc=R+'30',ec=R,lw=1.4))
        ax.text(i+k+0.5,y+0.5,f'{x[i+k]}',ha='center',va='center',fontsize=10.5,color=G)
        ax.text(i+k+0.5,y-0.02,f'×{wr[k]}',ha='center',va='top',fontsize=7.5,color=R)
    calc=' + '.join(f'{x[i+k]}×{wr[k]}' for k in range(4))
    ax.text(9.6,y+0.5,calc+' =',ha='left',va='center',fontsize=10,color=G,family=M)
    ax.add_patch(Rectangle((19.6,y),1.2,1,fc=GR+'30',ec=GR,lw=1.5)); ax.text(20.2,y+0.5,str(res[i]),ha='center',va='center',fontsize=12,color=GR,fontweight='bold')
    ax.text(-0.4,y+0.5,f'{i+1}번째',ha='right',va='center',fontsize=9.5,color=LG)
ax.text(20.2,9.95,'결과',ha='center',fontsize=10.5,color=GR,fontweight='bold')
ax.text(9.75,-0.6,'w_r이 x의 오른쪽 끝에 닿을 때까지 9 - 4 + 1 = 6번 옮길 수 있어서, 결과는 원소 6개 [63, 48, 49, 28, 21, 20]이에요.',ha='center',fontsize=10.5,color=G)
save(fig,'6-c03-conv1d')

# ---------- c04 convolution vs cross-correlation
fig,ax=plt.subplots(figsize=(13,5.6)); ax.set_xlim(0,26); ax.set_ylim(-1.6,9.6); ax.axis('off')
for px,title,ww,col,first,out,code in [(0.4,'합성곱 (convolution)',wr,R,63,[63,48,49,28,21,20],"convolve(x, w, mode='valid')"),
                                     (13.6,'교차 상관 (cross-correlation)',w,B,48,[48,57,24,25,16,39],"correlate(x, w, mode='valid')")]:
    rbox(ax,px,-1.3,12.0,10.5,col+'0d',col,1.6)
    ax.text(px+6,8.5,title,ha='center',fontsize=13,color=col,fontweight='bold')
    ax.text(px+6,7.7,'w를 뒤집어서 밀어요' if col==R else 'w를 그대로 밀어요',ha='center',fontsize=10.5,color=G)
    row(ax,px+1.5,6.0,x,fc='#f4f4f4',ec='#999999',fs=11)
    row(ax,px+1.5,4.8,ww,fc=col+'30',ec=col,fs=11)
    ax.text(px+1.3,6.5,'x',ha='right',va='center',fontsize=12,color=G,family=M)
    ax.text(px+1.3,5.3,'w_r' if col==R else 'w',ha='right',va='center',fontsize=12,color=col,family=M)
    calc=' + '.join(f'{x[k]}×{ww[k]}' for k in range(4))+f' = {first}'
    ax.text(px+6,3.9,'첫 번째 값: '+calc,ha='center',fontsize=10,color=G,family=M)
    ax.text(px+6,2.6,'결과',ha='center',fontsize=10.5,color=col,fontweight='bold')
    row(ax,px+3.0,1.2,out,fc=col+'22',ec=col,fs=11)
    ax.text(px+6,0.2,code,ha='center',fontsize=9.8,color=G,family=M)
    ax.text(px+6,-0.75,'[코드 6-3], [코드 6-4]' if col==R else '[코드 6-5]',ha='center',fontsize=9.5,color=LG)
save(fig,'6-c04-conv-vs-corr')

# ---------- c05 padding
fig,ax=plt.subplots(figsize=(13.5,8.6)); ax.set_xlim(-5.2,22); ax.set_ylim(-1.2,16.3); ax.axis('off')
def padrow(y,left,right,label,sub,out,col,code):
    xs=[0]*left+x+[0]*right; x0=3.0-left
    for k,v in enumerate(xs):
        z=(k<left or k>=left+9)
        ax.add_patch(Rectangle((x0+k,y),1,1,fc='#ffffff' if z else '#f4f4f4',ec='#bbbbbb' if z else '#999999',lw=1.1,ls='--' if z else '-'))
        ax.text(x0+k+0.5,y+0.5,str(v),ha='center',va='center',fontsize=11,color='#aaaaaa' if z else G)
    # first & last window
    ax.add_patch(Rectangle((x0,y-0.12),4,1.24,fc='none',ec=col,lw=2.2))
    ax.add_patch(Rectangle((x0+len(xs)-4,y-0.12),4,1.24,fc='none',ec=col,lw=2.2,ls=(0,(4,2))))
    ax.text(-3.0,y+1.15,label,ha='center',va='center',fontsize=12.5,color=col,fontweight='bold')
    ax.text(-3.0,y+0.35,sub,ha='center',va='center',fontsize=9.3,color=G,linespacing=1.3)
    ax.text(x0+len(xs)+0.4,y+0.5,code,ha='left',va='center',fontsize=9.5,color=G,family=M)
    row(ax,3.0-left+ (0 if col!=O else 0),y-1.6,out,fc=col+'22',ec=col,fs=10,s=1.0)
    ax.text(3.0-left+len(out)+0.3,y-1.1,f'← 출력 {len(out)}개',ha='left',va='center',fontsize=10,color=col)
full=[6,34,51,48,57,24,25,16,39,29,13,10]; same=full[1:10]; valid=[48,57,24,25,16,39]
padrow(13.0,0,0,'밸리드 패딩','valid\n0을 붙이지 않아요',valid,B,"mode='valid'")
padrow(8.0,3,3,'풀 패딩','full\n양쪽에 0을 3개씩',full,R,"mode='full'")
padrow(3.0,2,1,'세임 패딩','same\n출력 길이 = 입력 길이',same,O,"mode='same'")
ax.text(8.5,-0.9,'실선 상자: w가 놓이는 첫 자리 / 점선 상자: 마지막 자리. 점선 칸의 0이 패딩으로 붙인 값이에요.',ha='center',fontsize=10,color=G)
save(fig,'6-c05-padding')

# ---------- c06 stride
fig,ax=plt.subplots(figsize=(12.5,5.4)); ax.set_xlim(-3.6,21); ax.set_ylim(-0.9,9.6); ax.axis('off')
for (title,st,yy,col) in [('스트라이드 1',1,5.6,B),('스트라이드 2',2,0.6,O)]:
    row(ax,0,yy,x,fc='#f4f4f4',ec='#999999',fs=11)
    ax.text(-0.6,yy+0.5,title,ha='right',va='center',fontsize=12,color=col,fontweight='bold')
    starts=list(range(0,6,st))
    for n_,i in enumerate(starts):
        yb=yy+1.3+n_*0.5
        ax.plot([i+0.08,i+3.92],[yb,yb],color=col,lw=3,solid_capstyle='round')
        ax.plot([i+0.08,i+0.08],[yb-0.15,yb+0.15],color=col,lw=1.5); ax.plot([i+3.92,i+3.92],[yb-0.15,yb+0.15],color=col,lw=1.5)
    outs=[48,57,24,25,16,39][::st]
    row(ax,11.5,yy+0.0,outs,fc=col+'22',ec=col,fs=11)
    ax.text(11.5+len(outs)+0.3,yy+0.5,f'출력 {len(outs)}개',ha='left',va='center',fontsize=10.5,color=col)
    arr(ax,(9.3,yy+0.5),(11.3,yy+0.5),G,1.4)
ax.text(9.0,-0.75,'막대 하나가 w(원소 4개)가 놓인 자리예요. 스트라이드 2는 한 번에 2칸씩 건너뛰어서 출력이 절반쯤으로 줄어요.',ha='center',fontsize=10,color=G)
save(fig,'6-c06-stride')
print('a ok')
