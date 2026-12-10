CELLS = [
("2-1", "라이브러리 불러오기", """import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split"""),
("2-2", "시그모이드 함수 만들기", """def sigmoid(z):
    return 1 / (1 + np.exp(-z))        # a = 1 / (1 + e^(-z))

for z in [-10, -5, -2, 0, 2, 5, 10]:
    print(z, round(sigmoid(z), 5))"""),
("2-3", "시그모이드 그래프 그리기", """z = np.linspace(-10, 10, 200)              # -10부터 10까지 숫자 200개
plt.plot(z, sigmoid(z))
plt.axhline(0.5, color='gray', linestyle='--')   # a = 0.5 가로선
plt.axvline(0, color='gray', linestyle='--')     # z = 0 세로선
plt.xlabel('z (점수)')
plt.ylabel('a (확률)')
plt.show()"""),
("2-4", "오즈와 로짓 확인하기", """p = np.array([0.2, 0.5, 0.8, 0.9, 0.99])   # 성공 확률
odds = p / (1 - p)                          # 오즈
logit = np.log(odds)                        # 로짓 = 오즈에 로그
print(np.round(odds, 2))
print(np.round(logit, 2))
print(sigmoid(logit))                       # 로짓을 시그모이드에 넣으면?"""),
("2-5", "로지스틱 손실 함수 만들기", """def logistic_loss(y, a):
    return -(y * np.log(a) + (1 - y) * np.log(1 - a))

for a in [0.99, 0.9, 0.5, 0.1, 0.01]:      # 정답이 1일 때
    print(a, round(logistic_loss(1, a), 3))"""),
("2-6", "로지스틱 손실 그래프 그리기", """a = np.linspace(0.01, 0.99, 100)
plt.plot(a, logistic_loss(1, a), label='정답 y = 1')
plt.plot(a, logistic_loss(0, a), label='정답 y = 0')
plt.xlabel('a (모델이 말한 확률)')
plt.ylabel('손실')
plt.legend()
plt.show()"""),
("2-7", "미분 결과를 숫자로 확인하기", """x_s, w_s, b_s, y_s = 2.0, 0.5, 0.0, 1      # 특성 1개짜리 샘플 하나

def loss_of_w(w):
    a = sigmoid(w * x_s + b_s)
    return logistic_loss(y_s, a)

h = 0.0001
print((loss_of_w(w_s + h) - loss_of_w(w_s)) / h)   # w를 아주 조금 바꿔서 직접 잰 기울기
a_s = sigmoid(w_s * x_s + b_s)
print(-(y_s - a_s) * x_s)                          # 공식: -(y - a)x"""),
("2-8", "종양 데이터 불러오기", """cancer = load_breast_cancer()
print(cancer.target_names)"""),
("2-9", "데이터 크기 확인하기", """print(cancer.data.shape, cancer.target.shape)"""),
("2-10", "첫 번째 샘플 보기", """print(cancer.data[0])"""),
("2-11", "박스 플롯 그리기", """plt.boxplot(cancer.data)       # 특성 30개 각각에 상자를 하나씩
plt.xlabel('특성 번호')
plt.ylabel('값')
plt.show()"""),
("2-12", "값이 큰 특성 이름 확인하기", """print(cancer.feature_names[[3, 13, 23]])"""),
("2-13", "타깃 개수 세기", """print(np.unique(cancer.target, return_counts=True))"""),
("2-14", "x와 y 저장하기", """x = cancer.data      # 입력: 569 × 30
y = cancer.target    # 타깃: 0 또는 1이 569개"""),
("2-15", "훈련 세트와 테스트 세트로 나누기", """x_train, x_test, y_train, y_test = train_test_split(
    x, y, stratify=y, test_size=0.2, random_state=1)
print(x_train.shape, x_test.shape)"""),
("2-16", "클래스 비율 확인하기", """print(np.unique(y_train, return_counts=True))
print(np.unique(y_test, return_counts=True))"""),
("2-17", "넘파이 배열의 원소별 계산", """a = np.array([2, 4, 6])
b = np.array([1, 3, 5])
print(a + b)
print(a * b)
print(np.sum(a * b))"""),
("2-18", "np.clip()으로 값 자르기", """print(np.clip(np.array([-500, -50, 0, 30]), -100, None))"""),
("2-19", "LogisticNeuron 클래스 만들기", """class LogisticNeuron:

    def __init__(self):
        self.w = None                          # 가중치: 아직 정하지 않음
        self.b = None                          # 절편: 아직 정하지 않음

    def forpass(self, x):
        z = np.sum(x * self.w) + self.b        # z = b + Σ w·x
        return z

    def backprop(self, x, err):
        w_grad = x * err                       # 가중치에 대한 그레이디언트
        b_grad = 1 * err                       # 절편에 대한 그레이디언트
        return w_grad, b_grad

    def activation(self, z):
        z = np.clip(z, -100, None)             # 안전한 np.exp() 계산을 위해
        a = 1 / (1 + np.exp(-z))               # 시그모이드
        return a

    def fit(self, x, y, epochs=100):
        self.w = np.ones(x.shape[1])           # 특성 개수만큼 1로 채운 가중치
        self.b = 0                             # 절편은 0으로 시작
        for i in range(epochs):                # 에포크 반복
            for x_i, y_i in zip(x, y):         # 샘플 하나씩
                z = self.forpass(x_i)          # ① 정방향 계산
                a = self.activation(z)         # ② 활성화 함수
                err = -(y_i - a)               # ③ 오차
                w_grad, b_grad = self.backprop(x_i, err)   # ④ 역방향 계산
                self.w -= w_grad               # ⑤ 가중치 업데이트
                self.b -= b_grad               # ⑥ 절편 업데이트

    def predict(self, x):
        z = [self.forpass(x_i) for x_i in x]   # 샘플마다 z 계산
        a = self.activation(np.array(z))       # 확률로 바꾸기
        return a > 0.5                         # 0.5 기준으로 자르기"""),
("2-20", "LogisticNeuron 훈련하고 정확도 구하기", """neuron = LogisticNeuron()
neuron.fit(x_train, y_train)
print(np.mean(neuron.predict(x_test) == y_test))"""),
("2-21", "정확도 계산을 한 단계씩 보기", """pred = neuron.predict(x_test)
print(pred[:5])
print(y_test[:5])
print(pred[:5] == y_test[:5])
print(np.sum(pred == y_test), '/', len(y_test))"""),
("2-22", "처음 가중치로 계산한 z 보기", """print(np.sum(x_train[0] * np.ones(30)) + 0)   # 가중치 1, 절편 0일 때의 z
print(sigmoid(np.sum(x_train[0])))"""),
("2-23", "번호표 섞기", """np.random.seed(0)
print(np.random.permutation(np.arange(10)))"""),
("2-24", "SingleLayer 클래스 만들기", """class SingleLayer:

    def __init__(self):
        self.w = None
        self.b = None
        self.losses = []                       # 에포크마다 손실을 기록할 리스트

    def forpass(self, x):
        z = np.sum(x * self.w) + self.b
        return z

    def backprop(self, x, err):
        w_grad = x * err
        b_grad = 1 * err
        return w_grad, b_grad

    def activation(self, z):
        z = np.clip(z, -100, None)
        a = 1 / (1 + np.exp(-z))
        return a

    def fit(self, x, y, epochs=100):
        self.w = np.ones(x.shape[1])
        self.b = 0
        for i in range(epochs):
            loss = 0
            indexes = np.random.permutation(np.arange(len(x)))   # 번호표를 섞어요
            for i in indexes:                  # 섞인 번호표 순서대로
                z = self.forpass(x[i])
                a = self.activation(z)
                err = -(y[i] - a)
                w_grad, b_grad = self.backprop(x[i], err)
                self.w -= w_grad
                self.b -= b_grad
                a = np.clip(a, 1e-10, 1 - 1e-10)                 # 안전한 로그 계산을 위해
                loss += -(y[i] * np.log(a) + (1 - y[i]) * np.log(1 - a))
            self.losses.append(loss / len(y))  # 에포크마다 평균 손실을 저장

    def predict(self, x):
        z = [self.forpass(x_i) for x_i in x]
        return np.array(z) > 0                 # z > 0 은 a > 0.5 와 같아요

    def score(self, x, y):
        return np.mean(self.predict(x) == y)   # 정확도"""),
("2-25", "SingleLayer 훈련하고 평가하기", """np.random.seed(42)                     # 섞는 순서를 고정 (결과 재현용)
layer = SingleLayer()
layer.fit(x_train, y_train)
print(layer.score(x_test, y_test))"""),
("2-26", "손실 그래프 그리기", """plt.plot(layer.losses)
plt.xlabel('에포크')
plt.ylabel('평균 손실')
plt.show()
print(round(layer.losses[0], 2), round(layer.losses[-1], 2))"""),
("2-27", "SGDClassifier로 같은 일 하기", """from sklearn.linear_model import SGDClassifier

sgd = SGDClassifier(loss='log_loss', max_iter=100, tol=1e-3, random_state=42)
sgd.fit(x_train, y_train)
print(sgd.score(x_test, y_test))"""),
("2-28", "SGDClassifier로 예측하기", """print(sgd.predict(x_test[0:10]))
print(y_test[0:10])"""),
("2-29", "직접 해 보기 ① 옛날 이름 loss='log'를 쓰면?", """try:
    SGDClassifier(loss='log').fit(x_train, y_train)
except Exception as e:
    print(type(e).__name__)"""),
("2-30", "직접 해 보기 ② 섞는 순서를 바꿔 20번 훈련하기", """scores = []
for seed in range(20):
    np.random.seed(seed)
    layer_s = SingleLayer()
    layer_s.fit(x_train, y_train)
    scores.append(layer_s.score(x_test, y_test))
print(round(min(scores), 3), round(max(scores), 3), round(np.mean(scores), 3))"""),
("2-31", "직접 해 보기 ③ 특성 크기를 맞추고 다시 20번", """mean = np.mean(x_train, axis=0)          # 특성마다 평균
std = np.std(x_train, axis=0)            # 특성마다 표준 편차
x_train_scaled = (x_train - mean) / std
x_test_scaled = (x_test - mean) / std

scores_scaled = []
for seed in range(20):
    np.random.seed(seed)
    layer_s = SingleLayer()
    layer_s.fit(x_train_scaled, y_train)
    scores_scaled.append(layer_s.score(x_test_scaled, y_test))
print(round(min(scores_scaled), 3), round(max(scores_scaled), 3), round(np.mean(scores_scaled), 3))"""),
]
