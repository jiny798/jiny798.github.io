import numpy as np
w = np.array([2, 1, 5, 3])
w_r = np.flip(w)
x3 = np.array([1, 0, 2])
x3_pad = np.pad(x3, 3)                  # 양쪽 끝에 0을 3개씩 붙이기
print(x3_pad)
for i in range(len(x3_pad) - 3):        # w_r을 한 칸씩 6번 옮겨요
    print(i, x3_pad[i:i+4], np.dot(x3_pad[i:i+4], w_r))
