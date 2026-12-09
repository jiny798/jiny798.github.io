---
title: "[머신러닝 기초 학습 5편] 여러 개를 분류하는 다중 분류, 소프트맥스부터 케라스까지"
date: 2026-11-17 23:30:00 +0900
categories: [AI 입문, 머신러닝 기초 학습]
tags: [머신러닝, 신경망, 다중분류, 소프트맥스, 크로스엔트로피, 원핫인코딩, 패션MNIST, 텐서플로, 케라스, 파이썬]
math: true
description: 여러 개 중 하나를 고르는 다중 분류 신경망을 코드를 직접 치고 실행하면서 만듭니다. 소프트맥스와 크로스 엔트로피를 숫자로 계산해 보고, 의류 이미지 데이터로 직접 만든 신경망과 케라스 신경망을 훈련해 비교합니다.
---

> **이 글에서 배우는 것**
> 지금까지는 종양이 악성인지 양성인지, **둘 중 하나**를 고르는 이진 분류만 했어요. 이번에는 티셔츠, 바지, 가방, 운동화처럼 **여러 개 중 하나**를 고르는 **다중 분류**를 배워요. 출력값을 확률로 바꿔 주는 **소프트맥스 함수**와 다중 분류용 손실 함수인 **크로스 엔트로피**를 한 셀씩 계산해 보고, 의류 이미지 6만 장으로 신경망을 직접 훈련해요. 마지막에는 딥러닝 패키지인 **텐서플로와 케라스**로 같은 신경망을 단 몇 줄로 만들어 봐요.
{: .prompt-info }

## 시작하기 전에

### 준비물

- **실습 환경**: 아직 준비하지 않았다면 [0편 실습 환경 준비하기](/posts/ml-basics-00-setup/)를 먼저 따라 해 주세요.
- **새 노트북**: `ml-05-multiclass.ipynb`를 만들어 주세요.
- **코랩이라면**: 아래의 **[코드 5-0]**을 가장 먼저 실행해 주세요. 텐서플로는 코랩에 이미 설치되어 있어요.
- **텐서플로**: 이번 편에서 처음 써요. 코랩에는 이미 설치되어 있어요. 내 컴퓨터라면 가상 환경을 켠 상태에서 아래 명령어로 설치해 주세요.

```bash
pip install tensorflow
```
{: file="내 컴퓨터에서만" }

글에 나오는 **[코드 5-1]**부터 **[코드 5-38]**까지를 노트북에 **한 셀씩 순서대로** 쳐서 실행하면 돼요. 이번 편은 4편까지의 노트북과 이어지지 않아서, 새 노트북 하나로 처음부터 끝까지 따라올 수 있어요.

> **훈련 셀은 시간이 좀 걸려요**
> 의류 이미지 4만 8천 장으로 훈련하는 셀([코드 5-22], [코드 5-26], [코드 5-32], [코드 5-37], [코드 5-38])은 셀 하나에 30초에서 2분쯤 걸려요(이 글을 쓴 컴퓨터 기준. 코랩은 더 걸릴 수 있어요). 실행 번호 자리에 `*`가 보이면 아직 실행 중이라는 뜻이니 기다려 주세요.
{: .prompt-warning }

> 이번 편에는 지수 함수 $$e^z$$와 로그 $$\log$$, 그리고 분수를 미분하는 방법이 자주 나와요. 이 부분이 낯설다면 **[보충] 지수 함수, 로그, 분수의 미분 쉽게 이해하기**를 먼저 읽고 오면 훨씬 수월해요. [보충 글 바로 가기](/posts/ml-basics-extra-02-exp-log/)
{: .prompt-tip }

### 코랩이라면 이 셀부터 실행하세요

```python
!pip install koreanize-matplotlib
```
{: file="[코드 5-0] 코랩에서만: 한글 글꼴 도구 설치" }

> **`No module named 'koreanize_matplotlib'` 오류가 나면**
> 이 셀을 실행하지 않고 [코드 5-1]을 실행해서 그래요. 이 셀을 실행해서 마지막 줄에 `Successfully installed koreanize-matplotlib-...`가 나온 뒤, [코드 5-1]을 다시 실행하면 돼요. 코랩은 연결이 끊기면 설치한 라이브러리가 사라지니까, **노트북을 다시 열 때마다 이 셀을 가장 먼저** 실행해 주세요. 내 컴퓨터에서 실습한다면 0편에서 이미 설치했으니 건너뛰어도 돼요.
{: .prompt-warning }

### 이번 편에서 할 일

![5편 학습 지도](/assets/img/posts/ml-basics/5-c01-roadmap.svg)
_화살표 순서대로 진행해요. 상자 아래 번호가 그 단계에서 실행할 코드예요._

---

## 파트 1. 다중 분류 신경망은 출력층만 달라요

코드를 치기 전에 이번 편의 신경망이 4편과 무엇이 다른지부터 볼게요.

### 1-1. 이진 분류 신경망 다시 보기

4편에서 만든 2층 신경망은 이진 분류를 위해 **출력층에 뉴런을 하나만** 두었어요. 출력층의 활성화 출력(시그모이드를 통과한 값)이 0.5보다 크면 양성 클래스, 아니면 음성 클래스로 분류했죠.

뉴런이 하나뿐인데 두 클래스를 구분할 수 있었던 건, 출력값 $$\hat{y}$$ 하나가 "양성일 확률"을 뜻하고 "음성일 확률"은 $$1 - \hat{y}$$로 저절로 정해지기 때문이에요. "양성 종양일 확률이 0.9"라고만 말해도 "악성 종양일 확률은 0.1"이라는 걸 알 수 있죠.

### 1-2. 클래스 수만큼 출력 뉴런을 둬요

그런데 자동차, 비행기, 로켓 중 하나를 고르는 문제라면 어떨까요? "자동차일 확률이 0.6"이라는 것만으로는 나머지 0.4가 비행기와 로켓에 어떻게 나뉘는지 알 수 없어요. 그래서 다중 분류 신경망은 **출력층에 분류할 클래스 개수만큼 뉴런을 둬요.** 클래스가 3개면 출력 뉴런도 3개, 10개면 10개예요.

![이진 분류 신경망과 다중 분류 신경망](/assets/img/posts/ml-basics/5-01-binary-vs-multi.svg)
_입력층과 은닉층은 똑같고, 출력층의 뉴런 개수만 달라요._

- **이진 분류**: 양성 클래스에 대한 확률 $$\hat{y}$$ **하나**만 출력해요.
- **다중 분류**: 클래스마다 확률을 하나씩 출력하고, **가장 큰 값을 가진 클래스**를 정답으로 예측해요.

4편의 규칙 "가중치 행렬의 크기 = (입력의 개수, 출력의 개수)"를 떠올리면, 출력층 가중치 $$\boldsymbol{W}_2$$의 크기는 **(은닉층의 뉴런 개수, 클래스 개수)**가 돼요.

---

## 파트 2. 소프트맥스 함수: 출력의 합을 1로 만들기

### 2-1. 시그모이드만 쓰면 생기는 문제

먼저 라이브러리를 불러올게요.

```python
import numpy as np
import matplotlib.pyplot as plt
import koreanize_matplotlib            # 그래프에서 한글이 깨지지 않게 해 줘요
```
{: file="[코드 5-1] 라이브러리 불러오기" }

자동차, 비행기, 로켓 이미지를 분류하는 신경망이 있다고 해 볼게요. 출력층의 세 뉴런에 지금까지처럼 **시그모이드 함수**를 쓰면, 두 자동차 사진에 대한 출력이 이렇게 나올 수 있어요.

| | 자동차 | 비행기 | 로켓 |
|---|---|---|---|
| 왼쪽 샘플 (스포츠카 사진) | 0.9 | 0.8 | 0.7 |
| 오른쪽 샘플 (오래된 자동차 사진) | 0.5 | 0.2 | 0.1 |

두 샘플 모두 자동차의 값이 가장 크니까 "자동차"라고 예측해요. 그런데 **어느 쪽이 더 확신 있게 자동차라고 말한 걸까요?** 출력값을 모두 더해 볼게요.

```python
a_left = np.array([0.9, 0.8, 0.7])    # 스포츠카 사진: 시그모이드 출력 (자동차, 비행기, 로켓)
a_right = np.array([0.5, 0.2, 0.1])   # 오래된 자동차 사진
print(a_left.sum(), a_right.sum())
```
{: file="[코드 5-2] 시그모이드 출력의 합 확인하기" }

```text
2.4000000000000004 0.7999999999999999
```
{: file="실행 결과" }

- 왼쪽의 합은 2.4, 오른쪽은 0.8이에요. (끝자리 `...0004`는 컴퓨터의 소수 계산 오차예요.)
- 왼쪽은 뉴런들이 각자 "90% 자동차", "80% 비행기", "70% 로켓"이라고 주장하고 있어요. 셋 다 확신에 차 있으니 사실상 **헷갈리고 있는 거예요.**
- 문제는 **합이 1이 아니라서** 서로 공정하게 비교할 수 없다는 거예요. 시그모이드는 뉴런마다 따로따로 0~1 사이 값을 만들 뿐, 다른 뉴런의 값은 신경 쓰지 않거든요.

### 2-2. 소프트맥스 함수의 정의

이 문제를 해결하는 함수가 **소프트맥스 함수(softmax function)**예요. 소프트맥스는 출력값들을 **합이 1이 되도록** 바꿔 줘요. 합이 1이면 각 값을 진짜 확률처럼 비교할 수 있어요.

출력이 3개일 때 소프트맥스는 이렇게 생겼어요. $$z_1, z_2, z_3$$는 출력층의 세 뉴런이 계산한 **선형 출력**(가중치 곱의 합 + 절편)이고, $$e$$는 약 2.718인 **자연 상수**예요.

$$
a_1 = \frac{e^{z_1}}{e^{z_1} + e^{z_2} + e^{z_3}}, \quad
a_2 = \frac{e^{z_2}}{e^{z_1} + e^{z_2} + e^{z_3}}, \quad
a_3 = \frac{e^{z_3}}{e^{z_1} + e^{z_2} + e^{z_3}}
$$

하는 일은 딱 두 단계예요.

1. 각 출력을 $$e^z$$로 바꿔요. (지수 함수는 항상 **양수**를 만들고, 큰 값을 **더 크게** 벌려 줘요.)
2. 그 값들을 **모두 더한 값으로 나눠요.** 전체에서 내 몫이 얼마인지 비율을 구하는 거예요.

피자 한 판을 각자 낸 돈의 비율대로 나누는 것과 같아요. 비율이니까 다 합치면 반드시 1(피자 한 판)이 돼요. 클래스가 $$c$$개면 이렇게 써요.

$$
a_i = \frac{e^{z_i}}{\sum_{k=1}^{c} e^{z_k}}
$$

### 2-3. 숫자로 직접 계산하기

