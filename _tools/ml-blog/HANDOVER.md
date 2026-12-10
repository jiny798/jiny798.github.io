# 인수인계: 머신러닝 기초 학습 연재 (jiny798.log)

이 문서는 다른 AI 에이전트(예: 안티그래비티)가 블로그 연재를 이어서 작업하기 위한 안내서예요. **작업을 시작하기 전에 끝까지 읽어 주세요.**

`_tools/` 폴더는 밑줄로 시작해서 Jekyll이 사이트에 올리지 않아요. 여기 있는 파일은 블로그에 공개되지 않아요.

## 1. 한눈에 보기

- 블로그: jiny798.log (https://jiny798.github.io), Jekyll Chirpy 테마
- 저장소: `jiny798/jiny798.github.io`
- 배포: `main`에 푸시하면 GitHub Actions의 **Build and Deploy** 워크플로(htmlproofer 포함)가 사이트를 배포해요.
- 연재: 책 사진을 바탕으로 AI 입문자를 위한 실습형 글을 한 편씩 올려요.

### 공개된 글

| 편 | 파일 (`_posts/`) | 주소 | 완성 노트북 |
|---|---|---|---|
| 0편 실습 환경 준비 | `2026-11-09-ml-basics-00-setup.md` | /posts/ml-basics-00-setup/ | 없음 |
| 1편 선형 회귀와 첫 번째 뉴런 | `2026-11-09-ml-basics-01-linear-regression.md` | /posts/ml-basics-01-linear-regression/ | `ml-01-linear-regression.ipynb` |
| 2편 로지스틱 회귀 | `2026-11-10-ml-basics-02-logistic-neuron.md` | /posts/ml-basics-02-logistic-neuron/ | `ml-02-logistic-neuron.ipynb` |
| 3편 모델 훈련 노하우 | `2026-11-11-ml-basics-03-training-know-how.md` | /posts/ml-basics-03-training-know-how/ | `ml-03-training-know-how.ipynb` |
| 4편 2개의 층 | `2026-11-17-ml-basics-04-two-layers.md` | /posts/ml-basics-04-two-layers/ | `ml-04-two-layers.ipynb` |
| 5편 다중 분류 | `2026-11-17-ml-basics-05-multiclass.md` | /posts/ml-basics-05-multiclass/ | `ml-05-multiclass.ipynb` |
| 6편 합성곱 신경망 | `2026-12-10-ml-basics-06-cnn.md` | /posts/ml-basics-06-cnn/ | `ml-06-cnn.ipynb` |
| 보충 1 평균, 분산, 표준 편차 | `2026-11-11-ml-basics-extra-01-mean-variance-std.md` | /posts/ml-basics-extra-01-mean-variance-std/ | 없음 |
| 보충 2 지수 함수, 로그 | `2026-11-17-ml-basics-extra-02-exp-log.md` | /posts/ml-basics-extra-02-exp-log/ | 없음 |
| 보충 3 2층 신경망 이야기 | `2026-12-02-ml-basics-extra-03-two-layer-story.md` | /posts/ml-basics-extra-03-two-layer-story/ | 없음 |
| 보충 4 미분과 연쇄 법칙 | `2026-12-02-ml-basics-extra-04-derivative-chain-rule.md` | /posts/ml-basics-extra-04-derivative-chain-rule/ | 없음 |

- 글 주소는 파일 이름에서 날짜를 뺀 부분이에요. (`/posts/<날짜 뺀 파일 이름>/`)
- 그림: `assets/img/posts/ml-basics/`, 완성 노트북: `assets/notebooks/`
- 0편의 "편마다 노트북 하나씩" 표와 "도구" 표에 새 편과 새 라이브러리를 추가해요.
- 새 편을 올리면 바로 앞 편의 끝부분(다음 편 예고 문장)에 새 편 링크를 달아요.

## 2. 사용자의 규칙 (반드시 지킬 것)

1. **사진을 다 받은 뒤에만 작성해요.** 사용자가 사진을 여러 번에 나눠 보내요. 받는 동안에는 "N장 받았어요, 지금까지 모두 M장"처럼 짧게만 답하고, 사용자가 "다 보냈어"라고 말하면 그때 시작해요.
2. **책 출처 표현 금지.** "이 책에서", "책 N장에서" 같은 문구를 절대 쓰지 않아요. 자기 글처럼 써요.
3. **책 문장을 그대로 옮기지 않아요.** 내용은 같아도 설명은 내 말로 새로 써요. 그림도 책 그림을 따라 그리지 말고 직접 새로 그려요. 예제 숫자(배열 값 등)는 책과 같아도 괜찮아요.
4. **실제로 실행한 출력만 써요.** 숫자를 지어내거나 책의 출력값을 베끼지 않아요. 결과가 책과 달라도 실제 값을 쓰고 그에 맞게 설명해요.
5. **초보자 눈높이, 자연스러운 해요체.** 용어는 처음 나올 때 풀어 설명하고, 수식에는 말로 된 풀이를 붙여요. 이전 편 내용과 연결해서 설명하면 좋아요.
6. **푸시 전에 사용자에게 확인을 받아요.** 사용자가 승인하면 `main`에 푸시해요.
7. 사용자 개인정보(이름, 이메일 등)를 외부 서비스에 보내지 않아요.

## 3. 글 구조 (실습 강의형)

모든 편이 같은 틀을 따라요. `_posts/2026-12-10-ml-basics-06-cnn.md`를 기준 예시로 보세요.

1. Front matter
   ```yaml
   ---
   title: "[머신러닝 기초 학습 N편] 주제, 부제"
   date: YYYY-MM-DD HH:MM:SS +0900
   categories: [AI 입문, 머신러닝 기초 학습]
   tags: [머신러닝, ...]
   math: true
   description: 한두 문장 요약
   ---
   ```
   - `date`가 배포 시각보다 미래면 Jekyll이 글을 건너뛰어요. 현재 시각보다 이전으로 써요.
2. `> **이 글에서 배우는 것**` 상자 (`{: .prompt-info }`)
3. `## 시작하기 전에`: 준비물(새 노트북 이름 `ml-0N-주제.ipynb`), 훈련 시간 안내 상자, `### 코랩이라면 이 셀부터 실행하세요`(`[코드 N-0]` = `!pip install koreanize-matplotlib`와 오류 안내 상자), `### 이번 편에서 할 일`(학습 지도 그림 `N-c01-roadmap.svg`)
4. `## 파트 1. ...`부터 `### N-n. ...` 소제목으로 진행
5. 코드와 실행 결과는 셀마다 한 쌍이에요.
   ````
   ```python
   코드
   ```
   {: file="[코드 N-n] 셀 제목" }

   ```text
   실제 출력
   ```
   {: file="실행 결과" }
   ````
   - 독자가 노트북에 **한 셀씩 순서대로** 쳐서 실행해요. 셀 번호는 1부터 빠짐없이 이어져요.
   - 실행 결과 다음에는 코드를 한 줄씩 풀어 주는 글머리표 설명을 붙여요.
6. 개념 그림으로 내부 동작을 보여 줘요. 이미지 아래 `_설명 문장_` 캡션을 붙여요.
7. `## 직접 해 보기`: 코드 셀 1~2개와 `> **더 해 볼 것**` 팁 상자
8. `## 마무리`: `### 핵심 요약`(글머리표 목록), `### 헷갈리기 쉬운 포인트`(번호 목록), `### 완성 노트북`(내려받기 링크), 맺음말

## 4. 서식 함정 (실제로 문제가 됐던 것들)

- **수식**: `$$ ... $$`로 써요. 수식 안의 밑줄 `_`은 `\_`로 써요(예: `\text{fan\_in}`).
- **링크 문법 주의**: `[글자](주소가 아닌 것)` 형태를 쓰면 kramdown이 링크로 만들어서 htmlproofer가 실패해요. 내부 링크는 `/posts/...`처럼 `/`로 시작해요. `[코드 6-3]`처럼 대괄호만 쓰는 건 괜찮아요.
- **표 안에 긴 코드를 넣지 않아요.** 코드 글자는 줄바꿈이 안 돼서 표가 옆으로 넘쳐요. 긴 내용은 글머리표 목록으로 바꿔요.
- **코드 한 줄 길이**: 영문 기준 74자 정도를 넘으면 코드 상자가 옆으로 스크롤돼요. 주석이 길면 윗줄로 올리거나 줄을 나눠요. (`pipeline/width.py`로 확인, 한글은 2칸으로 계산)
- **그림**: matplotlib + koreanize_matplotlib(나눔고딕), `svg.fonttype='path'`로 SVG 저장. 고정폭 글꼴에 한글이 섞이면 `family=['DejaVu Sans Mono','NanumGothic']`. 나눔고딕에 없는 기호(`−` 마이너스 기호, `∗` 등)는 경고가 나니 `-`처럼 바꿔요. PNG로도 저장해서 글자 겹침을 눈으로 확인해요. 겹치는 도형은 반투명 대신 불투명한 색을 써요.
- **그림 이름**: 개념 그림은 `N-cNN-이름.svg`, 코드 실행 결과 그래프는 `N-out-셀번호-이름.svg`
- **케라스 `summary()` 출력**은 코드 상자보다 조금 넓어서 옆으로 스크롤돼요. 5편, 6편 모두 그대로 뒀어요.

## 5. 작업 도구 (`_tools/ml-blog/pipeline/`)

파이썬 가상 환경에 `numpy matplotlib koreanize-matplotlib scikit-learn scipy tensorflow nbformat nbclient ipykernel`가 필요해요. (koreanize-matplotlib는 파이썬 3.12 이상에서 `setuptools`도 필요해요.)

1. **셀 원본 쓰기**: `posts/pN/cells.py`에 셀 목록을 써요.
   ```python
   CELLS = [
   ("6-1", "셀 제목", """코드"""),
   ...
   ]
   ```
2. **셀 실행**: 모든 셀을 순서대로 실행해서 출력과 그래프를 저장해요.
   ```
   python -I _tools/ml-blog/pipeline/run.py <cells.py> <출력 폴더> pN
   ```
   - `<출력 폴더>/pN-results.json`에 셀별 출력이, `pN-<셀번호>-<순번>.svg/png`에 `plt.show()` 그래프가 저장돼요.
   - 훈련 셀은 `tf.keras.utils.set_random_seed(42)`로 시드를 고정해요. 그래야 글과 노트북의 숫자가 같아요.
3. **글 템플릿 채우기**: `template.md`에 `@@CELL 6-3@@`(코드 블록), `@@OUT 6-3@@`(실행 결과 블록)를 써 두면 채워 줘요.
   ```
   python _tools/ml-blog/pipeline/fill.py <template.md> <cells.py> <pN-results.json> _posts/<글 파일>.md
   ```
   - `missing cells: []`가 나와야 모든 셀이 글에 들어간 거예요.
4. **완성 노트북 만들기**: 셀을 실제로 실행한 노트북을 만들어요. `errors: 0`이 나와야 해요.
   ```
   python _tools/ml-blog/pipeline/mknb.py <cells.py> assets/notebooks/ml-0N-주제.ipynb "머신러닝 기초 학습 N편: 제목"
   ```
   - 만든 뒤 노트북의 출력과 `pN-results.json`의 출력이 같은지 비교해요(케라스 `summary()`는 노트북에서 표 형태로 나와서 비교에서 빼요).
5. **각 편의 원본**: `posts/p0`~`posts/p6`에 셀 원본, 템플릿, 그림 스크립트가 있어요. `posts/extras`는 보충 글과 4편, 5편에 나중에 추가한 그림의 스크립트예요(일부는 데이터 파일이 있어야 실행돼요).
   - `posts/pN/pN-results.json`은 글에 실린 실제 출력이에요. 셀을 다시 실행하지 않고도 `fill.py`로 지금 글을 **똑같이** 다시 만들 수 있어요(2026-12-10에 1~6편 모두 확인).
   - **최종본은 `_posts/`의 글 파일이에요.** 글을 고칠 때는 템플릿도 같이 고쳐서 둘이 어긋나지 않게 해요. 셀을 다시 실행하면 시드를 고정하지 않은 셀은 숫자가 달라질 수 있으니 글과 비교해요.
   - 그림 스크립트는 `python figs.py <출력 폴더>`처럼 출력 폴더를 받아요.

## 6. 올리기 전 검사

1. 사이트 빌드
   ```
   bundle exec jekyll build -d _site
   ```
2. 링크 검사 (환경 변수 `LANG=C.UTF-8`, `LC_ALL=C.UTF-8`을 꼭 설정해요. 안 하면 인코딩 오류로 0.02초 만에 "성공"이라고 잘못 나와요.)
   ```
   bundle exec htmlproofer _site --disable-external --ignore-urls "/^http:\/\/127.0.0.1/,/^http:\/\/0.0.0.0/,/^http:\/\/localhost/"
   ```
3. 수식 검사: `pipeline/`에서 `npm install` 후 `node mathjax-check.js _site/posts/<글>/index.html` → `errors 0`
4. 화면 검사: `node page-check.js _site <스크린샷 폴더> '[["a","찾을 글자"]]' <글 주소 이름>` (Playwright 필요). 코드 상자, 표가 옆으로 넘치는 곳과 깨진 이미지를 알려 주고, 지정한 글자 근처를 캡처해요. 브라우저로 직접 열어 봐도 돼요.
5. 금지 문구 검사: 글에 "이 책", "책에서"가 없는지 찾아봐요.

## 7. 배포

1. 커밋 메시지는 한국어로 짧게 써요. (예: `6편 합성곱 신경망 글 추가`)
2. 사용자에게 확인을 받은 뒤 `git push origin main`
3. GitHub Actions의 **Build and Deploy**가 성공했는지 확인해요.
4. 실제 사이트(https://jiny798.github.io/posts/<글 주소 이름>/)를 열어서 새 글, 그림, 노트북 링크가 보이는지 확인해요.

## 8. 환경 메모 (6편 기준)

- 텐서플로 2.22, 케라스 3.16, 넘파이 2.5, 싸이파이 1.18에서 실행했어요.
- `np.float`는 없어졌어요. `float`를 써요.
- `tf.keras.utils.to_categorical()`은 `float64`를 돌려줘요. 텐서플로 함수로 직접 계산할 때는 `float32`로 바꿔야 해요(섞으면 오류).
- 케라스 모델은 `Sequential()` + `Input(shape=...)` 층으로 만들어요(층에 `input_shape=`를 넣는 예전 방식은 경고가 나요).
- 사이킷런 `SGDClassifier`는 `loss='log'` 대신 `loss='log_loss'`를 써요.

## 9. 다음 작업

- 다음 편은 사용자가 보내는 사진을 기준으로 정해요. 6편 끝에는 따로 다음 편 예고를 넣지 않았어요. 7편을 올리면 6편 마무리에 7편 링크를 추가해요.
- 사용자가 나중에 LLM을 직접 만들어 보는 연재에도 관심이 있어요(PyTorch 사용, 사용자 PC는 RTX 5050 8GB).
