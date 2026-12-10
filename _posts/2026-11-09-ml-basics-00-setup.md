---
title: "[머신러닝 기초 학습 0편] 실습 환경 준비하기, 설치부터 첫 코드 실행까지"
date: 2026-11-09 22:45:00 +0900
categories: [AI 입문, 머신러닝 기초 학습]
tags: [머신러닝, 파이썬, 코랩, 주피터, 설치, 넘파이, 사이킷런]
math: true
description: 머신러닝 기초 학습 연재를 직접 코드를 치며 따라올 수 있도록, 구글 코랩과 내 컴퓨터에 실습 환경을 준비하고 첫 코드를 실행하는 방법을 처음부터 안내합니다.
---

> **이 글에서 하는 것**
> 이 연재는 **글을 읽기만 하지 않고, 코드를 직접 치고 실행하면서** 배우도록 만들었어요. 0편에서는 그 준비를 해요. 실습 환경을 만들고, 첫 코드를 실행해서 결과와 그래프가 제대로 나오는지 확인하면 끝이에요.
{: .prompt-info }

## 이 연재를 따라오는 방법

### 편마다 노트북 하나씩

이 연재는 **노트북**이라는 파일에 코드를 쓰고 실행해요. 편마다 노트북을 하나씩 새로 만들어 주세요. 이름은 아래처럼 맞추면 나중에 찾기 편해요.

| 편 | 노트북 이름 |
|---|---|
| 0편 (지금 이 글) | `ml-00-setup.ipynb` |
| 1편 선형 회귀와 첫 번째 뉴런 | `ml-01-linear-regression.ipynb` |
| 2편 로지스틱 회귀 | `ml-02-logistic-neuron.ipynb` |
| 3편 모델 훈련 노하우 | `ml-03-training-know-how.ipynb` |
| 4편 2개의 층 | `ml-04-two-layers.ipynb` |
| 5편 다중 분류 | `ml-05-multiclass.ipynb` |
| 6편 합성곱 신경망 | `ml-06-cnn.ipynb` |

### 코드 블록 하나 = 셀 하나

글에 나오는 코드에는 이렇게 제목이 붙어 있어요.

```python
print('안녕하세요')
```
{: file="[코드 0-0] 예시" }

```text
안녕하세요
```
{: file="실행 결과" }

- **[코드 0-0]** 같은 제목이 붙은 블록 하나가 노트북의 **셀 하나**예요. 새 셀을 만들고, 코드를 **직접 쳐서** 실행해 보세요. 복사해서 붙여 넣어도 되지만, 직접 치면 손이 코드를 기억해요.
- **실행 결과** 블록은 그 셀을 실행하면 나와야 하는 결과예요. 내 결과와 비교해 보세요.
- 코드는 **위에서부터 순서대로** 실행하도록 만들었어요. 앞의 셀에서 만든 변수를 뒤의 셀에서 계속 쓰기 때문에, 중간을 건너뛰면 오류가 나요.

> 파이썬이나 라이브러리 버전에 따라 **소수점 끝자리**가 조금 다르게 나올 수 있어요. 앞자리가 같으면 괜찮아요.
{: .prompt-tip }

---

## 1. 무엇이 필요할까요

### 1-1. 이 연재에서 쓰는 도구

| 도구 | 하는 일 | 처음 쓰는 편 |
|---|---|---|
| **파이썬(Python)** | 코드를 쓰는 언어 | 1편 |
| **넘파이(NumPy)** | 숫자 배열을 빠르게 계산해요 | 1편 |
| **맷플롯립(Matplotlib)** | 그래프를 그려요 | 1편 |
| **사이킷런(scikit-learn)** | 연습용 데이터와 머신러닝 도구를 줘요 | 1편 |
| **koreanize-matplotlib** | 그래프의 한글이 네모로 깨지지 않게 해 줘요 | 1편 |
| **텐서플로(TensorFlow)** | 신경망을 쉽게 만드는 도구예요 | 5편 |
| **싸이파이(SciPy)** | 과학 계산 도구예요. 사이킷런을 설치하면 함께 설치돼요 | 6편 |

### 1-2. 노트북이란?

