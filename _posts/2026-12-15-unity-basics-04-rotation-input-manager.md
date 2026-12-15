---
title: "[유니티 기초 4편] 회전과 입력 매니저, Quaternion으로 바라보고 Input System과 비교하기"
date: 2026-12-15 11:00:00 +0900
categories: [게임 개발, 유니티 기초]
tags: [유니티, Unity6, Transform, Rotation, Quaternion, Slerp, Action, InputManager, InputSystem, CSharp]
description: Transform의 회전을 오일러 각과 쿼터니언으로 들여다보고, 짐벌 락과 LookRotation, Slerp로 플레이어가 움직이는 쪽을 부드럽게 바라보게 만듭니다. C#의 Action으로 키 입력을 한곳에서 받아 나눠 주는 입력 매니저를 만들고, 마지막으로 예전 방식(Input Manager)과 새 방식(Input System 패키지)을 같은 키로 비교합니다.
---

> **이 글에서 배우는 것**
> 3단원 **Transform**의 두 번째 편이에요. 먼저 Inspector의 Rotation 값과 코드의 `rotation` 값이 왜 다르게 생겼는지 **오일러 각과 쿼터니언(Quaternion)**으로 확인하고, 각도만으로는 생기는 문제인 **짐벌 락**을 직접 봐요. 그다음 플레이어가 **움직이는 쪽을 바라보게** 만드는데, 3편의 `Translate`와 부딪히는 버그를 만나고 고친 뒤 `Slerp`로 부드럽게 돌려요. 후반에는 C#의 **`Action`(델리게이트)**으로 키 입력을 한곳에서 받아 나눠 주는 **입력 매니저**를 만들어 `Managers`에 붙여요. 마지막으로 2편부터 미뤄 온 **Input Manager(예전 방식)와 Input System(새 방식) 비교**를 해요. 화면과 출력은 모두 Unity 6.7 LTS에서 직접 실행해서 얻었어요.
{: .prompt-info }

## 시작하기 전에

### 지난 편과 이어지는 부분

[3편](/posts/unity-basics-03-position-vector3/)에서는 플레이어를 WASD로 움직이고, 월드 좌표와 로컬 좌표의 차이를 확인한 뒤 `Translate`로 바라보는 방향 기준으로 움직였어요. 그런데 플레이어는 늘 처음 놓은 방향만 봐요. 이번 편에서는 플레이어가 **가려는 쪽으로 몸을 돌리게** 만들어요.

입력도 정리해요. 지금은 `PlayerController`가 매 프레임 직접 키를 물어보는데, 키를 쓰는 스크립트가 늘어나면 곳곳에서 같은 일을 하게 돼요. 2편에서 만든 `Managers` 아래에 **입력 매니저**를 두고, 키 입력을 그곳에서 한 번만 확인해서 필요한 스크립트에 알려 주는 구조로 바꿔요.

### 이번 편에서 할 일

1. 회전 값이 어떻게 저장되는지 확인하기 (오일러 각, 쿼터니언, Debug 모드)
2. 회전을 만드는 방법 익히기 (`Rotate`, `Quaternion.Euler`, 곱하기, `LookRotation`)
3. 짐벌 락을 직접 보기
4. 움직이는 쪽을 바라보게 하기 (버그 하나 고치고 `Slerp`로 부드럽게)
5. `Action`으로 입력 매니저 만들기
6. Input Manager와 Input System 비교하기

## 파트 1. 회전 값 들여다보기

### 1-1. Inspector의 Rotation과 코드의 rotation

Player를 선택하고 Inspector에서 **Rotation Y에 90**을 넣어 보세요. 플레이어가 오른쪽(+X)을 봐요. 이 값을 코드에서도 볼 수 있는데, 이름이 비슷한 두 가지가 있어요.

- **`transform.eulerAngles`**: X, Y, Z축으로 몇 도씩 돌았는지를 나타내는 `Vector3`예요. 이렇게 축마다 각도로 나타낸 값을 **오일러 각(Euler angles)**이라고 해요. Inspector의 Rotation 칸이 이 방식이에요.
- **`transform.rotation`**: `Quaternion`(쿼터니언)이라는 타입이에요. x, y, z, w 네 개의 숫자로 회전을 나타내요. **Unity가 실제로 저장하는 값은 이쪽**이에요.

Inspector를 **Debug 모드**로 바꾸면 저장된 값을 그대로 볼 수 있어요. Inspector 창 오른쪽 위의 **⋮(점 세 개) 메뉴 > Debug**를 고르면 돼요. 돌아갈 때는 위쪽의 **Exit Debug** 버튼을 눌러요.

![보통 모드와 Debug 모드의 Rotation](/assets/img/posts/unity-basics/4-01-euler-vs-quaternion.webp)
_같은 회전을 보통 모드는 각도 (0, 90, 0)으로, Debug 모드는 쿼터니언 (0, 0.7071068, 0, 0.7071068)로 보여 줘요_

쿼터니언 숫자는 사람이 읽기 어려워요. 90이라는 숫자는 어디에도 없죠. 그래서 Unity는 Inspector에서 각도로 바꿔 보여 주고, 코드에서도 보통은 각도로 회전을 만든 뒤 쿼터니언으로 바꿔서 넣어요. **쿼터니언 안의 숫자를 직접 고칠 일은 거의 없어요.** 만들고, 곱하고, 비교하는 함수만 알면 돼요.

> Inspector의 Rotation은 정확히는 **부모 기준(로컬)** 각도예요. 3편에서 Position이 부모 기준이었던 것과 같아요. 코드에서는 `localEulerAngles`, `localRotation`이 Inspector 값과 같고, `eulerAngles`, `rotation`은 월드 기준이에요. 지금 Player는 부모가 없어서 둘이 같아요.
{: .prompt-tip }

### 1-2. 코드로 확인하기

회전 값을 여러 가지로 바꿔 보며 Console에 찍는 연습용 스크립트예요. `HelloObject`처럼 아무 물체에나 붙이고 플레이해요. 마지막 줄에서 회전을 원래대로 돌려놓아요.

