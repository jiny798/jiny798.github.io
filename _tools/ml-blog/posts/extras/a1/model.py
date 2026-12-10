import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

class SingleLayer:
    def activation(self, z):
        return 1 / (1 + np.exp(-z))
    def predict(self, x):
        return self.forpass(x) > 0
    def score(self, x, y):
        return np.mean(self.predict(x) == y.reshape(-1, 1))
    def update_val_loss(self, x_val, y_val):
        z = self.forpass(x_val); a = self.activation(z); a = np.clip(a, 1e-10, 1 - 1e-10)
        val_loss = np.sum(-(y_val * np.log(a) + (1 - y_val) * np.log(1 - a)))
        self.val_losses.append((val_loss + self.reg_loss()) / len(y_val))

class DualLayer(SingleLayer):
    def __init__(self, units=10, learning_rate=0.1, l1=0, l2=0):
        self.units=units; self.w1=self.b1=self.w2=self.b2=self.a1=None
        self.losses=[]; self.val_losses=[]; self.lr=learning_rate; self.l1=l1; self.l2=l2
    def forpass(self, x):
        z1 = np.dot(x, self.w1) + self.b1
        self.a1 = self.activation(z1)
        return np.dot(self.a1, self.w2) + self.b2
    def backprop(self, x, err):
        m = len(x)
        w2_grad = np.dot(self.a1.T, err) / m; b2_grad = np.sum(err) / m
        e = np.dot(err, self.w2.T) * self.a1 * (1 - self.a1)
        return np.dot(x.T, e) / m, np.sum(e, axis=0) / m, w2_grad, b2_grad
    def init_weights(self, n):
        self.w1 = np.ones((n, self.units)); self.b1 = np.zeros(self.units)
        self.w2 = np.ones((self.units, 1)); self.b2 = 0
    def fit(self, x, y, epochs=100, x_val=None, y_val=None):
        y = y.reshape(-1, 1); y_val = y_val.reshape(-1, 1); m = len(x)
        self.init_weights(x.shape[1])
        for i in range(epochs):
            a = self.training(x, y, m); a = np.clip(a, 1e-10, 1 - 1e-10)
            loss = np.sum(-(y * np.log(a) + (1 - y) * np.log(1 - a)))
            self.losses.append((loss + self.reg_loss()) / m); self.update_val_loss(x_val, y_val)
    def training(self, x, y, m):
        z = self.forpass(x); a = self.activation(z); err = -(y - a)
        g1, gb1, g2, gb2 = self.backprop(x, err)
        g1 += (self.l1 * np.sign(self.w1) + self.l2 * self.w1) / m
        g2 += (self.l1 * np.sign(self.w2) + self.l2 * self.w2) / m
        self.w1 -= self.lr * g1; self.b1 -= self.lr * gb1; self.w2 -= self.lr * g2; self.b2 -= self.lr * gb2
        return a
    def reg_loss(self):
        return self.l1 * (np.sum(np.abs(self.w1)) + np.sum(np.abs(self.w2))) + \
               self.l2 / 2 * (np.sum(self.w1 ** 2) + np.sum(self.w2 ** 2))

class RandomInitNetwork(DualLayer):
    def init_weights(self, n):
        np.random.seed(42)
        self.w1 = np.random.normal(0, 1, (n, self.units)); self.b1 = np.zeros(self.units)
        self.w2 = np.random.normal(0, 1, (self.units, 1)); self.b2 = 0

cancer = load_breast_cancer(); x, y = cancer.data, cancer.target
x_train_all, x_test, y_train_all, y_test = train_test_split(x, y, stratify=y, test_size=0.2, random_state=1)
x_train, x_val, y_train, y_val = train_test_split(x_train_all, y_train_all, stratify=y_train_all, test_size=0.2, random_state=1)
sc = StandardScaler().fit(x_train); xtr = sc.transform(x_train); xva = sc.transform(x_val)