**노트북(notebook)**은 코드와 실행 결과를 **한 화면에 차례대로** 쌓아 가는 파일이에요. 확장자는 `.ipynb`예요. 코드를 조금 쓰고 바로 실행해서 결과를 보고, 다음 코드를 이어서 쓰기 좋아서 머신러닝 공부에 가장 많이 써요.

![주피터 노트북 화면의 구성](/assets/img/posts/ml-basics/0-01-notebook.png)
_노트북 화면이에요. 코드를 쓰는 칸(셀)과 그 아래에 나오는 실행 결과가 한 쌍이에요._

- **① 코드 셀**: 코드를 쓰는 칸이에요.
- **② 실행 번호**: 이 셀을 몇 번째로 실행했는지 알려 줘요. 아직 실행하지 않았으면 비어 있어요.
- **③ 실행 결과**: `print()`로 출력한 내용이 셀 바로 아래에 나와요.
- **④ 그래프**: 그래프도 셀 바로 아래에 그려져요.

노트북을 실행하는 방법은 두 가지예요.

| | 방법 A: 구글 코랩 | 방법 B: 내 컴퓨터 |
|---|---|---|
| 설치 | **필요 없어요** (브라우저만 있으면 돼요) | 파이썬과 라이브러리를 설치해요 |
| 필요한 것 | 구글 계정 | 내 컴퓨터 (Windows, macOS) |
| 장점 | 바로 시작할 수 있어요 | 인터넷이 없어도 되고, 파일이 내 컴퓨터에 남아요 |
| 단점 | 한동안 안 쓰면 연결이 끊겨서 다시 실행해야 해요 | 처음 설치가 조금 번거로워요 |

**처음이라면 방법 A(코랩)를 추천해요.** 설치에서 막히지 않고 바로 1편을 시작할 수 있어요. 둘 중 하나만 하면 되니, 해당하는 부분만 따라오세요.

---

## 2. 방법 A: 구글 코랩으로 시작하기

**구글 코랩(Google Colab)**은 구글이 제공하는 무료 온라인 노트북이에요. 넘파이, 맷플롯립, 사이킷런, 텐서플로가 이미 설치되어 있어요.

### 2-1. 새 노트북 만들기

1. 구글 계정으로 로그인한 상태에서 `colab.research.google.com`에 접속해요.
2. 처음 열리는 창에서 **새 노트북**을 눌러요. 창이 안 보이면 위쪽 메뉴에서 **파일 → Drive의 새 노트북**을 눌러도 돼요. (영어 화면이면 File → New notebook in Drive)
3. 왼쪽 위의 파일 이름 `Untitled0.ipynb`를 눌러서 `ml-00-setup.ipynb`로 바꿔요.

만든 노트북은 내 구글 드라이브의 **Colab Notebooks** 폴더에 자동으로 저장돼요.

### 2-2. 한글 글꼴 도구 설치하기

코랩에는 `koreanize-matplotlib`만 빠져 있어서 직접 설치해야 해요. 첫 번째 셀에 아래 코드를 쓰고, **Shift + Enter**를 눌러 실행해요.

```python
!pip install koreanize-matplotlib
```
{: file="[코드 0-1] 코랩에서만: 한글 글꼴 도구 설치" }

```text
Successfully installed koreanize-matplotlib-0.1.1
```
{: file="실행 결과 (마지막 줄)" }

- 맨 앞의 `!`는 "이 줄은 파이썬 코드가 아니라 **명령어**로 실행해 줘"라는 뜻이에요. `pip install`은 라이브러리를 설치하는 명령어예요.
- 설치 과정이 여러 줄 출력되고, 마지막에 `Successfully installed ...`가 나오면 성공이에요. 버전 번호는 달라도 괜찮아요.

> **코랩은 연결이 끊기면 설치한 게 사라져요**
> 코랩은 한동안 쓰지 않으면 연결(런타임)이 끊기고, 다시 연결하면 **직접 설치한 라이브러리가 사라져요.** 그래서 노트북을 다시 열 때마다 이 `!pip install` 셀을 **가장 먼저 한 번** 실행해 주세요. 1편부터도 노트북의 첫 셀에 이 줄을 넣어 두면 편해요.
{: .prompt-warning }

