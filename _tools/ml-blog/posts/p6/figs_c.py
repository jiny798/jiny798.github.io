exec(open(__file__.replace('figs_c.py','figs_a.py')).read().split('# ---------- c01')[0])
def block(ax,x0,y0,h,w,d,cols,dx=0.18,dy=0.18,ec='white',lw=0.8):
    for k in range(d-1,-1,-1):
        ax.add_patch(Rectangle((x0+k*dx,y0+k*dy),w,h,fc=cols[k%len(cols)],ec=ec,lw=lw))
# ---------- c12 CNN structure
fig,ax=plt.subplots(figsize=(14.5,6.6)); ax.set_xlim(-0.3,30.5); ax.set_ylim(-3.6,10.4); ax.axis('off')
Y=3.0
block(ax,0.3,Y,3.4,3.4,1,['#d9d9d9'],ec='#999999',lw=1.2)
ax.text(2.0,Y+5.4,'입력',ha='center',fontsize=12,color=G,fontweight='bold'); ax.text(2.0,Y+4.7,'28×28×1',ha='center',fontsize=10.5,color=G,family=M)
oc=['#fbd3ad','#f8bd85','#f4a660','#ee8f43','#e8772e']
block(ax,6.0,Y-0.3,3.4,3.4,10,oc,dx=0.17,dy=0.17)
ax.text(8.5,Y+5.4,'합성곱 + 렐루',ha='center',fontsize=12,color=O,fontweight='bold'); ax.text(8.5,Y+4.7,'28×28×10',ha='center',fontsize=10.5,color=G,family=M)
pc=['#d5c4ea','#c4abe0','#b392d6','#a27acc','#7a3fb0']
block(ax,13.2,Y+0.3,1.7,1.7,10,pc,dx=0.17,dy=0.17)
ax.text(14.9,Y+5.4,'최대 풀링',ha='center',fontsize=12,color=P,fontweight='bold'); ax.text(14.9,Y+4.7,'14×14×10',ha='center',fontsize=10.5,color=G,family=M)
# flatten bar
for k in range(14):
    ax.add_patch(Rectangle((19.0,Y-1.2+k*0.38),0.5,0.38,fc=B+'55' if k%2 else B+'30',ec='white',lw=0.6))
ax.text(19.25,Y+5.4,'펼치기',ha='center',fontsize=12,color=B,fontweight='bold'); ax.text(19.25,Y+4.7,'1960',ha='center',fontsize=10.5,color=G,family=M)
for k in range(8):
    ax.add_patch(plt.Circle((22.9,Y-0.6+k*0.58),0.22,fc=GR+'55',ec=GR,lw=1))
ax.text(22.9,Y+5.4,'은닉층',ha='center',fontsize=12,color=GR,fontweight='bold'); ax.text(22.9,Y+4.7,'100, 렐루',ha='center',fontsize=10.5,color=G)
for k in range(5):
    ax.add_patch(plt.Circle((26.4,Y+0.2+k*0.58),0.22,fc=R+'55',ec=R,lw=1))
ax.text(26.4,Y+5.4,'출력층',ha='center',fontsize=12,color=R,fontweight='bold'); ax.text(26.4,Y+4.7,'10, 소프트맥스',ha='center',fontsize=10.5,color=G)
for a,b in [(4.0,5.7),(11.6,13.0),(17.2,18.8),(19.7,22.4),(23.3,25.9)]:
    arr(ax,(a,Y+1.4),(b,Y+1.4),G,1.4)
ax.text(28.0,Y+1.4,'10개 클래스\n확률',ha='left',va='center',fontsize=10,color=R,linespacing=1.4)
ax.text(4.85,Y+1.75,'3×3 커널\n10개, same',ha='center',va='bottom',fontsize=8.8,color=O,linespacing=1.3)
ax.text(12.3,Y+1.75,'2×2',ha='center',va='bottom',fontsize=8.8,color=P)
# params row
rbox(ax,0.2,-3.4,30.0,3.0,'#f6f6f6','#cccccc',1.2)
ax.text(0.6,-0.9,'학습할 가중치 개수',ha='left',fontsize=11,color=G,fontweight='bold')
items=[(8.5,'합성곱층','3×3×1×10 + 10 = 100',O),(14.9,'풀링층','0',P),(19.25,'펼치기','0',B),(22.9,'은닉층','1960×100 + 100\n= 196,100',GR),(26.9,'출력층','100×10 + 10\n= 1,010',R)]
for x_,t,v,c in items:
    ax.text(x_,-1.6,t,ha='center',fontsize=10,color=c,fontweight='bold'); ax.text(x_,-2.1,v,ha='center',va='top',fontsize=9.5,color=G,linespacing=1.3)
ax.text(0.6,-2.3,'합계 197,210개',ha='left',fontsize=10.5,color=G)
save(fig,'6-c12-cnn-structure')