```csharp
using UnityEngine;

public class RotationPractice : MonoBehaviour
{
    void Start()
    {
        // 1. Inspector의 Rotation은 각도, 코드의 rotation은 Quaternion
        transform.eulerAngles = new Vector3(0f, 90f, 0f);
        Debug.Log($"eulerAngles {transform.eulerAngles}");
        Debug.Log($"rotation {transform.rotation}");

        // 2. 각도는 0 ~ 360 사이로 정리돼서 돌아와요
        transform.eulerAngles = new Vector3(0f, -90f, 0f);
        Debug.Log($"-90을 넣으면 {transform.eulerAngles}");
        transform.eulerAngles = new Vector3(0f, 450f, 0f);
        Debug.Log($"450을 넣으면 {transform.eulerAngles}");

        // 3. Quaternion을 방향 벡터에 곱하면 그 벡터가 돌아가요
        Quaternion turnRight = Quaternion.Euler(0f, 90f, 0f);
        Debug.Log($"앞을 오른쪽으로 90도: {turnRight * Vector3.forward}");

        // 4. Quaternion끼리 곱하면 차례로 돈 결과예요
        Quaternion twice = turnRight * turnRight;
        Debug.Log($"90도를 두 번: {twice.eulerAngles}");

        // 5. 짐벌 락: X가 90도면 Y와 Z가 같은 쪽으로 돌려요
        Quaternion a = Quaternion.Euler(90f, 30f, 0f);
        Quaternion b = Quaternion.Euler(90f, 0f, -30f);
        Debug.Log($"(90, 30, 0)과 (90, 0, -30)의 차이 " +
                  $"{Quaternion.Angle(a, b)}도");
        Quaternion c = Quaternion.Euler(0f, 30f, 0f);
        Quaternion d = Quaternion.Euler(0f, 0f, -30f);
        Debug.Log($"(0, 30, 0)과 (0, 0, -30)의 차이 " +
                  $"{Quaternion.Angle(c, d)}도");

        // 6. 방향을 주면 그쪽을 바라보는 회전을 만들어 줘요
        Quaternion lookRight = Quaternion.LookRotation(Vector3.right);
        Quaternion lookBack = Quaternion.LookRotation(Vector3.back);
        Debug.Log($"LookRotation(right) {lookRight.eulerAngles}, " +
                  $"LookRotation(back) {lookBack.eulerAngles}");

        // 7. 길이 0인 방향은 바라볼 수 없어요
        Quaternion zero = Quaternion.LookRotation(Vector3.zero);
        Debug.Log($"LookRotation(zero) {zero.eulerAngles}");

        transform.rotation = Quaternion.identity;   // 원래대로
    }
}
```
{: file="Assets/Scripts/Practice/RotationPractice.cs" }

먼저 1, 2번의 출력이에요.

```text
eulerAngles (0.00, 90.00, 0.00)
rotation (0.00000, 0.70711, 0.00000, 0.70711)
-90을 넣으면 (0.00, 270.00, 0.00)
450을 넣으면 (0.00, 90.00, 0.00)
```
{: file="Console 출력 (1, 2번)" }

- `rotation`을 찍으면 (x, y, z, w) 네 숫자가 나와요. Debug 모드에서 본 값과 같아요.
- **-90을 넣으면 270, 450을 넣으면 90**으로 돌아와요. Unity는 각도를 저장하지 않고 쿼터니언으로 바꿔 저장하기 때문에, 다시 꺼낼 때는 0 ~ 360 사이의 각도로 새로 계산해서 줘요. -90도와 270도는 같은 방향이니까요.

> 그래서 **`eulerAngles`로 꺼낸 값을 넣은 값과 그대로 비교하면 안 돼요.** `-90`을 넣고 `if (transform.eulerAngles.y == -90)`처럼 확인하면 절대 맞지 않아요. 회전을 직접 관리해야 한다면 각도를 내 변수(`float _yaw` 같은)에 따로 들고 있다가, 그 값으로 회전을 만들어 넣는 쪽이 안전해요.
{: .prompt-warning }

### 1-3. 회전을 만드는 방법들

3, 4번의 출력이에요.

```text
앞을 오른쪽으로 90도: (1.00, 0.00, 0.00)
90도를 두 번: (0.00, 180.00, 0.00)
```
{: file="Console 출력 (3, 4번)" }

- **`Quaternion.Euler(x, y, z)`**: 각도로 쿼터니언을 만들어요. 코드에서 회전을 만들 때 가장 많이 써요.
- **쿼터니언 × 벡터**: 그 벡터를 돌린 결과예요. 앞(0, 0, 1)을 Y축으로 90도 돌리니 오른쪽(1, 0, 0)이 됐어요. 순서가 정해져 있어서 `벡터 * 쿼터니언`은 컴파일 오류예요.
- **쿼터니언 × 쿼터니언**: 두 회전을 차례로 한 결과예요. 90도를 두 번 하니 180도가 됐어요. 각도를 더하는 대신 곱한다고 기억하면 돼요. 단, 덧셈과 달리 **곱하는 순서를 바꾸면 결과가 달라질 수 있어요.** (`a * b`와 `b * a`가 다를 수 있어요.) 한 축으로만 돌릴 때는 상관없지만, 여러 축을 섞을 때는 순서를 지켜요.

2편의 `Rotator`에서 쓴 `transform.Rotate`도 같은 일을 해요. 지금 회전에 주어진 각도만큼 **더 돌려요.** 정리하면 이래요.

| 하고 싶은 일 | 코드 |
|---|---|
| 각도로 딱 정하기 | `transform.eulerAngles = new Vector3(0, 90, 0);` |
| 쿼터니언으로 딱 정하기 | `transform.rotation = Quaternion.Euler(0, 90, 0);` |
| 지금보다 더 돌리기 | `transform.Rotate(0, 90, 0);` |
| 회전 없음 (처음 상태) | `transform.rotation = Quaternion.identity;` |
| 방향 벡터 돌리기 | `Quaternion.Euler(0, 90, 0) * Vector3.forward` |
| 두 회전 사이의 각도 | `Quaternion.Angle(a, b)` |

> Scene 창에서 `E`를 누르면 **회전 도구**가 나와요. 공 모양 핸들의 고리를 끌면 그 축으로 돌아가요. `W`(이동), `R`(크기)과 함께 자주 써요.
{: .prompt-tip }

### 1-4. 짐벌 락: 각도만으로는 안 되는 이유

5번의 출력이에요.

```text
(90, 30, 0)과 (90, 0, -30)의 차이 0도
(0, 30, 0)과 (0, 0, -30)의 차이 42.18118도
```
{: file="Console 출력 (5번)" }

`Quaternion.Angle`은 두 회전이 몇 도 차이 나는지 알려 줘요. 아래 줄을 보면 Y로 30도 돈 것과 Z로 -30도 돈 것은 42도쯤 다른 회전이에요. 당연하죠. 그런데 **X가 90도일 때는 0도, 즉 완전히 같은 회전**이 돼요.

에디터에서도 볼 수 있어요. 코드로 Player의 `eulerAngles`에 (90, 30, 0)을 넣고 Inspector를 보면 이렇게 나와요.

