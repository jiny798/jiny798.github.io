import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from PIL import Image
OUT=sys.argv[1]; SHOT=sys.argv[2]
B,O,G,R,GR='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':11})
# annotated screenshot (PNG output)
im=Image.open(SHOT); W,H=im.size
fig=plt.figure(figsize=(W/200+3.2,H/200)); ax=fig.add_axes([0,0,W/(W+640),1]); ax.imshow(im); ax.set_xlim(0,W+640); ax.set_ylim(H,0); ax.axis('off')
def box(x0,y0,x1,y1,n,label,ty):
    ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fill=False,ec=R,lw=2.5))
    ax.text(x1+20 if x1<W-200 else W+30,ty,f'{n} {label}',color=R,fontsize=12,va='center',fontweight='bold')
    if x1>=W-200: ax.annotate('',xy=(x1,ty),xytext=(W+25,ty),arrowprops=dict(arrowstyle='-',color=R,lw=1.5))
box(196,44,1756,378,'①','코드 셀: 여기에 코드를 입력해요',210)
box(70,52,190,92,'②','',72); ax.text(60,125,'② 실행 번호\n(몇 번째로 실행했는지)',color=R,fontsize=10.5,va='top',ha='left',fontweight='bold')
box(184,382,430,522,'③','실행 결과 (출력)',452)
box(186,912,1290,1820,'④','그래프도 셀 바로 아래에 나와요',1360)
fig.savefig(f'{OUT}/0-01-notebook.png',dpi=100); plt.close(fig)

# run order diagram
fig,axs=plt.subplots(1,2,figsize=(12,4.0))
def cell(ax,y,num,code,out,outcol=G,hl=False):
    ax.text(0.2,y+0.45,f'[{num}]',fontsize=11,color='#888888',va='center',family=M)
    ax.add_patch(Rectangle((1.4,y),7.6,0.9,fc='#f4f6fb',ec='#9aa7bd',lw=1.2))
    ax.text(1.6,y+0.45,code,fontsize=11,va='center',color=G,family=M)
    ax.text(1.6,y-0.45,out,fontsize=10.5,va='center',color=outcol,family=M)
for ax,title,col,seq in [(axs[0],'위에서부터 순서대로 실행하면',GR,[(1,'a = 10',''),(2,'print(a + 5)','15')]),
                          (axs[1],'아래 셀을 먼저 실행하면',R,[(2,'a = 10',''),(1,'print(a + 5)',"NameError: name 'a' is not defined")])]:
    ax.set_xlim(0,10); ax.set_ylim(0,5.2); ax.axis('off')
    ax.text(5,4.8,title,ha='center',fontsize=12.5,color=col,fontweight='bold')
    cell(ax,3.2,seq[0][0],seq[0][1],seq[0][2])
    cell(ax,1.4,seq[1][0],seq[1][1],seq[1][2],GR if col==GR else R)
axs[1].text(5,0.15,'실행 번호 [1], [2]를 보면 어떤 순서로 실행했는지 알 수 있어요',ha='center',fontsize=10,color=G)
fig.tight_layout(); fig.savefig(f'{OUT}/0-02-run-order.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/0-02-run-order.png',dpi=120,bbox_inches='tight'); plt.close(fig)
