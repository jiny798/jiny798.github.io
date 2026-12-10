import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle
OUT=sys.argv[1]
B,O,G,R,P,GR='#2f6fdb','#e8772e','#444444','#d64545','#7a3fb0','#2a9d5c'
plt.rcParams.update({'svg.fonttype':'path','font.size':11})
def save(fig,name):
    fig.savefig(f'{OUT}/{name}.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/{name}.png',dpi=180,bbox_inches='tight'); plt.close(fig)

class Canvas:
    def __init__(s,w,h,xmax,ymin,ymax):
        s.fig,s.ax=plt.subplots(figsize=(w,h)); s.ax.set_xlim(0,xmax); s.ax.set_ylim(ymin,ymax); s.ax.axis('off')
    def mat(s,x,yc,w,h,name,shape,sub='',fc='#f4f6fb',ec=G,namecol=G):
        y=yc-h/2; s.ax.add_patch(Rectangle((x,y),w,h,fc=fc,ec=ec,lw=1.2))
        s.ax.text(x+w/2,y+h+0.62,name,ha='center',fontsize=13,color=namecol,fontweight='bold')
        s.ax.text(x+w/2,y+h+0.2,shape,ha='center',fontsize=9.5,color=G)
        if sub: s.ax.text(x+w/2,y-0.25,sub,ha='center',va='top',fontsize=9,color=G,linespacing=1.4)
        return (x,y,w,h)
    def band(s,r,frac0,frac1,axis,col,alpha=0.5):
        x,y,w,h=r
        if axis=='row': s.ax.add_patch(Rectangle((x,y+h*(1-frac1)),w,h*(frac1-frac0),fc=col,alpha=alpha,ec='none'))
        else: s.ax.add_patch(Rectangle((x+w*frac0,y),w*(frac1-frac0),h,fc=col,alpha=alpha,ec='none'))
    def op(s,x,yc,t,fs=18): s.ax.text(x,yc,t,ha='center',va='center',fontsize=fs,color=G)
    def note(s,x,y,t,col=G,fs=9.5,ha='left'): s.ax.text(x,y,t,fontsize=fs,color=col,ha=ha,va='center',linespacing=1.45)

# ---------- 1. W2 gradient ----------
c=Canvas(10.5,4.3,21,-1.9,4.4); yc=1.4
r1=c.mat(0.3,yc,5.2,1.6,'A1$^T$','(10, 364)','행: 뉴런 10개\n열: 샘플 364개')
c.band(r1,0.3,0.4,'row',B)
c.op(6.0,yc,'·')
r2=c.mat(6.5,yc,0.45,4.0,'오차 err','(364, 1)','샘플마다\n-(y - a$_2$)',namecol=R)
c.ax.add_patch(Rectangle((6.5,yc-2),0.45,4,fc=R,alpha=0.25,ec='none'))
c.op(7.6,yc,'=')
r3=c.mat(8.2,yc,0.45,1.6,'∂L/∂W2','(10, 1)','W2와\n같은 크기',namecol=GR)
c.band(r3,0.3,0.4,'row',P,0.8)
c.note(9.4,2.9,'A1의 열(뉴런 j가 샘플 364개에 낸 값)이\nA1$^T$에서는 행이 돼요',B)
c.note(9.4,1.4,'뉴런 j의 그레이디언트\n= Σ (샘플 i에서 뉴런 j의 출력 × 샘플 i의 오차)',P)
c.note(9.4,-0.2,'→ 크게 켜졌던 샘플에서 오차가 컸던 뉴런일수록\n   그레이디언트가 커요 (책임이 커요)',G)
c.note(9.4,-1.35,'b2: 오차를 모두 더해요  np.sum(err) → 숫자 1개',G)
save(c.fig,'bp-01-w2')

# ---------- 2. error to hidden ----------
c=Canvas(12,4.6,24,-2.2,4.6); yc=1.2
r1=c.mat(0.3,yc,0.45,4.0,'err','(364, 1)','',namecol=R)
c.ax.add_patch(Rectangle((0.3,yc-2),0.45,4,fc=R,alpha=0.25,ec='none'))
c.op(1.2,yc,'·')
r2=c.mat(1.6,yc,2.4,0.4,'W2$^T$','(1, 10)','뉴런마다\n출력층 가중치')
c.op(4.5,yc,'=')
r3=c.mat(5.0,yc,2.4,4.0,'','(364, 10)','오차를 뉴런에게\nW2 비율로 나눠 줘요')
c.ax.text(6.2,yc+2.62,'err · W2$^T$',ha='center',fontsize=12,color=G,fontweight='bold')
c.op(7.95,yc,'⊙',fs=16)
r4=c.mat(8.5,yc,2.4,4.0,'A1 ⊙ (1 - A1)','(364, 10)','시그모이드의 기울기\n(칸마다 최대 0.25)')
c.op(11.45,yc,'=')
r5=c.mat(12.0,yc,2.4,4.0,'err_to_hidden','(364, 10)','은닉층에 도착한 오차',namecol=O,fc='#fdf1e8')
for r in (r3,r4,r5): c.band(r,0.75,0.82,'row',O,0.45)
c.note(15.0,3.0,'한 행 = 샘플 1개의 오차가\n뉴런 10개에게 나눠진 몫',O)
c.note(15.0,1.2,'· (점)은 행렬 곱셈 np.dot()\n⊙ 는 같은 자리끼리 곱하기 (넘파이 *)',G)
c.note(15.0,-0.6,'세 행렬의 크기가 (364, 10)으로 같아서\n칸끼리 곱할 수 있어요',G)
save(c.fig,'bp-02-err-hidden')

# ---------- 3. W1 gradient ----------
c=Canvas(11,4.4,22,-2.0,4.6); yc=1.3
r1=c.mat(0.3,yc,5.2,2.2,'X$^T$','(30, 364)','행: 특성 30개\n열: 샘플 364개')
c.band(r1,0.4,0.48,'row',B)
c.op(6.0,yc,'·')
r2=c.mat(6.5,yc,1.6,4.0,'err_to_hidden','(364, 10)','',namecol=O,fc='#fdf1e8')
c.band(r2,0.3,0.4,'col',O,0.55)
c.op(8.7,yc,'=')
r3=c.mat(9.2,yc,1.6,2.2,'∂L/∂W1','(30, 10)','W1과\n같은 크기',namecol=GR)
x,y,w,h=r3; c.ax.add_patch(Rectangle((x+w*0.3,y+h*(1-0.48)),w*0.1,h*0.08,fc=P,alpha=0.85,ec='none'))
c.note(11.6,3.0,'칸 (특성 k, 뉴런 j)\n= Σ (샘플 i의 특성 k 값 × 샘플 i에서 뉴런 j에 도착한 오차)',P)
c.note(11.6,1.3,'출력층과 같은 모양이에요:\n(그 층의 입력)$^T$ · (그 층에 도착한 오차)',G)
c.note(11.6,-0.4,'b1: err_to_hidden을 세로(샘플 방향)로 더해요\nnp.sum(err_to_hidden, axis=0) → (10,)',G)
save(c.fig,'bp-03-w1')