이제 아래의 **4. 설치 확인하기**로 넘어가세요. (3번은 내 컴퓨터에 설치하는 방법이라 건너뛰어도 돼요.)

---

## 3. 방법 B: 내 컴퓨터에 설치하기

### 3-1. 파이썬 설치하기

1. `python.org`에 접속해서 **Downloads** 메뉴로 가요.
2. **파이썬 3.12** 버전을 내려받아 설치해요. (3.12를 추천하는 이유는 5편에서 쓰는 텐서플로가 가장 안정적으로 설치되는 버전이기 때문이에요.)
3. **Windows**라면 설치 첫 화면 아래쪽의 **Add python.exe to PATH**를 꼭 체크하고 설치해요. 이걸 빼먹으면 명령어 창에서 `python`을 찾지 못해요.

설치가 끝나면 **명령어 창**을 열어 버전을 확인해요. Windows는 시작 메뉴에서 **PowerShell**, macOS는 **터미널**을 열면 돼요.

```bash
python --version
```
{: file="Windows (PowerShell)" }

```bash
python3 --version
```
{: file="macOS (터미널)" }

```text
Python 3.12.x
```
{: file="실행 결과" }

> 앞으로 나오는 명령어에서 Windows는 `python`, macOS는 `python3`라고 쓰면 돼요. 가상 환경을 켠 뒤에는 둘 다 `python`으로 써도 괜찮아요.
{: .prompt-tip }

### 3-2. 실습 폴더와 가상 환경 만들기

**가상 환경**은 이 연재에서 쓸 라이브러리만 따로 담아 두는 상자예요. 다른 프로그램의 라이브러리와 섞이지 않게 해 줘요. 실습 폴더 `ml-study`를 만들고 그 안에 가상 환경을 만들어요.

```bash
mkdir ml-study
cd ml-study
python -m venv .venv
.venv\Scripts\activate
```
{: file="Windows (PowerShell)" }

```bash
mkdir ml-study
cd ml-study
python3 -m venv .venv
source .venv/bin/activate
```
{: file="macOS (터미널)" }

- `mkdir ml-study`: `ml-study` 폴더를 만들어요.
- `cd ml-study`: 그 폴더 안으로 들어가요.
- `python -m venv .venv`: 폴더 안에 `.venv`라는 가상 환경을 만들어요.
- 마지막 줄은 가상 환경을 **켜는** 명령어예요. 성공하면 명령어 창의 맨 앞에 `(.venv)`가 붙어요.

> **Windows에서 "스크립트를 실행할 수 없습니다" 오류가 나면**
> PowerShell이 처음에는 스크립트 실행을 막아 두기 때문이에요. 아래 명령어를 한 번 실행하고 `Y`를 입력한 뒤, 가상 환경을 켜는 명령어를 다시 실행하세요.
>
> ```bash
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```
{: .prompt-warning }

### 3-3. 라이브러리 설치하기

가상 환경이 켜진 상태(`(.venv)`가 보이는 상태)에서 필요한 라이브러리를 한 번에 설치해요. Windows와 macOS 모두 같아요.

```bash
pip install numpy matplotlib scikit-learn koreanize-matplotlib setuptools jupyterlab
```
{: file="Windows, macOS 공통" }

- `jupyterlab`은 노트북을 실행하는 프로그램이에요.
- `setuptools`는 `koreanize-matplotlib`이 파이썬 3.12 이상에서 제대로 동작하려면 필요해서 함께 설치해요. 빼먹으면 `No module named 'distutils'` 오류가 나요.

설치에는 몇 분 걸릴 수 있어요. 마지막에 `Successfully installed ...`가 나오면 성공이에요.

### 3-4. 주피터랩 실행하고 새 노트북 만들기

```bash
jupyter lab
```
{: file="Windows, macOS 공통" }

1. 잠시 기다리면 브라우저가 열리면서 **주피터랩(JupyterLab)** 화면이 나와요. 자동으로 열리지 않으면 명령어 창에 나온 `http://localhost:8888/lab?token=...` 주소를 브라우저에 붙여 넣어요.
2. 첫 화면(Launcher)의 **Notebook** 아래 **Python 3 (ipykernel)**을 눌러 새 노트북을 만들어요.
3. 왼쪽 파일 목록에서 새로 생긴 `Untitled.ipynb`를 마우스 오른쪽 버튼으로 누르고 **Rename**을 눌러 `ml-00-setup.ipynb`로 바꿔요.