소프트맥스에는 시그모이드를 통과하기 **전**의 값 $$z$$가 필요해요. 시그모이드 공식 $$a = \frac{1}{1+e^{-z}}$$을 $$z$$에 대해 거꾸로 풀면 $$z = -\ln\left(\frac{1}{a} - 1\right)$$이 되니까, 이걸로 $$z$$를 되돌려요. ($$\ln$$은 $$e$$를 밑으로 하는 로그이고, 넘파이에서는 `np.log()`예요.)

```python
z_left = -np.log(1 / a_left - 1)     # 시그모이드를 거꾸로 풀면 z = -ln(1/a - 1)
z_right = -np.log(1 / a_right - 1)
print(np.round(z_left, 2))
print(np.round(z_right, 2))
```
{: file="[코드 5-3] 시그모이드 이전의 값 z 되돌리기" }

```text
[2.2  1.39 0.85]
[-0.   -1.39 -2.2 ]
```
{: file="실행 결과" }

넘파이 배열 연산이라 세 값이 한 번에 계산됐어요. 둘째 줄의 `-0.`은 0과 같은 값이에요(0.5의 z는 0이에요). 이제 왼쪽 샘플에 소프트맥스를 한 단계씩 적용해 볼게요.

```python
exp_left = np.exp(z_left)               # ① 각 z를 e^z로 바꾸기
print(np.round(exp_left, 2))
print(np.round(exp_left.sum(), 2))      # ② 모두 더하기
print(np.round(exp_left / exp_left.sum(), 2))   # ③ 합으로 나누기
```
{: file="[코드 5-4] 소프트맥스를 한 단계씩 계산하기" }

```text
[9.   4.   2.33]
15.33
[0.59 0.26 0.15]
```
{: file="실행 결과" }

![소프트맥스 함수의 계산 과정](/assets/img/posts/ml-basics/5-03-softmax-steps.svg)
_[코드 5-4]가 한 일을 그림으로 그렸어요. e^z로 바꾸고, 모두 더하고, 합으로 나눠요._

- ① $$e^{2.20} = 9.00$$, $$e^{1.39} = 4.00$$, $$e^{0.85} = 2.33$$으로 바뀌었어요.
- ② 모두 더하면 15.33이에요.
- ③ 각각을 15.33으로 나누면 0.59, 0.26, 0.15예요. 합이 1이 됐어요. 왼쪽 샘플은 **자동차일 확률이 59%**예요.

이 세 단계를 함수 하나로 묶어서, 두 샘플을 모두 계산해 볼게요.

```python
def softmax(z):
    exp_z = np.exp(z)
    return exp_z / np.sum(exp_z)

print(np.round(softmax(z_left), 2))
print(np.round(softmax(z_right), 2))
print(softmax(z_right).sum())
```
{: file="[코드 5-5] softmax() 함수 만들기" }

```text
[0.59 0.26 0.15]
[0.73 0.18 0.08]
0.9999999999999999
```
{: file="실행 결과" }

오른쪽 샘플은 **자동차일 확률이 73%**예요. 세 번째 줄을 보면 합도 1이에요(끝자리는 소수 계산 오차예요).

![시그모이드만 쓴 출력과 소프트맥스를 쓴 출력](/assets/img/posts/ml-basics/5-02-sigmoid-vs-softmax.svg)
_시그모이드만 쓰면 왼쪽이 더 확신하는 것처럼 보이지만, 소프트맥스로 바꾸면 오른쪽이 더 확신하고 있어요._

숫자만 보고는 왼쪽(0.9)이 더 확신하는 것 같았지만, 합을 1로 맞추니 **오른쪽 샘플이 자동차일 가능성이 더 높다(73% > 59%)**는 걸 확실히 말할 수 있게 됐어요.

> $$e^z$$가 9, 4, 2.33처럼 깔끔하게 나온 건 우연이 아니에요. $$z = -\ln\left(\frac{1}{a}-1\right)$$이면 $$e^z = \frac{a}{1-a}$$이고, 이건 2편에서 배운 **오즈(odds)**예요. 0.9의 오즈는 $$0.9 \div 0.1 = 9$$, 0.8의 오즈는 $$0.8 \div 0.2 = 4$$죠.
{: .prompt-info }

### 2-4. 소프트맥스는 출력층 전체에 하나

시그모이드는 뉴런마다 따로 붙어 있었지만, 소프트맥스는 **출력층의 모든 출력을 한꺼번에** 받아서 처리해요. 분모에 모든 뉴런의 값이 들어가니까요. 그래서 신경망 그림에서는 출력층 오른쪽에 소프트맥스 함수 하나를 그려서 표현해요.

---

## 파트 3. 크로스 엔트로피 손실 함수

### 3-1. 로지스틱 손실 함수의 일반화 버전

확률을 얻었으니, 이제 가중치를 고치기 위한 **손실 함수**가 필요해요. 다중 분류에서는 **크로스 엔트로피(cross entropy) 손실 함수**를 써요. 2편에서 배운 **로지스틱 손실 함수의 일반화 버전**이에요.

$$
\begin{aligned}
\text{크로스 엔트로피:}\quad L &= -\sum_{c=1}^{C} y_c \log(a_c) = -\bigl(y_1\log(a_1) + y_2\log(a_2) + \cdots + y_C\log(a_C)\bigr) \\
\text{로지스틱 손실:}\quad L &= -\bigl(y\log(a) + (1-y)\log(1-a)\bigr)
\end{aligned}
$$

- $$C$$는 **전체 클래스 개수**예요. 자동차, 비행기, 로켓이면 3이에요.
- $$y_c$$는 $$c$$번째 클래스의 **타깃**이에요. **정답 클래스의 타깃은 1이고, 나머지는 0**이에요.
- $$a_c$$는 $$c$$번째 클래스에 대한 소프트맥스의 출력(확률)이에요.

### 3-2. 결국 정답 클래스의 항만 남아요

타깃이 0인 항은 곱하면 0이 되니까 모두 사라져요. 오른쪽 샘플(정답: 자동차)로 계산해 볼게요.

```python
y_car = np.array([1, 0, 0])            # 정답: 자동차 (정답 자리만 1)
a = softmax(z_right)
loss = -np.sum(y_car * np.log(a))       # 크로스 엔트로피
print(round(loss, 2))
print(round(-np.log(a[0]), 2))          # 정답 클래스 확률의 -log
```
{: file="[코드 5-6] 크로스 엔트로피 손실 계산하기" }

```text
0.31
0.31
```
{: file="실행 결과" }

- `y_car = [1, 0, 0]`: 정답 자리만 1인 타깃이에요. 이런 모양을 **원-핫**이라고 하는데, 파트 7에서 자세히 봐요.
- `y_car * np.log(a)`: 같은 자리끼리 곱하면 0인 자리는 모두 0이 되고, 자동차 자리의 $$\log 0.73$$만 남아요.
- 두 줄의 결과가 똑같아요. 크로스 엔트로피는 결국 **정답 클래스의 확률에 $$-\log$$를 붙인 값**이에요.

$$
L = -\log(a_{\text{정답}})
$$

정답에 준 확률이 손실에 어떤 영향을 주는지 숫자와 그래프로 볼게요.

```python
for p in [0.9, 0.5, 0.1]:
    print(p, round(-np.log(p), 2))

p = np.linspace(0.01, 1, 100)
plt.plot(p, -np.log(p))
plt.xlabel('정답 클래스에 준 확률')
plt.ylabel('손실 (-log)')
plt.show()
```
{: file="[코드 5-7] 정답 확률에 따른 손실 그려 보기" }

```text
0.9 0.11
0.5 0.69
0.1 2.3
```
{: file="실행 결과" }

![정답 확률에 따른 크로스 엔트로피 손실](/assets/img/posts/ml-basics/5-out-07-ce-loss.svg)
_[코드 5-7]의 실행 결과예요. 정답에 준 확률이 0에 가까울수록 손실이 급격히 커져요._

- 정답에 확률 0.9를 줬다면 손실은 0.11로 아주 작아요.
- 0.5를 줬다면 0.69예요.
- 0.1밖에 안 줬다면 2.3으로 커져요. 0에 가까워질수록 손실이 **끝없이** 커져요. 확신을 가지고 틀릴수록 큰 벌점을 받는 구조예요.

### 3-3. 로지스틱 손실과 크로스 엔트로피는 사실 같은 식이에요

로지스틱 손실 함수를 타깃이 양성일 때와 음성일 때로 나눠 보면 이래요.

$$
L =
\begin{cases}
-\log a & (y = 1, \text{ 양성 클래스인 경우}) \\
-\log(1-a) & (y = 0, \text{ 음성 클래스인 경우})
\end{cases}
$$

이진 분류에서 $$a$$는 양성 클래스의 확률이고, $$1-a$$는 음성 클래스의 확률이에요. 두 경우 모두 "정답 클래스의 확률에 $$-\log$$를 붙인 값"이죠. 로지스틱 손실은 크로스 엔트로피에서 클래스가 2개뿐인 특별한 경우예요.

---

## 파트 4. 크로스 엔트로피 손실 함수 미분하기

경사 하강법을 쓰려면 손실 함수를 미분해야 해요. 자동차, 비행기, 로켓의 3개 클래스로 유도하고, 마지막에 코드로 맞는지 확인할게요.

> 이 파트는 이번 편에서 가장 수학이 많은 부분이에요. 결론만 먼저 말하면 **"로지스틱 손실의 미분과 똑같이 $$-(y-a)$$가 나와서, 4편의 역전파 코드를 그대로 쓸 수 있다"**예요. 수식이 부담스러우면 4-5의 코드만 실행해 봐도 괜찮아요.
{: .prompt-tip }

### 4-1. 주의할 점: z₁ 하나가 a₁, a₂, a₃ 모두를 바꿔요

먼저 $$\frac{\partial L}{\partial z_1}$$을 구할 거예요. 시그모이드에서는 $$z_1$$이 $$a_1$$에만 영향을 줬어요. 그런데 소프트맥스는 분모에 $$e^{z_1}$$이 들어 있어서, $$z_1$$이 바뀌면 **분모가 바뀌고, 그래서 $$a_1, a_2, a_3$$가 모두 바뀌어요.**

![z1이 소프트맥스의 세 출력 모두에 영향을 주는 모습](/assets/img/posts/ml-basics/5-05-softmax-paths.svg)
_z1에서 손실 L까지 가는 길이 세 갈래예요._

그래서 연쇄 법칙도 세 갈래 길을 **모두 더해야** 해요.

$$
\frac{\partial L}{\partial z_1}
= \frac{\partial L}{\partial a_1}\frac{\partial a_1}{\partial z_1}
+ \frac{\partial L}{\partial a_2}\frac{\partial a_2}{\partial z_1}
+ \frac{\partial L}{\partial a_3}\frac{\partial a_3}{\partial z_1}
$$

> 어떤 값이 여러 길을 통해 결과에 영향을 주면, **각 길의 영향을 모두 더해요.** 물건 가격이 오르면 내 지출이 "직접 사는 물건"과 "그 물건이 들어간 다른 상품" 두 길로 늘어나는 것과 비슷해요.
{: .prompt-info }

