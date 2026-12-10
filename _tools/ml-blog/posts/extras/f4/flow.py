import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
OUT=sys.argv[1]
B,O,G,R,GR,LG='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c','#c4c4c4'
TXT_OFF='#a8a8a8'
plt.rcParams.update({'svg.fonttype':'path','font.size':11,'mathtext.fontset':'dejavusans'})
W,H,GAP,Y0=1.9,1.1,4.4,0.7
NODES={'X':('$X$',B,'(m, 30)','입력 (특성)'),'Z1':('$Z_1$',O,'(m, 10)','은닉층 점수'),'A1':('$A_1$',O,'(m, 10)','은닉층 출력'),
       'Z2':('$Z_2$',R,'(m, 1)','출력층 점수'),'A2':('$A_2$',R,'(m, 1)','예측 확률'),'L':('$L$',G,'숫자 1개','손실'),'Yh':('$\\hat{Y}$',GR,'(m, 1)','예측 (0 또는 1)')}
def box(ax,x,y,w,h,lab,col,on,fs=17):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.04,rounding_size=0.18',fc=(col+'1f') if on else 'white',ec=col if on else LG,lw=2.2 if on else 1.2))
    ax.text(x+w/2,y+h/2,lab,ha='center',va='center',fontsize=fs,color=col if on else TXT_OFF)
def arrow(ax,p,q,col,lw=1.5,rad=0.0,ms=13):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=ms,color=col,lw=lw,connectionstyle=f'arc3,rad={rad}'))

def chain(ax,order,edges,on_nodes,on_edges,x0=0.3):
    pos={}
    for i,k in enumerate(order):
        x=x0+i*GAP; pos[k]=x; lab,col,shape,desc=NODES[k]; on=k in on_nodes
        box(ax,x,Y0,W,H,lab,col,on)
        ax.text(x+W/2,Y0-0.15,shape,ha='center',va='top',fontsize=9.5,color=G if on else TXT_OFF)
        ax.text(x+W/2,Y0-0.6,desc,ha='center',va='top',fontsize=9.5,color=G if on else TXT_OFF)
    for a,b,lab in edges:
        on=(a,b) in on_edges
        arrow(ax,(pos[a]+W+0.08,Y0+H/2),(pos[b]-0.08,Y0+H/2),G if on else LG,1.4)
        ax.text((pos[a]+W+pos[b])/2,Y0+H/2+0.15,lab,ha='center',va='bottom',fontsize=9.5,color=G if on else '#b5b5b5')
    return pos

FWD=[('X','Z1','$\\cdot W_1 + b_1$'),('Z1','A1','시그모이드'),('A1','Z2','$\\cdot W_2 + b_2$'),('Z2','A2','시그모이드')]

# ---------- 4-07 forward shapes ----------
fig,ax=plt.subplots(figsize=(13.5,3.6)); ax.set_xlim(0,26.8); ax.set_ylim(-2.4,3.2); ax.axis('off')
order=['X','Z1','A1','Z2','A2','Yh']; edges=FWD+[('A2','Yh','0.5보다 크면 1')]
pos=chain(ax,order,edges,set(order),{(a,b) for a,b,_ in edges})
ax.text(pos['X']+W+GAP/2-W/2+0.0,2.55,'$W_1$: (30, 10)   $b_1$: 10개',ha='center',fontsize=10.5,color=O)
ax.text(pos['A1']+W+(GAP-W)/2,2.55,'$W_2$: (10, 1)   $b_2$: 1개',ha='center',fontsize=10.5,color=R)
for a,b,lab,col in [('X','A1','은닉층 = 1번째 층',O),('A1','A2','출력층 = 2번째 층',R)]:
    x1=pos[a]+W*0.55 if a!='X' else pos[a]+W+0.3; x2=pos[b]+W
    x1=pos['Z1'] if a=='X' else pos['Z2']; x2=pos['A1']+W if a=='X' else pos['A2']+W
    ax.plot([x1,x2],[-1.55,-1.55],color=col,lw=2); ax.text((x1+x2)/2,-1.75,lab,ha='center',va='top',fontsize=11,color=col,fontweight='bold')