주피터랩을 끌 때는 브라우저 창을 닫고, 명령어 창에서 **Ctrl + C**를 누르면 돼요.

### 3-5. 다음에 다시 열 때

다음부터는 설치 없이 세 줄이면 돼요. 명령어 창을 열고 실습 폴더로 가서 가상 환경을 켠 뒤 주피터랩을 실행해요.

```bash
cd ml-study
.venv\Scripts\activate
jupyter lab
```
{: file="Windows (PowerShell)" }

```bash
cd ml-study
source .venv/bin/activate
jupyter lab
```
{: file="macOS (터미널)" }

> **VS Code를 쓰고 싶다면**
> VS Code에 **Python**과 **Jupyter** 확장을 설치하면 `.ipynb` 파일을 VS Code 안에서 열어 실행할 수 있어요. 오른쪽 위의 **커널 선택**에서 `ml-study/.venv`의 파이썬을 고르면 위에서 설치한 라이브러리를 그대로 써요.
{: .prompt-info }

---

## 4. 설치 확인하기

코랩이든 내 컴퓨터든, 이제 `ml-00-setup.ipynb`에서 두 개의 셀을 실행해 볼게요.

### 4-1. 버전 확인하기

```python
import sys
import numpy as np
import matplotlib
import sklearn

print('파이썬', sys.version.split()[0])
print('넘파이', np.__version__)
print('맷플롯립', matplotlib.__version__)
print('사이킷런', sklearn.__version__)
```
{: file="[코드 0-2] 버전 확인하기" }

```text
파이썬 3.13.18
넘파이 2.5.5
맷플롯립 3.11.2
사이킷런 1.9.1
```
{: file="실행 결과 (예시)" }

- `import`는 라이브러리를 **불러오는** 명령이에요. `import numpy as np`는 넘파이를 불러와서 앞으로 `np`라는 짧은 이름으로 부르겠다는 뜻이에요.
- `__version__`은 라이브러리의 버전 번호예요.
- 버전 번호는 설치한 시기에 따라 달라요. **오류 없이 네 줄이 나오면 성공**이에요.

### 4-2. 한글 그래프 그려 보기

```python
import matplotlib.pyplot as plt
import koreanize_matplotlib

x = [1, 2, 3, 4, 5]
y = [3, 5, 7, 9, 11]
plt.plot(x, y, marker='o')
plt.title('첫 번째 그래프: y = 2x + 1')
plt.xlabel('x')
plt.ylabel('y')
plt.show()
```
{: file="[코드 0-3] 한글 그래프 그려 보기" }

- `import koreanize_matplotlib` 한 줄만 쓰면 그래프의 한글 글꼴이 설정돼요. 이 줄이 없으면 제목의 한글이 □□□처럼 네모로 나와요.
- `plt.plot(x, y, marker='o')`: x와 y 목록의 같은 번호끼리 점을 찍고 선으로 이어요. `marker='o'`는 점을 동그라미로 표시하라는 뜻이에요.
- `plt.title()`, `plt.xlabel()`, `plt.ylabel()`: 그래프 제목과 x축, y축 이름이에요.
- `plt.show()`: 그래프를 화면에 그려요.

실행하면 위의 노트북 화면 그림처럼 **오른쪽 위로 올라가는 직선**이 그려지고, 제목의 한글이 제대로 보이면 준비 완료예요.

---

## 5. 노트북을 쓸 때 알아 둘 다섯 가지

**① 셀 실행은 Shift + Enter**
실행하고 아래 셀로 넘어가요. 마지막 셀이면 새 셀이 생겨요. 코랩은 셀 왼쪽의 ▶ 버튼을 눌러도 돼요.

**② 새 셀 만들기**
코랩은 위쪽의 **+ 코드** 버튼, 주피터랩은 위쪽의 **+** 버튼을 눌러요.

