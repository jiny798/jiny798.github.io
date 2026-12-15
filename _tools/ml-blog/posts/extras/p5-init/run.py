import sys, gzip, time, ast
import numpy as np
from sklearn.model_selection import train_test_split
src = open(__import__('os').path.join(__import__('os').path.dirname(__file__), '../../p5/cells.py'), encoding='utf-8').read()
CELLS = ast.literal_eval(src[src.index('['):])
code = dict((c[0], c[2]) for c in CELLS)
g = {'np': np}
exec(code['5-11'], g)
MCN = g['MultiClassNetwork']
fm = sys.argv[1]
with gzip.open(fm + '/train-labels-idx1-ubyte.gz') as f: y_all = np.frombuffer(f.read(), np.uint8, offset=8)
with gzip.open(fm + '/train-images-idx3-ubyte.gz') as f: x_all = np.frombuffer(f.read(), np.uint8, offset=16).reshape(-1, 28, 28)
x_train, x_val, y_train, y_val = train_test_split(x_all, y_all, stratify=y_all, test_size=0.2, random_state=1)
x_train = (x_train / 255).reshape(-1, 784); x_val = (x_val / 255).reshape(-1, 784)
Ytr = np.eye(10, dtype='float32')[y_train]; Yva = np.eye(10, dtype='float32')[y_val]
names = ['티셔츠','바지','스웨터','드레스','코트','샌들','셔츠','스니커즈','가방','앵클부츠']

class Track(MCN):
    def update_val_loss(self, x_val, y_val):
        super().update_val_loss(x_val, y_val)
        self.__dict__.setdefault('accs', []).append(self.score(x_val, y_val))
class NoAxis(Track):
    def backprop(self, x, err):
        w1g, b1g, w2g, _ = super().backprop(x, err)
        return w1g, b1g, w2g, np.sum(err) / len(x)
class Glorot(Track):
    def init_weights(self, n_features, n_classes):
        l1 = np.sqrt(6 / (n_features + self.units)); l2 = np.sqrt(6 / (self.units + n_classes))
        self.w1 = np.random.uniform(-l1, l1, (n_features, self.units)); self.b1 = np.zeros(self.units)
        self.w2 = np.random.uniform(-l2, l2, (self.units, n_classes)); self.b2 = np.zeros(n_classes)

which = sys.argv[2]
t = time.time()
if which == 'base256':
    m = Track(units=100, batch_size=256); m.fit(x_train, Ytr, x_val=x_val, y_val=Yva, epochs=40)
    print('\nscore', m.score(x_val, Yva))
    pred = m.predict(x_val)
    cm = np.zeros((10, 10), int)
    np.add.at(cm, (y_val, pred), 1)
    print(cm)
    for i in range(10):
        row = cm[i].copy(); row[i] = -1; j = row.argmax()
        print(names[i], 'acc', round(cm[i, i] / cm[i].sum(), 2), '-> most confused as', names[j], cm[i, j])
    z1 = x_train[:1000] @ m.w1  # init-scale check not meaningful after training
elif which == 'noaxis':
    m = NoAxis(units=100, batch_size=256); m.fit(x_train, Ytr, x_val=x_val, y_val=Yva, epochs=40)
    print('\nscore', m.score(x_val, Yva)); print('b2', m.b2, 'all equal', np.all(m.b2 == m.b2[0]), 'exact zero', np.all(m.b2 == 0))
elif which == 'lr001':
    m = Track(units=100, batch_size=32, learning_rate=0.01); m.fit(x_train, Ytr, x_val=x_val, y_val=Yva, epochs=int(sys.argv[3]))
    print('\nacc by epoch', {e: round(m.accs[e-1], 4) for e in [1, 10, 20, 40, 60, 80, 100, 120, 150, 200] if e <= len(m.accs)})
elif which == 'glorot':
    m = Glorot(units=100, batch_size=32, learning_rate=0.01); m.fit(x_train, Ytr, x_val=x_val, y_val=Yva, epochs=40)
    print('\nacc by epoch', {e: round(m.accs[e-1], 4) for e in [1, 2, 39, 40]})
elif which == 'initscale':
    np.random.seed(42); w1 = np.random.normal(0, 1, (784, 100))
    z = x_train[:2000] @ w1; a = 1 / (1 + np.exp(-z))
    print('N(0,1) z1 std', round(z.std(), 2), 'frac sigmoid saturated (a<0.01 or a>0.99)', round(np.mean((a < 0.01) | (a > 0.99)), 3))
    l = np.sqrt(6 / 884); w1 = np.random.uniform(-l, l, (784, 100)); z = x_train[:2000] @ w1; a = 1 / (1 + np.exp(-z))
    print('Glorot z1 std', round(z.std(), 2), 'frac saturated', round(np.mean((a < 0.01) | (a > 0.99)), 3))
print('time', round(time.time() - t, 1), 's')