### 4-2. 손실을 a로 미분하기

$$L = -(y_1\log a_1 + y_2\log a_2 + y_3\log a_3)$$을 $$a_1$$로 미분하면, $$a_1$$이 없는 항은 사라지고 $$y_1\log a_1$$만 남아요. $$\log a$$의 도함수는 $$\frac{1}{a}$$이에요.

$$
\frac{\partial L}{\partial a_1} = -\frac{y_1}{a_1}, \qquad
\frac{\partial L}{\partial a_2} = -\frac{y_2}{a_2}, \qquad
\frac{\partial L}{\partial a_3} = -\frac{y_3}{a_3}
$$

### 4-3. 소프트맥스를 z₁로 미분하기

소프트맥스는 분수라서 **분수의 미분 공식(몫의 미분)**을 써요.

$$
\left(\frac{f}{g}\right)' = \frac{f'g - fg'}{g^2}
$$

분모를 $$S = e^{z_1} + e^{z_2} + e^{z_3}$$로 부를게요. 미리 알아 둘 사실은 두 가지예요.

- $$e^{z_1}$$을 $$z_1$$로 미분하면 그대로 $$e^{z_1}$$이에요.
- $$S$$를 $$z_1$$로 미분하면 $$e^{z_1}$$만 남아요. ($$e^{z_2}$$, $$e^{z_3}$$는 상수예요.)

**① $$a_1$$을 $$z_1$$로 미분 (자기 자신)**

$$
\frac{\partial a_1}{\partial z_1}
= \frac{e^{z_1}\cdot S - e^{z_1}\cdot e^{z_1}}{S^2}
= \frac{e^{z_1}}{S} - \left(\frac{e^{z_1}}{S}\right)^2
= a_1(1 - a_1)
$$

시그모이드의 도함수 $$a(1-a)$$와 모양이 똑같아요.

**② $$a_2$$를 $$z_1$$로 미분 (다른 출력)**

분자 $$e^{z_2}$$에는 $$z_1$$이 없으니 분자의 미분은 0이에요.

$$
\frac{\partial a_2}{\partial z_1}
= \frac{0\cdot S - e^{z_2}\cdot e^{z_1}}{S^2}
= -a_2 a_1
$$

**③ $$a_3$$를 $$z_1$$로 미분**도 같은 방법으로 $$-a_3 a_1$$이에요.

내 출력은 $$z_1$$이 커지면 **커지고**, 다른 출력은 **작아져요**. 합이 항상 1이어야 하니까, 하나가 커지면 나머지가 줄어드는 게 당연하죠.

### 4-4. 모두 합치기

$$
\begin{aligned}
\frac{\partial L}{\partial z_1}
&= \left(-\frac{y_1}{a_1}\right)a_1(1-a_1) + \left(-\frac{y_2}{a_2}\right)(-a_2a_1) + \left(-\frac{y_3}{a_3}\right)(-a_3a_1) \\
&= -y_1(1-a_1) + y_2a_1 + y_3a_1 \\
&= -y_1 + (y_1 + y_2 + y_3)\,a_1
\end{aligned}
$$

정답 타깃만 1이고 나머지는 0이니까 **타깃의 합 $$y_1 + y_2 + y_3$$는 항상 1**이에요. 그러면 식이 깔끔해져요.

$$
\frac{\partial L}{\partial z_1} = -(y_1 - a_1)
\qquad\Rightarrow\qquad
\frac{\partial L}{\partial \boldsymbol{z}} = -(\boldsymbol{y} - \boldsymbol{a})
$$

**2편의 로지스틱 손실 미분과 정확히 같은 모양이에요!** 그래서 4편의 `backprop()`을 그대로 쓸 수 있고, 오차도 똑같이 `err = -(y - a)`로 계산하면 돼요.

### 4-5. 코드로 확인하기

정말 맞는지 코드로 확인해 볼게요. 출력층의 선형 출력이 $$\boldsymbol{z} = [1.0,\ 0.5,\ -0.5]$$이고 정답이 두 번째 클래스라고 해 볼게요.

```python
z = np.array([1.0, 0.5, -0.5])        # 출력층의 선형 출력
y = np.array([0, 1, 0])               # 정답: 두 번째 클래스
a = softmax(z)
print(np.round(a, 4))
print(np.round(-(y - a), 4))          # 유도한 미분 공식 -(y - a)
```
{: file="[코드 5-8] 미분 공식 확인하기: 유도한 식" }

```text
[0.5465 0.3315 0.122 ]
[ 0.5465 -0.6685  0.122 ]
```
{: file="실행 결과" }

첫째 줄은 소프트맥스 확률, 둘째 줄은 우리가 유도한 미분 공식의 값이에요. 이번에는 $$z$$를 아주 조금(0.000001)씩 움직여서 손실이 얼마나 변하는지 **직접 재 볼게요.** 이런 방법을 **수치 미분**이라고 해요.

```python
def ce_loss(z):
    return -np.sum(y * np.log(softmax(z)))

h = 1e-6
num_grad = []
for i in range(3):
    z_h = z.copy()
    z_h[i] += h                       # z의 i번째 값만 아주 조금 키우기
    num_grad.append((ce_loss(z_h) - ce_loss(z)) / h)
print(np.round(num_grad, 4))
```
{: file="[코드 5-9] 미분 공식 확인하기: 직접 재기" }

```text
[ 0.5465 -0.6685  0.122 ]
```
{: file="실행 결과" }

- `z.copy()`: 원래 `z`를 건드리지 않으려고 복사본을 만들어요.
- `z_h[i] += h`: i번째 값만 아주 조금 키워요. 나머지는 그대로예요(편미분).
- `(손실 변화) / h`: 손실이 몇 배만큼 변했는지예요.

수치 미분 결과가 유도한 공식과 **소수점 아래 4자리까지 똑같아요.** 해석도 자연스러워요. 정답(두 번째)에 대한 미분값은 음수라서 경사 하강법이 $$z_2$$를 **키우고**, 오답에 대한 미분값은 양수라서 $$z_1, z_3$$를 **줄여요.** 정답의 확률은 올리고 오답의 확률은 내리는 방향이에요.

---

## 파트 5. 다중 분류 신경망 구현하기: MultiClassNetwork

4편의 `MinibatchNetwork`를 고쳐서 다중 분류를 하는 `MultiClassNetwork` 클래스를 만들게요. 이번에는 상속 없이 클래스 하나에 전체 코드를 담아요.

### 5-1. 여러 샘플에 소프트맥스 한꺼번에 적용하기

[코드 5-5]의 `softmax()`는 샘플 하나만 처리했어요. 신경망에서는 출력이 (샘플 수, 클래스 수) 크기의 **행렬**로 나와서, **행(샘플)마다 따로** 소프트맥스를 적용해야 해요. 샘플 두 개로 해 볼게요.

```python
z = np.array([[0.9, 0.8, 0.7],
              [0.5, 0.2, 0.1]])        # (샘플 2개, 클래스 3개)
exp_z = np.exp(z)
print(np.round(exp_z, 2))
print(np.round(np.sum(exp_z, axis=1), 2))                    # 행(샘플)마다 합
print(np.round(exp_z / np.sum(exp_z, axis=1).reshape(-1, 1), 2))
```
{: file="[코드 5-10] 행렬에서 소프트맥스 계산하기" }

```text
[[2.46 2.23 2.01]
 [1.65 1.22 1.11]]
[6.7  3.98]
[[0.37 0.33 0.3 ]
 [0.41 0.31 0.28]]
```
{: file="실행 결과" }

- **첫째 결과 `np.exp(z)`**: 모든 원소를 $$e^z$$로 바꿨어요. 넘파이 함수라 원소별로 한꺼번에 계산돼요.
- **둘째 결과 `np.sum(exp_z, axis=1)`**: **각 행의 합**을 구했어요. `axis=1`은 "가로 방향으로 더하라"는 뜻이에요. 결과는 숫자 2개짜리 1차원 배열이에요.
- **셋째 결과**: `.reshape(-1, 1)`로 합을 **열 벡터**로 세운 뒤 나눴어요. 그래야 각 행이 **자기 행의 합**으로 나눠져요. 결과에서 각 행의 합이 1이에요.

> 열 벡터로 세우지 않고 `(2, 3)` 행렬을 `(2,)` 배열로 나누면 넘파이가 크기를 맞추지 못해 **오류**가 나요. 클래스가 2개처럼 우연히 크기가 맞으면 오류 없이 **엉뚱한 값**이 나오고요. 4편에서 본 `reshape(-1, 1)` 함정이 여기서도 나와요.
{: .prompt-warning }

### 5-2. MultiClassNetwork 클래스 만들기

[코드 5-11]은 길지만 4편의 `MinibatchNetwork`와 대부분 같아요. 달라진 곳에 주석을 달았으니, 아래 표와 함께 보면서 쳐 보세요.