**③ 셀은 위에서부터 순서대로 실행해요**
노트북은 **실행한 순서대로** 기억해요. 앞의 셀을 실행하지 않고 뒤의 셀부터 실행하면, 아직 만들어지지 않은 변수를 쓰게 되어 오류가 나요.

![셀 실행 순서에 따라 결과가 달라지는 예](/assets/img/posts/ml-basics/0-02-run-order.svg)
_왼쪽은 위에서부터 실행해서 15가 나왔고, 오른쪽은 아래 셀을 먼저 실행해서 오류가 났어요._

`NameError: name 'a' is not defined`는 "a라는 이름을 모른다"는 뜻이에요. 이 오류가 나면 **앞의 셀을 실행했는지** 먼저 확인하세요.

**④ 꼬였을 때는 처음부터 다시 실행해요**
여러 셀을 고치고 다시 실행하다 보면 상태가 꼬일 때가 있어요. 그럴 때는 모든 변수를 지우고 처음부터 다시 실행해요.

- 코랩: **런타임 → 다시 시작 및 모두 실행**
- 주피터랩: **Kernel → Restart Kernel and Run All Cells...**

**⑤ 저장은 Ctrl + S**
macOS는 **Cmd + S**예요. 코랩은 자동으로 저장되지만, 습관처럼 눌러 두면 좋아요.

---

## 6. 5편을 위한 텐서플로 설치

텐서플로는 5편에서 처음 써요. 지금 설치하지 않아도 돼요.

- **코랩**: 이미 설치되어 있어서 따로 할 일이 없어요.
- **내 컴퓨터**: 가상 환경을 켠 상태에서 아래 명령어를 실행해요.

```bash
pip install tensorflow
```
{: file="5편 전에, 내 컴퓨터에서만" }

> 텐서플로는 지원하는 파이썬 버전이 정해져 있어요. 설치가 안 되면 파이썬 버전을 확인하고, 3.12로 가상 환경을 다시 만들어 설치해 보세요.
{: .prompt-info }

---

## 7. 자주 만나는 오류

| 오류 메시지 | 원인 | 해결 방법 |
|---|---|---|
| `ModuleNotFoundError: No module named 'sklearn'` | 라이브러리가 설치되지 않았어요 | 코랩은 `!pip install scikit-learn`, 내 컴퓨터는 가상 환경을 켜고 `pip install scikit-learn` |
| `No module named 'distutils'` | 파이썬 3.12 이상에서 `koreanize-matplotlib`에 필요한 도구가 없어요 | `pip install setuptools` (코랩은 `!pip install setuptools`) |
| 그래프의 한글이 □□□로 나와요 | `import koreanize_matplotlib`을 실행하지 않았어요 | 그래프를 그리기 전에 이 줄을 실행해요 |
| `NameError: name '...' is not defined` | 앞의 셀을 실행하지 않았어요 | 위에서부터 순서대로 다시 실행해요 |
| `'python'은(는) 내부 또는 외부 명령...이 아닙니다` (Windows) | 설치할 때 PATH를 체크하지 않았어요 | 파이썬을 다시 설치하면서 **Add python.exe to PATH**를 체크해요 |
| `pip`으로 설치했는데 노트북에서 못 찾아요 (내 컴퓨터) | 가상 환경을 켜지 않고 설치했거나, 다른 파이썬으로 노트북을 열었어요 | `(.venv)`가 보이는 상태에서 설치하고, 같은 창에서 `jupyter lab`을 실행해요 |

---

## 마무리: 준비 끝 체크리스트

- [ ] 코랩 또는 내 컴퓨터에서 노트북을 열 수 있어요.
- [ ] `[코드 0-2]`를 실행해서 버전 네 줄이 나왔어요.
- [ ] `[코드 0-3]`을 실행해서 한글 제목이 있는 그래프가 그려졌어요.
- [ ] 셀은 위에서부터 순서대로 실행해야 한다는 걸 알았어요.

모두 체크했다면 준비 끝이에요. 이제 [1편](/posts/ml-basics-01-linear-regression/)에서 새 노트북 `ml-01-linear-regression.ipynb`를 만들고, 컴퓨터가 데이터만 보고 직선을 스스로 찾아가는 과정을 직접 실행해 볼게요!
