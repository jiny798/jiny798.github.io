import numpy as np
from scipy.signal import convolve
w = np.array([2, 1, 5, 3])
for f in ['demo1.py', 'demo2.py']:
    print('====', f); exec(open(f, encoding='utf-8').read())