```python
class MultiClassNetwork:

    def __init__(self, units=10, batch_size=32, learning_rate=0.1, l1=0, l2=0):
        self.units = units            # 은닉층의 뉴런 개수
        self.batch_size = batch_size  # 미니 배치 크기
        self.w1 = None                # 은닉층의 가중치 W1, (특성 수, units)
        self.b1 = None                # 은닉층의 절편 b1
        self.w2 = None                # 출력층의 가중치 W2, (units, 클래스 수)
        self.b2 = None                # 출력층의 절편 b2, 클래스마다 1개
        self.a1 = None                # 은닉층의 출력 A1
        self.losses = []              # 훈련 손실
        self.val_losses = []          # 검증 손실
        self.lr = learning_rate       # 학습률
        self.l1 = l1                  # L1 규제의 강도
        self.l2 = l2                  # L2 규제의 강도

    def forpass(self, x):
        z1 = np.dot(x, self.w1) + self.b1        # 은닉층 점수 (m, units)
        self.a1 = self.sigmoid(z1)               # 은닉층 출력 (m, units)
        z2 = np.dot(self.a1, self.w2) + self.b2  # 출력층 점수 (m, 클래스 수)
        return z2

    def backprop(self, x, err):
        m = len(x)
        w2_grad = np.dot(self.a1.T, err) / m
        b2_grad = np.sum(err, axis=0) / m        # 클래스마다 따로 더해요 (axis=0)
        err_to_hidden = np.dot(err, self.w2.T) * self.a1 * (1 - self.a1)
        w1_grad = np.dot(x.T, err_to_hidden) / m
        b1_grad = np.sum(err_to_hidden, axis=0) / m
        return w1_grad, b1_grad, w2_grad, b2_grad

    def sigmoid(self, z):
        z = np.clip(z, -100, None)               # np.exp()가 넘치지 않게
        return 1 / (1 + np.exp(-z))

    def softmax(self, z):
        z = np.clip(z, -100, None)
        exp_z = np.exp(z)
        return exp_z / np.sum(exp_z, axis=1).reshape(-1, 1)   # 행마다 합으로 나누기

    def init_weights(self, n_features, n_classes):
        self.w1 = np.random.normal(0, 1, (n_features, self.units))
        self.b1 = np.zeros(self.units)
        self.w2 = np.random.normal(0, 1, (self.units, n_classes))
        self.b2 = np.zeros(n_classes)

    def fit(self, x, y, epochs=100, x_val=None, y_val=None):
        np.random.seed(42)
        self.init_weights(x.shape[1], y.shape[1])   # y.shape[1]이 클래스 수
        for i in range(epochs):
            loss = 0
            print('.', end='')                      # 에포크마다 점 하나
            for x_batch, y_batch in self.gen_batch(x, y):
                a = self.training(x_batch, y_batch)
                a = np.clip(a, 1e-10, 1 - 1e-10)
                loss += np.sum(-y_batch * np.log(a))   # 크로스 엔트로피 손실
            self.losses.append((loss + self.reg_loss()) / len(x))
            self.update_val_loss(x_val, y_val)

    def gen_batch(self, x, y):
        length = len(x)
        bins = length // self.batch_size
        if length % self.batch_size:
            bins += 1
        indexes = np.random.permutation(np.arange(len(x)))   # 순서 섞기
        x = x[indexes]
        y = y[indexes]
        for i in range(bins):
            start = self.batch_size * i
            end = self.batch_size * (i + 1)
            yield x[start:end], y[start:end]

    def training(self, x, y):
        m = len(x)
        z = self.forpass(x)
        a = self.softmax(z)                       # 출력층은 소프트맥스
        err = -(y - a)                            # 오차 = 확률 - 정답(원-핫)
        w1_grad, b1_grad, w2_grad, b2_grad = self.backprop(x, err)
        w1_grad += (self.l1 * np.sign(self.w1) + self.l2 * self.w1) / m
        w2_grad += (self.l1 * np.sign(self.w2) + self.l2 * self.w2) / m
        self.w1 -= self.lr * w1_grad
        self.b1 -= self.lr * b1_grad
        self.w2 -= self.lr * w2_grad
        self.b2 -= self.lr * b2_grad
        return a

    def predict(self, x):
        z = self.forpass(x)
        return np.argmax(z, axis=1)               # 가장 큰 값의 위치 = 예측 클래스

    def score(self, x, y):
        return np.mean(self.predict(x) == np.argmax(y, axis=1))

    def reg_loss(self):
        return self.l1 * (np.sum(np.abs(self.w1)) + np.sum(np.abs(self.w2))) + \
               self.l2 / 2 * (np.sum(self.w1 ** 2) + np.sum(self.w2 ** 2))

    def update_val_loss(self, x_val, y_val):
        z = self.forpass(x_val)
        a = self.softmax(z)
        a = np.clip(a, 1e-10, 1 - 1e-10)
        val_loss = np.sum(-y_val * np.log(a))
        self.val_losses.append((val_loss + self.reg_loss()) / len(y_val))
```
{: file="[코드 5-11] MultiClassNetwork 클래스 만들기" }

실행 결과는 없어요. 4편과 달라진 곳은 이래요.

| 메서드 | 4편 (이진 분류) | 5편 (다중 분류) |
|---|---|---|
| `sigmoid()`, `softmax()` | `activation()` 하나 | 은닉층은 `sigmoid()`, 출력층은 `softmax()`로 나눴어요 |
| `init_weights()` | `w2`가 (units, 1) | `w2`가 (units, 클래스 수), `b2`도 클래스 수만큼 |
| `fit()` | `y`를 열 벡터로 바꿈, 로지스틱 손실 | `y`는 이미 (샘플 수, 클래스 수), 손실은 크로스 엔트로피, 에포크마다 점(`.`) 출력 |
| `training()` | 출력층에 시그모이드 | 출력층에 **소프트맥스** |
| `backprop()` | `b2_grad = np.sum(err) / m` | `b2_grad = np.sum(err, axis=0) / m` |
| `predict()` | `z > 0` | `np.argmax(z, axis=1)`: 가장 큰 값의 위치 |
| `score()` | 예측과 `y`를 바로 비교 | `np.argmax(y, axis=1)`로 정답 번호를 꺼내 비교 |

몇 가지는 자세히 볼게요.

- **`fit()`의 `y.shape[1]`**: 다중 분류의 타깃은 (샘플 수, 클래스 수) 크기의 2차원 배열이라서 `y.shape[1]`이 곧 클래스 개수예요. 왜 2차원인지는 파트 7에서 봐요.
- **`-y_batch * np.log(a)`**: [코드 5-6]에서 본 크로스 엔트로피 계산이에요. 타깃이 0인 자리는 모두 0이 되고 정답 자리의 $$-\log a$$만 남아요.
- **`predict()`의 `np.argmax(z, axis=1)`**: 샘플(행)마다 가장 큰 값이 **몇 번째에 있는지** 알려 줘요. 예를 들어 `[0.2, 3.1, -0.5]`면 1이에요. 예측할 때는 소프트맥스를 거칠 필요가 없어요. $$z$$가 가장 큰 클래스가 소프트맥스 확률에서도 가장 크거든요.

> **`b2_grad`의 `axis=0`을 빼먹으면 생기는 일**
> 4편에서는 출력이 1개라서 `np.sum(err)`로 다 더해도 괜찮았어요. 그런데 이제 오차가 (샘플 수, 클래스 수) 크기라서, `axis=0` 없이 더하면 모든 클래스의 오차가 **숫자 하나**로 섞여 버려요. 게다가 소프트맥스의 오차는 한 샘플 안에서 더하면 $$\sum(a_c - y_c) = 1 - 1 = 0$$이라서, `np.sum(err)`는 **항상 0**이 되고 출력층 절편은 처음 값 0에서 **영원히 움직이지 않아요.** 실제로 `axis=0`을 빼고 [코드 5-22]와 똑같이 훈련해 보니, 40 에포크 뒤에도 `b2`가 10개 모두 0이었어요. 그런데도 검증 정확도는 0.8104로, `axis=0`을 넣었을 때(0.8108)와 거의 같았어요. 오류 메시지도 없고 정확도도 거의 차이가 없어서 알아채기 어려운 버그예요. 행렬을 `np.sum()`으로 더할 때는 **어느 방향(`axis`)으로 더하는지** 꼭 확인하세요.
{: .prompt-warning }

#### 그림으로 이해하기: 행렬의 크기 따라가기

이번 편에서 쓸 의류 이미지 데이터(샘플 m개, 픽셀 784개, 클래스 10개)를 넣었을 때 행렬의 크기가 어떻게 바뀌는지 그려 보면 이래요.

![MultiClassNetwork의 행렬 크기](/assets/img/posts/ml-basics/5-c02-shapes.svg)
_4편과 같은 흐름이고, 출력층이 뉴런 10개와 소프트맥스로 바뀌었어요. 정답도 (m, 10) 크기라서 오차가 클래스마다 하나씩 나와요._

---

## 파트 6. 의류 이미지 데이터를 준비해요

### 6-1. 패션 MNIST 데이터 세트

