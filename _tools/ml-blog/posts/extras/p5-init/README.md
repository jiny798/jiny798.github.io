# 5편 11-6절, 직접 해 보기 ①에 넣은 숫자의 출처

패션 MNIST 원본 파일(`train-images-idx3-ubyte.gz`, `train-labels-idx1-ubyte.gz`, 출처: storage.googleapis.com/tensorflow/tf-keras-datasets/)이 있는 폴더를 첫 인자로 줘요. numpy, scikit-learn만 있으면 돼요. BLAS 스레드가 겹치면 아주 느려지니 `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`로 실행해요.

- `python demo.py <데이터 폴더> demo_cell.py`: 은닉층 출력이 시그모이드 양 끝에 붙은 비율(정규 분포 0.667, 글로럿 0.0)과 글에 실린 맛보기 코드의 실행 결과(0.85625)
- `python run.py <데이터 폴더> lr001 200`: 학습률 0.01, 미니 배치 32에서 에포크별 검증 정확도(80: 0.8242, 120: 0.8357, 200: 0.8462)
- `python run.py <데이터 폴더> base256`: [코드 5-22] 재현(0.81075)과 혼동 행렬(티셔츠를 가장 많이 셔츠로 틀림)
- `python run.py <데이터 폴더> noaxis`: `axis=0`을 뺐을 때(0.8104, b2는 10개 모두 같은 값 약 3e-18)
