# jiny798.log

> 공부한 것을 코드와 그림으로 정리하는 기록장 → **https://jiny798.github.io**

백엔드 개발자 jiny798의 공부 기록 블로그예요. 직접 실행한 코드와 직접 찍은 화면으로, 처음 배우는 사람도 따라올 수 있게 한 단계씩 풀어 씁니다.
실습 코드는 [Study 저장소](https://github.com/jiny798/Study)에, 개념 설명은 이 블로그에 나눠서 남겨요.

## 연재

연재별 전체 목차는 블로그의 [연재](https://jiny798.github.io/series/) 탭에서도 볼 수 있어요.

### 🎮 유니티 기초

Unity 6.7 LTS의 실제 화면으로 에디터 기초부터 시작해서, 직접 만든 매니저 코드를 쌓아 작은 RPG까지 만들어 가요.
`Unity 6` `C#` · 실습 코드: [Study/unity/MMORPG-Part3](https://github.com/jiny798/Study/tree/main/unity/MMORPG-Part3)

| 편 | 글 | 날짜 |
|---|---|---|
| 1편 | [설치부터 Hello Unity까지, 유니티 에디터와 첫 만남](https://jiny798.github.io/posts/unity-basics-01-setup/) | 2026.12.14 |
| 2편 | [컴포넌트와 매니저, 싱글톤으로 어디서든 꺼내 쓰는 Managers 만들기](https://jiny798.github.io/posts/unity-basics-02-component-manager/) | 2026.12.14 |
| 3편 | [플레이어 움직이기, Position과 Vector3로 위치와 방향 다루기](https://jiny798.github.io/posts/unity-basics-03-position-vector3/) | 2026.12.15 |
| 4편 | [회전과 입력 매니저, Quaternion으로 바라보고 Input System과 비교하기](https://jiny798.github.io/posts/unity-basics-04-rotation-input-manager/) | 2026.12.15 |

### 🧠 머신러닝 기초 학습

선형 회귀부터 합성곱 신경망까지, 코드를 한 셀씩 직접 실행하면서 뉴런과 신경망을 처음부터 만들어 봐요.
`Python` `NumPy` `scikit-learn` `TensorFlow` `Keras` · 실습 노트북: [assets/notebooks](assets/notebooks)

| 편 | 글 | 날짜 |
|---|---|---|
| 0편 | [실습 환경 준비하기, 설치부터 첫 코드 실행까지](https://jiny798.github.io/posts/ml-basics-00-setup/) | 2026.11.09 |
| 1편 | [선형 회귀부터 첫 번째 뉴런까지, 컴퓨터가 직선을 스스로 찾는 방법](https://jiny798.github.io/posts/ml-basics-01-linear-regression/) | 2026.11.09 |
| 2편 | [분류하는 뉴런 만들기, 예/아니오를 스스로 판단하는 로지스틱 회귀](https://jiny798.github.io/posts/ml-basics-02-logistic-neuron/) | 2026.11.10 |
| 3편 | [모델을 제대로 훈련하는 법, 검증 세트부터 규제와 교차 검증까지](https://jiny798.github.io/posts/ml-basics-03-training-know-how/) | 2026.11.11 |
| 4편 | [2개의 층 연결하기, 행렬로 계산하는 다층 신경망과 미니 배치](https://jiny798.github.io/posts/ml-basics-04-two-layers/) | 2026.11.17 |
| 5편 | [여러 개를 분류하는 다중 분류, 소프트맥스부터 케라스까지](https://jiny798.github.io/posts/ml-basics-05-multiclass/) | 2026.11.17 |
| 6편 | [이미지에 강한 합성곱 신경망, 직접 만들고 케라스로도 만들기](https://jiny798.github.io/posts/ml-basics-06-cnn/) | 2026.12.10 |

보충 글: 본편을 읽다가 막히는 개념을 따로 풀었어요.

| 글 | 함께 보면 좋은 편 | 날짜 |
|---|---|---|
| [평균, 분산, 표준 편차 쉽게 이해하기](https://jiny798.github.io/posts/ml-basics-extra-01-mean-variance-std/) | 3편 | 2026.11.11 |
| [지수 함수, 로그, 분수의 미분 쉽게 이해하기](https://jiny798.github.io/posts/ml-basics-extra-02-exp-log/) | 5편 | 2026.11.17 |
| [심사위원 이야기로 이해하는 2층 신경망과 역전파](https://jiny798.github.io/posts/ml-basics-extra-03-two-layer-story/) | 4편 | 2026.12.02 |
| [미분과 연쇄 법칙, 왜 필요하고 무엇을 구하는 걸까](https://jiny798.github.io/posts/ml-basics-extra-04-derivative-chain-rule/) | 전체 | 2026.12.02 |

### 📌 그 밖의 글

- [블로그를 시작합니다](https://jiny798.github.io/posts/blog-start/) (2026.11.09)

## 글을 쓰는 방식

- **직접 실행한 결과만** 써요. 글에 나오는 출력과 숫자는 모두 실제로 실행해서 얻은 값이에요.
- **화면과 그림은 직접** 만들어요. 스크린샷은 내 PC에서 찍고, 개념 그림은 새로 그려요.
- **처음 배우는 눈높이**로 써요. 용어는 처음 나올 때 풀어 쓰고, 헷갈리기 쉬운 점을 따로 짚어요.
- 연재 글쓰기 규칙과 검사 방법은 [`_tools/ml-blog/HANDOVER.md`](_tools/ml-blog/HANDOVER.md), 유니티 연재 진행 방법은 Study 저장소의 [`unity/HANDOVER.md`](https://github.com/jiny798/Study/blob/main/unity/HANDOVER.md)에 있어요.

## 사이트 구성

[Jekyll](https://jekyllrb.com) + [Chirpy](https://github.com/cotes2020/jekyll-theme-chirpy) 7.6 테마(gem)를 쓰고, `main`에 푸시하면 GitHub Actions의 **Build and Deploy**가 빌드, 링크 검사(htmlproofer), 배포까지 해요. (README만 바꾼 푸시는 배포하지 않아요.)

테마 위에 이 블로그에서 바꾼 부분이에요.

| 파일 | 하는 일 |
|---|---|
| `_layouts/home.html` | 포트폴리오형 홈: 소개, 연재 카드, 최근 글 카드 (2쪽부터는 글 목록만) |
| `_tabs/series.html` | 연재 탭: 연재별 본편/보충 글 목차를 자동으로 만들어요 |
| `_data/series.yml` | 연재 목록 (이름, 카테고리, 색, 아이콘, 소개, 기술) |
| `_includes/jy-series-cards.html` | 홈과 소개 페이지가 함께 쓰는 연재 카드 |
| `_tabs/about.md` | 소개 페이지 (관심 분야, 공부한 기술, 글 쓰는 방식) |
| `assets/css/jekyll-theme-chirpy.scss` | 색, 글꼴, 카드 스타일 (`jy-` 로 시작하는 클래스) |
| `_includes/metadata-hook.html` | 한글 글꼴 [Pretendard](https://github.com/orioncactus/pretendard) 불러오기 |
| `_data/locales/ko-KR.yml` | 탭 이름 바꾸기 (연재 추가, 정보 → 소개) |
| `assets/img/site/` | 프로필 이미지, 링크 공유용 미리보기 이미지 |

**새 연재를 시작할 때**는 글 머리말의 `categories`를 `[큰 분류, 연재 이름]`으로 정하고, `_data/series.yml`에 같은 연재 이름으로 한 항목을 추가하면 홈과 연재 탭에 자동으로 나타나요. 제목은 `[연재 이름 N편] 주제, 부제` 형식이고, 제목에 `보충`이 들어가면 보충 글로 따로 모여요.

```text
_posts/                    글 (YYYY-MM-DD-영문-주소.md)
_tabs/                     사이드바 탭 페이지
_layouts/, _includes/      테마를 덮어쓴 화면 조각
_data/                     연재 목록, 탭 이름, 연락처
assets/img/posts/<연재>/   글에 들어가는 그림
assets/notebooks/          머신러닝 연재 실습 노트북
_tools/                    글을 만들 때 쓴 도구와 안내 문서 (사이트에는 안 올라가요)
```

## 내 PC에서 미리 보기

Ruby를 설치하지 않고 Docker로 띄울 수 있어요. 저장소 폴더에서 실행하고 http://localhost:4000 을 열어요.

```powershell
docker run --rm -it -p 127.0.0.1:4000:4000 -v chirpy-bundle:/usr/local/bundle -v "${PWD}:/srv/jekyll" -w /srv/jekyll ruby:3.4 bash -c "bundle install && bundle exec jekyll serve --host 0.0.0.0 --force_polling"
```

Ruby가 있다면 `bundle install` 후 `bundle exec jekyll serve`로도 돼요. `_config.yml`을 고쳤을 때는 서버를 다시 켜야 반영돼요.

## 라이선스

테마는 [Chirpy](https://github.com/cotes2020/jekyll-theme-chirpy) (MIT)를 바탕으로 했어요.
