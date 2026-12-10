import numpy as np

X = np.array([[1., 2., 0.],      # 사진 1의 단서 3개
              [0., 1., 3.],      # 사진 2
              [2., 0., 1.]])     # 사진 3
Y = np.array([[1.], [0.], [1.]]) # 정답 (1: 양성, 0: 악성)
W1 = np.array([[ 0.5, -0.3],     # 단서 1의 중요도 (A, B)
               [ 0.2,  0.4],     # 단서 2의 중요도 (A, B)
               [-0.1,  0.6]])    # 단서 3의 중요도 (A, B)
b1 = np.array([0., 0.])
W2 = np.array([[1.0], [-1.0]])   # 위원장이 A, B를 믿는 정도
b2 = 0.
sigmoid = lambda z: 1 / (1 + np.exp(-z))

# 앞으로 가기: 단서 → 심사위원 → 위원장
A1 = sigmoid(np.dot(X, W1) + b1)    # 심사위원의 확신 (3, 2)
A2 = sigmoid(np.dot(A1, W2) + b2)   # 위원장의 답 (3, 1)
print(np.round(A1, 3))
print(np.round(A2, 3))
print('--')
# 거꾸로 가기: 위원장 → 심사위원 → 단서 중요도
err = -(Y - A2)                                    # 오차 = 답 - 정답
w2_grad = np.dot(A1.T, err)                        # 믿는 정도를 고칠 양
err_to_hidden = np.dot(err, W2.T) * A1 * (1 - A1)  # 심사위원에게 도착한 오차
w1_grad = np.dot(X.T, err_to_hidden)               # 단서 중요도를 고칠 양
print(np.round(err, 3))
print(np.round(w2_grad, 3))
print(np.round(err_to_hidden, 3))
print(np.round(w1_grad, 3))
print('--')
m = len(X)
W2 -= 0.1 * w2_grad / m
W1 -= 0.1 * w1_grad / m
print(np.round(W2, 3))
print(np.round(W1, 3))
print('--')
z, y = 0.088, 1                                  # 사진 1의 위원장 점수와 정답
loss = lambda z: -np.log(sigmoid(z))             # 정답이 1일 때의 손실
print((loss(z + 0.0001) - loss(z)) / 0.0001)     # 점수를 아주 조금 올렸을 때 손실의 변화
print(sigmoid(z) - y)                            # 답 - 정답
