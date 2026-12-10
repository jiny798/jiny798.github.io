CELLS = [
("1-1", "라이브러리 불러오기", """import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib            # 그래프에서 한글이 깨지지 않게 해 줘요
from sklearn.datasets import load_diabetes"""),
("1-2", "당뇨병 데이터 불러오기", """diabetes = load_diabetes()
print(diabetes.keys())"""),
("1-3", "데이터 크기 확인하기", """print(diabetes.data.shape)
print(diabetes.target.shape)"""),
("1-4", "특성 이름 확인하기", """print(diabetes.feature_names)"""),
("1-5", "입력 데이터 앞부분 보기", """print(diabetes.data[0:3])"""),
("1-6", "타깃 데이터 앞부분 보기", """print(diabetes.target[:3])"""),
("1-7", "산점도 그리기", """plt.scatter(diabetes.data[:, 2], diabetes.target)
plt.xlabel('x (BMI)')
plt.ylabel('y (1년 뒤 진행 정도)')
plt.show()"""),
("1-8", "x와 y 저장하기", """x = diabetes.data[:, 2]   # 입력: 모든 환자의 BMI
y = diabetes.target       # 타깃: 모든 환자의 1년 뒤 진행 정도
print(x.shape, y.shape)
print(x[:3])
print(y[:3])"""),
("1-9", "아무렇게나 시작해서 예측해 보기", """w = 1.0
b = 1.0
y_hat = x[0] * w + b      # 첫 번째 환자의 예측값
print(y_hat)
print(y[0])               # 첫 번째 환자의 정답"""),
("1-10", "w의 변화율 구하기", """w_inc = w + 0.1                              # w를 0.1 키워 보기
y_hat_inc = x[0] * w_inc + b                 # 키운 w로 다시 예측
w_rate = (y_hat_inc - y_hat) / (w_inc - w)   # ŷ가 늘어난 양 ÷ w가 늘어난 양
print(y_hat_inc)
print(w_rate)
print(x[0])"""),
("1-11", "b의 변화율 구하기", """b_inc = b + 0.1
y_hat_inc = x[0] * w + b_inc
b_rate = (y_hat_inc - y_hat) / (b_inc - b)
print(b_rate)"""),
("1-12", "변화율만 더해서 고치기", """w_new = w + w_rate
b_new = b + b_rate
print(w_new, b_new)"""),
("1-13", "오차를 곱해서 고치기: 1번 환자", """err = y[0] - y_hat            # 오차 = 정답 - 예측
w_new = w + w_rate * err      # w를 (변화율 × 오차)만큼 고치기
b_new = b + 1 * err           # b를 (1 × 오차)만큼 고치기
print(err)
print(w_new, b_new)"""),
("1-14", "오차를 곱해서 고치기: 2번 환자", """y_hat = x[1] * w_new + b_new  # 고친 모델로 2번 환자 예측
err = y[1] - y_hat
w_rate = x[1]                 # w의 변화율은 x와 같아요
w_new = w_new + w_rate * err
b_new = b_new + 1 * err
print(y_hat, err)
print(w_new, b_new)"""),
("1-15", "환자 442명에게 한 바퀴 반복하기", """w = 1.0
b = 1.0
for x_i, y_i in zip(x, y):    # 환자 한 명씩 (x, y)를 짝지어 꺼내요
    y_hat = x_i * w + b       # ① 예측
    err = y_i - y_hat         # ② 오차
    w = w + x_i * err         # ③ w 고치기 (변화율 x × 오차)
    b = b + 1 * err           # ④ b 고치기 (변화율 1 × 오차)
print(w, b)"""),
("1-16", "100 에포크 반복하고 기록하기", """w = 1.0
b = 1.0
history = []                          # 에포크마다 w, b를 기록할 리스트
for epoch in range(100):              # 전체 데이터를 100바퀴
    for x_i, y_i in zip(x, y):        # 한 바퀴 = 환자 442명
        y_hat = x_i * w + b
        err = y_i - y_hat
        w = w + x_i * err
        b = b + 1 * err
    history.append((w, b))            # 한 바퀴가 끝날 때마다 기록
print(w, b)
for epoch in [1, 2, 5, 10, 100]:
    w_e, b_e = history[epoch - 1]     # 리스트는 0부터 세니까 1을 빼요
    print(epoch, round(w_e, 2), round(b_e, 2))"""),
("1-17", "에포크마다 직선이 바뀌는 모습 그리기", """plt.scatter(x, y, color='lightgray')
x_line = np.array([-0.1, 0.17])               # 직선을 그릴 x 범위의 양 끝
for epoch in [1, 2, 5, 100]:
    w_e, b_e = history[epoch - 1]
    plt.plot(x_line, w_e * x_line + b_e, label=f'{epoch} 에포크')
plt.legend()
plt.xlabel('x (BMI)')
plt.ylabel('y (1년 뒤 진행 정도)')
plt.show()"""),
("1-18", "새 환자 예측하기", """x_new = 0.15
y_pred = x_new * w + b
print(y_pred)

plt.scatter(x, y)
plt.plot(x_line, w * x_line + b, color='orange')
plt.scatter(x_new, y_pred, color='red', s=80)
plt.xlabel('x (BMI)')
plt.ylabel('y (1년 뒤 진행 정도)')
plt.show()"""),
("1-19", "손실 계산하기: 평균 제곱 오차", """def mean_squared_error(w, b):
    y_hat = x * w + b                  # 442명 모두의 예측을 한 번에 계산
    return np.mean((y - y_hat) ** 2)   # (정답 - 예측)²의 평균

print(mean_squared_error(1.0, 1.0))    # 처음 시작한 w, b
print(mean_squared_error(w, b))        # 100 에포크 학습한 w, b"""),
("1-20", "손실 그래프 그리기", """w_list = np.linspace(0, 2000, 200)           # w를 0부터 2000까지 200개
loss_list = [mean_squared_error(w_i, b) for w_i in w_list]
plt.plot(w_list, loss_list)
plt.axvline(w, color='red', linestyle='--')  # 우리가 찾은 w의 위치
plt.xlabel('w')
plt.ylabel('평균 제곱 오차')
plt.show()"""),
("1-21", "Neuron 클래스 만들기", """class Neuron:

    def __init__(self):
        self.w = 1.0                     # 가중치 시작값
        self.b = 1.0                     # 절편 시작값

    def forpass(self, x):
        y_hat = x * self.w + self.b      # 정방향 계산: ŷ = w·x + b
        return y_hat

    def backprop(self, x, err):
        w_grad = x * err                 # 가중치의 그레이디언트
        b_grad = 1 * err                 # 절편의 그레이디언트
        return w_grad, b_grad

    def fit(self, x, y, epochs=100):
        for i in range(epochs):                          # ① 에포크 반복
            for x_i, y_i in zip(x, y):                   # ② 샘플 하나씩
                y_hat = self.forpass(x_i)                # ③ 정방향 계산
                err = -(y_i - y_hat)                     # ④ 오차 (ŷ - y)
                w_grad, b_grad = self.backprop(x_i, err) # ⑤ 역방향 계산
                self.w -= w_grad                         # ⑥ 가중치 업데이트
                self.b -= b_grad                         # ⑦ 절편 업데이트"""),
("1-22", "뉴런 훈련하기", """neuron = Neuron()
neuron.fit(x, y)
print(neuron.w, neuron.b)"""),
("1-23", "결과 그래프 그리기", """plt.scatter(x, y)
plt.plot(x_line, neuron.w * x_line + neuron.b, color='orange')
plt.xlabel('x (BMI)')
plt.ylabel('y (1년 뒤 진행 정도)')
plt.show()"""),
("1-24", "직접 해 보기 ① 에포크 바꾸기", """neuron_1 = Neuron()
neuron_1.fit(x, y, epochs=1)
print(neuron_1.w, neuron_1.b)"""),
("1-25", "직접 해 보기 ② 다른 특성으로 학습하기", """x_s3 = diabetes.data[:, 6]          # 7번째 특성 s3
neuron_s3 = Neuron()
neuron_s3.fit(x_s3, y)
print(neuron_s3.w, neuron_s3.b)

plt.scatter(x_s3, y)
x_line_s3 = np.array([-0.11, 0.18])
plt.plot(x_line_s3, neuron_s3.w * x_line_s3 + neuron_s3.b, color='orange')
plt.xlabel('x (s3)')
plt.ylabel('y (1년 뒤 진행 정도)')
plt.show()"""),
]
