import sys, gzip, ast
import numpy as np
from sklearn.model_selection import train_test_split
src = open(__import__('os').path.join(__import__('os').path.dirname(__file__), '../../p5/cells.py'), encoding='utf-8').read()
code = dict((c[0], c[2]) for c in ast.literal_eval(src[src.index('['):]))
exec(code['5-11'])
fm = sys.argv[1]
with gzip.open(fm + '/train-labels-idx1-ubyte.gz') as f: y_train_all = np.frombuffer(f.read(), np.uint8, offset=8)
with gzip.open(fm + '/train-images-idx3-ubyte.gz') as f: x_train_all = np.frombuffer(f.read(), np.uint8, offset=16).reshape(-1, 28, 28)
x_train, x_val, y_train, y_val = train_test_split(x_train_all, y_train_all, stratify=y_train_all, test_size=0.2, random_state=1)
x_train = x_train / 255; x_val = x_val / 255
x_train = x_train.reshape(-1, 784); x_val = x_val.reshape(-1, 784)
y_train_encoded = np.eye(10)[y_train]; y_val_encoded = np.eye(10)[y_val]
# saturation check
np.random.seed(42); w1 = np.random.normal(0, 1, (784, 100))
a1 = 1 / (1 + np.exp(-np.dot(x_train[:2000], w1)))
print('sat normal', np.mean((a1 < 0.01) | (a1 > 0.99)), 'z std', np.dot(x_train[:2000], w1).std())
lim1 = np.sqrt(6 / (784 + 100)); print('lim1', lim1, 'lim2', np.sqrt(6 / 110))
np.random.seed(42); w1g = np.random.uniform(-lim1, lim1, (784, 100))
a1 = 1 / (1 + np.exp(-np.dot(x_train[:2000], w1g)))
print('sat glorot', np.mean((a1 < 0.01) | (a1 > 0.99)))
print('---- demo')
DEMO = open(sys.argv[2], encoding='utf-8').read()
exec(DEMO)
