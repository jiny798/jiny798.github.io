x3 = np.array([1, 0, 2])
t = 2                                   # 2초에 들리는 소리
for k in range(len(x3)):                # 0초, 1초, 2초 박수
    print(f'{k}초 박수: {t - k}초 지남 → w[{t - k}]')
print(x3, w[t::-1])                     # 짝이 되는 x와 w
print(np.dot(x3, w[t::-1]))             # 곱해서 더하기
