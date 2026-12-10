import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
OUT=sys.argv[1]
B,O,G,R,GR,P='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c','#7a3fb0'
plt.rcParams.update({'svg.fonttype':'path','font.size':11,'mathtext.fontset':'dejavusans',
  'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':G,'axes.labelcolor':G,'xtick.color':G,'ytick.color':G})
def save(fig,name):
    fig.tight_layout(); fig.savefig(f'{OUT}/{name}.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/{name}.png',dpi=150,bbox_inches='tight'); plt.close(fig)
L=lambda w:(w-3)**2+1; dL=lambda w:2*(w-3)
W=np.linspace(-1,7,300)

# 1. fog: only the slope at your feet is visible
fig,ax=plt.subplots(figsize=(8,4.2))
ax.plot(W,L(W),color=B,lw=2.2,ls=(0,(4,3)),alpha=0.35)
w0=0; t=np.linspace(-0.9,0.9,10)
ax.plot(t+w0,L(w0)+dL(w0)*t,color=R,lw=2.4)
ax.add_patch(Rectangle((1.1,-1),6.5,30,fc='#eef1f6',ec='none',alpha=0.85,zorder=3))
ax.text(4.3,13,'안개 때문에\n여기는 보이지 않아요',ha='center',va='center',fontsize=11,color='#8090a8',zorder=4)
ax.scatter([w0],[L(w0)],s=90,color=R,zorder=5,edgecolor='white',lw=1.5)
ax.annotate('',xy=(1.0,L(0)+0.6),xytext=(0.15,L(0)+0.6),arrowprops=dict(arrowstyle='-|>',color=GR,lw=2),zorder=5)
ax.text(-0.25,5.0,'지금 위치 w = 0\n발밑의 기울기 = -6',ha='center',va='center',fontsize=10.5,color=R,zorder=5)
ax.text(0.55,L(0)-1.2,'내리막 쪽',ha='center',fontsize=10,color=GR,zorder=5)
ax.set_xlim(-1,7); ax.set_ylim(0,18); ax.set_xlabel('가중치 w'); ax.set_ylabel('손실 L')
save(fig,'ex4-01-fog')

# 2. secant lines approaching tangent
fig,ax=plt.subplots(figsize=(8,4.6))
X=np.linspace(1.5,4.6,200); ax.plot(X,X**2,color=G,lw=2,label='$y = x^2$')
for x2,c in [(4,'#f0a46b'),(3.5,O),(3.1,'#b35a1f')]:
    s=(x2**2-9)/(x2-3); xs=np.linspace(2.2,4.4,10); ax.plot(xs,9+s*(xs-3),color=c,lw=1.4,ls='--')
    ax.scatter([x2],[x2**2],color=c,s=30,zorder=4)
    ax.text(4.75,{4:16.5,3.5:14.8,3.1:13.1}[x2],f'{x2-3:g}만큼 움직이면 기울기 {s:g}',fontsize=10,color=c,va='center')
xs=np.linspace(2.2,4.4,10); ax.plot(xs,9+6*(xs-3),color=R,lw=2.2)
ax.text(4.75,11.4,'아주 조금 움직이면 기울기 6 (미분값)',fontsize=10,color=R,va='center',fontweight='bold')
ax.scatter([3],[9],color=R,s=60,zorder=5); ax.text(2.95,10.3,'x = 3',ha='right',fontsize=10,color=R)
ax.set_xlim(1.5,8.4); ax.set_ylim(0,20); ax.set_xlabel('x'); ax.set_ylabel('y'); ax.legend(loc='upper left',frameon=False)
save(fig,'ex4-02-secant')

# 3. sign of derivative
fig,ax=plt.subplots(figsize=(8,4.4))
ax.plot(W,L(W),color=B,lw=2.2)
for w0,c,txt,dx in [(1,O,'기울기 -4 (음수)\n→ w를 키우면 손실이 줄어요',-0.2),(3,GR,'기울기 0\n→ 바닥이에요',0),(5,R,'기울기 +4 (양수)\n→ w를 줄이면 손실이 줄어요',0.2)]:
    t=np.linspace(-0.8,0.8,10); ax.plot(t+w0,L(w0)+dL(w0)*t,color=c,lw=2.4)
    ax.scatter([w0],[L(w0)],s=70,color=c,zorder=5,edgecolor='white',lw=1.4)
    xy={1:(2.0,12.6),3:(3.0,0.8),5:(4.1,8.8)}[w0]
    ax.text(xy[0],xy[1],txt,ha='center',va='bottom' if w0!=3 else 'top',fontsize=10,color=c,linespacing=1.4)
