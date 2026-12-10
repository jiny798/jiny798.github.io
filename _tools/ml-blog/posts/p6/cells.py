CELLS = [
("6-1", "라이브러리 불러오기", """import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib            # 그래프에서 한글이 깨지지 않게 해 줘요"""),
("6-2", "두 배열을 만들고 작은 배열 뒤집기", """x = np.array([2, 8, 3, 7, 1, 2, 0, 4, 5])   # 원소 9개인 배열
w = np.array([2, 1, 5, 3])                  # 원소 4개인 작은 배열
w_r = np.flip(w)                            # 순서를 거꾸로 뒤집기
print(w_r)
print(w[::-1])                              # 슬라이싱으로 뒤집어도 같아요"""),
("6-3", "뒤집은 배열을 옮겨 가며 곱해서 더하기", """result = []
for i in range(len(x) - len(w) + 1):        # 9 - 4 + 1 = 6번 옮겨요
    result.append(np.dot(x[i:i+4], w_r))    # 겹친 4칸끼리 곱해서 더하기
print(np.array(result))"""),
("6-4", "싸이파이로 합성곱 확인하기", """from scipy.signal import convolve
print(convolve(x, w, mode='valid'))"""),
("6-5", "뒤집지 않고 계산하기: 교차 상관", """result = []
for i in range(len(x) - len(w) + 1):
    result.append(np.dot(x[i:i+4], w))      # 뒤집지 않은 w를 그대로 써요
print(np.array(result))

from scipy.signal import correlate
print(correlate(x, w, mode='valid'))"""),
("6-6", "풀 패딩과 세임 패딩", """print(correlate(x, w, mode='full'))     # 풀 패딩: 원소를 모두 끝까지 쓰기
print(correlate(x, w, mode='same'))     # 세임 패딩: 출력 길이 = 입력 길이"""),
("6-7", "0을 직접 붙여서 풀 패딩 확인하기", """x_pad = np.pad(x, 3)                    # 양쪽 끝에 0을 3개씩 붙이기
print(x_pad)
print(correlate(x_pad, w, mode='valid'))"""),
("6-8", "두 칸씩 건너뛰기: 스트라이드 2", """result = []
for i in range(0, len(x) - len(w) + 1, 2):  # i = 0, 2, 4 (2칸씩 이동)
    result.append(np.dot(x[i:i+4], w))
print(np.array(result))"""),
("6-9", "2차원 배열의 교차 상관", """from scipy.signal import correlate2d
x2 = np.array([[1, 2, 3],
               [4, 5, 6],
               [7, 8, 9]])
w2 = np.array([[2, 0],
               [0, 0]])
print(correlate2d(x2, w2, mode='valid'))"""),
("6-10", "2차원 세임 패딩", """print(correlate2d(x2, w2, mode='same'))"""),
("6-11", "텐서플로로 합성곱 하기", """import tensorflow as tf

x_4d = x2.astype(float).reshape(1, 3, 3, 1)   # (샘플, 높이, 너비, 채널)
w_4d = w2.astype(float).reshape(2, 2, 1, 1)   # (높이, 너비, 입력 채널, 커널)
c_out = tf.nn.conv2d(x_4d, w_4d, strides=1, padding='SAME')
print(c_out.shape)
print(c_out.numpy().reshape(3, 3))            # 보기 좋게 3×3으로"""),
("6-12", "채널이 여러 개인 합성곱", """np.random.seed(42)
# 입력: 샘플 2개, 3×3 크기, 채널 3개 (빨강, 초록, 파랑)
x_rgb = np.random.randint(0, 5, size=(2, 3, 3, 3)).astype(float)
# 커널: 2×2 크기, 입력 채널 3개, 커널 5개
w_rgb = np.random.randint(0, 3, size=(2, 2, 3, 5)).astype(float)
c_rgb = tf.nn.conv2d(x_rgb, w_rgb, strides=1, padding='VALID')
print(c_rgb.shape)

print(c_rgb[0, 0, 0, 0].numpy())        # 0번 샘플, 왼쪽 위, 0번 커널의 결과
patch = x_rgb[0, 0:2, 0:2, :]           # 0번 샘플의 왼쪽 위 2×2×3 조각
print(np.sum(patch * w_rgb[:, :, :, 0]))   # 직접 곱해서 모두 더하기"""),
("6-13", "최대 풀링 직접 해 보기", """x_p = np.arange(1, 17).reshape(4, 4)        # 1~16을 4×4로
print(x_p)
pooled = np.zeros((2, 2))
for i in range(2):                          # 위에서 아래로 2칸씩
    for j in range(2):                      # 왼쪽에서 오른쪽으로 2칸씩
        window = x_p[i*2:i*2+2, j*2:j*2+2]  # 2×2 칸 잘라 내기
        pooled[i, j] = np.max(window)       # 그중 가장 큰 값
print(pooled)"""),
("6-14", "텐서플로로 최대 풀링, 평균 풀링 하기", """x_p4 = x_p.astype(float).reshape(1, 4, 4, 1)   # (샘플, 높이, 너비, 채널)
p_max = tf.nn.max_pool2d(x_p4, ksize=2, strides=2, padding='VALID')
p_avg = tf.nn.avg_pool2d(x_p4, ksize=2, strides=2, padding='VALID')
print(p_max.numpy().reshape(2, 2))
print(p_avg.numpy().reshape(2, 2))"""),
("6-15", "렐루 함수 만들기", """def relu(x):
    return np.maximum(x, 0)                 # 0보다 작으면 0, 아니면 그대로

r_x = np.array([-1, 2, -3, 4, -5])
print(relu(r_x))
print(tf.nn.relu(r_x).numpy())              # 텐서플로의 렐루
print((r_x > 0).astype(int))                # 렐루의 미분: 양수면 1, 아니면 0"""),
("6-16", "자동 미분 복습: 세제곱 함수 미분하기", """x_g = tf.Variable(np.array([1.0, 2.0, 3.0]))
with tf.GradientTape() as tape:             # 블록 안의 계산을 기록해요
    y_g = x_g ** 3 + 2 * x_g + 5
print(tape.gradient(y_g, x_g).numpy())      # 3x² + 2에 1, 2, 3을 넣은 값"""),
("6-17", "출력이 여러 개일 때 tape.gradient()", """with tf.GradientTape() as tape:
    s = tf.nn.softmax(x_g)                  # 합이 항상 1인 출력 3개
print(s.numpy(), s.numpy().sum())
print(tape.gradient(s, x_g).numpy())        # 출력 3개의 '합'을 미분한 값"""),
("6-18", "소프트맥스와 크로스 엔트로피를 한 번에", """logits = tf.constant([[2.0, 1.0, 0.1]])  # 소프트맥스 전의 z (로짓)
target = tf.constant([[1.0, 0.0, 0.0]])  # 원-핫 타깃: 정답은 0번 클래스
loss = tf.nn.softmax_cross_entropy_with_logits(target, logits)
print(loss.numpy())

prob = tf.nn.softmax(logits).numpy()     # 5편 방식: 소프트맥스 먼저
print(np.round(prob, 3), -np.log(prob[0, 0]))"""),
("6-19", "글로럿 초기화의 범위 확인하기", """g = tf.initializers.glorot_uniform(seed=42)
conv_w0 = g((3, 3, 1, 10)).numpy()          # 합성곱 커널 10개
w1_0 = g((1960, 100)).numpy()               # 은닉층 가중치
print(conv_w0.min(), conv_w0.max(), np.sqrt(6 / (9 + 90)))
print(w1_0.min(), w1_0.max(), np.sqrt(6 / (1960 + 100)))"""),
("6-20", "ConvolutionNetwork 클래스 만들기", """class ConvolutionNetwork:

    def __init__(self, n_kernels=10, units=10, batch_size=32,
                 learning_rate=0.1):
        self.n_kernels = n_kernels    # 합성곱 커널 개수
        self.units = units            # 은닉층의 뉴런 개수
        self.batch_size = batch_size  # 미니 배치 크기
        self.lr = learning_rate       # 학습률
        self.optimizer = None         # 가중치를 고쳐 줄 옵티마이저
        self.conv_w = None            # 합성곱층의 커널
        self.conv_b = None            # 합성곱층의 절편
        self.w1 = None                # 은닉층의 가중치와 절편
        self.b1 = None
        self.w2 = None                # 출력층의 가중치와 절편
        self.b2 = None
        self.losses = []              # 에포크마다 훈련 손실
        self.val_losses = []          # 에포크마다 검증 손실

    def forpass(self, x):
        # ① 합성곱: 3×3 커널, 세임 패딩 → (m, 28, 28, n_kernels)
        c_out = tf.nn.conv2d(x, self.conv_w, strides=1,
                             padding='SAME') + self.conv_b
        r_out = tf.nn.relu(c_out)                     # ② 렐루
        # ③ 2×2 최대 풀링 → (m, 14, 14, n_kernels)
        p_out = tf.nn.max_pool2d(r_out, ksize=2, strides=2,
                                 padding='VALID')
        f_out = tf.reshape(p_out, [x.shape[0], -1])  # ④ 펼치기
        z1 = tf.matmul(f_out, self.w1) + self.b1     # ⑤ 은닉층
        a1 = tf.nn.relu(z1)
        z2 = tf.matmul(a1, self.w2) + self.b2        # ⑥ 출력층
        return z2                                    # 소프트맥스 전의 값

    def init_weights(self, n_classes):
        g = tf.initializers.glorot_uniform()         # 글로럿 초기화
        self.conv_w = tf.Variable(g((3, 3, 1, self.n_kernels)))
        self.conv_b = tf.Variable(tf.zeros(self.n_kernels))
        n_features = 14 * 14 * self.n_kernels        # 펼친 특성 개수
        self.w1 = tf.Variable(g((n_features, self.units)))
        self.b1 = tf.Variable(tf.zeros(self.units))
        self.w2 = tf.Variable(g((self.units, n_classes)))
        self.b2 = tf.Variable(tf.zeros(n_classes))

    def fit(self, x, y, epochs=10, x_val=None, y_val=None):
        self.init_weights(y.shape[1])                # 출력 = 클래스 개수
        self.optimizer = tf.optimizers.SGD(learning_rate=self.lr)
        for i in range(epochs):
            batch_losses = []
            for x_batch, y_batch in self.gen_batch(x, y):
                batch_losses.append(self.training(x_batch, y_batch))
            self.losses.append(float(np.mean(batch_losses)))
            self.val_losses.append(self.get_loss(x_val, y_val))
            print('에포크', i + 1, '손실', round(self.losses[-1], 3),
                  '검증 손실', round(self.val_losses[-1], 3))

    def gen_batch(self, x, y):
        length = len(x)
        bins = length // self.batch_size
        if length % self.batch_size:
            bins += 1
        indexes = np.random.permutation(np.arange(len(x)))   # 순서 섞기
        x = x[indexes]
        y = y[indexes]
        for i in range(bins):
            start = self.batch_size * i
            end = self.batch_size * (i + 1)
            yield x[start:end], y[start:end]

    def training(self, x, y):
        weights = [self.conv_w, self.conv_b, self.w1, self.b1,
                   self.w2, self.b2]
        with tf.GradientTape() as tape:              # 계산 과정을 기록
            z = self.forpass(x)
            loss = tf.nn.softmax_cross_entropy_with_logits(y, z)
            loss = tf.reduce_mean(loss)              # 미니 배치의 평균 손실
        grads = tape.gradient(loss, weights)         # 6개의 그레이디언트
        self.optimizer.apply_gradients(zip(grads, weights))   # 업데이트
        return float(loss)

    def predict(self, x):
        z = self.forpass(x)
        return np.argmax(z.numpy(), axis=1)          # 가장 큰 z의 위치

    def score(self, x, y):
        return np.mean(self.predict(x) == np.argmax(y, axis=1))

    def get_loss(self, x, y):
        z = self.forpass(x)
        loss = tf.nn.softmax_cross_entropy_with_logits(y, z)
        return float(tf.reduce_mean(loss))"""),
("6-21", "패션 MNIST 불러와서 나누기", """from sklearn.model_selection import train_test_split
(x_train_all, y_train_all), (x_test, y_test) = \\
    tf.keras.datasets.fashion_mnist.load_data()
x_train, x_val, y_train, y_val = train_test_split(
    x_train_all, y_train_all, stratify=y_train_all,
    test_size=0.2, random_state=42)
print(x_train.shape, x_val.shape)"""),
("6-22", "타깃을 원-핫 인코딩하기", """y_train_encoded = tf.keras.utils.to_categorical(y_train)
y_val_encoded = tf.keras.utils.to_categorical(y_val)
y_train_encoded = y_train_encoded.astype(np.float32)   # 32비트 실수로
y_val_encoded = y_val_encoded.astype(np.float32)
print(y_train_encoded.shape, y_train_encoded.dtype)"""),
("6-23", "펼치지 않고 4차원으로 바꾸기", """x_train = x_train.reshape(-1, 28, 28, 1)     # (샘플, 높이, 너비, 채널)
x_val = x_val.reshape(-1, 28, 28, 1)
x_train = x_train.astype(np.float32) / 255   # 0~1로 정규화
x_val = x_val.astype(np.float32) / 255
print(x_train.shape, x_val.shape, x_train.dtype)"""),
("6-24", "직접 만든 합성곱 신경망 훈련하기", """tf.keras.utils.set_random_seed(42)           # 결과를 고정하는 시드
cn = ConvolutionNetwork(n_kernels=10, units=100, batch_size=128,
                        learning_rate=0.01)
cn.fit(x_train, y_train_encoded,
       x_val=x_val, y_val=y_val_encoded, epochs=20)"""),
("6-25", "손실 그래프 그리기", """plt.plot(cn.losses)
plt.plot(cn.val_losses)
plt.ylabel('loss')
plt.xlabel('epoch')
plt.legend(['train_loss', 'val_loss'])
plt.show()"""),
("6-26", "검증 세트 정확도 확인하기", """print(cn.score(x_val, y_val_encoded))"""),
("6-27", "커널과 특성 맵 들여다보기", """plt.imshow(x_val[0, :, :, 0], cmap='gray')   # 살펴볼 검증 이미지
plt.show()

kernels = cn.conv_w.numpy()                    # (3, 3, 1, 10)
c_one = tf.nn.conv2d(x_val[:1], cn.conv_w, strides=1, padding='SAME')
f_map = tf.nn.relu(c_one + cn.conv_b).numpy()  # (1, 28, 28, 10)
fig, axs = plt.subplots(2, 10, figsize=(12, 3))
for i in range(10):
    axs[0, i].imshow(kernels[:, :, 0, i], cmap='gray')   # 위: 커널
    axs[1, i].imshow(f_map[0, :, :, i], cmap='gray')     # 아래: 특성 맵
    axs[0, i].axis('off')
    axs[1, i].axis('off')
plt.show()"""),
("6-28", "케라스로 합성곱 신경망 만들기", """from tensorflow.keras import Sequential, Input
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense

tf.keras.utils.set_random_seed(42)
conv1 = Sequential()
conv1.add(Input(shape=(28, 28, 1)))                # 입력 이미지의 크기
conv1.add(Conv2D(10, (3, 3), activation='relu',
                 padding='same'))                  # 합성곱층 + 렐루
conv1.add(MaxPooling2D((2, 2)))                    # 풀링층
conv1.add(Flatten())                               # 펼치기
conv1.add(Dense(100, activation='relu'))           # 은닉층
conv1.add(Dense(10, activation='softmax'))         # 출력층
conv1.summary()"""),
("6-29", "컴파일하고 훈련하기", """conv1.compile(optimizer='adam', loss='categorical_crossentropy',
              metrics=['accuracy'])
history = conv1.fit(x_train, y_train_encoded, epochs=20, verbose=0,
                    validation_data=(x_val, y_val_encoded))
h = history.history
for i in [0, 4, 9, 14, 19]:                # 1, 5, 10, 15, 20번째 에포크
    print(i + 1, 'loss', round(h['loss'][i], 4),
          'val_loss', round(h['val_loss'][i], 4),
          'val_accuracy', round(h['val_accuracy'][i], 4))"""),
("6-30", "손실과 정확도 그래프 그리기", """plt.plot(history.history['loss'])
plt.plot(history.history['val_loss'])
plt.ylabel('loss')
plt.xlabel('epoch')
plt.legend(['train_loss', 'val_loss'])
plt.show()

plt.plot(history.history['accuracy'])
plt.plot(history.history['val_accuracy'])
plt.ylabel('accuracy')
plt.xlabel('epoch')
plt.legend(['train_accuracy', 'val_accuracy'])
plt.show()"""),
("6-31", "검증 세트로 평가하기", """loss, accuracy = conv1.evaluate(x_val, y_val_encoded, verbose=0)
print(accuracy)"""),
("6-32", "드롭아웃 층이 하는 일 보기", """from tensorflow.keras.layers import Dropout

tf.keras.utils.set_random_seed(42)
drop = Dropout(0.5)                            # 50%를 0으로 만드는 층
ones = np.ones((1, 10), dtype=np.float32)      # 1이 10개인 입력
print(drop(ones, training=True).numpy())       # 훈련할 때
print(drop(ones, training=False).numpy())      # 평가, 예측할 때"""),
("6-33", "드롭아웃을 넣은 합성곱 신경망 만들기", """tf.keras.utils.set_random_seed(42)
conv2 = Sequential()
conv2.add(Input(shape=(28, 28, 1)))
conv2.add(Conv2D(10, (3, 3), activation='relu', padding='same'))
conv2.add(MaxPooling2D((2, 2)))
conv2.add(Flatten())
conv2.add(Dropout(0.5))                        # 펼친 출력의 절반을 끄기
conv2.add(Dense(100, activation='relu'))
conv2.add(Dense(10, activation='softmax'))
conv2.summary()"""),
("6-34", "드롭아웃 모델 훈련하기", """conv2.compile(optimizer='adam', loss='categorical_crossentropy',
              metrics=['accuracy'])
history = conv2.fit(x_train, y_train_encoded, epochs=20, verbose=0,
                    validation_data=(x_val, y_val_encoded))
h = history.history
for i in [0, 4, 9, 14, 19]:
    print(i + 1, 'loss', round(h['loss'][i], 4),
          'val_loss', round(h['val_loss'][i], 4),
          'val_accuracy', round(h['val_accuracy'][i], 4))"""),
("6-35", "드롭아웃 모델의 그래프 그리기", """plt.plot(history.history['loss'])
plt.plot(history.history['val_loss'])
plt.ylabel('loss')
plt.xlabel('epoch')
plt.legend(['train_loss', 'val_loss'])
plt.show()

plt.plot(history.history['accuracy'])
plt.plot(history.history['val_accuracy'])
plt.ylabel('accuracy')
plt.xlabel('epoch')
plt.legend(['train_accuracy', 'val_accuracy'])
plt.show()"""),
("6-36", "드롭아웃 모델 평가하기", """loss, accuracy = conv2.evaluate(x_val, y_val_encoded, verbose=0)
print(accuracy)"""),
("6-37", "직접 해 보기 ① 테스트 세트로 마지막 평가하기", """x_test_4d = x_test.reshape(-1, 28, 28, 1).astype(np.float32) / 255
y_test_encoded = tf.keras.utils.to_categorical(y_test)
print(conv2.evaluate(x_test_4d, y_test_encoded, verbose=0)[1])"""),
("6-38", "직접 해 보기 ② 커널을 32개로 늘리기", """tf.keras.utils.set_random_seed(42)
conv3 = Sequential()
conv3.add(Input(shape=(28, 28, 1)))
conv3.add(Conv2D(32, (3, 3), activation='relu',
                 padding='same'))                  # 커널 10개 → 32개
conv3.add(MaxPooling2D((2, 2)))
conv3.add(Flatten())
conv3.add(Dropout(0.5))
conv3.add(Dense(100, activation='relu'))
conv3.add(Dense(10, activation='softmax'))
conv3.compile(optimizer='adam', loss='categorical_crossentropy',
              metrics=['accuracy'])
conv3.fit(x_train, y_train_encoded, epochs=20, verbose=0)
print(conv3.count_params())
print(conv3.evaluate(x_val, y_val_encoded, verbose=0)[1])"""),
]
