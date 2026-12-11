def gen_small_batch(data, batch_size):
    for i in range(0, len(data), batch_size):
        print(f'  [제너레이터] {i}번부터 잘라서 건네요')
        yield data[i:i + batch_size]      # 여기서 값을 건네고 멈춰요
    print('  [제너레이터] 더 건넬 게 없어서 끝나요')

for batch in gen_small_batch(list(range(10)), 4):
    print('[for문] 받은 묶음:', batch)
