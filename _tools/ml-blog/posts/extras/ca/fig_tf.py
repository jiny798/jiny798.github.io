import sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, koreanize_matplotlib
from matplotlib.patches import FancyBboxPatch
OUT=sys.argv[1]
B,O,G,R,GR,P='#2f6fdb','#e8772e','#444444','#d64545','#2a9d5c','#7a3fb0'
M=['DejaVu Sans Mono','NanumGothic']
plt.rcParams.update({'svg.fonttype':'path','font.size':10.5})
rows=[('① 가중치 만들기','w = tf.Variable(tf.zeros(shape=(1)))\nb = tf.Variable(tf.zeros(shape=(1)))','Dense(1)이 w, b를 알아서 만들어요','self.w = 1.0\nself.b = 1.0'),
      ('② 정방향 계산','z_net = w * x_toy + b','Dense(1)이 계산해요','x * self.w + self.b'),
      ('③ 손실 계산','tf.reduce_mean(\n  tf.square(y_toy - z_net))',"compile(loss='mse')",'(1편은 손실을\n따로 계산하지 않았어요)'),
      ('④ 미분','tape.gradient(mean_cost, [w, b])','fit() 안에서 자동','backprop(): x * err'),
      ('⑤ 가중치 업데이트','optimizer.apply_gradients(...)\n(SGD, 학습률 0.1)','compile(optimizer=SGD(...))\n+ fit() 안에서 자동','self.w -= w_grad'),
      ('⑥ 반복','for step in range(200):','fit(..., epochs=200)','for i in range(epochs):')]
fig,ax=plt.subplots(figsize=(14,8.2)); ax.set_xlim(0,28); ax.set_ylim(-0.9,16.6); ax.axis('off')
cols=[(0.2,4.4,'단계',G),(4.8,9.2,'텐서플로 저수준 [코드 5-28]\n내가 직접 써요',B),(14.2,7.6,'케라스 [코드 5-29]\n케라스가 대신 해 줘요',GR),(22.0,5.8,'1편 Neuron 클래스\n(비교용)','#888888')]
for x,w,t,c in cols: ax.text(x+w/2,15.7,t,ha='center',va='center',fontsize=11.5,color=c,fontweight='bold',linespacing=1.4)
rh=2.25
for k,(st,tfc,kc,nc) in enumerate(rows):
    y=14.2-(k+1)*rh
    ax.add_patch(FancyBboxPatch((0.2,y+0.12),4.4,rh-0.3,boxstyle='round,pad=0.02,rounding_size=0.15',fc='#f4f4f4',ec='#cccccc'))
    ax.text(2.4,y+rh/2,st,ha='center',va='center',fontsize=11,color=G,fontweight='bold')
    ax.add_patch(FancyBboxPatch((4.8,y+0.12),9.2,rh-0.3,boxstyle='round,pad=0.02,rounding_size=0.15',fc=B+'12',ec=B,lw=1.3))
    ax.text(5.0,y+rh/2,tfc,ha='left',va='center',fontsize=9.3,color=G,family=M,linespacing=1.4)
    ax.add_patch(FancyBboxPatch((14.2,y+0.12),7.6,rh-0.3,boxstyle='round,pad=0.02,rounding_size=0.15',fc=GR+'14',ec=GR,lw=1.3))
    ax.text(14.4,y+rh/2,kc,ha='left',va='center',fontsize=9.6,color=G,family=M,linespacing=1.4)
    ax.add_patch(FancyBboxPatch((22.0,y+0.12),5.8,rh-0.3,boxstyle='round,pad=0.02,rounding_size=0.15',fc='#fafafa',ec='#dddddd',lw=1))
    ax.text(22.2,y+rh/2,nc,ha='left',va='center',fontsize=9,color='#777777',family=M,linespacing=1.4)
ax.text(14,-0.45,'세 방법 모두 같은 일(①~⑥)을 해요. 케라스는 그중 대부분을 Dense, compile(), fit() 안에서 대신 해 줘요.',ha='center',fontsize=10.5,color=P)
fig.savefig(f'{OUT}/5-c05-tf-vs-keras.svg',bbox_inches='tight'); fig.savefig(f'{OUT}/5-c05-tf-vs-keras.png',dpi=130,bbox_inches='tight')