![짐벌 락 상태의 플레이어와 Inspector](/assets/img/posts/unity-basics/4-02-gimbal-lock.webp)
_(90, 30, 0)을 넣었는데 Inspector에는 (90, 0, -30)이 보여요. 둘은 같은 회전이라 Unity가 고른 표현이 다를 뿐이에요_

오일러 각은 세 축을 **정해진 순서로 차례차례** 돌리는 방식이에요. Unity의 `Quaternion.Euler`는 Z → X → Y 순서로 돌려서 **X가 가운데**예요. 가운데 축(X)이 90도가 되면 나머지 두 축(Z와 Y)이 **한 줄로 겹쳐서**, 둘 중 어느 걸 돌려도 **같은 축을 중심으로** 돌게 돼요. Y로 +30도 돈 것과 Z로 -30도 돈 것이 같은 회전이 된 이유예요. 돌릴 수 있는 방향 하나가 사라지는 셈이에요. 이걸 **짐벌 락(gimbal lock)**이라고 해요. 이 상태에서 각도를 조금씩 바꿔 회전을 이어 가면 갑자기 엉뚱하게 튀는 움직임이 나와요.

쿼터니언은 축을 나눠 차례로 돌리지 않고 **"어느 축을 중심으로 몇 도"**를 한 번에 담아서 이런 문제가 없어요. Unity가 회전을 쿼터니언으로 저장하는 이유예요. 우리는 그냥 이렇게 기억하면 돼요.

- 사람이 값을 **넣고 읽을 때**는 각도(`Quaternion.Euler`, Inspector)
- 회전을 **계산하고 이어 붙일 때**는 쿼터니언(곱하기, `LookRotation`, `Slerp`)

### 1-5. LookRotation: "이 방향을 봐"

6, 7번의 출력이에요.

```text
LookRotation(right) (0.00, 90.00, 0.00), LookRotation(back) (0.00, 180.00, 0.00)
Look rotation viewing vector is zero
LookRotation(zero) (0.00, 0.00, 0.00)
```
{: file="Console 출력 (6, 7번)" }

**`Quaternion.LookRotation(방향)`**은 물체의 앞(+Z)이 그 방향을 보게 하는 회전을 만들어 줘요. 오른쪽을 주면 Y 90도, 뒤를 주면 Y 180도예요. 각도를 계산할 필요 없이 **"어디를 볼지"만 알려 주면** 되니까 캐릭터를 돌릴 때 아주 편해요.

단, **길이가 0인 방향**을 주면 볼 곳이 없어서 Unity가 `Look rotation viewing vector is zero`라는 메시지를 Console에 찍고, 회전 없음(0, 0, 0)을 돌려줘요. 아무 키도 안 눌렀을 때의 방향이 (0, 0, 0)이니까, 다음 파트에서 꼭 피해야 해요.

## 파트 2. 가는 쪽을 바라보게 하기

### 2-1. 회전을 재는 도구 만들기

3편의 `MoveLogger`처럼, 돌다가 멈출 때마다 **몇 프레임 동안 몇 도를 돌았는지** 찍어 주는 연습용 스크립트를 만들어요. Player에 `MoveLogger`와 함께 붙여 둬요.

```csharp
using UnityEngine;

// 돌다가 멈출 때마다 Y축으로 몇 도를 얼마 동안 돌았는지 찍어요
public class TurnLogger : MonoBehaviour
{
    float _lastY;
    int _frames;
    float _time;
    float _angle;

    void Start()
    {
        _lastY = transform.eulerAngles.y;
    }

    void LateUpdate()
    {
        // 지난 프레임과 이번 프레임의 Y 차이 (359도와 1도는 2도 차이)
        float y = transform.eulerAngles.y;
        float step = Mathf.Abs(Mathf.DeltaAngle(_lastY, y));
        _lastY = y;

        if (step > 0.0001f)
        {
            _frames++;
            _time += Time.deltaTime;
            _angle += step;
            return;
        }
        if (_frames == 0)
            return;

        Debug.Log($"{_frames}프레임, {_time:F2}초 동안 " +
                  $"{_angle:F1}도 돌았어요. Y {y:F1}");
        _frames = 0;
        _time = 0f;
        _angle = 0f;
    }
}
```
{: file="Assets/Scripts/Practice/TurnLogger.cs" }

- **`Mathf.DeltaAngle(a, b)`**: 두 각도의 차이를 -180 ~ 180 사이로 알려 줘요. 1-2에서 본 것처럼 각도는 0 ~ 360으로 정리되니, 359도에서 1도로 넘어갈 때 그냥 빼면 358도를 돈 걸로 계산돼요. `DeltaAngle`은 이걸 2도로 바로잡아 줘요.

### 2-2. 첫 번째 시도: LookRotation을 넣어 봐요

3편의 `PlayerController`(네 번째 시도)에 두 가지를 더해요. 아무 키도 안 눌렀으면 **함수를 바로 끝내는 줄**(`return`)과, 방향을 다 모은 뒤 **그쪽을 바라보게** 하는 줄이에요.

```csharp
using UnityEngine;

public class PlayerController : MonoBehaviour
{
    [SerializeField] float _speed = 10f;

    void Update()
    {
        // 누른 키들을 모아 방향 하나로 만들어요
        Vector3 dir = Vector3.zero;
        if (Input.GetKey(KeyCode.W)) dir += Vector3.forward;
        if (Input.GetKey(KeyCode.S)) dir += Vector3.back;
        if (Input.GetKey(KeyCode.A)) dir += Vector3.left;
        if (Input.GetKey(KeyCode.D)) dir += Vector3.right;

        // 아무 키도 안 눌렀으면 할 일이 없어요
        if (dir == Vector3.zero)
            return;
        dir = dir.normalized;

        // 가려는 쪽을 바로 바라봐요
        transform.rotation = Quaternion.LookRotation(dir);

        // 3편의 Translate 그대로 (로컬 기준)
        transform.Translate(dir * _speed * Time.deltaTime);
    }
}
```
{: file="Assets/Scripts/PlayerController.cs (첫 번째 시도)" }

`if (dir == Vector3.zero) return;`이 1-5의 "길이 0" 문제를 막아 줘요. 키를 안 누르면 회전도 건드리지 않으니 마지막에 보던 방향을 그대로 유지해요.

플레이해서 **D를 0.5초쯤** 눌러 보세요.

```text
1프레임, 0.01초 동안 90.0도 돌았어요. Y 90.0
115프레임, 0.47초 동안 4.65만큼 움직였어요. 위치 (0.00, 1.00, -4.65)
```
{: file="Console 출력 (첫 번째 시도, D)" }

오른쪽을 보도록 한 번에 90도 돈 것까지는 좋아요. 그런데 위치가 **(0, 1, -4.65)**, 오른쪽이 아니라 **뒤(-Z)**로 갔어요. 위에서 내려다보면 이래요.

