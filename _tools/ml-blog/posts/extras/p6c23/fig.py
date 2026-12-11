import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import Rectangle, FancyBboxPatch
OUT=sys.argv[1]
B,O,G,GR,P,LG='#2f6fdb','#e8772e','#444444','#2a9d5c','#7a3fb0','#888888'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':12})
w=np.array([2,1,5,3]); x=np.array([1,0,2]); Y=np.convolve(x,w); assert list(Y)==[2,1,9,5,10,6]
X0,X1,Y0,Y1=-0.3,19.0,-15.5,1.6; u=0.44
fig=plt.figure(figsize=((X1-X0)*u,(Y1-Y0)*u)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.axis('off')
# --- w legend
ax.text(0.0,1.0,'w = 박수 한 번(세기 1)을 치면 들리는 소리',ha='left',va='center',fontsize=13.5,color=O,fontweight='bold')
wl=['치는 순간','1초 뒤','2초 뒤','3초 뒤']; cw=2.3; wx=0.3
for k in range(4):
    ax.add_patch(Rectangle((wx+k*cw,-1.2),cw,1.0,fc='#fbe4d4',ec='white',lw=2))
    ax.text(wx+(k+0.5)*cw,-0.7,f'{w[k]}',ha='center',va='center',fontsize=15,color=G,family=M,fontweight='bold')
    ax.text(wx+(k+0.5)*cw,0.1,wl[k],ha='center',va='center',fontsize=11.5,color=G)
    ax.text(wx+(k+0.5)*cw,-1.5,f'w[{k}]',ha='center',va='center',fontsize=11,color=O,family=M)
ax.text(wx+4*cw+0.4,-0.45,'x = [1, 0, 2]',ha='left',va='center',fontsize=13.5,color=B,family=M,fontweight='bold')
ax.text(wx+4*cw+0.4,-1.15,'0초에 세기 1, 1초엔 안 침,\n2초에 세기 2로 박수',ha='left',va='top',fontsize=11.5,color=B,linespacing=1.35)
# --- main table
c=1.68; gx=6.5; yt=-3.0
ax.text(0.0,yt+0.05,'시간마다 들리는 소리',ha='left',va='center',fontsize=13.5,color=G,fontweight='bold')
for t in range(6): ax.text(gx+(t+0.5)*c,yt+0.05,f'{t}초',ha='center',va='center',fontsize=12,color=G)
ch=1.15
rows=[('0초 박수 (세기 1)',0,1,'#fbe4d4'),('1초 박수 (세기 0)',1,0,'#f2f2f2'),('2초 박수 (세기 2)',2,2,'#d9ecf9')]
y=yt-0.45
for lab,t0,s,fc in rows:
    ax.text(gx-0.25,y-ch/2,lab,ha='right',va='center',fontsize=12.5,color=G)
    for k in range(4):
        t=t0+k; v=s*int(w[k])
        ax.add_patch(Rectangle((gx+t*c,y-ch),c,ch,fc=fc,ec='white',lw=2))
        ax.text(gx+(t+0.5)*c,y-ch*0.38,str(v),ha='center',va='center',fontsize=14,color=G if s else '#aaaaaa',family=M,fontweight='bold' if s else 'normal')
        ax.text(gx+(t+0.5)*c,y-ch*0.8,f'{s}×w[{k}]',ha='center',va='center',fontsize=11,color=O if s else '#aaaaaa',family=M)
    y-=ch+0.12
ax.plot([gx,gx+6*c],[y+0.04,y+0.04],color=G,lw=1.6)
y-=0.15
ax.text(gx-0.25,y-ch/2,'들리는 소리 (더하기)',ha='right',va='center',fontsize=12.5,color=O,fontweight='bold')
for t in range(6):
    hl=(t==2)
    ax.add_patch(Rectangle((gx+t*c,y-ch),c,ch,fc=O if hl else '#f6c9a6',ec='white',lw=2))
    ax.text(gx+(t+0.5)*c,y-ch/2,str(int(Y[t])),ha='center',va='center',fontsize=15,color='white' if hl else G,family=M,fontweight='bold')
ybot=y-ch
ax.add_patch(Rectangle((gx+2*c-0.07,ybot-0.07),c+0.14,(yt-0.45)-ybot+0.14,fc='none',ec=P,lw=2.4,ls=(0,(4,3)),zorder=6))
ax.text(gx+6*c+0.2,ybot+ch/2,'= 합성곱',ha='left',va='center',fontsize=12,color=O)
# --- zoom
zy=ybot-1.0
ax.add_patch(FancyBboxPatch((0.0,zy-5.6),18.7,5.5,boxstyle='round,pad=0.02,rounding_size=0.2',fc='#faf7fd',ec='#d9c6ee',lw=1.4))
ax.text(0.3,zy-0.5,'2초에 들리는 소리 9는 어디서 왔을까요?',ha='left',va='center',fontsize=13.5,color=P,fontweight='bold')
lines=[('0초 박수','2초 전에 침','→ "2초 뒤" 소리','w[2] = 5','× 세기 1 = 5'),
       ('1초 박수','1초 전에 침','→ "1초 뒤" 소리','w[1] = 1','× 세기 0 = 0'),
       ('2초 박수','지금 침','→ "치는 순간" 소리','w[0] = 2','× 세기 2 = 4')]
for i,(a,b,cc,d,e) in enumerate(lines):
    yy=zy-1.35-i*0.85
    ax.text(0.5,yy,a,ha='left',va='center',fontsize=12.5,color=B,fontweight='bold')
    ax.text(2.6,yy,b,ha='left',va='center',fontsize=12.5,color=G)
    ax.text(5.3,yy,cc,ha='left',va='center',fontsize=12.5,color=G)
    ax.text(9.6,yy,d,ha='left',va='center',fontsize=12.5,color=O,family=M,fontweight='bold')
    ax.text(12.2,yy,e,ha='left',va='center',fontsize=12.5,color=G)
ax.text(12.2,zy-3.95,'더하면 5 + 0 + 4 = 9',ha='left',va='center',fontsize=12.5,color=G,fontweight='bold')
ax.text(0.5,zy-4.85,'x를 0초부터 읽으면 [1, 0, 2], 짝이 되는 w는 [w[2], w[1], w[0]] → 거꾸로예요',ha='left',va='center',fontsize=12.5,color=P,fontweight='bold')
fig.savefig(f'{OUT}/6-c23-why-flip-echo.svg',bbox_inches='tight',pad_inches=0.1); fig.savefig(f'{OUT}/6-c23-why-flip-echo.png',dpi=130,bbox_inches='tight',pad_inches=0.1)
print('ok')
