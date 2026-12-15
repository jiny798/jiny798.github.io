CELLS = [
("5-1", "라이브러리 불러오기", """import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib            # 그래프에서 한글이 깨지지 않게 해 줘요"""),
("5-2", "시그모이드 출력의 합 확인하기", """a_left = np.array([0.9, 0.8, 0.7])    # 스포츠카 사진: 시그모이드 출력 (자동차, 비행기, 로켓)
a_right = np.array([0.5, 0.2, 0.1])   # 오래된 자동차 사진
print(a_left.sum(), a_right.sum())"""),
("5-3", "시그모이드 이전의 값 z 되돌리기", """z_left = -np.log(1 / a_left - 1)     # 시그모이드를 거꾸로 풀면 z = -ln(1/a - 1)
z_right = -np.log(1 / a_right - 1)
print(np.round(z_left, 2))
print(np.round(z_right, 2))"""),
("5-4", "소프트맥스를 한 단계씩 계산하기", """exp_left = np.exp(z_left)               # ① 각 z를 e^z로 바꾸기
print(np.round(exp_left, 2))
print(np.round(exp_left.sum(), 2))      # ② 모두 더하기
print(np.round(exp_left / exp_left.sum(), 2))   # ③ 합으로 나누기"""),
("5-5", "softmax() 함수 만들기", """def softmax(z):
    exp_z = np.exp(z)
    return exp_z / np.sum(exp_z)

print(np.round(softmax(z_left), 2))
print(np.round(softmax(z_right), 2))
print(softmax(z_right).sum())"""),
("5-6", "크로스 엔트로피 손실 계산하기", """y_car = np.array([1, 0, 0])            # 정답: 자동차 (정답 자리만 1)
a = softmax(z_right)
loss = -np.sum(y_car * np.log(a))       # 크로스 엔트로피
print(round(loss, 2))
print(round(-np.log(a[0]), 2))          # 정답 클래스 확률의 -log"""),
("5-7", "정답 확률에 따른 손실 그려 보기", """for p in [0.9, 0.5, 0.1]:
    print(p, round(-np.log(p), 2))

p = np.linspace(0.01, 1, 100)
plt.plot(p, -np.log(p))
plt.xlabel('정답 클래스에 준 확률')
plt.ylabel('손실 (-log)')
plt.show()"""),
("5-8", "미분 공식 확인하기: 유도한 식", """z = np.array([1.0, 0.5, -0.5])        # 출력층의 선형 출력
y = np.array([0, 1, 0])               # 정답: 두 번째 클래스
a = softmax(z)
print(np.round(a, 4))
print(np.round(-(y - a), 4))          # 유도한 미분 공식 -(y - a)"""),
("5-9", "미분 공식 확인하기: 직접 재기", """def ce_loss(z):
    return -np.sum(y * np.log(softmax(z)))

h = 1e-6
num_grad = []
for i in range(3):
    z_h = z.copy()
    z_h[i] += h                       # z의 i번째 값만 아주 조금 키우기
    num_grad.append((ce_loss(z_h) - ce_loss(z)) / h)
print(np.round(num_grad, 4))"""),
("5-10", "행렬에서 소프트맥스 계산하기", """z = np.array([[0.9, 0.8, 0.7],
              [0.5, 0.2, 0.1]])        # (샘플 2개, 클래스 3개)
exp_z = np.exp(z)
print(np.round(exp_z, 2))
print(np.round(np.sum(exp_z, axis=1), 2))                    # 행(샘플)마다 합
print(np.round(exp_z / np.sum(exp_z, axis=1).reshape(-1, 1), 2))"""),
("5-11", "MultiClassNetwork 클래스 만들기", """class MultiClassNetwork:

    def __init__(self, units=10, batch_size=32, learning_rate=0.1, l1=0, l2=0):
        self.units = units            # 은닉층의 뉴런 개수
        self.batch_size = batch_size  # 미니 배치 크기
        self.w1 = None                # 은닉층의 가중치 W1, (특성 수, units)
        self.b1 = None                # 은닉층의 절편 b1
        self.w2 = None                # 출력층의 가중치 W2, (units, 클래스 수)
        self.b2 = None                # 출력층의 절편 b2, 클래스마다 1개
        self.a1 = None                # 은닉층의 출력 A1
        self.losses = []              # 훈련 손실
        self.val_losses = []          # 검증 손실
        self.lr = learning_rate       # 학습률
        self.l1 = l1                  # L1 규제의 강도
        self.l2 = l2                  # L2 규제의 강도

    def forpass(self, x):
        z1 = np.dot(x, self.w1) + self.b1        # 은닉층 점수 (m, units)
        self.a1 = self.sigmoid(z1)               # 은닉층 출력 (m, units)
        z2 = np.dot(self.a1, self.w2) + self.b2  # 출력층 점수 (m, 클래스 수)
        return z2

    def backprop(self, x, err):
        m = len(x)
        w2_grad = np.dot(self.a1.T, err) / m
        b2_grad = np.sum(err, axis=0) / m        # 클래스마다 따로 더해요 (axis=0)
        err_to_hidden = np.dot(err, self.w2.T) * self.a1 * (1 - self.a1)
        w1_grad = np.dot(x.T, err_to_hidden) / m
        b1_grad = np.sum(err_to_hidden, axis=0) / m
        return w1_grad, b1_grad, w2_grad, b2_grad

    def sigmoid(self, z):
        z = np.clip(z, -100, None)               # np.exp()가 넘치지 않게
        return 1 / (1 + np.exp(-z))

    def softmax(self, z):
        z = np.clip(z, -100, None)
        exp_z = np.exp(z)
        return exp_z / np.sum(exp_z, axis=1).reshape(-1, 1)   # 행마다 합으로 나누기

    def init_weights(self, n_features, n_classes):
        self.w1 = np.random.normal(0, 1, (n_features, self.units))
        self.b1 = np.zeros(self.units)
        self.w2 = np.random.normal(0, 1, (self.units, n_classes))
        self.b2 = np.zeros(n_classes)

    def fit(self, x, y, epochs=100, x_val=None, y_val=None):
        np.random.seed(42)
        self.init_weights(x.shape[1], y.shape[1])   # y.shape[1]이 클래스 수
        for i in range(epochs):
            loss = 0
            print('.', end='')                      # 에포크마다 점 하나
            for x_batch, y_batch in self.gen_batch(x, y):
                a = self.training(x_batch, y_batch)
                a = np.clip(a, 1e-10, 1 - 1e-10)
                loss += np.sum(-y_batch * np.log(a))   # 크로스 엔트로피 손실
            self.losses.append((loss + self.reg_loss()) / len(x))
            self.update_val_loss(x_val, y_val)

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
        m = len(x)
        z = self.forpass(x)
        a = self.softmax(z)                       # 출력층은 소프트맥스
        err = -(y - a)                            # 오차 = 확률 - 정답(원-핫)
        w1_grad, b1_grad, w2_grad, b2_grad = self.backprop(x, err)
        w1_grad += (self.l1 * np.sign(self.w1) + self.l2 * self.w1) / m
        w2_grad += (self.l1 * np.sign(self.w2) + self.l2 * self.w2) / m
        self.w1 -= self.lr * w1_grad
        self.b1 -= self.lr * b1_grad
        self.w2 -= self.lr * w2_grad
        self.b2 -= self.lr * b2_grad
        return a

    def predict(self, x):
        z = self.forpass(x)
        return np.argmax(z, axis=1)               # 가장 큰 값의 위치 = 예측 클래스

    def score(self, x, y):
        return np.mean(self.predict(x) == np.argmax(y, axis=1))

    def reg_loss(self):
        return self.l1 * (np.sum(np.abs(self.w1)) + np.sum(np.abs(self.w2))) + \\
               self.l2 / 2 * (np.sum(self.w1 ** 2) + np.sum(self.w2 ** 2))

    def update_val_loss(self, x_val, y_val):
        z = self.forpass(x_val)
        a = self.softmax(z)
        a = np.clip(a, 1e-10, 1 - 1e-10)
        val_loss = np.sum(-y_val * np.log(a))
        self.val_losses.append((val_loss + self.reg_loss()) / len(y_val))"""),
("5-12", "텐서플로 불러오기", """import tensorflow as tf
print(tf.__version__)"""),
("5-13", "패션 MNIST 불러오기", """(x_train_all, y_train_all), (x_test, y_test) = tf.keras.datasets.fashion_mnist.load_data()"""),
("5-14", "데이터 크기 확인하기", """print(x_train_all.shape, y_train_all.shape)
print(x_test.shape, y_test.shape)"""),
("5-15", "첫 번째 이미지 그려 보기", """plt.imshow(x_train_all[0], cmap='gray')
plt.show()
print(x_train_all[0][10, 10:18])      # 인덱스 10인 줄의 픽셀 값 8개"""),
("5-16", "타깃과 클래스 이름 확인하기", """print(y_train_all[:10])
class_names = ['티셔츠/윗도리', '바지', '스웨터', '드레스', '코트',
               '샌들', '셔츠', '스니커즈', '가방', '앵클부츠']
print(class_names[y_train_all[0]])"""),
("5-17", "클래스별 개수 세기", """print(np.bincount(y_train_all))"""),
("5-18", "훈련 세트와 검증 세트 나누기", """from sklearn.model_selection import train_test_split
x_train, x_val, y_train, y_val = train_test_split(x_train_all, y_train_all,
    stratify=y_train_all, test_size=0.2, random_state=1)
print(x_train.shape, x_val.shape)     # 이미지가 몇 장씩 나뉘었나
print(np.bincount(y_train))           # 훈련 세트의 클래스별 개수
print(np.bincount(y_val))             # 검증 세트의 클래스별 개수"""),
("5-19", "정규화하고 1줄로 펼치기", """x_train = x_train / 255               # 0~255 → 0~1
x_val = x_val / 255
x_train = x_train.reshape(-1, 784)    # 28×28 → 784
x_val = x_val.reshape(-1, 784)
print(x_train.shape, x_val.shape)"""),
("5-20", "to_categorical() 연습하기", """print(tf.keras.utils.to_categorical([0, 1, 3]))"""),
("5-21", "타깃을 원-핫 인코딩하기", """y_train_encoded = tf.keras.utils.to_categorical(y_train)
y_val_encoded = tf.keras.utils.to_categorical(y_val)
print(y_train_encoded.shape, y_val_encoded.shape)
print(y_train[0], y_train_encoded[0])"""),
("5-22", "직접 만든 신경망 훈련하기", """fc = MultiClassNetwork(units=100, batch_size=256)
fc.fit(x_train, y_train_encoded,
       x_val=x_val, y_val=y_val_encoded, epochs=40)"""),
("5-23", "손실 그래프 그리기", """plt.plot(fc.losses)
plt.plot(fc.val_losses)
plt.ylabel('loss')
plt.xlabel('epoch')
plt.legend(['train_loss', 'val_loss'])
plt.show()
print(round(fc.losses[-1], 2), round(fc.val_losses[-1], 2))"""),
("5-24", "검증 세트 정확도 확인하기", """print(fc.score(x_val, y_val_encoded))"""),
("5-25", "클래스별 정확도 확인하기", """pred = fc.predict(x_val)                        # 검증 샘플 12,000개의 예측 클래스 (0~9)
class_acc = []                                  # 클래스별 정확도를 모을 리스트
for i in range(10):                             # 클래스 0번부터 9번까지 하나씩
    mask = (y_val == i)                         # 정답이 i번 클래스인 자리만 True
    class_acc.append(np.mean(pred[mask] == i))  # 그 샘플들 중 i번으로 맞힌 비율
    print(class_names[i], round(class_acc[i], 2))

plt.barh(class_names, class_acc)                # 클래스별 정확도를 가로 막대로
plt.xlabel('검증 정확도')
plt.show()"""),
("5-26", "미니 배치를 32로 줄여 보기", """fc32 = MultiClassNetwork(units=100, batch_size=32)
fc32.fit(x_train, y_train_encoded,
         x_val=x_val, y_val=y_val_encoded, epochs=40)
print()
print(fc32.score(x_val, y_val_encoded))"""),
("5-27", "연습용 데이터 만들기", """x_toy = np.linspace(0, 1, 100)         # 입력 100개
y_toy = 3 * x_toy + 2                   # 정답: 기울기 3, 절편 2인 직선"""),
("5-28", "텐서플로 저수준 기능으로 선형 회귀 만들기", """w = tf.Variable(tf.zeros(shape=(1)))    # ① 가중치 w를 0으로 시작
b = tf.Variable(tf.zeros(shape=(1)))    # ① 절편 b도 0으로 시작
optimizer = tf.optimizers.SGD(learning_rate=0.1)   # ⑤ 고치는 방법(학습률 0.1)

for step in range(200):                 # ⑥ 200번 반복
    with tf.GradientTape() as tape:     # 블록 안의 계산을 기록해 둬요
        z_net = w * x_toy + b           # ② 정방향 계산
        mean_cost = tf.reduce_mean(tf.square(y_toy - z_net))   # ③ 손실
    grads = tape.gradient(mean_cost, [w, b])          # ④ 미분
    optimizer.apply_gradients(zip(grads, [w, b]))     # ⑤ 업데이트
print(w.numpy(), b.numpy())"""),
("5-29", "케라스로 같은 선형 회귀 만들기", """tf.keras.utils.set_random_seed(42)            # 결과를 고정하는 시드
toy_model = tf.keras.models.Sequential()      # 층을 쌓을 빈 모델
toy_model.add(tf.keras.Input(shape=(1,)))     # 입력: 특성 1개
toy_model.add(tf.keras.layers.Dense(1))       # ①② w, b 만들기 + 정방향 계산
toy_model.compile(
    optimizer=tf.keras.optimizers.SGD(learning_rate=0.1),   # ⑤ 고치는 방법
    loss='mse')                                             # ③ 손실
# ④⑤⑥ 미분, 업데이트, 200번 반복은 fit()이 알아서 해요
toy_model.fit(x_toy.reshape(-1, 1), y_toy, epochs=200, verbose=0)
w_k, b_k = toy_model.layers[0].get_weights()  # Dense 층의 w, b 꺼내기
print(w_k.ravel(), b_k)"""),
("5-30", "케라스로 다중 분류 신경망 만들기", """from tensorflow.keras import Sequential, Input
from tensorflow.keras.layers import Dense

tf.keras.utils.set_random_seed(42)            # 결과를 고정하려고 시드 설정
model = Sequential()
model.add(Input(shape=(784,)))                 # 입력 데이터의 크기
model.add(Dense(100, activation='sigmoid'))    # 은닉층
model.add(Dense(10, activation='softmax'))     # 출력층
model.summary()"""),
("5-31", "최적화 알고리즘과 손실 함수 정하기", """model.compile(optimizer='sgd', loss='categorical_crossentropy',
              metrics=['accuracy'])"""),
("5-32", "케라스 모델 훈련하기", """history = model.fit(x_train, y_train_encoded, epochs=40, verbose=0,
                    validation_data=(x_val, y_val_encoded))
for epoch in [1, 2, 39, 40]:
    i = epoch - 1
    print(epoch,
          'loss', round(history.history['loss'][i], 4),
          'accuracy', round(history.history['accuracy'][i], 4),
          'val_loss', round(history.history['val_loss'][i], 4),
          'val_accuracy', round(history.history['val_accuracy'][i], 4))"""),
("5-33", "기록된 값 확인하기", """print(history.history.keys())"""),
("5-34", "손실과 정확도 그래프 그리기", """plt.plot(history.history['loss'])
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
("5-35", "검증 세트로 평가하기", """loss, accuracy = model.evaluate(x_val, y_val_encoded, verbose=0)
print(accuracy)"""),
("5-36", "예측 확률 확인하기", """proba = model.predict(x_val[:3], verbose=0)
print(np.round(proba, 3))
print(np.argmax(proba, axis=1), y_val[:3])"""),
("5-37", "직접 해 보기 ① 학습률을 0.01로 낮추기", """fc_lr = MultiClassNetwork(units=100, batch_size=32, learning_rate=0.01)
fc_lr.fit(x_train, y_train_encoded,
          x_val=x_val, y_val=y_val_encoded, epochs=40)
print()
print(fc_lr.score(x_val, y_val_encoded))"""),
("5-38", "직접 해 보기 ② 케라스로 은닉층 하나 더 쌓기", """tf.keras.utils.set_random_seed(42)
model2 = Sequential()
model2.add(Input(shape=(784,)))
model2.add(Dense(100, activation='sigmoid'))   # 은닉층 1
model2.add(Dense(100, activation='sigmoid'))   # 은닉층 2 (한 줄 추가!)
model2.add(Dense(10, activation='softmax'))
model2.compile(optimizer='sgd', loss='categorical_crossentropy', metrics=['accuracy'])
model2.fit(x_train, y_train_encoded, epochs=40, verbose=0)
print(model2.evaluate(x_val, y_val_encoded, verbose=0)[1])"""),
]