![위에서 본 이동 비교](/assets/img/posts/unity-basics/4-03-translate-vs-position.webp)
_가운데: 첫 번째 시도(Translate)는 오른쪽을 보고 아래(-Z)로 가요. 오른쪽: 두 번째 시도(position +=)는 오른쪽으로 가요_

이유는 3편에서 배운 **로컬 좌표**예요. `Translate`는 기본이 **물체 자신의 기준**이에요.

1. D를 누르면 `dir`은 오른쪽 (1, 0, 0)이에요.
2. `LookRotation`으로 플레이어가 오른쪽을 봐요. 이제 **플레이어의 앞은 월드의 오른쪽**, **플레이어의 오른쪽은 월드의 뒤**예요.
3. 그 상태에서 `Translate((1, 0, 0))`은 "**내** 오른쪽으로" 가라는 뜻이라 월드의 뒤로 가요.

방향을 월드 기준으로 모아 놓고, 몸도 그쪽으로 돌렸으니, 이동까지 로컬 기준으로 하면 **두 번 돌린 셈**이에요.

### 2-3. 두 번째 시도: 이동은 월드 기준으로

방향을 이미 월드 기준으로 모았으니 이동도 월드 기준이면 돼요. 마지막 줄만 바꿔요.

```csharp
        // 이동은 월드 기준으로 해요
        transform.position += dir * _speed * Time.deltaTime;
```
{: file="Assets/Scripts/PlayerController.cs (두 번째 시도, 바뀐 줄)" }

D를 누르고, 이어서 W와 D를 같이 눌러 봤어요.

```text
1프레임, 0.01초 동안 90.0도 돌았어요. Y 90.0
144프레임, 0.52초 동안 5.25만큼 움직였어요. 위치 (5.25, 1.00, 0.00)
1프레임, 0.00초 동안 45.0도 돌았어요. Y 45.0
149프레임, 0.51초 동안 5.11만큼 움직였어요. 위치 (8.86, 1.00, 3.61)
```
{: file="Console 출력 (두 번째 시도, D 그다음 W + D)" }

이제 오른쪽을 보고 오른쪽(+X)으로 가요. W + D는 오른쪽 앞 대각선이라 Y 45도를 보고, 0.5초에 약 5만큼 움직였어요. 3편에서 `normalized`로 맞춘 덕분에 대각선도 같은 속도예요.

> 3편 4-4에서는 몸을 돌리지 않은 채 **지금 보는 쪽을 기준으로** 앞뒤좌우로 움직이려고 `Translate`를 썼어요. 그 조작에는 로컬 기준 이동이 맞아요. 이번처럼 **누른 방향으로 몸을 돌리는** 조작에서는 월드 기준 이동이 맞아요. 어느 쪽이 정답이 아니라, 방향을 무엇 기준으로 모았는지에 맞춰 고르는 거예요.
{: .prompt-tip }

### 2-4. 세 번째 시도: Slerp로 부드럽게

두 번째 시도는 동작은 맞지만 몸이 **1프레임 만에 휙** 돌아요. 출력에도 "1프레임, 90도"라고 나와요. 실제 게임 캐릭터처럼 조금씩 돌게 바꿔요.

```csharp
    [SerializeField] float _turnSpeed = 10f;
```

```csharp
        // 가려는 쪽을 향해 조금씩 돌아요
        Quaternion target = Quaternion.LookRotation(dir);
        transform.rotation = Quaternion.Slerp(
            transform.rotation, target, _turnSpeed * Time.deltaTime);
```
{: file="Assets/Scripts/PlayerController.cs (세 번째 시도, 바뀐 부분)" }

**`Quaternion.Slerp(a, b, t)`**는 회전 a에서 b까지 가는 길의 **t만큼(0 ~ 1) 지점**에 있는 회전을 돌려줘요. t가 0이면 a, 1이면 b, 0.5면 딱 중간이에요. 여기서는 a에 **지금 회전**을 넣고 t에 `_turnSpeed * Time.deltaTime`을 넣었어요. 1초에 270프레임쯤 도는 이 PC에서는 한 프레임에 0.04쯤이에요. 그러면 매 프레임 **남은 각도의 몇 %씩** 다가가요.

D를 0.8초쯤 누르고, 이어서 반대쪽 A를 0.8초쯤 눌렀어요.

```text
231프레임, 0.84초 동안 90.0도 돌았어요. Y 90.0
231프레임, 0.84초 동안 8.41만큼 움직였어요. 위치 (8.41, 1.00, 0.00)
230프레임, 0.83초 동안 179.9도 돌았어요. Y 270.0
230프레임, 0.83초 동안 8.33만큼 움직였어요. 위치 (0.08, 1.00, 0.00)
```
{: file="Console 출력 (세 번째 시도, D 그다음 A)" }

- 이제 1프레임이 아니라 **키를 누르는 동안 계속** 돌아요. 남은 각도의 일정 비율씩 도니까 **처음엔 빠르고 목표에 가까울수록 느려져요.** 끝으로 갈수록 아주 조금씩 돌아서 기록이 키를 뗄 때까지 이어졌어요.
- 오른쪽(90도)에서 왼쪽(270도)으로는 **179.9도** 돌았어요. `Slerp`는 두 회전 사이의 **가장 짧은 길**로 돌아요. 정반대라 어느 쪽으로 돌아도 180도예요.
- 이동은 돌기와 상관없이 누른 순간부터 그 방향으로 해요. 그래서 몸이 다 돌기 전에도 바로 출발해요.

> `_turnSpeed * Time.deltaTime`은 "1초에 몇 도"가 아니라 **"남은 각도의 몇 %"**라서, 엄밀히 말하면 1초에 도는 프레임 수(FPS)가 달라지면 도는 모양이 아주 조금 달라져요. 이 글처럼 부드럽게 따라가는 느낌을 낼 때는 충분하고, 정확히 "1초에 360도"처럼 돌려야 하면 `Quaternion.RotateTowards(지금, 목표, 360f * Time.deltaTime)`를 써요. 이쪽은 한 프레임에 돌 수 있는 **최대 각도**를 정해 줘요.
{: .prompt-info }

## 파트 3. 입력 매니저 만들기

### 3-1. 입력을 한곳에서 받는 이유

지금은 `PlayerController.Update`가 매 프레임 키를 물어봐요. 키를 쓰는 스크립트가 플레이어, 카메라, UI, 단축키… 이렇게 늘어나면 각자 `Update`에서 같은 질문을 반복하게 돼요. 입력을 막아야 하는 상황(대화 창이 떠 있을 때 등)이 생기면 그 스크립트들을 하나하나 고쳐야 하고요.

