CELLS = [
("4-1", "라이브러리 불러오고 데이터 나누기", """import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

cancer = load_breast_cancer()
x = cancer.data
y = cancer.target
x_train_all, x_test, y_train_all, y_test = train_test_split(
    x, y, stratify=y, test_size=0.2, random_state=1)
x_train, x_val, y_train, y_val = train_test_split(
    x_train_all, y_train_all, stratify=y_train_all, test_size=0.2, random_state=1)
print(x_train.shape, x_val.shape)"""),
("4-2", "StandardScaler로 표준화하기", """from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
scaler.fit(x_train)                         # 훈련 세트의 평균과 표준 편차를 익혀요
x_train_scaled = scaler.transform(x_train)  # 훈련 세트를 변환해요
x_val_scaled = scaler.transform(x_val)      # 검증 세트도 훈련 세트 기준으로 변환해요
print(np.round(x_train_scaled.mean(axis=0)[:3], 3))
print(np.round(x_train_scaled.std(axis=0)[:3], 3))"""),
("4-3", "for문과 행렬 곱셈의 속도 비교하기", """import time

w = np.ones(30)                                   # 가중치 30개 (모두 1)

start = time.perf_counter()
for _ in range(1000):                             # 1,000번 반복해서 시간을 재요
    z_loop = [np.sum(x_i * w) for x_i in x_train_scaled]
loop_time = (time.perf_counter() - start) / 1000

start = time.perf_counter()
for _ in range(1000):
    z_dot = np.dot(x_train_scaled, w)
dot_time = (time.perf_counter() - start) / 1000

print(np.allclose(z_loop, z_dot))                 # 두 방법의 결과가 같은지
print(f'for문: {loop_time * 1000:.4f}ms, np.dot: {dot_time * 1000:.4f}ms')
print(f'약 {loop_time / dot_time:.0f}배 빨라요')"""),
("4-4", "원소별 곱셈과 점 곱", """x_ex = np.array([2, 1, 3])
w_ex = np.array([0.5, -1, 2])
print(x_ex * w_ex)            # 원소별 곱셈
print(np.sum(x_ex * w_ex))    # 모두 더하면 점 곱
print(np.dot(x_ex, w_ex))     # np.dot()은 이 두 단계를 한 번에"""),
("4-5", "행렬 곱셈으로 모든 샘플 한 번에 계산하기", """w_col = np.ones((30, 1))                  # 가중치를 (30, 1) 열 벡터로
z_all = np.dot(x_train_scaled, w_col)     # (364, 30)·(30, 1)
print(z_all.shape)
print(np.round(z_all[:3], 3))             # 앞 샘플 3개의 z"""),
("4-6", "브로드캐스팅으로 절편 더하기", """z_small = np.array([[1], [2], [3]])
print(z_small + 10)"""),
("4-7", "전치 해 보기", """a_ex = np.array([[1, 2, 3],
                 [4, 5, 6]])
print(a_ex.shape, a_ex.T.shape)
print(a_ex.T)"""),
("4-8", "그레이디언트를 행렬 곱셈으로 구하기", """err_ex = np.full((364, 1), 0.5)              # 샘플마다 오차가 0.5라고 해 볼게요
g = np.dot(x_train_scaled.T, err_ex) / 364    # (30, 364)·(364, 1) → (30, 1)
print(g.shape)"""),
("4-9", "크기가 다른 배열을 빼면 생기는 일", """a_zero = np.zeros((364, 1))
print(y_train.shape)
print((y_train - a_zero).shape)                  # 1차원 - 열 벡터
print((y_train.reshape(-1, 1) - a_zero).shape)   # 열 벡터 - 열 벡터"""),
("4-10", "배치 경사 하강법 SingleLayer 클래스", """class SingleLayer:

    def __init__(self, learning_rate=0.1, l1=0, l2=0):
        self.w = None                     # 가중치
        self.b = None                     # 절편
        self.losses = []                  # 훈련 손실
        self.val_losses = []              # 검증 손실
        self.w_history = []               # 가중치 기록
        self.lr = learning_rate           # 학습률
        self.l1 = l1                      # L1 규제의 강도
        self.l2 = l2                      # L2 규제의 강도

    def forpass(self, x):
        z = np.dot(x, self.w) + self.b    # 모든 샘플의 z를 한 번에: XW + b
        return z

    def backprop(self, x, err):
        m = len(x)                        # 샘플 수
        w_grad = np.dot(x.T, err) / m     # 가중치의 평균 그레이디언트: XᵀE / m
        b_grad = np.sum(err) / m          # 절편의 평균 그레이디언트: 오차의 평균
        return w_grad, b_grad

    def activation(self, z):
        z = np.clip(z, -100, None)        # 안전한 np.exp() 계산을 위해
        a = 1 / (1 + np.exp(-z))          # 시그모이드
        return a

    def fit(self, x, y, epochs=100, x_val=None, y_val=None):
        y = y.reshape(-1, 1)              # 타깃을 (m, 1) 열 벡터로
        y_val = y_val.reshape(-1, 1)      # 검증 타깃도 열 벡터로
        m = len(x)                        # 샘플 수
        self.w = np.ones((x.shape[1], 1)) # 가중치를 (특성 수, 1) 크기로 초기화
        self.b = 0
        self.w_history.append(self.w.copy())
        for i in range(epochs):           # 샘플을 하나씩 도는 for문이 없어요
            z = self.forpass(x)           # 정방향 계산 (전체 샘플)
            a = self.activation(z)
            err = -(y - a)                # 오차 (m, 1)
            w_grad, b_grad = self.backprop(x, err)
            w_grad += (self.l1 * np.sign(self.w) + self.l2 * self.w) / m
            self.w -= self.lr * w_grad    # 가중치 업데이트
            self.b -= self.lr * b_grad    # 절편도 학습률을 곱해 업데이트
            self.w_history.append(self.w.copy())
            a = np.clip(a, 1e-10, 1 - 1e-10)
            loss = np.sum(-(y * np.log(a) + (1 - y) * np.log(1 - a)))
            self.losses.append((loss + self.reg_loss()) / m)
            self.update_val_loss(x_val, y_val)

    def predict(self, x):
        z = self.forpass(x)
        return z > 0                      # (m, 1) 크기의 True/False

    def score(self, x, y):
        return np.mean(self.predict(x) == y.reshape(-1, 1))

    def reg_loss(self):
        return self.l1 * np.sum(np.abs(self.w)) + self.l2 / 2 * np.sum(self.w ** 2)

    def update_val_loss(self, x_val, y_val):
        z = self.forpass(x_val)
        a = self.activation(z)
        a = np.clip(a, 1e-10, 1 - 1e-10)
        val_loss = np.sum(-(y_val * np.log(a) + (1 - y_val) * np.log(1 - a)))
        self.val_losses.append((val_loss + self.reg_loss()) / len(y_val))"""),
("4-11", "SingleLayer 훈련하기", """single_layer = SingleLayer(l2=0.01)
single_layer.fit(x_train_scaled, y_train,
                 x_val=x_val_scaled, y_val=y_val, epochs=10000)
print(single_layer.score(x_val_scaled, y_val))
print(round(single_layer.losses[99], 3))      # 100번째 에포크의 훈련 손실"""),
("4-12", "SingleLayer의 손실 그래프 그리기", """plt.ylim(0, 0.3)
plt.plot(single_layer.losses)
plt.plot(single_layer.val_losses)
plt.ylabel('loss')
plt.xlabel('epoch')
plt.legend(['train_loss', 'val_loss'])
plt.show()

best = np.argmin(single_layer.val_losses)     # 검증 손실이 가장 낮은 에포크
print(best + 1, round(single_layer.val_losses[best], 3))"""),
("4-13", "가중치가 움직인 길 그리기", """w2 = []
w3 = []
for w_h in single_layer.w_history:
    w2.append(w_h[2])
    w3.append(w_h[3])
plt.plot(w2, w3)
plt.plot(w2[-1], w3[-1], 'ro')
plt.xlabel('w[2]')
plt.ylabel('w[3]')
plt.show()"""),
("4-14", "작은 2층 신경망의 정방향 계산", """X = np.array([[1., 2., 0.],      # 샘플 1
              [0., 1., 3.],      # 샘플 2
              [2., 0., 1.]])     # 샘플 3
Y = np.array([[1.], [0.], [1.]]) # 정답
W1 = np.array([[ 0.5, -0.3],     # 1번 특성 → 뉴런 A, 뉴런 B
               [ 0.2,  0.4],     # 2번 특성 → 뉴런 A, 뉴런 B
               [-0.1,  0.6]])    # 3번 특성 → 뉴런 A, 뉴런 B
b1 = np.array([0., 0.])
W2 = np.array([[1.0], [-1.0]])   # 뉴런 A, 뉴런 B → 출력
b2 = 0.
sigmoid = lambda z: 1 / (1 + np.exp(-z))

Z1 = np.dot(X, W1) + b1     # (3, 3)·(3, 2) = (3, 2)
A1 = sigmoid(Z1)
Z2 = np.dot(A1, W2) + b2    # (3, 2)·(2, 1) = (3, 1)
A2 = sigmoid(Z2)
print(np.round(Z1, 3))
print(np.round(A1, 3))
print(np.round(Z2, 3))
print(np.round(A2, 3))"""),
("4-15", "활성화 함수 없이 층을 쌓으면", """no_act = np.dot(np.dot(X, W1), W2)    # (XW1)W2: 활성화 함수 없이 두 층
one_layer = np.dot(X, np.dot(W1, W2))  # X(W1W2): 행렬 하나짜리 층
print(np.dot(W1, W2).shape)
print(np.allclose(no_act, one_layer))"""),
("4-16", "역전파 ①② 출력층의 그레이디언트", """err = -(Y - A2)                # ① 오차 = 예측 확률 - 정답
w2_grad = np.dot(A1.T, err)    # ② (2, 3)·(3, 1) = (2, 1)
b2_grad = np.sum(err)
print(np.round(err, 3))
print(np.round(w2_grad, 3))
print(round(b2_grad, 3))"""),
("4-17", "역전파 ③④ 오차를 은닉층으로 보내기", """err_to_hidden = np.dot(err, W2.T) * A1 * (1 - A1)   # (3, 2)
print(np.round(np.dot(err, W2.T), 3))      # ③ W2만큼 나눠 준 오차
print(np.round(A1 * (1 - A1), 3))          # ④ 시그모이드의 기울기
print(np.round(err_to_hidden, 3))          # ③과 ④를 같은 자리끼리 곱한 값"""),
("4-18", "역전파 ⑤ 은닉층의 그레이디언트", """w1_grad = np.dot(X.T, err_to_hidden)   # (3, 3)·(3, 2) = (3, 2)
b1_grad = np.sum(err_to_hidden, axis=0)
print(np.round(w1_grad, 4))
print(np.round(b1_grad, 4))"""),
("4-19", "수치 미분으로 역전파 검산하기", """def total_loss(W1_):
    A1_ = sigmoid(np.dot(X, W1_) + b1)
    A2_ = sigmoid(np.dot(A1_, W2) + b2)
    return np.sum(-(Y * np.log(A2_) + (1 - Y) * np.log(1 - A2_)))

eps = 1e-6
num_grad = np.zeros_like(W1)
for i in range(W1.shape[0]):
    for j in range(W1.shape[1]):
        W_plus = W1.copy();  W_plus[i, j] += eps     # 한 칸만 아주 조금 키우고
        W_minus = W1.copy(); W_minus[i, j] -= eps    # 아주 조금 줄여서
        num_grad[i, j] = (total_loss(W_plus) - total_loss(W_minus)) / (2 * eps)
print(np.round(num_grad, 4))
print(np.max(np.abs(num_grad - w1_grad)))     # 역전파 결과와의 가장 큰 차이"""),
("4-20", "한 번 업데이트하고 손실 비교하기", """m_ex = len(X)
W1_new = W1 - 0.1 * w1_grad / m_ex
W2_new = W2 - 0.1 * w2_grad / m_ex
b1_new = b1 - 0.1 * b1_grad / m_ex
b2_new = b2 - 0.1 * b2_grad / m_ex

def loss_of(W1_, b1_, W2_, b2_):
    A2_ = sigmoid(np.dot(sigmoid(np.dot(X, W1_) + b1_), W2_) + b2_)
    return np.sum(-(Y * np.log(A2_) + (1 - Y) * np.log(1 - A2_)))

print(round(loss_of(W1, b1, W2, b2), 3))
print(round(loss_of(W1_new, b1_new, W2_new, b2_new), 3))"""),
("4-21", "DualLayer 클래스 만들기", """class DualLayer(SingleLayer):
    # SingleLayer를 상속해요. activation(), predict(), score(),
    # update_val_loss()는 SingleLayer의 것을 그대로 물려받아 써요.

    def __init__(self, units=10, learning_rate=0.1, l1=0, l2=0):
        self.units = units          # 은닉층의 뉴런 개수 (기본 10개)
        self.w1 = None              # 은닉층의 가중치 W1, (특성 수, units)
        self.b1 = None              # 은닉층의 절편 b1, 뉴런마다 1개
        self.w2 = None              # 출력층의 가중치 W2, (units, 1)
        self.b2 = None              # 출력층의 절편 b2, 숫자 1개
        self.a1 = None              # 은닉층의 출력 A1 (역전파에서 다시 쓰려고 저장)
        self.losses = []            # 에포크마다의 훈련 손실
        self.val_losses = []        # 에포크마다의 검증 손실
        self.lr = learning_rate     # 학습률: 가중치를 한 번에 고치는 보폭
        self.l1 = l1                # L1 규제의 강도 (0이면 L1 규제 없음)
        self.l2 = l2                # L2 규제의 강도 (0이면 L2 규제 없음)

    def forpass(self, x):
        # 정방향 계산: X → Z1 → A1 → Z2
        # 은닉층 점수 Z1 = X·W1 + b1  →  (m, 30)·(30, 10) = (m, 10)
        z1 = np.dot(x, self.w1) + self.b1
        # 은닉층 출력 A1 = 시그모이드(Z1), 크기는 그대로 (m, 10)
        self.a1 = self.activation(z1)
        # 출력층 점수 Z2 = A1·W2 + b2  →  (m, 10)·(10, 1) = (m, 1)
        z2 = np.dot(self.a1, self.w2) + self.b2
        return z2                   # 출력층의 시그모이드는 training()에서 적용해요

    def backprop(self, x, err):
        # 역방향 계산. err는 출력층의 오차 -(Y - A2) = 예측 확률 - 정답, (m, 1)
        m = len(x)                  # 샘플 수. 그레이디언트를 평균 내려고 나눠요
        # [출력층] 입력(A1)ᵀ · 오차  →  (10, m)·(m, 1) = (10, 1), W2와 같은 크기
        w2_grad = np.dot(self.a1.T, err) / m
        # 출력층 절편: 입력이 늘 1인 가중치라서 오차를 모두 더하면 돼요
        b2_grad = np.sum(err) / m
        # [오차를 은닉층으로] 오차 · W2ᵀ: 뉴런마다 W2만큼 책임을 나눠 줘요 → (m, 10)
        # * A1 * (1 - A1): 시그모이드를 거꾸로 통과해요 (같은 자리끼리 곱하기)
        err_to_hidden = np.dot(err, self.w2.T) * self.a1 * (1 - self.a1)
        # [은닉층] 입력(X)ᵀ · 도착한 오차  →  (30, m)·(m, 10) = (30, 10), W1과 같은 크기
        w1_grad = np.dot(x.T, err_to_hidden) / m
        # 은닉층 절편: 도착한 오차를 뉴런마다 세로(샘플 방향)로 더해요 → (10,)
        b1_grad = np.sum(err_to_hidden, axis=0) / m
        return w1_grad, b1_grad, w2_grad, b2_grad

    def init_weights(self, n_features):
        # 가중치를 모두 1로 시작해요 (파트 8에서 무작위 초기화로 바꿔요)
        self.w1 = np.ones((n_features, self.units))  # (특성 수, 은닉 뉴런 수)
        self.b1 = np.zeros(self.units)               # 은닉 뉴런 수만큼 0
        self.w2 = np.ones((self.units, 1))           # (은닉 뉴런 수, 1)
        self.b2 = 0                                  # 출력층 절편

    def fit(self, x, y, epochs=100, x_val=None, y_val=None):
        y = y.reshape(-1, 1)            # 정답을 (m, 1) 열 벡터로 (A2와 크기를 맞춰요)
        y_val = y_val.reshape(-1, 1)    # 검증 세트의 정답도 열 벡터로
        m = len(x)                      # 훈련 샘플 수
        self.init_weights(x.shape[1])   # x.shape[1]은 특성 수 (30)
        for i in range(epochs):         # 에포크마다 훈련 세트 전체로 한 번씩 고쳐요
            # 정방향 → 역방향 → 가중치 업데이트를 하고, 예측 확률 A2를 돌려받아요
            a = self.training(x, y, m)
            # log(0)이 되지 않게 0과 1에 딱 붙은 값을 살짝 잘라요
            a = np.clip(a, 1e-10, 1 - 1e-10)
            # 로지스틱 손실을 샘플마다 구해서 모두 더해요
            loss = np.sum(-(y * np.log(a) + (1 - y) * np.log(1 - a)))
            # 규제 손실을 더하고 샘플 수로 나눠 평균 손실을 기록해요
            self.losses.append((loss + self.reg_loss()) / m)
            # 같은 방법으로 검증 세트의 손실도 기록해요
            self.update_val_loss(x_val, y_val)

    def training(self, x, y, m):
        z = self.forpass(x)             # 정방향 계산: 출력층 점수 Z2, (m, 1)
        a = self.activation(z)          # A2 = 시그모이드(Z2): 예측 확률, (m, 1)
        err = -(y - a)                  # 오차 = 예측 확률 - 정답
        # 오차를 거꾸로 전달해서 네 가지 그레이디언트를 구해요
        w1_grad, b1_grad, w2_grad, b2_grad = self.backprop(x, err)
        # 규제 항의 미분값을 더해요 (l1, l2가 0이면 아무것도 더해지지 않아요)
        # 손실을 m으로 나눠 평균을 냈으니 규제 미분값도 m으로 나눠요
        # 절편은 모델의 복잡도와 상관이 없어서 규제하지 않아요
        w1_grad += (self.l1 * np.sign(self.w1) + self.l2 * self.w1) / m
        w2_grad += (self.l1 * np.sign(self.w2) + self.l2 * self.w2) / m
        # 경사 하강법: 그레이디언트의 반대 방향으로 학습률만큼 고쳐요
        self.w1 -= self.lr * w1_grad
        self.b1 -= self.lr * b1_grad
        self.w2 -= self.lr * w2_grad
        self.b2 -= self.lr * b2_grad
        return a                        # 손실 계산에 쓰려고 A2를 돌려줘요

    def reg_loss(self):
        # 규제 손실: L1은 가중치 절댓값의 합, L2는 가중치 제곱의 합의 절반
        # W1과 W2를 모두 규제하고, 절편은 규제하지 않아요
        return self.l1 * (np.sum(np.abs(self.w1)) + np.sum(np.abs(self.w2))) + \\
               self.l2 / 2 * (np.sum(self.w1 ** 2) + np.sum(self.w2 ** 2))"""),
("4-22", "DualLayer 훈련하기", """dual_layer = DualLayer(l2=0.01)
dual_layer.fit(x_train_scaled, y_train,
               x_val=x_val_scaled, y_val=y_val, epochs=20000)
print(dual_layer.score(x_val_scaled, y_val))"""),
("4-23", "DualLayer의 손실 그래프 그리기", """plt.ylim(0, 0.3)
plt.plot(dual_layer.losses)
plt.plot(dual_layer.val_losses)
plt.ylabel('loss')
plt.xlabel('epoch')
plt.legend(['train_loss', 'val_loss'])
plt.show()

below = np.argmax(np.array(dual_layer.losses) < 0.1)   # 처음으로 0.1 아래로 내려간 곳
print(below + 1)"""),
("4-24", "은닉층 뉴런 10개의 가중치 들여다보기", """print(np.round(dual_layer.w1[:3, :4], 4))     # 앞 특성 3개 × 앞 뉴런 4개
same = np.allclose(dual_layer.w1, dual_layer.w1[:, [0]])
print(same)                                    # 10개 열이 모두 첫 번째 열과 같은지"""),
("4-25", "무작위로 초기화하는 RandomInitNetwork", """class RandomInitNetwork(DualLayer):

    def init_weights(self, n_features):
        np.random.seed(42)                                          # 결과를 재현하려고 고정
        self.w1 = np.random.normal(0, 1, (n_features, self.units))  # (특성 수, 은닉 뉴런 수)
        self.b1 = np.zeros(self.units)                              # 은닉 뉴런 수만큼 0
        self.w2 = np.random.normal(0, 1, (self.units, 1))           # (은닉 뉴런 수, 1)
        self.b2 = 0"""),
("4-26", "RandomInitNetwork 훈련하기", """random_init_net = RandomInitNetwork(l2=0.01)
random_init_net.fit(x_train_scaled, y_train,
                    x_val=x_val_scaled, y_val=y_val, epochs=500)
print(random_init_net.score(x_val_scaled, y_val))"""),
("4-27", "두 초기화 방법의 손실 비교하기", """plt.plot(dual_layer.losses[:500], color='gray', label='모두 1로 초기화')
plt.plot(random_init_net.losses, color='green', label='무작위로 초기화')
plt.ylim(0, 1.0)
plt.ylabel('loss')
plt.xlabel('epoch')
plt.legend()
plt.show()

print(round(dual_layer.losses[0], 2), round(dual_layer.losses[499], 2))
print(round(random_init_net.losses[0], 2), round(random_init_net.losses[499], 2))"""),
("4-28", "미니 배치 MinibatchNetwork 클래스", """class MinibatchNetwork(RandomInitNetwork):

    def __init__(self, units=10, batch_size=32, learning_rate=0.1, l1=0, l2=0):
        super().__init__(units, learning_rate, l1, l2)   # 나머지는 부모에게 맡겨요
        self.batch_size = batch_size                     # 미니 배치 크기

    def fit(self, x, y, epochs=100, x_val=None, y_val=None):
        y_val = y_val.reshape(-1, 1)          # 검증 타깃을 열 벡터로
        self.init_weights(x.shape[1])         # 가중치를 무작위로 초기화
        np.random.seed(42)                    # 섞는 순서를 재현하려고 고정
        for i in range(epochs):
            loss = 0                          # 에포크마다 손실을 0부터 누적
            for x_batch, y_batch in self.gen_batch(x, y):   # 미니 배치를 하나씩
                y_batch = y_batch.reshape(-1, 1)
                m = len(x_batch)              # 이번 미니 배치의 샘플 수
                a = self.training(x_batch, y_batch, m)
                a = np.clip(a, 1e-10, 1 - 1e-10)
                loss += np.sum(-(y_batch * np.log(a) + (1 - y_batch) * np.log(1 - a)))
            self.losses.append((loss + self.reg_loss()) / len(x))
            self.update_val_loss(x_val, y_val)

    def gen_batch(self, x, y):
        length = len(x)
        bins = length // self.batch_size      # 미니 배치 개수 (몫)
        if length % self.batch_size:
            bins += 1                         # 나머지가 있으면 하나 더
        indexes = np.random.permutation(np.arange(len(x)))  # 순서를 섞어요
        x = x[indexes]
        y = y[indexes]
        for i in range(bins):
            start = self.batch_size * i
            end = self.batch_size * (i + 1)
            yield x[start:end], y[start:end]  # batch_size만큼 잘라서 하나씩 건네요"""),
("4-29", "제너레이터가 건네주는 미니 배치 확인하기", """demo = MinibatchNetwork(batch_size=32)
sizes = [len(x_b) for x_b, y_b in demo.gen_batch(x_train_scaled, y_train)]
print(len(sizes))
print(sizes)"""),
("4-30", "batch_size 32로 훈련하기", """minibatch_32 = MinibatchNetwork(l2=0.01, batch_size=32)
minibatch_32.fit(x_train_scaled, y_train,
                 x_val=x_val_scaled, y_val=y_val, epochs=500)
print(minibatch_32.score(x_val_scaled, y_val))"""),
("4-31", "batch_size 128로 훈련하기", """minibatch_128 = MinibatchNetwork(l2=0.01, batch_size=128)
minibatch_128.fit(x_train_scaled, y_train,
                  x_val=x_val_scaled, y_val=y_val, epochs=500)
print(minibatch_128.score(x_val_scaled, y_val))"""),
("4-32", "배치와 미니 배치의 훈련 손실 비교하기", """plt.plot(random_init_net.losses, label='배치 (364개)')
plt.plot(minibatch_128.losses, label='미니 배치 128')
plt.plot(minibatch_32.losses, label='미니 배치 32')
plt.ylim(0, 0.5)
plt.ylabel('train loss')
plt.xlabel('epoch')
plt.legend()
plt.show()

for name, net in [('배치', random_init_net), ('128', minibatch_128), ('32', minibatch_32)]:
    first = np.argmax(np.array(net.losses) < 0.15) + 1     # 처음으로 0.15 아래
    print(name, first, round(net.losses[-1], 3))"""),
("4-33", "훈련 손실과 검증 손실 함께 보기", """fig, axs = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, net, title in [(axs[0], minibatch_32, 'batch_size=32'),
                       (axs[1], minibatch_128, 'batch_size=128')]:
    ax.plot(net.losses, label='train_loss')
    ax.plot(net.val_losses, label='val_loss')
    ax.set_title(title)
    ax.set_xlabel('epoch')
    ax.legend()
axs[0].set_ylim(0, 0.3)
axs[0].set_ylabel('loss')
plt.show()

best = np.argmin(minibatch_32.val_losses)
print(best + 1, round(minibatch_32.val_losses[best], 3))"""),
("4-34", "사이킷런 MLPClassifier로 훈련하기", """from sklearn.neural_network import MLPClassifier

mlp = MLPClassifier(hidden_layer_sizes=(10, ), activation='logistic',
                    solver='sgd', alpha=0.01, batch_size=32,
                    learning_rate_init=0.1, max_iter=500, random_state=42)
mlp.fit(x_train_scaled, y_train)
print(mlp.score(x_val_scaled, y_val))
print(mlp.n_iter_)                     # 실제로 훈련한 에포크 수"""),
("4-35", "직접 해 보기 ① batch_size 64로 바꾸기", """minibatch_64 = MinibatchNetwork(l2=0.01, batch_size=64)
minibatch_64.fit(x_train_scaled, y_train,
                 x_val=x_val_scaled, y_val=y_val, epochs=500)
print(minibatch_64.score(x_val_scaled, y_val))
print(np.argmax(np.array(minibatch_64.losses) < 0.15) + 1, round(minibatch_64.losses[-1], 3))"""),
("4-36", "직접 해 보기 ② random_state 바꿔 보기", """for seed in [0, 1, 2, 3, 42]:
    mlp_s = MLPClassifier(hidden_layer_sizes=(10, ), activation='logistic',
                          solver='sgd', alpha=0.01, batch_size=32,
                          learning_rate_init=0.1, max_iter=500, random_state=seed)
    mlp_s.fit(x_train_scaled, y_train)
    print(seed, round(mlp_s.score(x_val_scaled, y_val), 3), mlp_s.n_iter_)"""),
]
