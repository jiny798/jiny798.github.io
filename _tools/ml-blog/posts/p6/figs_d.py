exec(open(__file__.replace('figs_d.py','figs_a.py')).read().split('# ---------- c01')[0])
# ---------- c15 own vs keras
rows=[('합성곱층','tf.nn.conv2d(x, conv_w, strides=1,\n  padding=\'SAME\') + conv_b',"Conv2D(10, (3, 3), padding='same',"),
      ('렐루','tf.nn.relu(c_out)',"       activation='relu')"),
      ('풀링층','tf.nn.max_pool2d(r_out, ksize=2,\n  strides=2, padding=\'VALID\')','MaxPooling2D((2, 2))'),
      ('펼치기','tf.reshape(p_out, [x.shape[0], -1])','Flatten()'),
      ('은닉층','tf.nn.relu(tf.matmul(f_out, w1) + b1)',"Dense(100, activation='relu')"),
      ('출력층','tf.matmul(a1, w2) + b2\n(소프트맥스는 손실 함수 안에서)',"Dense(10, activation='softmax')"),
      ('가중치 초기화','glorot_uniform()으로 직접','기본값이 glorot_uniform'),
      ('손실 함수','softmax_cross_entropy_with_logits()',"loss='categorical_crossentropy'"),
      ('미분과 업데이트','GradientTape + SGD (training())',"optimizer='adam' + fit()")]
fig,ax=plt.subplots(figsize=(14,9.6)); ax.set_xlim(0,28); ax.set_ylim(-0.4,19.6); ax.axis('off')
ax.text(2.4,18.9,'단계',ha='center',fontsize=11.5,color=G,fontweight='bold')
ax.text(10.2,18.9,'직접 만든 ConvolutionNetwork [코드 6-20]',ha='center',fontsize=11.5,color=B,fontweight='bold')
ax.text(21.6,18.9,'케라스 [코드 6-28], [코드 6-29]',ha='center',fontsize=11.5,color=GR,fontweight='bold')
rh=2.0
for k,(st,a,b) in enumerate(rows):
    y=18.0-(k+1)*rh
    c=GR
    rbox(ax,0.2,y+0.12,4.4,rh-0.3,'#f4f4f4','#cccccc',1.0)
    ax.text(2.4,y+rh/2,st,ha='center',va='center',fontsize=10.8,color=G,fontweight='bold')
    rbox(ax,4.8,y+0.12,10.8,rh-0.3,B+'12',B,1.2)
    ax.text(5.0,y+rh/2,a,ha='left',va='center',fontsize=9.3,color=G,family=M,linespacing=1.35)
    if k==1:
        rbox(ax,15.8,y+0.12,11.8,rh-0.3,'#ffffff','#bbbbbb',1.0); 
        ax.text(16.0,y+rh/2,"activation='relu'로 합성곱층 안에 포함 (한 줄 위)",ha='left',va='center',fontsize=9.3,color='#777777')
    else:
        rbox(ax,15.8,y+0.12,11.8,rh-0.3,GR+'12',GR,1.2)
        ax.text(16.0,y+rh/2,b if k!=0 else "Conv2D(10, (3, 3), activation='relu',\n       padding='same')",ha='left',va='center',fontsize=9.3,color=G,family=M,linespacing=1.35)
save(fig,'6-c15-own-vs-keras')

# ---------- c16 dropout
import matplotlib.patches as mp
fig,ax=plt.subplots(figsize=(13,6.2)); ax.set_xlim(-0.6,26); ax.set_ylim(-2.4,10.4); ax.axis('off')
rng=np.random.RandomState(3); off=[1,3,4,7]
def net(x0,drop,title,sub,col):
    ys_in=[1.5+i*1.0 for i in range(8)]; ys_h=[2.5+i*1.0 for i in range(6)]; ys_o=[3.5+i*1.0 for i in range(4)]
    for i,yi in enumerate(ys_in):
        for yh in ys_h:
            if drop and i in off: continue
            ax.plot([x0,x0+4],[yi,yh],color='#bbbbbb',lw=0.6,zorder=1)
    for yh in ys_h:
        for yo in ys_o: ax.plot([x0+4,x0+8],[yh,yo],color='#bbbbbb',lw=0.6,zorder=1)
    for i,yi in enumerate(ys_in):
        if drop and i in off:
            ax.add_patch(plt.Circle((x0,yi),0.3,fc='white',ec='#bbbbbb',lw=1.2,ls='--',zorder=2)); ax.text(x0,yi,'0',ha='center',va='center',fontsize=9,color='#aaaaaa',zorder=3)
            ax.plot([x0-0.35,x0+0.35],[yi-0.35,yi+0.35],color=R,lw=1.6,zorder=3); ax.plot([x0-0.35,x0+0.35],[yi+0.35,yi-0.35],color=R,lw=1.6,zorder=3)
        else:
            ax.add_patch(plt.Circle((x0,yi),0.3,fc='#b9cdf3',ec=B,lw=1.2,zorder=2))
            if drop: ax.text(x0-0.5,yi,'×2',ha='right',va='center',fontsize=12,color=O,fontweight='bold')
    for yh in ys_h: ax.add_patch(plt.Circle((x0+4,yh),0.3,fc='#b8e0c8',ec=GR,lw=1.2,zorder=2))
    for yo in ys_o: ax.add_patch(plt.Circle((x0+8,yo),0.3,fc='#efb9b9',ec=R,lw=1.2,zorder=2))
    ax.text(x0+4,9.6,title,ha='center',fontsize=16,color=col,fontweight='bold')
    ax.text(x0+4,-0.2,sub,ha='center',va='top',fontsize=13,color=G,linespacing=1.5)
    ax.text(x0,0.75,'펼친 출력',ha='center',fontsize=11.5,color=B); ax.text(x0+4,1.75,'은닉층',ha='center',fontsize=11.5,color=GR); ax.text(x0+8,2.75,'출력층',ha='center',fontsize=11.5,color=R)
net(1.8,True,'훈련할 때','미니 배치마다 무작위로 절반을 0으로 꺼요.\n살아남은 값은 2배(= 1 ÷ (1 - 0.5))로 키워요.',O)
net(15.4,False,'평가하거나 예측할 때','모든 뉴런을 그대로 써요.\n키우지도 끄지도 않아요.',GR)
ax.plot([13.0,13.0],[-1.6,9.8],color='#dddddd',lw=1.2)
save(fig,'6-c16-dropout')
print('d ok')