그래서 이렇게 바꿔요.

1. **입력 매니저 하나**가 매 프레임 "키가 눌렸나?"를 확인해요.
2. 눌렸으면 **미리 등록해 둔 함수들을 차례로 불러** 줘요.
3. 키가 필요한 스크립트는 처음에 자기 함수를 **등록(구독)**만 해 두면 돼요.

"일이 생기면 등록해 둔 함수들에게 알려 준다"는 구조예요. 여기에 필요한 C# 기능이 **델리게이트**예요.

### 3-2. C#의 Action: 함수를 담는 변수

**`Action`**은 "매개변수도 반환값도 없는 함수"를 담을 수 있는 변수 타입이에요. `using System;`이 필요해요. 신기한 점은 **함수를 여러 개 담을 수 있다**는 거예요. 직접 확인해 봐요.

```csharp
using System;
using UnityEngine;

public class DelegatePractice : MonoBehaviour
{
    // 함수를 담아 두는 변수예요. 여러 개를 담을 수 있어요
    Action _onKey;

    void Hello() => Debug.Log("Hello가 불렸어요");
    void Bye() => Debug.Log("Bye가 불렸어요");

    void Start()
    {
        _onKey += Hello;
        _onKey += Bye;
        Debug.Log("--- Hello, Bye를 구독하고 Invoke");
        _onKey.Invoke();

        _onKey += Hello;   // 실수로 한 번 더
        Debug.Log("--- Hello를 한 번 더 구독하고 Invoke");
        _onKey.Invoke();

        _onKey -= Hello;
        _onKey -= Hello;
        _onKey -= Hello;   // 없는 함수를 빼도 오류는 안 나요
        Debug.Log("--- Hello를 세 번 빼고 Invoke");
        _onKey.Invoke();

        _onKey -= Bye;
        Debug.Log($"--- Bye까지 빼면 null일까요? {_onKey == null}");
        _onKey?.Invoke();   // null이면 아무것도 안 해요
    }
}
```
{: file="Assets/Scripts/Practice/DelegatePractice.cs" }

```text
--- Hello, Bye를 구독하고 Invoke
Hello가 불렸어요
Bye가 불렸어요
--- Hello를 한 번 더 구독하고 Invoke
Hello가 불렸어요
Bye가 불렸어요
Hello가 불렸어요
--- Hello를 세 번 빼고 Invoke
Bye가 불렸어요
--- Bye까지 빼면 null일까요? True
```
{: file="Console 출력" }

- `void Hello() => Debug.Log(...);`는 한 줄짜리 함수를 짧게 쓴 거예요. 중괄호로 쓴 함수와 같아요.
- **`+=`로 넣고 `-=`로 빼요.** `Invoke()`를 부르면 넣은 순서대로 모두 불려요. `+=` 대신 `=`를 쓰면 그전에 넣어 둔 함수가 전부 지워지니 조심해요.
- **같은 함수를 두 번 넣으면 두 번 불려요.** 실수로 구독을 두 번 하면 키 한 번에 두 칸 움직이는 버그가 돼요.
- **없는 함수를 빼도 오류가 안 나요.** 그래서 "혹시 들어 있으면 빼고, 다시 넣기"(`-=` 다음 `+=`)로 중복 구독을 막는 방법을 자주 써요.
- 다 빼면 **`null`**이 돼요. 그 상태에서 `_onKey.Invoke()`를 부르면 `NullReferenceException`이 나요. **`?.Invoke()`**는 null이면 그냥 넘어가요.

### 3-3. InputManager: 일반 C# 클래스로

2편에서 `Managers`를 만들 때 "세부 매니저는 일반 C# 클래스로 만들고 `Managers`가 대신 불러 준다"고 했어요. 입력 매니저가 그 첫 번째예요.

```csharp
using System;
using UnityEngine;

// MonoBehaviour가 아닌 일반 C# 클래스예요
// Managers가 하나 만들어 들고 있다가 매 프레임 불러 줘요
public class InputManager
{
    // 키 입력이 있을 때 불러 줄 함수들을 담아 둬요
    public Action KeyAction = null;

    public void OnUpdate()
    {
        // 아무 키도 안 눌렸으면 할 일이 없어요
        if (Input.anyKey == false)
            return;

        KeyAction?.Invoke();
    }
}
```
{: file="Assets/Scripts/Managers/InputManager.cs" }

- `MonoBehaviour`를 상속하지 않아서 게임 오브젝트에 붙일 수 없고, `Update`도 저절로 불리지 않아요. 대신 `new`로 만들 수 있어요.
- **`Input.anyKey`**: 키보드 키나 마우스 버튼이 하나라도 눌려 있으면 `true`예요. 아무것도 안 눌렀으면 구독한 함수들을 부를 필요가 없어서 함수를 바로 빠져나와요.
- 그래서 **키를 모두 뗀 프레임**에는 `anyKey`가 이미 `false`라서 `KeyAction`이 불리지 않아요. 키를 뗀 순간을 알려 주는 `GetKeyUp`은 이 구조로는 잡을 수 없어요. 지금 쓰는 `GetKey`, `GetKeyDown`은 문제없어요.

`Managers`에는 이 클래스를 하나 만들어 들고, 매 프레임 불러 주는 부분을 더해요. 2편의 코드에 아래만 추가하면 돼요.

```csharp
    // 세부 매니저는 일반 C# 클래스라서 new로 만들어 들고 있어요
    InputManager _input = new InputManager();

    // Managers.Input으로 어디서든 꺼내 써요
    public static InputManager Input => Instance._input;

    void Update()
    {
        // 매 프레임 입력을 확인해서 구독한 함수들을 불러 줘요
        _input.OnUpdate();
    }
```
{: file="Assets/Scripts/Managers/Managers.cs (추가한 부분)" }

- **`public static InputManager Input => Instance._input;`**: `Managers.Input`이라고 쓰면 싱글톤 안의 입력 매니저를 꺼내 줘요. `=>`로 쓴 건 "꺼낼 때마다 이 값을 돌려주는 속성(property)"이에요.
- `Managers`는 `MonoBehaviour`라서 `Update`가 저절로 불려요. 그 안에서 `_input.OnUpdate()`를 불러 주니, `InputManager`도 매 프레임 일하게 돼요.

> **이름이 겹쳐요.** `Managers` 클래스 **안에서는** `Input`이 이제 방금 만든 속성을 가리켜요. 그래서 `Managers` 안에서 Unity의 `Input.GetKey`를 쓰려면 `UnityEngine.Input.GetKey`처럼 전체 이름을 써야 해요. 다른 클래스(`InputManager`, `PlayerController`)에서는 영향이 없어요.
{: .prompt-warning }

