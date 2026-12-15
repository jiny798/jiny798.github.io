import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle
OUT=sys.argv[1]
B,O,G,LG='#2f6fdb','#e8772e','#444444','#888888'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
w=np.array([2,1,5,3]); w_r=np.flip(w); x=np.array([1,0,2])
xt=np.array([0,1,0,2,0])            # -1초 ~ 3초 (양 끝은 박수 없음)
times=[-1,0,1,2,3]
X0,X1,Y0,Y1=-0.1,16.3,-8.0,0.9; u=0.45
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
c=1.15; yt=-1.0; yx=-1.5; yw=-3.0; ym=-4.65
labels=[('시간',yt),('x (박수 세기)',yx-c/2),('w_r',yw-c/2),('몇 초 전 박수?',ym)]
for s,y in labels:
    ax.text(2.75,y,s,ha='right',va='center',fontsize=11.5,color=B if s.startswith('x') else (O if s=='w_r' else G),fontweight='bold' if s in ('w_r',) or s.startswith('x') else 'normal',family=M if s=='w_r' else None)
for p,(gx,t) in enumerate([(2.95,2),(10.2,3)]):
    start=t-3-times[0]                      # 창의 왼쪽 끝 칸 번호
    terms=[]
    ax.text(gx+2.5*c,0.35,f'{t}초에 들리는 소리',ha='center',va='center',fontsize=13.5,color=G,fontweight='bold')
    for j,tm in enumerate(times):
        now=(tm==t)
        ax.text(gx+(j+0.5)*c,yt,f'{tm}초',ha='center',va='center',fontsize=11.5,color=O if now else LG,fontweight='bold' if now else 'normal')
        real=0<=tm<=2
        ax.add_patch(Rectangle((gx+j*c,yx-c),c,c,fc='#c9d8f5' if real else 'white',ec='#9fb6e6' if real else '#bbbbbb',lw=1.3,ls='-' if real else (0,(3,2))))
        ax.text(gx+(j+0.5)*c,yx-c/2,str(xt[j]),ha='center',va='center',fontsize=14,color=G if real else '#aaaaaa',family=M,fontweight='bold' if real else 'normal')
    for k in range(4):
        j=start+k
        ax.add_patch(Rectangle((gx+j*c,yw-c),c,c,fc='#fbe4d4',ec='white',lw=1.8,zorder=2))
        ax.text(gx+(j+0.5)*c,yw-c/2,str(w_r[k]),ha='center',va='center',fontsize=14,color=G,family=M,zorder=3)
        ax.text(gx+(j+0.5)*c,ym,['3초 전','2초 전','1초 전','지금'][k],ha='center',va='center',fontsize=10.5,color=O if k==3 else G)
        terms.append((int(xt[j]),int(w_r[k])))
    ax.add_patch(Rectangle((gx+start*c-0.06,yw-c-0.08),4*c+0.12,(yx-(yw-c))+0.16,fc='none',ec=O,lw=2.0,zorder=4))
    total=sum(a*b for a,b in terms)
    assert total==int(np.convolve(x,w)[t])
    ax.text(gx+2.5*c,-5.65,' + '.join(f'{a}×{b}' for a,b in terms)+f' = {total}',ha='center',va='center',fontsize=12.5,color=G,family=M)
    ax.add_patch(Rectangle((gx+2.5*c+2.08,-6.0),0.95,0.7,fc='none',ec=O,lw=1.6))
    pad_k=0 if t==2 else 3
    ax.text(gx+2.5*c,-6.75,f'{w_r[pad_k]}은 박수가 없는 {times[start+pad_k]}초와 겹쳐서' if pad_k==0 else f'{w_r[pad_k]}는 박수가 없는 {times[start+pad_k]}초와 겹쳐서',ha='center',va='center',fontsize=11,color=LG)
    ax.text(gx+2.5*c,-7.45,f'0 × {w_r[pad_k]} = 0이 돼요',ha='center',va='center',fontsize=11,color=LG)
    print(t, terms, total)
fig.savefig(f'{OUT}/6-c25-two-full-overlaps.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c25-two-full-overlaps.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok')