이번에 풀 문제는 **"의류 이미지 분류하기"**예요. 데이터는 **패션 MNIST(Fashion-MNIST)**를 써요. 원래 딥러닝 공부에는 손글씨 숫자 이미지인 **MNIST**가 많이 쓰였는데, 너무 쉬워서 요즘은 크기와 구성이 같은 이 의류 데이터가 널리 쓰여요. 자세한 정보는 [패션 MNIST 깃허브](https://github.com/zalandoresearch/fashion-mnist)에서 볼 수 있어요.

![패션 MNIST의 10개 클래스 샘플](/assets/img/posts/ml-basics/5-06-fashion-samples.svg)
_클래스마다 이미지 3장씩 골라 그렸어요. 숫자는 레이블(클래스 번호)이에요._

### 6-2. 텐서플로 불러오고 데이터 내려받기

패션 MNIST는 딥러닝 패키지인 **텐서플로(TensorFlow)**에서 바로 불러올 수 있어요. 텐서플로는 `tf`라는 이름으로 불러오는 것이 관례예요.

```python
import tensorflow as tf
print(tf.__version__)
```
{: file="[코드 5-12] 텐서플로 불러오기" }

```text
2.22.0
```
{: file="실행 결과" }

버전 번호는 설치한 시기에 따라 달라도 괜찮아요. 텐서플로는 2.0 버전부터 크게 바뀌어서 **케라스(Keras)**가 핵심 API가 됐어요. 케라스는 파트 9에서 자세히 볼게요.

```python
(x_train_all, y_train_all), (x_test, y_test) = tf.keras.datasets.fashion_mnist.load_data()
```
{: file="[코드 5-13] 패션 MNIST 불러오기" }

- `load_data()`는 데이터를 **훈련 세트와 테스트 세트로 나눠서** 돌려줘요. 그래서 변수 4개에 나눠 담아요.
- 처음 실행하면 데이터를 인터넷에서 내려받는 메시지(`Downloading data from ...`)가 몇 줄 나와요. 두 번째부터는 내려받은 파일을 써서 바로 끝나요.
- 이번 편에서는 **훈련 세트만** 써요. 3편에서 배운 것처럼 테스트 세트로 모델을 반복해서 평가하면, 실전 성능을 지나치게 좋게 예상하게 되거든요.

### 6-3. 데이터 크기 확인하기

```python
print(x_train_all.shape, y_train_all.shape)
print(x_test.shape, y_test.shape)
```
{: file="[코드 5-14] 데이터 크기 확인하기" }

```text
(60000, 28, 28) (60000,)
(10000, 28, 28) (10000,)
```
{: file="실행 결과" }

`x_train_all`은 **3차원 배열**이에요. 높이 28, 너비 28인 흑백 이미지(2차원 배열)가 6만 장 쌓여 있는 거예요. 28×28 크기의 종이 6만 장을 쌓아 놓은 상자를 떠올리면 돼요. 테스트 세트는 1만 장이에요.

### 6-4. 이미지 그려 보기

맷플롯립의 `imshow()`는 2차원 배열을 이미지로 그려 줘요. 흑백 이미지라서 `cmap='gray'`로 회색조 색을 지정할게요.

```python
plt.imshow(x_train_all[0], cmap='gray')
plt.show()
print(x_train_all[0][10, 10:18])      # 10번째 줄의 픽셀 값 8개
```
{: file="[코드 5-15] 첫 번째 이미지 그려 보기" }

![첫 번째 이미지](/assets/img/posts/ml-basics/5-out-15-first-image.svg)
_[코드 5-15]의 실행 결과예요. 첫 번째 샘플은 발목까지 오는 부츠예요._

```text
[  0   0   0 193 228 218 213 198]
```
{: file="실행 결과" }

- `x_train_all[0]`: 첫 번째 이미지예요. (28, 28) 크기의 2차원 배열이에요.
- `x_train_all[0][10, 10:18]`: 그 이미지의 10번째 줄에서 10~17번째 칸의 값이에요.

이미지는 사실 **0부터 255 사이의 숫자**가 칸마다 적힌 표예요. 0에 가까울수록 검게, 255에 가까울수록 밝게 그려져요. 이 숫자를 **픽셀 강도**라고 불러요.

![이미지와 픽셀 값](/assets/img/posts/ml-basics/5-07-pixels.svg)
_왼쪽 이미지의 가운데 부분을 픽셀 값으로 보여 준 거예요. 신경망은 이 784개(28×28)의 숫자를 특성으로 받아요._

### 6-5. 타깃과 클래스 이름 확인하기

```python
print(y_train_all[:10])
class_names = ['티셔츠/윗도리', '바지', '스웨터', '드레스', '코트',
               '샌들', '셔츠', '스니커즈', '가방', '앵클부츠']
print(class_names[y_train_all[0]])
```
{: file="[코드 5-16] 타깃과 클래스 이름 확인하기" }

```text
[9 0 0 3 0 2 7 2 5 5]
앵클부츠
```
{: file="실행 결과" }

타깃에는 0부터 9까지의 정수로 된 **클래스 레이블**이 들어 있어요. `class_names` 리스트에서 레이블 번호 자리의 이름을 꺼내면 어떤 옷인지 알 수 있어요. 첫 번째 샘플의 레이블은 9, 즉 '앵클부츠'로 [코드 5-15]에서 본 이미지와 같아요.

### 6-6. 클래스별 개수 세기

```python
print(np.bincount(y_train_all))
```
{: file="[코드 5-17] 클래스별 개수 세기" }

```text
[6000 6000 6000 6000 6000 6000 6000 6000 6000 6000]
```
{: file="실행 결과" }

넘파이의 `bincount()`는 정수 배열에서 0, 1, 2, …가 **각각 몇 번 나오는지** 세어 줘요. 클래스마다 정확히 6,000개씩 들어 있어요.

### 6-7. 훈련 세트와 검증 세트 나누기

3편처럼 `train_test_split()`으로 훈련 세트와 검증 세트를 8:2로 나눠요. `stratify=y_train_all`로 정해서 클래스 비율이 고르게 나뉘게 해요.

```python
from sklearn.model_selection import train_test_split
x_train, x_val, y_train, y_val = train_test_split(x_train_all, y_train_all,
    stratify=y_train_all, test_size=0.2, random_state=1)
print(np.bincount(y_train))
print(np.bincount(y_val))
```
{: file="[코드 5-18] 훈련 세트와 검증 세트 나누기" }

```text
[4800 4800 4800 4800 4800 4800 4800 4800 4800 4800]
[1200 1200 1200 1200 1200 1200 1200 1200 1200 1200]
```
{: file="실행 결과" }

훈련 세트에는 클래스마다 4,800개, 검증 세트에는 1,200개씩 같은 비율로 나뉘었어요. 분류 문제에서는 이렇게 **클래스의 균형이 맞는지** 확인하는 습관을 들이면 좋아요.

### 6-8. 정규화하고 1줄로 펼치기

```python
x_train = x_train / 255               # 0~255 → 0~1
x_val = x_val / 255
x_train = x_train.reshape(-1, 784)    # 28×28 → 784
x_val = x_val.reshape(-1, 784)
print(x_train.shape, x_val.shape)
```
{: file="[코드 5-19] 정규화하고 1줄로 펼치기" }

```text
(48000, 784) (12000, 784)
```
{: file="실행 결과" }

- **`/ 255`**: 픽셀 값을 255로 나눠 **0~1 사이로** 맞춰요. 3편의 표준화와 다르지만, 이미지는 모든 픽셀이 원래 같은 범위(0~255)를 써서 같은 수로 나누기만 해도 충분해요.
- **`reshape(-1, 784)`**: `MultiClassNetwork`는 샘플 하나가 **1차원 배열**(특성이 한 줄로 늘어선 것)이길 기대해요. 그래서 28×28 이미지를 784칸짜리 1줄로 펼쳐요. `-1`은 "샘플 수는 알아서 계산해 줘"라는 뜻이에요.

![28×28 이미지를 784칸짜리 1줄로 펼치기](/assets/img/posts/ml-basics/5-08-flatten.svg)
_그림은 간단히 줄여 그렸어요. 실제로는 28칸짜리 줄 28개를 이어 붙여요._

이제 훈련 세트는 48,000개 샘플 × 784개 특성으로, 종양 데이터(샘플 × 특성 30개)와 같은 모양이 됐어요.

> 이렇게 펼치면 "이 픽셀의 바로 아래 픽셀이 어떤 색인지" 같은 **위치 정보가 사라져요.** 이게 이 신경망의 한계이기도 한데, 마지막 파트에서 다시 이야기할게요.
{: .prompt-tip }

---

## 파트 7. 원-핫 인코딩: 타깃을 출력 뉴런에 맞추기

### 7-1. 왜 타깃을 바꿔야 할까

클래스가 10개니까 출력층의 뉴런도 **10개**이고, 출력층은 샘플마다 숫자 10개를 내놓아요. 그런데 `y_train`에는 0~9 사이의 **정수 하나**만 들어 있어요. 숫자 10개와 숫자 1개를 비교할 수는 없겠죠.

그래서 타깃을 [코드 5-6]의 `y_car`처럼 **정답 자리만 1이고 나머지는 모두 0**인, 원소 10개짜리 배열로 바꿔요. 이 방법을 **원-핫 인코딩(one-hot encoding)**이라고 해요. "하나(one)만 켜져 있다(hot)"는 뜻이에요.

![원-핫 인코딩](/assets/img/posts/ml-basics/5-09-one-hot.svg)
_정답 번호 자리만 1이 되고 나머지는 0이에요. 출력층의 뉴런 10개와 한 자리씩 짝지어져요._

### 7-2. to_categorical()로 원-핫 인코딩하기

케라스의 `to_categorical()` 함수가 원-핫 인코딩을 해 줘요. 작은 예로 먼저 연습해 볼게요.

```python
print(tf.keras.utils.to_categorical([0, 1, 3]))
```
{: file="[코드 5-20] to_categorical() 연습하기" }

```text
[[1. 0. 0. 0.]
 [0. 1. 0. 0.]
 [0. 0. 0. 1.]]
```
{: file="실행 결과" }

가장 큰 수가 3이니까 0~3, 4칸짜리 배열을 만들었어요. 2는 데이터에 없으니 **세 번째 열(인덱스 2)은 모두 0**이에요. 이제 진짜 타깃을 바꿔 볼게요.

```python
y_train_encoded = tf.keras.utils.to_categorical(y_train)
y_val_encoded = tf.keras.utils.to_categorical(y_val)
print(y_train_encoded.shape, y_val_encoded.shape)
print(y_train[0], y_train_encoded[0])
```
{: file="[코드 5-21] 타깃을 원-핫 인코딩하기" }

```text
(48000, 10) (12000, 10)
2 [0. 0. 1. 0. 0. 0. 0. 0. 0. 0.]
```
{: file="실행 결과" }

훈련 세트 타깃이 (48000,) 크기의 1차원 배열에서 (48000, 10) 크기의 2차원 배열로 바뀌었어요. 마지막 줄을 보면 레이블 2가 **세 번째 자리(인덱스 2)**에 1로 인코딩됐어요. 인코딩한 뒤에는 이렇게 **직접 출력해서 확인**하는 습관을 들이세요.

#### 그림으로 이해하기: 데이터 준비 과정 한눈에 보기

[코드 5-13]부터 [코드 5-21]까지 데이터가 어떻게 바뀌었는지 정리하면 이래요.

![의류 이미지 데이터 준비 과정](/assets/img/posts/ml-basics/5-c03-data-pipeline.svg)
_입력은 나누고, 0~1로 맞추고, 1줄로 펼쳤어요. 타깃은 나누고 원-핫 인코딩했어요._

---

## 파트 8. 직접 만든 신경망으로 의류 이미지 분류하기

### 8-1. 훈련하기

은닉층 뉴런 100개, 미니 배치 크기 256으로 40 에포크 동안 훈련해요.

```python
fc = MultiClassNetwork(units=100, batch_size=256)
fc.fit(x_train, y_train_encoded,
       x_val=x_val, y_val=y_val_encoded, epochs=40)
```
{: file="[코드 5-22] 직접 만든 신경망 훈련하기" }

```text
........................................
```
{: file="실행 결과" }

에포크마다 점이 하나씩 찍혀요. 점 40개가 모두 찍히면 훈련이 끝난 거예요. 학습할 값은 은닉층 가중치만 784 × 100 = 78,400개, 전체로는 **79,510개**예요. 그래도 행렬 계산 덕분에 이 글을 쓴 컴퓨터에서 30초 정도면 끝나요.

### 8-2. 손실 그래프와 정확도 확인하기

```python
plt.plot(fc.losses)
plt.plot(fc.val_losses)
plt.ylabel('loss')
plt.xlabel('epoch')
plt.legend(['train_loss', 'val_loss'])
plt.show()
print(round(fc.losses[-1], 2), round(fc.val_losses[-1], 2))
```
{: file="[코드 5-23] 손실 그래프 그리기" }

![MultiClassNetwork의 손실 그래프](/assets/img/posts/ml-basics/5-out-23-mcn-loss.svg)
_[코드 5-23]의 실행 결과예요. 훈련 손실과 검증 손실이 함께 줄어들어요._

```text
0.5 0.53
```
{: file="실행 결과" }

손실이 처음에는 빠르게 줄다가 점점 완만해져요. 40 에포크 뒤 훈련 손실은 0.5, 검증 손실은 0.53예요. 두 선이 거의 붙어 있어서 과대적합도 없어요.

> 첫 에포크의 훈련 손실이 검증 손실보다 훨씬 큰 이유가 있어요. 훈련 손실은 에포크 **동안** 미니 배치마다 계산한 값의 평균이라 아직 아무것도 모르던 처음 상태가 섞여 있고, 검증 손실은 에포크가 **끝난 뒤** 한 번 계산한 값이에요. 참고로 10개 중 하나를 아무렇게나 찍을 때의 손실이 $$-\log 0.1 = 2.30$$이에요.
{: .prompt-info }

```python
print(fc.score(x_val, y_val_encoded))
```
{: file="[코드 5-24] 검증 세트 정확도 확인하기" }

```text
0.81075
```
{: file="실행 결과" }

검증 세트에서 약 **81%**를 맞혔어요. 아무렇게나 찍으면 10%이니 훨씬 높은 점수예요. 하지만 다섯 벌 중 한 벌은 틀린다는 뜻이라 실전에 쓰기는 어려워요.

### 8-3. 어떤 옷을 많이 틀렸을까

전체 정확도 81%만으로는 모델이 **어떤 옷에서** 틀리는지 알 수 없어요. 클래스별로 정확도를 나눠 보면 모델이 어디서 헷갈리는지 보여요.

```python
pred = fc.predict(x_val)                        # 검증 샘플 12,000개의 예측 클래스 (0~9)
class_acc = []                                  # 클래스별 정확도를 모을 리스트
for i in range(10):                             # 클래스 0번부터 9번까지 하나씩
    mask = (y_val == i)                         # 정답이 i번 클래스인 자리만 True
    class_acc.append(np.mean(pred[mask] == i))  # 그 샘플들 중 i번으로 맞힌 비율
    print(class_names[i], round(class_acc[i], 2))

plt.barh(class_names, class_acc)                # 클래스별 정확도를 가로 막대로
plt.xlabel('검증 정확도')
plt.show()
```
{: file="[코드 5-25] 클래스별 정확도 확인하기" }

```text
티셔츠/윗도리 0.77
바지 0.94
스웨터 0.68
드레스 0.85
코트 0.75
샌들 0.88
셔츠 0.5
스니커즈 0.88
가방 0.93
앵클부츠 0.91
```
{: file="실행 결과" }

#### 그림으로 이해하기: 셔츠(6번)의 정확도는 어떻게 계산될까

for문이 `i = 6`(셔츠)일 때 무슨 일이 일어나는지, 검증 샘플 10개만 잘라서 실제 값으로 따라가 볼게요.

![mask로 셔츠의 정확도를 구하는 과정](/assets/img/posts/ml-basics/5-c04-class-acc-mask.svg)
_검증 샘플 253~262번의 실제 정답과 예측이에요. 정답이 셔츠인 자리만 골라서, 그중 셔츠로 맞힌 비율을 구해요._

1. **`pred = fc.predict(x_val)`**: 검증 샘플 12,000개마다 **가장 확률이 큰 클래스 번호**(0~9)를 돌려줘요. 그림의 `pred` 줄이에요. 256번은 정답이 코트(4)인데 스웨터(2)로, 262번은 정답이 셔츠(6)인데 코트(4)로 틀렸어요.
2. **`mask = (y_val == 6)`**: 정답 12,000개를 하나씩 6과 비교해서, 셔츠인 자리는 `True`, 아닌 자리는 `False`로 표시한 목록을 만들어요. 그림에서는 253, 257, 262번이 `True`예요.
3. **`pred[mask]`**: 넘파이 배열에 `True`/`False` 목록을 넣으면 **`True`인 자리의 값만** 골라 와요. 그래서 정답이 셔츠인 샘플들의 예측만 남아요(그림에서는 6, 6, 4).
4. **`pred[mask] == 6`**: 남은 예측이 6(셔츠)인지 하나씩 비교해요. 맞으면 `True`, 틀리면 `False`예요.
5. **`np.mean(...)`**: `True`는 1, `False`는 0으로 계산되니까, 평균이 곧 **맞힌 비율**이에요. 그림의 10개 안에서는 (1 + 1 + 0) ÷ 3 ≈ 0.67이에요.
6. **`class_acc.append(...)`, `print(...)`**: 구한 비율을 리스트에 모으고, 클래스 이름과 함께 소수 둘째 자리까지 출력해요.

이 과정을 for문이 `i = 0`부터 `9`까지 **클래스마다 한 번씩** 반복해요. 검증 세트 전체에서는 셔츠 1,200개 중 606개를 맞혀서 606 ÷ 1200 = 0.505예요. 출력에 0.5로 보이는 건 반올림 때문이에요. 넘파이는 딱 중간값(0.505)을 반올림할 때 짝수 쪽(0.50)으로 맞추거든요.

> **직접 확인해 보기**
> 그림과 같은 구간을 직접 출력해 보세요. 위에서부터 같은 코드를 실행했다면 같은 숫자가 나와요.
>
> ```python
> print(y_val[253:263])
> print(pred[253:263])
> print(y_val[253:263] == 6)
> ```
>
> ```text
> [6 4 4 4 6 1 1 3 7 6]
> [6 4 4 2 6 1 1 3 7 4]
> [ True False False False  True False False False False  True]
> ```
{: .prompt-tip }

#### 결과 읽기

![클래스별 검증 정확도](/assets/img/posts/ml-basics/5-out-25-class-acc.svg)
_[코드 5-25]의 실행 결과예요. 막대가 짧을수록 많이 틀린 클래스예요._

`plt.barh(class_names, class_acc)`는 클래스 이름을 세로축에, 정확도를 막대 길이로 그리는 **가로 막대그래프**예요.

- **잘 맞힌 클래스**: 바지(0.94), 가방(0.93), 앵클부츠(0.91). 모양이 다른 옷과 확실히 달라요.
- **많이 틀린 클래스**: 셔츠(0.5), 스웨터(0.68), 코트(0.75). 셋 다 **소매가 있는 윗옷**이라 28×28 흑백 이미지로는 서로 비슷해 보여요. 티셔츠(0.77)도 셔츠와 자주 헷갈려요.

사람이 봐도 헷갈릴 만한 것들이에요. 그림의 262번 셔츠도 코트로 예측했죠. 모델이 엉뚱하게 틀리는 게 아니라 **비슷한 것끼리** 헷갈린다는 건 제대로 배우고 있다는 신호이기도 해요.

### 8-4. 미니 배치를 32로 줄여 보기

4편에서 배운 것처럼 미니 배치가 작으면 에포크마다 가중치를 더 자주 고쳐요. 미니 배치를 32로 줄여 볼게요.

```python
fc32 = MultiClassNetwork(units=100, batch_size=32)
fc32.fit(x_train, y_train_encoded,
         x_val=x_val, y_val=y_val_encoded, epochs=40)
print()
print(fc32.score(x_val, y_val_encoded))
```
{: file="[코드 5-26] 미니 배치를 32로 줄여 보기" }

```text
........................................
0.8595833333333334
```
{: file="실행 결과" }

- `print()`: 점 40개 다음에 줄을 바꾸려고 빈 `print()`를 넣었어요.

| 설정 | 에포크당 업데이트 | 검증 정확도 |
|---|---|---|
| batch_size=256 ([코드 5-22]) | 188번 | 0.811 |
| batch_size=32 ([코드 5-26]) | 1,500번 | **0.860** |

미니 배치를 32로 줄이자 86%까지 올라갔어요. 이 숫자는 파트 11에서 케라스와 비교할 때 다시 쓸게요.

---

## 파트 9. 텐서플로와 케라스로 신경망 만들기

원리를 이해하는 데는 직접 만드는 게 최고지만, 실전에서는 **전문 딥러닝 라이브러리**를 써요. 더 빠르고, 다양한 기능이 이미 들어 있고, 실수할 여지가 적거든요. 지금부터는 구글이 만든 딥러닝 패키지 **텐서플로**와, 텐서플로를 쉽게 쓰게 해 주는 **케라스 API**를 알아볼게요. 앞으로는 간단히 **케라스**라고 부를게요.

### 9-1. 케라스는 딥러닝 패키지를 편하게 쓰는 래퍼

케라스는 복잡한 것을 감싸서 쓰기 쉽게 만든 **래퍼(wrapper) 패키지**예요. 차이를 직접 느껴 보려고, 아주 간단한 선형 회귀(1편에서 만든 뉴런 하나짜리 모델)를 두 방법으로 만들어 볼게요. 먼저 정답이 $$y = 3x + 2$$인 연습용 데이터를 만들어요.

```python
x_toy = np.linspace(0, 1, 100)         # 입력 100개
y_toy = 3 * x_toy + 2                   # 정답: 기울기 3, 절편 2인 직선
```
{: file="[코드 5-27] 연습용 데이터 만들기" }

**① 텐서플로의 저수준 기능으로 만들기**

```python
w = tf.Variable(tf.zeros(shape=(1)))   # 훈련할 가중치 변수
b = tf.Variable(tf.zeros(shape=(1)))
optimizer = tf.optimizers.SGD(learning_rate=0.1)

for step in range(200):
    with tf.GradientTape() as tape:       # 연산 과정을 기록해서 자동으로 미분
        z_net = w * x_toy + b
        mean_cost = tf.reduce_mean(tf.square(y_toy - z_net))
    grads = tape.gradient(mean_cost, [w, b])          # 그레이디언트 계산
    optimizer.apply_gradients(zip(grads, [w, b]))     # 가중치 업데이트
print(w.numpy(), b.numpy())
```
{: file="[코드 5-28] 텐서플로 저수준 기능으로 선형 회귀 만들기" }

```text
[2.899346] [2.0539439]
```
{: file="실행 결과" }

- `tf.Variable`: 훈련하면서 바뀌는 값(가중치)을 선언해요.
- `tf.GradientTape()`: 안에서 한 계산을 기록해 두었다가 `tape.gradient()`로 **미분을 자동으로** 해 줘요. 그래서 `backprop()`을 직접 만들 필요가 없어요.
- `optimizer.apply_gradients()`: 그레이디언트로 가중치를 고쳐요. 1편의 `w -= w_grad`예요.

200번 고쳐서 기울기 2.90, 절편 2.05로 정답(3, 2)에 가까워졌어요. 하지만 가중치 선언, 정방향 계산, 손실, 미분, 업데이트를 모두 직접 써야 했어요.

**② 케라스로 만들기**

```python
tf.keras.utils.set_random_seed(42)
toy_model = tf.keras.models.Sequential()
toy_model.add(tf.keras.Input(shape=(1,)))
toy_model.add(tf.keras.layers.Dense(1))
toy_model.compile(optimizer=tf.keras.optimizers.SGD(learning_rate=0.1), loss='mse')
toy_model.fit(x_toy.reshape(-1, 1), y_toy, epochs=200, verbose=0)
w_k, b_k = toy_model.layers[0].get_weights()
print(w_k.ravel(), b_k)
```
{: file="[코드 5-29] 케라스로 같은 선형 회귀 만들기" }

```text
[2.9999952] [2.0000026]
```
{: file="실행 결과" }

- `Sequential()`: 층을 쌓을 모델을 만들어요.
- `Input(shape=(1,))`: 입력이 특성 1개라고 알려 줘요.
- `Dense(1)`: 뉴런 1개짜리 층이에요. 이게 1편의 뉴런이에요.
- `compile()`: 최적화 방법과 손실 함수(`'mse'`는 제곱 오차)를 정해요.
- `fit()`: 훈련해요. 케라스는 입력이 (샘플 수, 특성 수) 크기의 **2차원 배열**이길 기대해서 `reshape(-1, 1)`로 세워서 넘겨요.

코드가 훨씬 짧은데 기울기 3.00, 절편 2.00으로 정답을 거의 정확히 찾았어요. 케라스의 `fit()`은 기본으로 샘플 32개씩 나눠서(미니 배치) 고치기 때문에, 샘플 100개면 한 에포크에 4번, 200 에포크면 800번 고쳐서 [코드 5-28]의 200번보다 더 많이 다가간 거예요. 구글은 케라스를 텐서플로 안에 포함시켜서, 텐서플로 2.0부터 케라스가 텐서플로의 **주력 파이썬 API**가 됐어요.

> 옛날 자료에는 `tf.optimizers.SGD(lr=0.01)`처럼 `lr`이라고 쓴 코드가 많아요. 최신 텐서플로에서는 이 이름을 쓸 수 없고 `learning_rate=0.01`로 써야 해요.
{: .prompt-warning }

### 9-2. 케라스를 쓰면 층을 직관적으로 설계할 수 있어요

케라스의 진짜 장점은 신경망을 **블록 쌓듯** 설계할 수 있다는 거예요. 이번 편의 다중 분류 신경망을 케라스의 눈으로 보면 이렇게 나뉘어요.

$$
\underbrace{\text{입력층} \longrightarrow \underbrace{\text{은닉층 (뉴런 100개)}}_{\texttt{Dense(100)}} \longrightarrow \underbrace{\text{출력층 (뉴런 10개)}}_{\texttt{Dense(10)}}}_{\texttt{Sequential()}}
$$

- `Sequential`은 이름 그대로 **층을 순서대로 쌓은 신경망 모델**이에요.
- `Dense`는 **완전 연결층** 하나예요. 4편에서 "밀집 연결(densely-connected)"이라는 이름을 봤었죠.

우리가 만든 `MultiClassNetwork`는 모델과 층이 한 클래스에 섞여 있었지만, 케라스는 **모델과 층이 나뉘어** 있어서 층을 바꾸거나 더 쌓기가 쉬워요.

---

## 파트 10. Sequential과 Dense 사용법

이 파트의 코드는 **형식만 보는 코드**예요. `...` 자리에 값이 없어서 실행하면 오류가 나니, 읽기만 하고 넘어가세요. 실제로 실행하는 코드는 파트 11에서 나와요.

### 10-1. Sequential 객체에 층을 추가하는 두 가지 방법

**① 객체를 만들 때 층의 리스트를 전달하기**

```python
model = Sequential([Dense(...), Dense(...)])
```

**② 객체를 만든 뒤 `add()` 메서드로 하나씩 추가하기**

```python
model = Sequential()
model.add(Dense(...))
model.add(Dense(...))
```

### 10-2. Dense 클래스의 매개변수

**뉴런의 개수: `units`**

첫 번째 매개변수는 층의 **유닛(unit) 개수**, 즉 뉴런 수예요. 매개변수 이름은 `unit`이 아니라 **`units`**(복수형)예요. 보통은 이름 없이 첫 번째 자리에 숫자만 써요.

```python
Dense(units=100)     # 또는 Dense(100)
```

**활성화 함수: `activation`**

`activation`은 활성화 함수를 정해요. **기본값은 `None`**이라서 정하지 않으면 활성화 함수가 적용되지 않아요. 시그모이드(`'sigmoid'`), 소프트맥스(`'softmax'`), 하이퍼볼릭 탄젠트(`'tanh'`), 렐루(`'relu'`) 등을 쓸 수 있어요.

```python
Dense(100, activation='sigmoid')
```

> **케라스는 가중치를 커널(kernel)이라고 불러요.** 그래서 `Dense`에는 가중치 초기화 방법을 정하는 `kernel_initializer`, 가중치를 규제하는 `kernel_regularizer`(3편의 L1·L2 규제) 같은 매개변수가 있어요.
{: .prompt-tip }

### 10-3. 최적화 알고리즘과 손실 함수 정하기: compile()

`compile()`로 **최적화 알고리즘**(`optimizer`)과 **손실 함수**(`loss`)를 정해요. `optimizer='sgd'`는 기본 경사 하강법이고, **학습률의 기본값은 0.01**이에요. 지금까지 배운 손실 함수의 케라스 이름은 이래요.

| 지금까지 배운 손실 함수 | 쓰는 곳 | 케라스의 `loss` 값 |
|---|---|---|
| 제곱 오차 | 회귀 (1편) | `'mse'` |
| 로지스틱 손실 함수 | 이진 분류 (2편~4편) | `'binary_crossentropy'` |
| 크로스 엔트로피 손실 함수 | 다중 분류 (5편) | `'categorical_crossentropy'` |

로지스틱 손실의 케라스 이름이 "이진(binary) 크로스 엔트로피"라는 점이 재미있어요. 파트 3에서 본 것처럼 로지스틱 손실은 크로스 엔트로피의 이진 분류 버전이니까요.

### 10-4. 훈련, 예측, 평가: fit(), predict(), evaluate()

훈련은 `fit()`, 예측은 `predict()`, 평가는 `evaluate()`예요. 사이킷런과 이름도 같고 쓰는 방법도 비슷해요. 전형적인 흐름은 이래요.

```python
model = Sequential()
model.add(Dense(...))
model.add(Dense(...))
model.compile(optimizer='...', loss='...')
model.fit(X, y, epochs=...)
model.predict(X)
model.evaluate(X, y)
```

---

## 파트 11. 케라스로 다중 분류 신경망 만들기

이제 케라스로 다중 분류 신경망을 만들고, 직접 만든 모델과 비교해 볼게요.

### 11-1. 모델을 만들고 층 추가하기

`MultiClassNetwork`와 **같은 크기**의 신경망을 만들어요. 은닉층은 유닛 100개에 시그모이드, 출력층은 유닛 10개에 소프트맥스예요.

```python
from tensorflow.keras import Sequential, Input
from tensorflow.keras.layers import Dense

tf.keras.utils.set_random_seed(42)            # 결과를 고정하려고 시드 설정
model = Sequential()
model.add(Input(shape=(784,)))                 # 입력 데이터의 크기
model.add(Dense(100, activation='sigmoid'))    # 은닉층
model.add(Dense(10, activation='softmax'))     # 출력층
model.summary()
```
{: file="[코드 5-30] 케라스로 다중 분류 신경망 만들기" }

```text
Model: "sequential_1"
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓
┃ Layer (type)                    ┃ Output Shape           ┃       Param # ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩
│ dense_1 (Dense)                 │ (None, 100)            │        78,500 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ dense_2 (Dense)                 │ (None, 10)             │         1,010 │
└─────────────────────────────────┴────────────────────────┴───────────────┘
 Total params: 79,510 (310.59 KB)
 Trainable params: 79,510 (310.59 KB)
 Non-trainable params: 0 (0.00 B)
```
{: file="실행 결과" }

- `tf.keras.utils.set_random_seed(42)`: 케라스는 가중치를 무작위로 시작해서 실행할 때마다 숫자가 조금씩 달라요. 시드를 고정하면 결과가 같아져요. (컴퓨터 환경에 따라 끝자리는 조금 다를 수 있어요.)
- `Input(shape=(784,))`: 입력 데이터의 크기예요. 첫 번째 차원인 **샘플 수**는 적지 않아요. 이 차원을 **배치 차원**이라고 불러요.
- 은닉층 파라미터: 가중치 784 × 100 = 78,400개 + 절편 100개 = **78,500개**
- 출력층 파라미터: 가중치 100 × 10 = 1,000개 + 절편 10개 = **1,010개**
- `Output Shape`의 `None`이 배치 차원이에요. 샘플이 몇 개 들어올지 아직 모르니 비워 둔 거예요.
- 모델 이름(`sequential_1`)과 층 이름(`dense_1` 등)의 번호는 앞에서 만든 모델 개수에 따라 달라져요.

> 예전 케라스 코드에서는 `Dense(100, activation='sigmoid', input_shape=(784,))`처럼 첫 번째 `Dense` 안에 `input_shape`를 넣었어요. 지금도 동작하지만 경고가 나와요. 위처럼 `Input(shape=(784,))`을 따로 추가하는 방식을 권장해요.
{: .prompt-warning }

### 11-2. 최적화 알고리즘과 손실 함수 정하기

```python
model.compile(optimizer='sgd', loss='categorical_crossentropy',
              metrics=['accuracy'])
```
{: file="[코드 5-31] 최적화 알고리즘과 손실 함수 정하기" }

`metrics=['accuracy']`는 훈련하면서 **정확도도 함께 기록**하라는 뜻이에요. 정하지 않으면 손실만 기록돼요.

### 11-3. 모델 훈련하기

```python
history = model.fit(x_train, y_train_encoded, epochs=40, verbose=0,
                    validation_data=(x_val, y_val_encoded))
for epoch in [1, 2, 39, 40]:
    i = epoch - 1
    print(epoch,
          'loss', round(history.history['loss'][i], 4),
          'accuracy', round(history.history['accuracy'][i], 4),
          'val_loss', round(history.history['val_loss'][i], 4),
          'val_accuracy', round(history.history['val_accuracy'][i], 4))
```
{: file="[코드 5-32] 케라스 모델 훈련하기" }

```text
1 loss 1.3779 accuracy 0.6529 val_loss 0.9634 val_accuracy 0.7262
2 loss 0.8396 accuracy 0.742 val_loss 0.7549 val_accuracy 0.7517
39 loss 0.3904 accuracy 0.8621 val_loss 0.4022 val_accuracy 0.857
40 loss 0.3886 accuracy 0.8627 val_loss 0.4008 val_accuracy 0.8572
```
{: file="실행 결과" }

- `validation_data=(x_val, y_val_encoded)`: 에포크마다 검증 세트의 손실과 정확도도 계산해요.
- `verbose=0`: 진행 막대를 출력하지 않아요. 대신 `fit()`이 돌려준 `history`에서 1, 2, 39, 40 에포크의 값만 골라 출력했어요. `verbose=0`을 빼면 에포크마다 진행 막대와 손실이 출력돼요.
- `fit()`의 `batch_size` 기본값은 **32**라서, 한 에포크에 가중치를 48,000 ÷ 32 = 1,500번 고쳐요.

### 11-4. 손실과 정확도 그래프 그리기

```python
print(history.history.keys())
```
{: file="[코드 5-33] 기록된 값 확인하기" }

```text
dict_keys(['accuracy', 'loss', 'val_accuracy', 'val_loss'])
```
{: file="실행 결과" }

`history.history`는 딕셔너리이고, 훈련 세트와 검증 세트의 손실과 정확도가 에포크마다 리스트로 들어 있어요. 그래프로 그려 볼게요.

```python
plt.plot(history.history['loss'])
plt.plot(history.history['val_loss'])
plt.ylabel('loss')
plt.xlabel('epoch')
plt.legend(['train_loss', 'val_loss'])
plt.show()

plt.plot(history.history['accuracy'])
plt.plot(history.history['val_accuracy'])
plt.ylabel('accuracy')
plt.xlabel('epoch')
plt.legend(['train_accuracy', 'val_accuracy'])
plt.show()
```
{: file="[코드 5-34] 손실과 정확도 그래프 그리기" }

![케라스 모델의 손실 그래프](/assets/img/posts/ml-basics/5-out-34-keras-loss.svg)
_[코드 5-34]의 첫 번째 그래프예요. 손실이 꾸준히 줄어들어요._

![케라스 모델의 정확도 그래프](/assets/img/posts/ml-basics/5-out-34-keras-acc.svg)
_[코드 5-34]의 두 번째 그래프예요. 정확도가 점점 올라가고, 훈련 세트와 검증 세트의 선이 거의 붙어 있어요._

### 11-5. 검증 세트로 평가하고 예측하기

```python
loss, accuracy = model.evaluate(x_val, y_val_encoded, verbose=0)
print(accuracy)
```
{: file="[코드 5-35] 검증 세트로 평가하기" }

```text
0.8571666479110718
```
{: file="실행 결과" }

`evaluate()`는 손실과 `metrics`에 넣은 정확도를 돌려줘요. 검증 정확도 약 **86%**예요.

이번에는 처음 세 샘플의 예측 확률을 볼게요. 출력층에 소프트맥스를 썼으니 **샘플마다 10개 확률의 합이 1**이에요.

```python
proba = model.predict(x_val[:3], verbose=0)
print(np.round(proba, 3))
print(np.argmax(proba, axis=1), y_val[:3])
```
{: file="[코드 5-36] 예측 확률 확인하기" }

```text
[[0.001 0.    0.001 0.    0.001 0.    0.004 0.    0.992 0.   ]
 [0.081 0.001 0.261 0.13  0.012 0.    0.514 0.    0.001 0.   ]
 [0.002 0.    0.956 0.002 0.013 0.    0.027 0.    0.    0.   ]]
[8 6 2] [8 0 2]
```
{: file="실행 결과" }

- 첫 번째 샘플은 **가방(8)**일 확률이 99.2%예요. 정답이에요.
- 두 번째 샘플은 정답이 **티셔츠(0)**인데, **셔츠(6)**일 확률을 51.4%로 가장 높게 매겨서 틀렸어요. 스웨터(26.1%)와 드레스(13%)도 후보에 올렸고, 정작 티셔츠는 8.1%였어요. 8-3에서 본 "윗옷끼리 헷갈리는" 모습 그대로예요.
- 세 번째 샘플은 **스웨터(2)**일 확률이 95.6%예요. 정답이에요.
- 마지막 줄의 왼쪽이 예측(`np.argmax`), 오른쪽이 정답이에요.

### 11-6. 직접 만든 모델과 비교하기

| 모델 | 미니 배치 | 학습률 | 검증 정확도 |
|---|---|---|---|
| MultiClassNetwork ([코드 5-22]) | 256 | 0.1 | 0.811 |
| 케라스 ([코드 5-32]) | 32 | 0.01 | **0.857** |
| MultiClassNetwork ([코드 5-26]) | 32 | 0.1 | **0.860** |

케라스 모델이 몇 줄 안 되는 코드로 직접 만든 모델([코드 5-22], 81%)보다 좋은 성능(86%)을 냈어요. 그런데 그 차이는 케라스가 특별해서라기보다 **설정의 차이**가 커요. 케라스는 미니 배치 기본값이 32라서 에포크마다 가중치를 1,500번 고쳤지만, [코드 5-22]는 256으로 188번만 고쳤거든요. 우리 모델도 미니 배치를 32로 줄인 [코드 5-26]에서는 **86%**로 비슷해졌어요. 직접 만든 신경망이 제대로 동작하고 있다는 증거이기도 해요.

그러면 케라스를 왜 쓸까요? **같은 성능을 훨씬 적은 코드로, 실수 없이** 낼 수 있기 때문이에요. 파트 5에서 본 `axis=0` 버그 같은 실수를 할 일이 없고, 층을 바꾸거나 더 쌓는 것도 한 줄이면 돼요.

### 11-7. 86%의 벽: 이미지에 맞는 신경망이 필요해요

두 모델 모두 86% 근처에서 멈췄어요. 이건 케라스나 우리 코드의 문제가 아니라, **완전 연결 신경망이 이미지 데이터에 잘 맞는 모델이 아니기 때문**이에요. 6-8에서 이미지를 1줄로 펼치면서 "어떤 픽셀이 어떤 픽셀 옆에 있는지"라는 **위치 정보**를 버렸던 걸 떠올려 보세요. 셔츠의 단추나 깃처럼 작은 모양의 차이를 알아보려면 주변 픽셀과의 관계가 중요한데, 펼친 순간 그 정보가 사라지는 거예요.

이미지 분류에 아주 효과적인 신경망이 따로 있어요. 바로 **합성곱 신경망(convolutional neural network, CNN)**이에요. 다음 편에서 합성곱 신경망을 파이썬으로 직접 만들어 보고, 그다음 케라스로도 만들어 볼게요.

---

## 직접 해 보기

**① 학습률을 0.01로 낮추면?**

[코드 5-26]처럼 미니 배치는 32로 두고, 학습률만 0.1에서 0.01로 낮춰 볼게요.

```python
fc_lr = MultiClassNetwork(units=100, batch_size=32, learning_rate=0.01)
fc_lr.fit(x_train, y_train_encoded,
          x_val=x_val, y_val=y_val_encoded, epochs=40)
print()
print(fc_lr.score(x_val, y_val_encoded))
```
{: file="[코드 5-37] 직접 해 보기 ① 학습률을 0.01로 낮추기" }

```text
........................................
0.8031666666666667
```
{: file="실행 결과" }

학습률을 낮추자 검증 정확도가 86%에서 **80%**로 떨어졌어요. 한 번에 조금씩만 고치니 40 에포크로는 바닥까지 충분히 내려가지 못한 거예요. 에포크를 늘리면 다시 올라가요. 이처럼 **하이퍼파라미터는 서로 영향을 주고받아요.**

**② 케라스로 은닉층을 하나 더 쌓으면?**

케라스에서는 `model2.add(Dense(...))` 한 줄만 추가하면 은닉층이 2개인 신경망이 돼요.

```python
tf.keras.utils.set_random_seed(42)
model2 = Sequential()
model2.add(Input(shape=(784,)))
model2.add(Dense(100, activation='sigmoid'))   # 은닉층 1
model2.add(Dense(100, activation='sigmoid'))   # 은닉층 2 (한 줄 추가!)
model2.add(Dense(10, activation='softmax'))
model2.compile(optimizer='sgd', loss='categorical_crossentropy', metrics=['accuracy'])
model2.fit(x_train, y_train_encoded, epochs=40, verbose=0)
print(model2.evaluate(x_val, y_val_encoded, verbose=0)[1])
```
{: file="[코드 5-38] 직접 해 보기 ② 케라스로 은닉층 하나 더 쌓기" }

```text
0.8502500057220459
```
{: file="실행 결과" }

층을 하나 더 쌓았더니 오히려 **85%**로 [코드 5-35]의 86%보다 조금 낮아졌어요. 층을 쌓는다고 항상 좋아지는 건 아니에요. 4편에서 본 것처럼 시그모이드의 기울기는 최대 0.25라서, 시그모이드 층이 많아질수록 앞쪽 층으로 전달되는 오차가 작아져 같은 40 에포크로는 덜 배우게 돼요. 그래도 층 하나를 더하는 데 코드 한 줄이면 충분하다는 게 케라스의 장점이에요.

> **더 해 볼 것**
> - [코드 5-30]의 은닉층 뉴런 수를 100에서 50이나 200으로 바꿔 보세요.
> - [코드 5-31]의 `optimizer='sgd'`를 `optimizer='adam'`으로 바꿔 보세요. 경사 하강법을 개선한 최적화 알고리즘이에요.
{: .prompt-tip }

---

## 마무리

### 핵심 요약

| 개념 | 한 줄 설명 | 코드 |
|---|---|---|
| 다중 분류 | 셋 이상의 클래스 중 하나를 고르는 문제. 출력층에 클래스 수만큼 뉴런을 둬요 | |
| 소프트맥스 함수 | $$e^{z_i}$$를 모든 $$e^{z}$$의 합으로 나눠서 출력의 합을 1로 만드는 함수 | 5-4, 5-5 |
| 크로스 엔트로피 | $$-\sum y_c\log a_c$$. 결국 정답 클래스 확률의 $$-\log$$ | 5-6, 5-7 |
| 크로스 엔트로피의 미분 | $$-(\boldsymbol{y}-\boldsymbol{a})$$. 로지스틱 손실의 미분과 같아요 | 5-8, 5-9 |
| 원-핫 인코딩 | 정답 자리만 1, 나머지는 0인 배열로 타깃을 바꾸는 것 | 5-20, 5-21 |
| `np.argmax()` | 가장 큰 값의 위치. 예측 클래스를 고를 때 써요 | 5-11 |
| 패션 MNIST | 28×28 흑백 의류 이미지 7만 장(훈련 6만, 테스트 1만), 10개 클래스 | 5-13, 5-14 |
| 정규화 (이미지) | 픽셀 값을 255로 나눠 0~1로 맞추기 | 5-19 |
| 텐서플로 / 케라스 | 구글이 만든 딥러닝 패키지 / 그것을 쉽게 쓰게 해 주는 래퍼 | 5-28, 5-29 |
| `Sequential` / `Dense` | 층을 순서대로 쌓은 모델 / 완전 연결층 | 5-30 |
| `compile()` | 최적화 알고리즘, 손실 함수, 측정 지표를 정해요 | 5-31 |
| `fit()` / `predict()` / `evaluate()` | 훈련 / 예측 / 평가 | 5-32 ~ 5-36 |

### 헷갈리기 쉬운 포인트

1. **시그모이드의 출력은 합이 1이 아니에요.** 다중 분류의 출력층에는 소프트맥스를 써서 확률로 비교해요.
2. **소프트맥스는 뉴런 하나가 아니라 출력층 전체에 하나**예요. 분모에 모든 출력이 들어가요.
3. **크로스 엔트로피에서 오답 클래스의 항은 모두 사라져요.** 타깃이 0이니까요.
4. **예측할 때는 소프트맥스가 필요 없어요.** $$z$$에서 가장 큰 클래스가 확률에서도 가장 커요.
5. **다중 분류에서 출력층 절편의 그레이디언트는 `np.sum(err, axis=0)`**이에요. `axis`를 빼면 절편이 영원히 0에 머물러요.
6. **`softmax()`에서 행의 합은 `reshape(-1, 1)`로 열 벡터로 세워서 나눠요.**
7. **타깃은 원-핫 인코딩하고, 인코딩한 뒤에는 꼭 출력해서 확인해요.** 인덱스는 0부터 세요.
8. **이미지를 1줄로 펼치면 위치 정보가 사라져요.** 완전 연결 신경망의 한계예요.
9. **케라스 `Dense`의 뉴런 개수 매개변수는 `units`**(복수형)예요. `kernel`은 가중치를 뜻해요.
10. **`sgd`의 기본 학습률은 0.01, `fit()`의 기본 `batch_size`는 32**예요.

### 완성 노트북

직접 친 코드가 잘 안 돌아가면 완성 노트북과 비교해 보세요. 모든 셀이 실행 결과까지 포함되어 있어요.

- [ml-05-multiclass.ipynb 내려받기](/assets/notebooks/ml-05-multiclass.ipynb)

지금까지 여러 개 중 하나를 고르는 다중 분류 신경망을 직접 만들고, 케라스로도 만들어 봤어요. 소프트맥스와 크로스 엔트로피는 앞으로 만들 거의 모든 분류 신경망의 출력층에 쓰이니 꼭 기억해 두세요. 다음 편에서는 이미지에 강한 **합성곱 신경망**을 다뤄 볼게요. 궁금한 점이나 틀린 부분이 있으면 편하게 알려 주세요!