### 3-4. PlayerController가 구독하기

`PlayerController`에서 `Update`를 없애고, 시작할 때 입력 매니저에 함수를 등록해요.

```csharp
using UnityEngine;

public class PlayerController : MonoBehaviour
{
    [SerializeField] float _speed = 10f;
    [SerializeField] float _turnSpeed = 10f;

    void Start()
    {
        // 두 번 구독되지 않게 먼저 빼고 다시 넣어요
        Managers.Input.KeyAction -= OnKeyboard;
        Managers.Input.KeyAction += OnKeyboard;
    }

    // 키가 하나라도 눌린 프레임에만 InputManager가 불러 줘요
    void OnKeyboard()
    {
        Vector3 dir = Vector3.zero;
        if (Input.GetKey(KeyCode.W)) dir += Vector3.forward;
        if (Input.GetKey(KeyCode.S)) dir += Vector3.back;
        if (Input.GetKey(KeyCode.A)) dir += Vector3.left;
        if (Input.GetKey(KeyCode.D)) dir += Vector3.right;

        // WASD가 아닌 키만 눌렸으면 할 일이 없어요
        if (dir == Vector3.zero)
            return;
        dir = dir.normalized;

        // 가려는 쪽을 향해 조금씩 돌아요
        Quaternion target = Quaternion.LookRotation(dir);
        transform.rotation = Quaternion.Slerp(
            transform.rotation, target, _turnSpeed * Time.deltaTime);

        // 이동은 월드 기준으로 해요
        transform.position += dir * _speed * Time.deltaTime;
    }
}
```
{: file="Assets/Scripts/PlayerController.cs" }

- `OnKeyboard`는 **키가 하나라도 눌린 프레임에만** 불려요. 그래도 그 키가 WASD라는 보장은 없어서 `dir == Vector3.zero` 확인은 그대로 둬요. (예: 스페이스바만 누르거나 마우스를 클릭한 경우)
- 씬에 놓아 둔 `@Managers`가 `Awake`에서 먼저 자리를 잡아요. 씬에 없더라도 `Managers.Input`을 처음 꺼낼 때 2편의 `Init`이 만들어 줘요.

플레이해서 D를 누르고, 이어서 W를 눌러 봤어요.

![입력 매니저로 움직이는 플레이어](/assets/img/posts/unity-basics/4-04-final-play.webp)
_(1) 키 입력을 받는 `@Managers`는 DontDestroyOnLoad 아래에 있어요. (2) D와 W를 눌렀을 때 플레이어가 돌고 움직인 기록이에요_

```text
231프레임, 0.84초 동안 90.0도 돌았어요. Y 90.0
231프레임, 0.84초 동안 8.42만큼 움직였어요. 위치 (8.42, 1.00, 0.00)
146프레임, 0.52초 동안 89.5도 돌았어요. Y 0.5
146프레임, 0.52초 동안 5.16만큼 움직였어요. 위치 (8.42, 1.00, 5.16)
```
{: file="Console 출력 (최종, D 그다음 W)" }

세 번째 시도와 똑같이 움직여요. 입력을 받는 곳만 바뀌었으니 당연하죠. W를 누른 세 번째 줄을 보면 0.52초 동안 **89.5도까지 돌고 0.5도가 남았어요.** 2-4에서 본 것처럼 끝으로 갈수록 느려지는 `Slerp`의 특징이 그대로 보여요.

> **구독했으면 언젠가는 빼야 해요.** `@Managers`는 씬이 바뀌어도 남지만, 플레이어는 씬과 함께 사라져요. 사라진 플레이어의 함수가 `KeyAction`에 남아 있으면 키를 누를 때 이미 없어진 물체를 건드리게 돼요. 지금은 씬이 하나뿐이라 문제가 없고, **씬을 바꾸는 단원에서 구독을 빼는 방법과 함께** 정리할게요.
{: .prompt-warning }

## 직접 해 보기: 제자리에서 90도씩 돌기

입력 매니저에 함수를 하나 더 등록해 봐요. **Q를 누르면 왼쪽으로, E를 누르면 오른쪽으로 90도씩** 도는 스크립트예요. Player에 붙이면 `PlayerController`와 나란히 같은 `KeyAction`을 구독해요.

```csharp
using UnityEngine;

// Q, E를 누를 때마다 제자리에서 90도씩 돌아요
public class TurnInPlace : MonoBehaviour
{
    void Start()
    {
        Managers.Input.KeyAction -= OnKeyboard;
        Managers.Input.KeyAction += OnKeyboard;
    }

    void OnKeyboard()
    {
        if (Input.GetKeyDown(KeyCode.Q))
            Turn(-90f);
        if (Input.GetKeyDown(KeyCode.E))
            Turn(90f);
    }

    void Turn(float degrees)
    {
        transform.Rotate(0f, degrees, 0f);
        Debug.Log($"{degrees}도 돌았어요. Y {transform.eulerAngles.y}");
    }
}
```
{: file="Assets/Scripts/Practice/TurnInPlace.cs" }

E, E, Q 순서로 눌렀어요. (`TurnLogger`의 줄은 빼고 적었어요.)

```text
90도 돌았어요. Y 90
90도 돌았어요. Y 180
-90도 돌았어요. Y 90
```
{: file="Console 출력" }

- 누르고 있는 동안이 아니라 **누른 순간 한 번**만 돌아야 하니 `GetKeyDown`을 썼어요. `GetKey`로 바꾸면 누르는 동안 매 프레임 90도씩 돌아서 팽이가 돼요.
- `Rotate`는 **지금보다 더** 돌리는 함수라 90 → 180 → 90으로 쌓여요.

> 이 스크립트도 `Managers.Input`을 쓰지만 `PlayerController`를 전혀 몰라요. 입력을 쓰는 쪽끼리 서로 알 필요가 없다는 게 이 구조의 장점이에요. 다 해 봤으면 Player에서 `TurnInPlace`를 빼 두세요. (이 상태로 WASD를 누르면 `Slerp`가 곧바로 가려는 쪽으로 다시 돌려요.)
{: .prompt-tip }

## 파트 4. Input Manager와 Input System 비교

1편에서 Unity가 "예전 입력 방식은 앞으로 없어질 예정이니 Input System 패키지를 쓰라"는 안내를 띄웠던 것 기억하나요? 지금까지는 예전 방식으로 왔어요. 이제 새 방식과 직접 비교해 봐요.

### 4-1. 이름부터 정리해요

비슷한 이름이 세 개라 헷갈리기 쉬워요.