fig.savefig(f'{OUT}/4-07-forward-shapes.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/4-07-forward-shapes.png',dpi=150,bbox_inches='tight'); plt.close(fig)

# ---------- backprop map (4-08 and 4-13..16) ----------
ORDER=['X','Z1','A1','Z2','A2','L']
BACK={'1':('L','Z2','① $\\partial L/\\partial Z_2 = -(Y - A_2)$','오차'),
      '3':('Z2','A1','③ $\\partial Z_2/\\partial A_1 = W_2$',''),
      '4':('A1','Z1','④ $\\partial A_1/\\partial Z_1 = A_1(1 - A_1)$','')}
PARAM={'W2':('Z2',-1,'$W_2$','② $\\partial Z_2/\\partial W_2 = A_1$',R),'b2':('Z2',1,'$b_2$','$\\partial Z_2/\\partial b_2 = 1$',R),
       'W1':('Z1',-1,'$W_1$','⑤ $\\partial Z_1/\\partial W_1 = X$',O),'b1':('Z1',1,'$b_1$','$\\partial Z_1/\\partial b_1 = 1$',O)}
def bpmap(name,on_nodes,on_back,on_param,legend=False,show=None):
    show=set(on_param) if show is None else show
    fig,ax=plt.subplots(figsize=(13.5,5.0)); ax.set_xlim(0,26.8); ax.set_ylim(-4.6,4.6); ax.axis('off')
    edges=FWD+[('A2','L','정답 Y와 비교')]
    pos=chain(ax,ORDER,edges,on_nodes,{(a,b) for a,b,_ in edges if a in on_nodes and b in on_nodes})
    for k,(node,side,lab,dlab,col) in PARAM.items():
        if k not in show: continue
        on=k in on_param; cx=pos[node]+W/2; bx=cx-0.6
        box(ax,bx,3.1,1.2,0.85,lab,col,on,fs=14)
        arrow(ax,(cx,Y0+H+0.05),(cx,3.05),GR if on else LG,1.8 if on else 1.2)
        ax.text(cx+0.25,2.35,dlab,ha='left',va='center',fontsize=10,color=GR if on else '#b5b5b5')
    for k,(a,b,lab,sub) in BACK.items():
        on=k in on_back
        arrow(ax,(pos[a]+W/2,-1.0),(pos[b]+W/2,-1.0),R if on else LG,2.0 if on else 1.2,rad=-0.25)
        xm=(pos[a]+pos[b])/2+W/2; span=abs(pos[a]-pos[b]); 
        ax.text(xm,-1.0-0.25*span/2-0.35,lab,ha='center',va='top',fontsize=10,color=R if on else '#b5b5b5')
        if sub: ax.text(xm,-1.0-0.25*span/2-0.95,sub,ha='center',va='top',fontsize=10,color=R if on else '#b5b5b5',fontweight='bold')
    if legend:
        ax.text(26.7,4.35,'회색 화살표: 정방향 (왼쪽 → 오른쪽)\n빨간 화살표: 역방향, 오차가 거꾸로 전달돼요\n초록 화살표: 고칠 가중치로 가는 미분\n(절편 b도 같은 자리에서 미분하면 1)',ha='right',va='top',fontsize=9.5,color=G,linespacing=1.5)
    fig.savefig(f'{OUT}/{name}.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/{name}.png',dpi=150,bbox_inches='tight'); plt.close(fig)
ALL=set(ORDER)
bpmap('4-08-backprop-flow',ALL,{'1','3','4'},{'W1','W2'},legend=True)
bpmap('4-13-map-w2',{'A1','Z2','A2','L'},{'1'},{'W2'})
bpmap('4-14-map-b2',{'Z2','A2','L'},{'1'},{'b2'})
bpmap('4-15-map-w1',{'X','Z1','A1','Z2','A2','L'},{'1','3','4'},{'W1'})
bpmap('4-16-map-b1',{'Z1','A1','Z2','A2','L'},{'1','3','4'},{'b1'})
