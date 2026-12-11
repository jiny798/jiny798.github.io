import numpy as np
from scipy.signal import convolve, correlate
w = np.array([2, 1, 5, 3])
x_one = np.array([0, 0, 0, 1, 0, 0, 0])    # 가운데 한 칸만 1
print(convolve(x_one, w, mode='valid'))     # 합성곱 (w를 뒤집어요)
print(correlate(x_one, w, mode='valid'))    # 교차 상관 (그대로 써요)
