out = np.zeros(6, dtype=int)
for k in range(len(x3)):                # 박수마다
    out[k:k+4] += x3[k] * w             # w를 그대로 퍼뜨려서 더하기
print(out)
print(convolve(x3, w))                  # 싸이파이 합성곱과 비교
