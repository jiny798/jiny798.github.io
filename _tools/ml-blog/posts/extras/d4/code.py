import numpy as np
print('--1')
def f(x):
    return x ** 2

x = 3
for h in [1, 0.1, 0.01, 0.001]:
    print(h, (f(x + h) - f(x)) / h)
print('--2')
def loss(w):
    return (w - 3) ** 2 + 1

def grad(w):
    return 2 * (w - 3)

w = 0.0
lr = 0.1
for i in range(20):
    w = w - lr * grad(w)
    if i < 3 or i == 19:
        print(i + 1, round(w, 3), round(loss(w), 3))
print('--3')
def y_of_x(x):
    u = 2 * x + 1
    return u ** 2

x = 1
h = 0.001
print((y_of_x(x + h) - y_of_x(x)) / h)
print('--4')
sigmoid = lambda z: 1 / (1 + np.exp(-z))
x, w, b, y = 2.0, 0.5, 0.0, 1

z = w * x + b
a = sigmoid(z)
L = -np.log(a)
print(z, a, L)

dL_da = -1 / a
da_dz = a * (1 - a)
dz_dw = x
print(dL_da, da_dz, dz_dw)
print(dL_da * da_dz * dz_dw)
print(-(y - a) * x)
print('--5')
def loss_w(w):
    return -np.log(sigmoid(w * x + b))

h = 0.0001
print((loss_w(w + h) - loss_w(w)) / h)