ax.set_xlim(-1,7); ax.set_ylim(-2.2,18); ax.set_xlabel('가중치 w'); ax.set_ylabel('손실 L')
save(fig,'ex4-03-sign')

# 4. gradient descent path
fig,ax=plt.subplots(figsize=(8,4.2))
ax.plot(W,L(W),color=B,lw=2,alpha=0.6)
w=0.0; ws=[w]
for i in range(20): w=w-0.1*dL(w); ws.append(w)
ws=np.array(ws)
ax.plot(ws,L(ws),color=R,lw=1.2,alpha=0.6); ax.scatter(ws,L(ws),color=R,s=28,zorder=5)
for i in [0,1,2,3]:
    ax.text(ws[i],L(ws[i])+0.6,f'{i}',ha='center',fontsize=9,color=R)
ax.text(ws[-1],L(ws[-1])-1.2,'20번째: w = 2.965',ha='center',va='top',fontsize=9.5,color=R)
ax.text(0.2,15,'w ← w - 0.1 × (기울기)를 20번 반복',fontsize=10.5,color=G)
ax.set_xlim(-1,7); ax.set_ylim(-1.5,18); ax.set_xlabel('가중치 w'); ax.set_ylabel('손실 L')
save(fig,'ex4-04-descent')

# helper for chain diagrams
def chainfig(name,nodes,locs,total,figsize,notes=None):
    fig,ax=plt.subplots(figsize=figsize); n=len(nodes); ax.set_xlim(0,4.4*n-1.2); ax.set_ylim(-2.6,3.0); ax.axis('off')
    xs=[0.3+i*4.4 for i in range(n)]
    for x,(lab,sub,val,col) in zip(xs,nodes):
        ax.add_patch(FancyBboxPatch((x,0),2.0,1.3,boxstyle='round,pad=0.04,rounding_size=0.2',fc=col+'1f',ec=col,lw=2))
        ax.text(x+1.0,0.85,lab,ha='center',va='center',fontsize=15,color=col)
        ax.text(x+1.0,0.3,sub,ha='center',va='center',fontsize=9.5,color=G)
        ax.text(x+1.0,1.55,val,ha='center',va='bottom',fontsize=10,color=G)
    for i,(fw,bw) in enumerate(locs):
        x1=xs[i]+2.05; x2=xs[i+1]-0.05
        ax.add_patch(FancyArrowPatch((x1,0.65),(x2,0.65),arrowstyle='-|>',mutation_scale=13,color=G,lw=1.4))
        ax.text((x1+x2)/2,0.85,fw,ha='center',va='bottom',fontsize=9.5,color=G)
        ax.add_patch(FancyArrowPatch((x2,-0.35),(x1,-0.35),arrowstyle='-|>',mutation_scale=13,color=R,lw=1.8))
        ax.text((x1+x2)/2,-0.55,bw,ha='center',va='top',fontsize=10,color=R,linespacing=1.4)
    ax.text((xs[0]+xs[-1]+2)/2,-2.0,total,ha='center',va='center',fontsize=11.5,color=P,fontweight='bold')
    save(fig,name)

chainfig('ex4-05-chain',
  [('$x$','처음 값','1 → 1.001',B),('$u = 2x + 1$','중간 값','3 → 3.002',O),('$y = u^2$','결과','9 → 9.012',R)],
  [('2배 하고 1 더하기','du/dx = 2\n(x가 변한 만큼의 2배)'),('제곱하기','dy/du = 2u = 6\n(u가 변한 만큼의 6배)')],
  '전체: dy/dx = 2 × 6 = 12   (x가 0.001 변하면 y는 0.012 변해요)',(10.5,3.4))

chainfig('ex4-06-neuron',
  [('$w$','가중치','0.5',B),('$z = wx + b$','점수','1.0',O),('$a = \\sigma(z)$','확률','0.731',GR),('$L = -\\log a$','손실 (정답 1)','0.313',R)],
  [('× x 하고 b 더하기','dz/dw = x\n= 2'),('시그모이드','da/dz = a(1 - a)\n= 0.197'),('로지스틱 손실','dL/da = -1/a\n= -1.368')],
  '전체: dL/dw = 2 × 0.197 × (-1.368) = -0.538   (= -(y - a)x)',(13.5,3.4))