| 이름 | 정체 | 어디 있나 |
|---|---|---|
| **Input Manager** (Unity 설정) | 예전 입력 방식. `Horizontal`, `Vertical` 같은 **축 이름과 키**를 정해 두는 설정 화면 | Edit > Project Settings > Input Manager |
| **`InputManager`** (우리 클래스) | 이번 편에서 만든 **우리 코드**. 키가 눌리면 구독한 함수를 불러 주는 역할 | Assets/Scripts/Managers |
| **Input System** (패키지) | 새 입력 방식. 장치(키보드, 게임패드…)와 **액션** 중심 | Package Manager로 추가 |

`Input.GetKey`, `Input.GetAxis`처럼 **`Input` 클래스로 묻는 것**은 모두 예전 방식이에요. 우리 `InputManager`도 속은 예전 방식(`Input.anyKey`)을 쓰는, 그 위에 얹은 **정리용 틀**이에요.

### 4-2. Input System 켜기

Unity 6.7에는 Input System 패키지가 **에디터에 함께 들어 있어요.** 따로 내려받지 않고 켜기만 하면 돼요. **Window > Package Management > Package Manager**를 열면 이렇게 보여요.

![Package Manager의 Input System](/assets/img/posts/unity-basics/4-05-package-manager.webp)
_프로젝트에 추가한 뒤의 모습이에요. Packages - Unity 아래 Input System 6.7.0이 있어요_

이 프로젝트에서는 `Packages/manifest.json`의 `dependencies`에 한 줄을 넣어서 추가했어요. Package Manager에서 Input System을 골라 설치해도 같은 줄이 생겨요.

```json
"com.unity.inputsystem": "6.7.0",
```
{: file="Packages/manifest.json (dependencies에 추가한 줄)" }

패키지만 넣는다고 끝이 아니에요. **두 방식 중 무엇을 쓸지** 정하는 설정이 따로 있어요. **Edit > Project Settings > Player > Other Settings**의 **Active Input Handling**이에요.

| 값 | 뜻 |
|---|---|
| Input Manager (Old) | 예전 방식만 |
| Input System Package (New) | 새 방식만 |
| Both | 둘 다 |

비교하려면 **Both**로 둬요. 이 값을 바꾸면 에디터를 다시 시작해야 적용돼요.

Package Manager에서 Input System을 설치하면 `Input System native platform backend not enabled`라는 창이 떠요. **Enable and Restart**를 누르면 에디터가 다시 켜지면서 새 방식이 켜지는데, 원래 Input Manager (Old)였다면 예전 방식은 그대로 둔 채 새 방식이 더해져서 **Both**가 돼요. 이 프로젝트는 manifest에 줄을 넣기 전에 Active Input Handling을 미리 Both로 맞춰 둬서 이 창이 뜨지 않았어요.

> **New만 고르면 예전 코드가 멈춰요.** 그 상태로 `Input.GetKey`를 부르면 `You are trying to read Input using the UnityEngine.Input class, but you have switched active Input handling to Input System package in Player Settings.`라는 오류가 나요. 지금까지 만든 코드는 전부 예전 방식이라, 이 연재에서는 **Both**로 두고 진행해요.
{: .prompt-danger }

### 4-3. 같은 키를 두 방식으로 읽어 보기

W, A, S, D를 예전 방식과 새 방식으로 동시에 읽어서 찍는 스크립트예요. `HelloObject`에 붙이고 플레이해요.

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

// 같은 WASD 입력을 예전 방식과 새 방식으로 읽어서 비교해요
public class InputCompare : MonoBehaviour
{
    InputAction _move;
    Vector2 _last;

    void Start()
    {
        // 새 방식 2: "Move"라는 액션을 만들고 WASD를 묶어요
        _move = new InputAction("Move", InputActionType.Value);
        _move.AddCompositeBinding("2DVector")
            .With("Up", "<Keyboard>/w")
            .With("Down", "<Keyboard>/s")
            .With("Left", "<Keyboard>/a")
            .With("Right", "<Keyboard>/d");
        _move.Enable();
    }

    void Update()
    {
        // 액션 값이 바뀐 프레임에만 찍어요
        Vector2 move = _move.ReadValue<Vector2>();
        if (move == _last)
            return;
        _last = move;

        // 예전 방식: Input 클래스에 키 이름, 축 이름으로 물어봐요
        bool oldW = Input.GetKey(KeyCode.W);
        float h = Input.GetAxisRaw("Horizontal");
        float v = Input.GetAxisRaw("Vertical");

        // 새 방식 1: 키보드 장치에 직접 물어봐요
        bool newW = Keyboard.current.wKey.isPressed;

        Debug.Log($"예전 GetKey(W) {oldW}, GetAxisRaw ({h}, {v})");
        Debug.Log($"새 wKey {newW}, Move 액션 {move}");
    }

