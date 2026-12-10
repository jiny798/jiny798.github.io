CELLS = [
("3-1", "라이브러리 불러오기", """import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import SGDClassifier"""),
("3-2", "데이터 불러와서 훈련 세트와 테스트 세트로 나누기", """cancer = load_breast_cancer()
x = cancer.data
y = cancer.target
x_train_all, x_test, y_train_all, y_test = train_test_split(
    x, y, stratify=y, test_size=0.2, random_state=1)
print(x_train_all.shape, x_test.shape)"""),
("3-3", "SGDClassifier로 훈련하고 테스트 세트로 평가하기", """sgd = SGDClassifier(loss='log_loss', random_state=42)
sgd.fit(x_train_all, y_train_all)
print(sgd.score(x_test, y_test))"""),
("3-4", "테스트 세트 점수를 보며 설정 고르기 (따라 하면 안 되는 방법)", """for loss in ['log_loss', 'hinge']:
    for alpha in [0.0001, 0.001, 0.01]:
        sgd = SGDClassifier(loss=loss, alpha=alpha, random_state=42)
        sgd.fit(x_train_all, y_train_all)
        print(loss, alpha, round(sgd.score(x_test, y_test), 4))"""),
("3-5", "훈련 세트를 다시 나눠 검증 세트 만들기", """x_train, x_val, y_train, y_val = train_test_split(
    x_train_all, y_train_all, stratify=y_train_all, test_size=0.2, random_state=1)
print(len(x_train), len(x_val))"""),
("3-6", "검증 세트로 평가하기", """sgd = SGDClassifier(loss='log_loss', random_state=42)
sgd.fit(x_train, y_train)
print(sgd.score(x_val, y_val))"""),
("3-7", "나누는 방법에 따라 검증 점수가 얼마나 흔들릴까", """for rs in range(5):
    xt, xv, yt, yv = train_test_split(
        x_train_all, y_train_all, stratify=y_train_all, test_size=0.2, random_state=rs)
    sgd = SGDClassifier(loss='log_loss', random_state=42)
    sgd.fit(xt, yt)
    print(rs, round(sgd.score(xv, yv), 3))"""),
("3-8", "두 특성의 스케일 비교하기", """print(cancer.feature_names[[2, 3]])
print(x_train[:, 2].min(), x_train[:, 2].max())   # mean perimeter의 최솟값, 최댓값
print(x_train[:, 3].min(), x_train[:, 3].max())   # mean area의 최솟값, 최댓값

plt.boxplot(x_train[:, 2:4])
plt.xticks([1, 2], ['mean perimeter', 'mean area'])
plt.ylabel('값')
plt.show()"""),
("3-9", "SingleLayer 클래스 만들기 (3편 완성판)", """class SingleLayer:

    def __init__(self, learning_rate=0.1, l1=0, l2=0):
        self.w = None
        self.b = None
        self.losses = []                       # 훈련 세트의 손실
        self.val_losses = []                   # 검증 세트의 손실 (파트 6)
        self.w_history = []                    # 가중치의 변화 (파트 3)
        self.lr = learning_rate                # 학습률 (파트 3)
        self.l1 = l1                           # L1 규제의 강도 (파트 7)
        self.l2 = l2                           # L2 규제의 강도 (파트 7)

    def forpass(self, x):
        z = np.sum(x * self.w) + self.b        # 직선 방정식을 계산
        return z

    def backprop(self, x, err):
        w_grad = x * err                       # 가중치에 대한 그레이디언트
        b_grad = 1 * err                       # 절편에 대한 그레이디언트
        return w_grad, b_grad

    def activation(self, z):
        z = np.clip(z, -100, None)             # 안전한 np.exp() 계산을 위해
        a = 1 / (1 + np.exp(-z))               # 시그모이드 계산
        return a

    def fit(self, x, y, epochs=100, x_val=None, y_val=None):
        self.w = np.ones(x.shape[1])           # 가중치를 초기화
        self.b = 0                             # 절편을 초기화
        self.w_history.append(self.w.copy())   # 처음 가중치를 기록
        np.random.seed(42)                     # 섞는 순서를 고정
        for i in range(epochs):                # epochs만큼 반복
            loss = 0
            indexes = np.random.permutation(np.arange(len(x)))   # 인덱스를 섞는다
            for i in indexes:                  # 모든 샘플에 대해 반복
                z = self.forpass(x[i])         # 정방향 계산
                a = self.activation(z)         # 활성화 함수 적용
                err = -(y[i] - a)              # 오차 계산
                w_grad, b_grad = self.backprop(x[i], err)                 # 역방향 계산
                w_grad += self.l1 * np.sign(self.w) + self.l2 * self.w   # 규제 (파트 7)
                self.w -= self.lr * w_grad     # 가중치 업데이트 (학습률 적용)
                self.b -= b_grad               # 절편 업데이트
                self.w_history.append(self.w.copy())                      # 가중치를 기록
                a = np.clip(a, 1e-10, 1 - 1e-10)                          # 안전한 로그 계산을 위해
                loss += -(y[i] * np.log(a) + (1 - y[i]) * np.log(1 - a))
            self.losses.append(loss / len(y) + self.reg_loss())   # 평균 손실을 저장
            self.update_val_loss(x_val, y_val)                    # 검증 손실을 계산 (파트 6)

    def predict(self, x):
        z = [self.forpass(x_i) for x_i in x]   # 정방향 계산
        return np.array(z) > 0                 # 계단 함수 적용

    def score(self, x, y):
        return np.mean(self.predict(x) == y)   # 정확도

    def reg_loss(self):                        # 규제 손실 (파트 7)
        return self.l1 * np.sum(np.abs(self.w)) + self.l2 / 2 * np.sum(self.w ** 2)

    def update_val_loss(self, x_val, y_val):   # 검증 손실 (파트 6)
        if x_val is None:
            return
        val_loss = 0
        for i in range(len(x_val)):
            z = self.forpass(x_val[i])         # 정방향 계산
            a = self.activation(z)             # 활성화 함수 적용
            a = np.clip(a, 1e-10, 1 - 1e-10)
            val_loss += -(y_val[i] * np.log(a) + (1 - y_val[i]) * np.log(1 - a))
        self.val_losses.append(val_loss / len(y_val) + self.reg_loss())"""),
("3-10", "스케일을 조정하지 않고 훈련하기", """layer1 = SingleLayer()
layer1.fit(x_train, y_train)
print(layer1.score(x_val, y_val))"""),
("3-11", "가중치가 움직인 길 그리기", """w2 = []
w3 = []
for w in layer1.w_history:
    w2.append(w[2])                            # mean perimeter의 가중치
    w3.append(w[3])                            # mean area의 가중치
plt.plot(w2, w3)
plt.plot(w2[-1], w3[-1], 'ro')                 # 최종 가중치는 빨간 점
plt.xlabel('w[2] (mean perimeter)')
plt.ylabel('w[3] (mean area)')
plt.show()"""),
("3-12", "넘파이로 표준화하기", """train_mean = np.mean(x_train, axis=0)          # 특성마다 평균 (30개)
train_std = np.std(x_train, axis=0)            # 특성마다 표준 편차 (30개)
x_train_scaled = (x_train - train_mean) / train_std

print('평균, 표준 편차의 크기:', train_mean.shape, train_std.shape)

# 30개 특성 중 2번, 3번 열(mean perimeter, mean area)만 골라서 확인해요
print('두 특성의 평균:', np.round(train_mean[2:4], 1))
print('두 특성의 표준 편차:', np.round(train_std[2:4], 1))
print('표준화 전 앞의 3명:')
print(np.round(x_train[:3, 2:4], 1))
print('표준화 후 앞의 3명:')
print(np.round(x_train_scaled[:3, 2:4], 2))
print('표준화 후 평균:', np.round(x_train_scaled[:, 2:4].mean(axis=0), 3))
print('표준화 후 표준 편차:', np.round(x_train_scaled[:, 2:4].std(axis=0), 3))"""),
("3-13", "표준화한 데이터로 훈련하고 가중치 그리기", """layer2 = SingleLayer()
layer2.fit(x_train_scaled, y_train)
w2 = []
w3 = []
for w in layer2.w_history:
    w2.append(w[2])
    w3.append(w[3])
plt.plot(w2, w3)
plt.plot(w2[-1], w3[-1], 'ro')
plt.xlabel('w[2] (mean perimeter)')
plt.ylabel('w[3] (mean area)')
plt.show()"""),
("3-14", "첫 번째 함정: 검증 세트를 변환하지 않고 평가하기", """print(layer2.score(x_val, y_val))"""),
("3-15", "두 번째 함정: 검증 세트를 자기 평균으로 표준화하기", """val_mean = np.mean(x_val, axis=0)
val_std = np.std(x_val, axis=0)
x_val_wrong = (x_val - val_mean) / val_std
print(layer2.score(x_val_wrong, y_val))"""),
("3-16", "훈련 세트와 검증 세트의 통계값 비교하기", """print('훈련 평균', np.round(train_mean[:2], 2), '표준 편차', np.round(train_std[:2], 2))
print('검증 평균', np.round(val_mean[:2], 2), '표준 편차', np.round(val_std[:2], 2))"""),
("3-17", "올바르게 검증 세트 표준화하기", """x_val_scaled = (x_val - train_mean) / train_std   # 훈련 세트의 평균과 표준 편차로!
print(layer2.score(x_val_scaled, y_val))"""),
("3-18", "훈련 손실과 검증 손실 함께 그리기", """layer3 = SingleLayer()
layer3.fit(x_train_scaled, y_train, x_val=x_val_scaled, y_val=y_val)

plt.ylim(0, 0.15)
plt.plot(layer3.losses, label='train_loss')
plt.plot(layer3.val_losses, label='val_loss')
plt.xlabel('에포크')
plt.ylabel('손실')
plt.legend()
plt.show()

best = np.argmin(layer3.val_losses)            # 검증 손실이 가장 낮은 위치 (0부터 셈)
print(best + 1, round(layer3.val_losses[best], 3))
print(round(np.mean(layer3.losses[-20:]), 3), round(np.mean(layer3.val_losses[-20:]), 3))"""),
("3-19", "조기 종료: 10 에포크만 훈련하기", """layer4 = SingleLayer()
layer4.fit(x_train_scaled, y_train, epochs=10)
print(layer4.score(x_val_scaled, y_val))"""),
("3-20", "직접 해 보기: 에포크를 바꿔 가며 검증 정확도 재기", """for epochs in [5, 10, 15, 20, 30, 50, 100]:
    lyr = SingleLayer()
    lyr.fit(x_train_scaled, y_train, epochs=epochs)
    print(epochs, round(lyr.score(x_val_scaled, y_val), 3))"""),
("3-21", "L1 규제 강도 바꿔 보기", """l1_list = [0.0001, 0.001, 0.01]
fig, axes = plt.subplots(3, 2, figsize=(10, 10))   # 3행 2열로 그래프 6개를 한 번에

for row, l1 in enumerate(l1_list):
    lyr = SingleLayer(l1=l1)
    lyr.fit(x_train_scaled, y_train, x_val=x_val_scaled, y_val=y_val)

    axes[row, 0].plot(lyr.losses, label='train_loss')     # 왼쪽: 학습 곡선
    axes[row, 0].plot(lyr.val_losses, label='val_loss')
    axes[row, 0].set_title(f'학습 곡선 (l1={l1})')
    axes[row, 0].set_ylim(0, 0.3)
    axes[row, 0].legend()

    axes[row, 1].plot(lyr.w, 'bo')                        # 오른쪽: 가중치 30개
    axes[row, 1].set_title(f'가중치 (l1={l1})')
    axes[row, 1].set_ylim(-4, 4)

plt.tight_layout()
plt.show()"""),
("3-22", "L1 규제 0.001로 훈련하기", """layer5 = SingleLayer(l1=0.001)
layer5.fit(x_train_scaled, y_train, epochs=20)
print(layer5.score(x_val_scaled, y_val))"""),
("3-23", "L2 규제 강도 바꿔 보기", """l2_list = [0.0001, 0.001, 0.01]
fig, axes = plt.subplots(3, 2, figsize=(10, 10))

for row, l2 in enumerate(l2_list):
    lyr = SingleLayer(l2=l2)
    lyr.fit(x_train_scaled, y_train, x_val=x_val_scaled, y_val=y_val)

    axes[row, 0].plot(lyr.losses, label='train_loss')
    axes[row, 0].plot(lyr.val_losses, label='val_loss')
    axes[row, 0].set_title(f'학습 곡선 (l2={l2})')
    axes[row, 0].set_ylim(0, 0.3)
    axes[row, 0].legend()

    axes[row, 1].plot(lyr.w, 'bo')
    axes[row, 1].set_title(f'가중치 (l2={l2})')
    axes[row, 1].set_ylim(-4, 4)

plt.tight_layout()
plt.show()"""),
("3-24", "규제에 따른 마지막 20 에포크의 평균 손실 비교하기", """settings = [('규제 없음', 0, 0), ('l1=0.01', 0.01, 0), ('l2=0.001', 0, 0.001), ('l2=0.01', 0, 0.01)]
for name, l1, l2 in settings:
    lyr = SingleLayer(l1=l1, l2=l2)
    lyr.fit(x_train_scaled, y_train, x_val=x_val_scaled, y_val=y_val)
    print(name, round(np.mean(lyr.losses[-20:]), 3), round(np.mean(lyr.val_losses[-20:]), 3))"""),
("3-25", "L2 규제 0.01로 50 에포크 훈련하기", """layer6 = SingleLayer(l2=0.01)
layer6.fit(x_train_scaled, y_train, epochs=50)
print(layer6.score(x_val_scaled, y_val))
print(np.sum(layer6.predict(x_val_scaled) == y_val))    # 맞힌 개수"""),
("3-26", "SGDClassifier에서 L2 규제 쓰기", """sgd = SGDClassifier(loss='log_loss', penalty='l2', alpha=0.001, random_state=42)
sgd.fit(x_train_scaled, y_train)
print(sgd.score(x_val_scaled, y_val))"""),
("3-27", "10-폴드 교차 검증 직접 만들기", """validation_scores = []

k = 10
bins = len(x_train_all) // k                   # 한 폴드의 샘플 수 (455 // 10 = 45)

for i in range(k):
    start = i * bins                           # 검증 폴드의 시작 인덱스
    end = (i + 1) * bins                       # 검증 폴드의 끝 인덱스
    val_fold = x_train_all[start:end]
    val_target = y_train_all[start:end]

    train_index = list(range(0, start)) + list(range(end, len(x_train_all)))
    train_fold = x_train_all[train_index]
    train_target = y_train_all[train_index]

    fold_mean = np.mean(train_fold, axis=0)    # 훈련 폴드로만 평균과
    fold_std = np.std(train_fold, axis=0)      # 표준 편차를 계산
    train_fold_scaled = (train_fold - fold_mean) / fold_std
    val_fold_scaled = (val_fold - fold_mean) / fold_std

    lyr = SingleLayer(l2=0.01)
    lyr.fit(train_fold_scaled, train_target, epochs=50)
    score = lyr.score(val_fold_scaled, val_target)
    validation_scores.append(score)

print(np.round(validation_scores, 3))
print(np.mean(validation_scores))"""),
("3-28", "사이킷런으로 교차 검증하기", """from sklearn.model_selection import cross_validate

sgd = SGDClassifier(loss='log_loss', penalty='l2', alpha=0.001, random_state=42)
scores = cross_validate(sgd, x_train_all, y_train_all, cv=10)
print(np.round(scores['test_score'], 2))
print(np.mean(scores['test_score']))"""),
("3-29", "파이프라인으로 표준화까지 묶어서 교차 검증하기", """from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

pipe = make_pipeline(StandardScaler(), sgd)
scores_pipe = cross_validate(pipe, x_train_all, y_train_all, cv=10, return_train_score=True)
print(np.round(scores_pipe['test_score'], 2))
print(np.mean(scores_pipe['test_score']))
print(np.mean(scores_pipe['train_score']))"""),
("3-30", "폴드별 점수를 막대그래프로 비교하기", """folds = np.arange(1, 11)
plt.bar(folds - 0.2, scores['test_score'], width=0.4, label='표준화 없음')
plt.bar(folds + 0.2, scores_pipe['test_score'], width=0.4, label='파이프라인 (표준화)')
plt.xticks(folds)
plt.xlabel('폴드')
plt.ylabel('검증 정확도')
plt.ylim(0, 1.25)
plt.legend(loc='upper center', ncol=2)
plt.show()"""),
("3-31", "마지막으로 테스트 세트에서 딱 한 번 평가하기", """pipe.fit(x_train_all, y_train_all)
print(pipe.score(x_test, y_test))"""),
]