# ---------- c13 init: local minimum
fig,ax=plt.subplots(figsize=(10,4.2))
w=np.linspace(-3,3,400); L=0.25*w**4-0.1*w**3-1.6*w**2+0.6*w+3.2
ax.plot(w,L,color=G,lw=2.2)
i_loc=np.argmin(np.where(w>0,L,9)); i_glob=np.argmin(np.where(w<0,L,9))
ax.plot(w[i_loc],L[i_loc],'o',color=O,ms=9); ax.plot(w[i_glob],L[i_glob],'o',color=GR,ms=9)
ax.annotate('지역 최솟값\n(여기서 멈추면 아쉬워요)',xy=(w[i_loc],L[i_loc]),xytext=(w[i_loc]-0.2,L[i_loc]+2.4),ha='center',fontsize=10,color=O,linespacing=1.4,arrowprops=dict(arrowstyle='->',color=O))
ax.annotate('전역 최솟값\n(가장 낮은 곳)',xy=(w[i_glob],L[i_glob]),xytext=(w[i_glob]+0.1,L[i_glob]-1.0),ha='center',va='top',fontsize=10,color=GR,linespacing=1.4,arrowprops=dict(arrowstyle='->',color=GR))
for st,c in [(2.6,O),(-2.4,GR)]:
    j=np.argmin(abs(w-st)); ax.plot(w[j],L[j],'s',color=c,ms=8)
ax.text(2.45,L[np.argmin(abs(w-2.6))],'출발점 A',ha='right',va='center',fontsize=9.5,color=O)
ax.text(-2.4,L[np.argmin(abs(w+2.4))]+0.35,'출발점 B',ha='center',fontsize=9.5,color=GR)
ax.set_xlabel('가중치'); ax.set_ylabel('손실'); ax.set_yticks([]); ax.set_xticks([])
ax.set_title('어디서 출발하느냐(초기화)에 따라 도착하는 곳이 달라질 수 있어요',fontsize=11.5)
ax.set_ylim(min(L)-2.6,max(L)+0.5)
fig.tight_layout(); save(fig,'6-c13-init')

# ---------- c14 class flow
fig,ax=plt.subplots(figsize=(13.5,6.6)); ax.set_xlim(0,27); ax.set_ylim(-0.6,13.4); ax.axis('off')
def box(x,y,w,h,title,body,col):
    rbox(ax,x,y,w,h,col+'14',col,1.8)
    ax.text(x+0.3,y+h-0.45,title,ha='left',va='top',fontsize=11.5,color=col,fontweight='bold',family=M)
    ax.text(x+0.3,y+h-1.25,body,ha='left',va='top',fontsize=9.6,color=G,linespacing=1.5)
box(0.3,8.6,8.0,4.4,'fit()','① init_weights(): 가중치 6개를 만들어요\n② 옵티마이저(SGD)를 만들어요\n③ 에포크마다 반복:\n     미니 배치마다 training()\n     손실, 검증 손실 기록',B)
box(9.3,8.6,8.4,4.4,'training()  ← 미니 배치 1개','with tf.GradientTape() as tape:\n    forpass() → z\n    소프트맥스 + 크로스 엔트로피 → 손실\ntape.gradient(): 그레이디언트 6개\napply_gradients(): 가중치 업데이트',O)
box(18.7,8.6,8.0,4.4,'forpass()','conv2d + conv_b → relu → max_pool2d\n→ reshape(펼치기)\n→ matmul(w1) + b1 → relu\n→ matmul(w2) + b2 → z 반환\n(소프트맥스 전의 값)',GR)
arr(ax,(8.4,10.8),(9.2,10.8),G,1.6); arr(ax,(17.8,10.8),(18.6,10.8),G,1.6)
rbox(ax,0.3,0.0,26.4,7.6,'#f7f7f7','#cccccc',1.2)
ax.text(13.5,7.0,'5편 MultiClassNetwork와 비교',ha='center',fontsize=12,color=G,fontweight='bold')
rows=[('정방향 계산','forpass(): 넘파이 행렬 곱 + 시그모이드','forpass(): 텐서플로 함수로 합성곱, 풀링, 렐루'),
      ('미분 (역방향)','backprop(): 미분 공식을 직접 코드로 써요','tape.gradient() 한 줄이 알아서 계산해요'),
      ('가중치 업데이트','self.w1 -= self.lr * w1_grad ...','optimizer.apply_gradients(...)'),
      ('손실 함수','소프트맥스 따로 + 크로스 엔트로피 직접 계산','softmax_cross_entropy_with_logits()'),
      ('초기화','np.random.normal(0, 1, ...)','glorot_uniform()')]
ax.text(5.6,6.0,'5편 (직접 미분)',ha='center',fontsize=10.5,color='#777777',fontweight='bold')
ax.text(18.8,6.0,'6편 (자동 미분)',ha='center',fontsize=10.5,color=O,fontweight='bold')
for k,(a,b,c) in enumerate(rows):
    y=5.1-k*1.1
    ax.text(0.8,y,a,ha='left',va='center',fontsize=10,color=G,fontweight='bold')
    ax.text(3.6,y,b,ha='left',va='center',fontsize=9.6,color='#666666')
    ax.text(13.4,y,c,ha='left',va='center',fontsize=9.6,color=G)
save(fig,'6-c14-class-flow')
print('c ok')