    void OnDestroy()
    {
        _move.Disable();
        _move.Dispose();
    }
}
```
{: file="Assets/Scripts/Practice/InputCompare.cs" }

W를 0.5초 누르고 뗐어요.

```text
예전 GetKey(W) True, GetAxisRaw (0, 1)
새 wKey True, Move 액션 (0.00, 1.00)
예전 GetKey(W) False, GetAxisRaw (0, 0)
새 wKey False, Move 액션 (0.00, 0.00)
```
{: file="Console 출력 (W)" }

같은 키를 두 방식 모두 똑같이 읽었어요. 차이는 **묻는 방법**이에요.

- **예전 방식**은 `Input` 클래스 하나에 키 이름(`KeyCode.W`)이나 **축 이름 문자열**(`"Horizontal"`)로 물어봐요. 축 이름과 키의 연결은 Project Settings > Input Manager에 적혀 있어요. `GetAxisRaw`는 -1, 0, 1을 바로 주고, `GetAxis`는 0에서 1까지 부드럽게 바뀌는 값을 줘요.
- **새 방식 1**은 **장치**에 직접 물어봐요. `Keyboard.current`는 지금 쓰는 키보드예요. 게임패드라면 `Gamepad.current`예요.
- **새 방식 2**는 "Move"라는 **액션**을 만들고 WASD를 묶었어요. 코드는 "어떤 키인지" 몰라도 `Move` 값만 읽으면 돼요. 같은 액션에 게임패드 스틱을 더 묶으면 코드를 안 고쳐도 둘 다 동작해요.

> W와 D를 같이 눌러 보세요. `GetAxisRaw`는 축마다 -1, 0, 1이라 **(1, 1)**로 길이가 1보다 길어요. 3편에서 `normalized`로 고쳤던 바로 그 문제예요. 반면 `2DVector`로 묶은 액션은 기본 설정에서 **길이를 1로 맞춘 값**을 줘요.
{: .prompt-tip }

### 4-4. 한눈에 비교

| | Input Manager (예전) | Input System (새) |
|---|---|---|
| 준비 | 처음부터 켜져 있음 | 패키지 추가 + Active Input Handling |
| 읽는 법 | `Input.GetKey(KeyCode.W)`, `Input.GetAxis("Horizontal")` | `Keyboard.current.wKey.isPressed`, `InputAction`의 `ReadValue` |
| 키 설정 | Project Settings > Input Manager의 축 | 액션에 바인딩 (코드 또는 Input Actions 에셋) |
| 장치 늘리기 | 장치마다 코드를 따로 | 같은 액션에 바인딩만 추가 |
| 실행 중 키 바꾸기 | 기본 기능 없음 | 다시 묶는(rebinding) 기능 있음 |
| 앞으로 | 없어질 예정이라는 안내가 떠요 | Unity가 권하는 방식 |

### 4-5. 이 연재는 어떻게 할까요

이번 편까지 만든 코드는 모두 예전 방식이고, 지금 단계에서는 키 몇 개만 읽으면 돼서 예전 방식이 더 짧고 읽기 쉬워요. 그래서 **당분간은 예전 방식 + 우리 `InputManager`**로 가요. Active Input Handling은 **Both**로 두고요.

대신 입력을 `InputManager` 한곳으로 모으는 습관을 들여 두면, 나중에 새 방식으로 옮길 때 고칠 곳이 줄어요. 지금은 `PlayerController`도 `Input.GetKey`를 직접 부르니 그때는 같이 고쳐야 해요. 마우스 입력처럼 입력 종류가 늘어나면 `InputManager`도 같이 키워 갈 거예요.

## 마무리

### 핵심 요약

- Inspector의 Rotation은 **오일러 각**(축마다 몇 도)이고, Unity가 실제로 저장하는 값은 **쿼터니언**(`Quaternion`, x y z w)이에요. Inspector를 **Debug 모드**로 보면 저장된 값이 보여요.
- `eulerAngles`는 꺼낼 때 **0 ~ 360**으로 다시 계산돼요. -90을 넣으면 270이 나와요. 꺼낸 각도를 넣은 값과 비교하지 말아요.
- 회전은 `Quaternion.Euler`로 만들고, **곱해서** 이어 붙여요. 쿼터니언 × 벡터는 그 벡터를 돌린 결과예요.
- **짐벌 락**: 오일러 각은 가운데 축이 90도가 되면 두 축이 겹쳐서 다른 각도가 같은 회전이 돼요. 그래서 계산은 쿼터니언으로 해요.
- **`LookRotation(방향)`**은 그 방향을 보는 회전을 만들어 줘요. 길이 0인 방향은 피해요.
- 누른 방향으로 몸을 돌릴 때 `Translate`(로컬)로 움직이면 **두 번 돌린 셈**이 돼요. 이동은 `position +=`(월드)로 해요.
- **`Slerp(지금, 목표, t)`**로 남은 각도의 일부씩 다가가면 부드럽게 돌아요. 목표에 가까울수록 느려져요.
- **`Action`**은 함수를 여러 개 담는 변수예요. `+=` / `-=`로 넣고 빼고, `?.Invoke()`로 불러요. **`-=` 다음 `+=`**로 중복 구독을 막아요.
- 입력 매니저는 **일반 C# 클래스**로 만들고, `Managers`가 들고 있다가 `Update`에서 불러 줘요. 키가 필요한 스크립트는 `Managers.Input.KeyAction`에 구독만 해요.
- Unity의 **Input Manager**(예전 방식 설정), 우리의 **`InputManager`** 클래스, **Input System** 패키지(새 방식)는 서로 다른 것이에요.

### 자주 쓰는 단축키

이번 편에서 쓴 단축키예요. 모두 Unity 6.7의 기본 설정에서 확인했어요.

- `W` / `E` / `R`: 이동 / 회전 / 크기 도구
- `F`: 선택한 물체로 화면 맞추기
- `Ctrl + P`: 플레이 시작 / 끝내기
- `Ctrl + Shift + P`: 플레이 일시 정지

### 헷갈리기 쉬운 포인트

1. **`eulerAngles` 값 비교**: 넣은 각도와 꺼낸 각도가 다를 수 있어요(-90 → 270, 짐벌 락에서는 다른 조합). 각도를 직접 관리하려면 내 변수에 따로 들고 있어요.
2. **`벡터 * 쿼터니언`은 오류**: 순서는 늘 `쿼터니언 * 벡터`예요.
3. **`LookRotation(Vector3.zero)`**: 볼 곳이 없어서 메시지가 찍히고 회전 없음이 돼요. 키를 안 눌렀을 때를 꼭 걸러요.
4. **`Translate` + `LookRotation`**: 몸을 돌린 뒤 로컬 기준으로 움직이면 엉뚱한 쪽으로 가요.
5. **구독을 두 번 하면 두 번 불려요**: `-=` 다음 `+=`로 막아요. 씬이 바뀔 때 빼는 것은 씬 단원에서 다뤄요.
6. **`Managers` 안의 `Input`**: 우리 속성 이름과 겹쳐요. 그 안에서 Unity 입력을 쓰려면 `UnityEngine.Input`이라고 써요.
7. **Active Input Handling = New만**: 예전 `Input` 클래스를 쓰는 코드가 오류를 내요. 이 연재는 Both로 둬요.
8. **`Input.anyKey`로 거르면 키를 다 뗀 프레임은 못 봐요**: `KeyAction` 안에서는 `GetKeyUp`이 잡히지 않아요.

### 실습 코드

이번 편의 코드는 Study 저장소에 있어요.

- [PlayerController.cs](https://github.com/jiny798/Study/blob/main/unity/MMORPG-Part3/Assets/Scripts/PlayerController.cs): 입력 매니저로 움직이고 가는 쪽을 바라보는 플레이어
- [Managers 폴더](https://github.com/jiny798/Study/tree/main/unity/MMORPG-Part3/Assets/Scripts/Managers): `Managers`, `InputManager`
- [Practice 폴더](https://github.com/jiny798/Study/tree/main/unity/MMORPG-Part3/Assets/Scripts/Practice): `RotationPractice`, `TurnLogger`, `DelegatePractice`, `TurnInPlace`, `InputCompare`

이번 편으로 Transform 단원이 끝났어요. 플레이어가 원하는 쪽으로 돌고 움직이고, 입력은 매니저 한곳에서 받아요. 다음 편에서는 **프리팹(Prefab)**을 다뤄요. 지금 씬에 하나씩 손으로 만든 플레이어와 큐브를 **설계도**로 저장해 두고, 코드로 원하는 만큼 찍어 내는 방법을 배워요.
