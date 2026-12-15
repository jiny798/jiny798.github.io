---
title: "[유니티 기초 3편] 플레이어 움직이기, Position과 Vector3로 위치와 방향 다루기"
date: 2026-12-15 09:00:00 +0900
categories: [게임 개발, 유니티 기초]
tags: [유니티, Unity6, Transform, Position, Vector3, deltaTime, 좌표계, Translate, CSharp]
description: 도형으로 플레이어를 만들고 WASD로 움직이면서 Transform의 Position을 다룹니다. Time.deltaTime으로 속도를 맞추고, Vector3를 직접 흉내 내 보며 위치 벡터와 방향 벡터, magnitude와 normalized를 익힙니다. 마지막으로 월드 좌표와 로컬 좌표의 차이를 확인하고 Translate로 바라보는 방향을 기준으로 움직여 봅니다.
---

> **이 글에서 배우는 것**
> 이번 편부터 3단원 **Transform**이에요. 기본 도형으로 플레이어를 만들고, 키보드(WASD)로 움직이면서 **위치(Position)**를 코드로 바꿔 봐요. 처음 짠 코드는 너무 빨라서 플레이어가 날아가 버리는데, `Time.deltaTime`으로 고치면서 **프레임과 시간**의 관계를 확인해요. 그다음 `Vector3`와 똑같이 동작하는 구조체를 직접 만들어 보며 **위치 벡터와 방향 벡터, 길이(magnitude)와 정규화(normalized)**를 익히고, 이걸로 "대각선으로 가면 더 빨라지는" 버그도 고쳐요. 마지막으로 플레이어를 돌려 놓으면 엉뚱한 쪽으로 가는 문제를 **월드 좌표와 로컬 좌표**로 풀어요. 화면과 출력은 모두 Unity 6.7 LTS에서 직접 실행해서 얻었어요.
{: .prompt-info }

## 시작하기 전에

### 지난 편과 이어지는 부분

[2편](/posts/unity-basics-02-component-manager/)에서는 컴포넌트로 큐브를 조립하고 `Rotator`로 돌렸어요. 게임 전체에서 쓰는 `Managers` 싱글톤도 만들었죠. 이번 편에서는 그 큐브를 돌리던 `transform`을 본격적으로 다뤄요.

Transform 단원은 내용이 많아서 두 편으로 나눴어요.

- **3편(이 글)**: 플레이어 준비, 위치(Position), `Vector3`, 월드 좌표와 로컬 좌표
- **4편**: 회전(Rotation), 입력 매니저, 그리고 2편 끝에서 예고한 **Input Manager와 Input System 비교**

이번 편에서는 키 입력을 예전 방식인 `Input.GetKey`로 받아요. 새 방식과의 비교는 입력을 정리하는 4편에서 한꺼번에 할게요.

### 이번 편에서 할 일

1. 바닥을 깔고 도형으로 플레이어 만들기 (부모와 자식, 머티리얼)
2. 새 스크립트의 기본 양식을 프로젝트에 맞게 바꾸기
3. WASD로 움직이고, 너무 빠른 문제를 `Time.deltaTime`으로 고치기
4. `Vector3`를 직접 흉내 내며 위치 벡터와 방향 벡터 익히기
5. 대각선 이동이 더 빠른 문제를 `normalized`로 고치기
6. 월드 좌표와 로컬 좌표를 구분하고 `Translate`로 움직이기

## 파트 1. 플레이어 준비하기

### 1-1. 3D 모델은 무엇으로 되어 있을까

게임 속 캐릭터 하나는 보통 세 가지로 되어 있어요.

| 구성 | 하는 일 | 유니티에서 맡는 컴포넌트 |
|---|---|---|
| **메시(Mesh)** | 모양. 수많은 삼각형으로 된 뼈대 | Mesh Filter |
| **머티리얼(Material)** | 겉모습. 색, 질감, 빛 반사 | Mesh Renderer |
| **애니메이션(Animation)** | 움직임. 걷기, 뛰기 같은 동작 | Animator |

2편에서 큐브를 조립할 때 본 Mesh Filter와 Mesh Renderer가 바로 앞의 두 가지예요. 애니메이션은 나중에 캐릭터를 쓸 때 다뤄요.

멋진 캐릭터 모델은 **에셋 스토어(Asset Store, assetstore.unity.com)**에서 구할 수 있어요. 에디터 툴바에도 **Asset Store** 메뉴가 있어요. 에셋 스토어에서 받은(구매한) 에셋은 **Package Manager 창의 My Assets** 목록에 나타나고, 거기서 프로젝트로 가져와요. 무료 에셋도 많지만 받을 때 약관 동의가 필요해요.

이번 편의 주제는 "위치를 코드로 다루기"라서 모델의 생김새는 중요하지 않아요. 그래서 유니티에 들어 있는 **기본 도형(Capsule, Cube, Plane)**으로 플레이어를 만들어요. 캐릭터 모델은 애니메이션을 다룰 때 바꿔 끼울게요.

### 1-2. 바닥과 플레이어 만들기

세 가지를 만들어요. 모두 메뉴 **GameObject → 3D Object**에 있어요.

1. **바닥**: `Plane`을 만들고 이름을 `Ground`로 바꿔요. Position은 (0, 0, 0), Scale은 (2, 1, 2)로 해요. Plane은 원래 가로세로 10칸 크기라서 Scale 2면 20칸이 돼요.
2. **플레이어**: `Capsule`을 만들고 이름을 `Player`로 바꿔요. Position을 (0, **1**, 0)으로 해요. 캡슐의 키가 2라서 가운데를 높이 1에 두어야 바닥 위에 딱 서요.
3. **얼굴 가리개(Visor)**: Hierarchy에서 `Player`를 **오른쪽 클릭 → 3D Object → Cube**로 만들면 Player의 **자식**으로 생겨요. 이름을 `Visor`로 바꾸고 Position (0, 0.5, 0.4), Scale (0.7, 0.25, 0.3)으로 해요.

캡슐은 어느 쪽에서 봐도 똑같이 생겨서 지금 어디를 보고 있는지 알 수가 없어요. 그래서 앞쪽(+Z)에 Visor를 붙여 **바라보는 방향**을 눈으로 보이게 했어요. 이 표시가 파트 4에서 중요한 역할을 해요.

![바닥과 플레이어를 만든 모습](/assets/img/posts/unity-basics/3-01-player-setup.webp)
_Hierarchy에서 Visor가 Player 아래(1)에 들어가 있어요. Visor의 Position(2)은 (0, 0.5, 0.4)인데, 이 값은 Player를 기준으로 한 위치예요. Scene 창(3)에는 앞쪽에 Visor를 단 플레이어가, Game 창(4)에는 카메라에서 본 플레이어의 뒷모습이 보여요._

> **자식의 Position은 부모 기준이에요**
> Player는 (0, 1, 0)에 있고 Visor의 Position은 (0, 0.5, 0.4)예요. 그런데 Visor가 실제로 놓인 자리는 (0, **1.5**, 0.4)예요. Inspector에 보이는 자식의 Position은 **부모로부터 얼마나 떨어져 있는지**를 뜻하기 때문이에요. 그래서 Player를 옮기면 Visor도 같이 따라가요. 이 이야기는 파트 4에서 코드로 다시 확인해요.
{: .prompt-tip }

카메라도 조금 옮겼어요. Main Camera의 Position을 (0, 8, -8), Rotation을 (45, 0, 0)으로 해서 플레이어를 비스듬히 내려다보게 했어요.

### 1-3. 머티리얼로 색 입히기

흰 캡슐과 흰 바닥은 구분이 잘 안 돼요. 머티리얼을 만들어 색을 입혀요.

1. Project 창의 `Assets`에 `Materials` 폴더를 만들어요.
2. 폴더 안에서 **오른쪽 클릭 → Create → Material**로 머티리얼 세 개를 만들어요. 이름은 `PlayerBody`, `Visor`, `Ground`로 해요.
3. 각 머티리얼을 선택하고 Inspector의 **Albedo** 옆 색 칸을 눌러 색을 골라요. 이 글에서는 파랑(`PlayerBody`), 거의 검정(`Visor`), 연두(`Ground`)를 썼어요. 비슷한 색이면 아무거나 괜찮아요.
4. 머티리얼을 Scene 창의 물체 위로 끌어다 놓으면 그 물체의 Mesh Renderer에 들어가요.

이 프로젝트는 Built-In 렌더 파이프라인이라 새 머티리얼의 셰이더가 **Standard**로 만들어져요. 색은 Albedo에서 바꿔요.

### 1-4. 와이어프레임으로 메시 들여다보기

메시가 정말 삼각형으로 되어 있는지 확인해 봐요. Scene 창 위쪽 툴바에 동그라미 모양 버튼 네 개가 있어요. 그리는 방식을 고르는 버튼이에요.

![Shaded Wireframe으로 본 플레이어](/assets/img/posts/unity-basics/3-02-shaded-wireframe.webp)
_두 번째 버튼(1)을 누르면 색 위에 삼각형 선이 겹쳐 보여요. 캡슐은 촘촘한 삼각형으로, 바닥은 네모 칸마다 대각선이 그어진 삼각형 두 개로 되어 있어요._

| 버튼 순서 | 이름 | 단축키 | 보이는 모습 |
|---|---|---|---|
| 1 | Wireframe | `Alt + 1` | 선만 보여요 |
| 2 | Shaded Wireframe | `Alt + 2` | 색 위에 선이 겹쳐 보여요 |
| 3 | Unlit | `Alt + 3` | 빛과 그림자 없이 색만 보여요 |
| 4 | Shaded | `Alt + 4` | 평소 모습 (기본값) |

확인했으면 네 번째 버튼(Shaded)으로 돌아와요.

### 1-5. 팁: 새 스크립트의 기본 양식 바꾸기

**Create → Scripting → MonoBehaviour Script**로 만든 스크립트에는 영어 주석 두 줄이 늘 들어 있어요. 매번 지우기 번거로우면 **이 프로젝트에서만 쓰는 양식**을 만들 수 있어요.

`Assets` 아래에 `ScriptTemplates` 폴더를 만들고, 아래 이름의 텍스트 파일을 넣어요. 파일 이름은 한 글자도 틀리면 안 돼요.

```text
폴더: Assets/ScriptTemplates/
파일: 1-Scripting__MonoBehaviour Script-NewMonoBehaviourScript.cs.txt
```

유니티 설치 폴더(`Editor/Data/Resources/ScriptTemplates`)에 **같은 이름의 기본 양식**이 들어 있어요. 이름 앞부분 `1-Scripting__MonoBehaviour Script`는 메뉴에서의 위치(Scripting → MonoBehaviour Script)를, 뒷부분 `NewMonoBehaviourScript`는 새 파일의 처음 이름을 뜻해요. 프로젝트에 같은 이름의 파일을 두면 기본 양식 대신 이 파일을 써요.

```text
using UnityEngine;

    #ROOTNAMESPACEBEGIN#
public class #SCRIPTNAME# : MonoBehaviour
{
    void Start()
    {
        #NOTRIM#
    }

    void Update()
    {
        #NOTRIM#
    }
}
#ROOTNAMESPACEEND#
```
{: file="새 스크립트 양식 (위 파일의 내용)" }

- **`#SCRIPTNAME#`**: 만들 때 입력한 이름으로 바뀌어요. 1편에서 본 "파일 이름 = 클래스 이름"이 이렇게 맞춰져요.
- **`#NOTRIM#`**: 빈 줄이 지워지지 않게 붙잡아 두는 표시예요. 실제 파일에는 남지 않아요.
- **`#ROOTNAMESPACEBEGIN#`, `#ROOTNAMESPACEEND#`**: 프로젝트에 기본 네임스페이스를 정해 두면 그 자리에 `namespace`를 넣어 줘요. 지금은 정해 둔 게 없어서 아무것도 안 들어가요.

기본 양식에서 주석 두 줄만 뺀 내용이에요. 파일을 넣고 **에디터를 다시 켜면** 적용돼요.

![새 양식으로 스크립트를 만드는 모습](/assets/img/posts/unity-basics/3-03-script-template.webp)
_메뉴는 그대로 MonoBehaviour Script 하나예요. 이름을 입력하는 칸(1)이 뜨고, 만들어진 파일에는 주석 없이 `Start`와 `Update`만 들어 있어요._

## 파트 2. 키보드로 움직이기

### 2-1. 얼마나 움직였는지 재는 도구 만들기

움직임을 눈으로만 보면 "빠르다", "느리다" 정도밖에 알 수 없어요. 그래서 **움직이다 멈출 때마다** 몇 프레임 동안 얼마나 움직였는지 Console에 찍어 주는 연습용 스크립트를 먼저 만들어요.

```csharp
using UnityEngine;

// 움직이다 멈출 때마다 얼마나 움직였는지 Console에 찍어요
public class MoveLogger : MonoBehaviour
{
    Vector3 _last;
    int _frames;
    float _time;
    float _distance;

    void Start()
    {
        _last = transform.position;
    }

    // LateUpdate는 모든 Update가 끝난 뒤에 불려요
    void LateUpdate()
    {
        float step = Vector3.Distance(transform.position, _last);
        if (step > 0f)
        {
            _frames++;
            _time += Time.deltaTime;
            _distance += step;
        }
        else if (_frames > 0)
        {
            Debug.Log($"{_frames}프레임, {_time:F2}초 동안 " +
                      $"{_distance:F2}만큼 움직였어요. " +
                      $"위치 {transform.position}");
            _frames = 0;
            _time = 0f;
            _distance = 0f;
        }
        _last = transform.position;
    }
}
```
{: file="Assets/Scripts/Practice/MoveLogger.cs" }

- **`LateUpdate`**: 그 프레임의 `Update`가 모두 끝난 다음에 불려요. 플레이어를 움직이는 코드가 `Update`에 있으니, 다 움직인 뒤의 위치를 재려고 여기에 썼어요.
- **`Vector3.Distance(a, b)`**: 두 위치 사이의 거리예요. 지난 프레임 위치와 비교해서 이번 프레임에 움직인 거리를 구해요.
- `{_time:F2}`처럼 `:F2`를 붙이면 소수점 둘째 자리까지 보여 줘요.

`Player`에 `MoveLogger`를 붙여 둬요.

### 2-2. 첫 번째 시도: 키를 누르는 동안 1씩

`Assets/Scripts`에 `PlayerController`를 만들어 `Player`에 붙여요.

```csharp
using UnityEngine;

public class PlayerController : MonoBehaviour
{
    void Update()
    {
        // 키를 누르고 있는 동안 매 프레임 1씩 움직여요
        if (Input.GetKey(KeyCode.W))
            transform.position += new Vector3(0f, 0f, 1f);
        if (Input.GetKey(KeyCode.S))
            transform.position -= new Vector3(0f, 0f, 1f);
        if (Input.GetKey(KeyCode.A))
            transform.position -= new Vector3(1f, 0f, 0f);
        if (Input.GetKey(KeyCode.D))
            transform.position += new Vector3(1f, 0f, 0f);
    }
}
```
{: file="Assets/Scripts/PlayerController.cs (첫 번째 시도)" }

- **`transform`**: 이 컴포넌트가 붙은 게임 오브젝트의 Transform이에요. 2편의 `Rotator`에서도 썼어요.
- **`transform.position`**: 게임 오브젝트의 위치예요. 여기에 `Vector3`를 더하면 그만큼 옮겨져요.
- W는 앞(+Z), S는 뒤(-Z), A는 왼쪽(-X), D는 오른쪽(+X)이에요.

플레이하고 W를 0.5초쯤 눌렀다 뗐어요.

![deltaTime 없이 움직인 결과](/assets/img/posts/unity-basics/3-04-v1-too-fast.webp)
_0.5초 남짓 눌렀을 뿐인데 Console(1)에 190프레임 동안 190만큼 움직였다고 찍혔고, Position Z(2)가 190이 됐어요. 바닥은 20칸뿐이라 플레이어는 이미 화면 밖이에요._

```text
190프레임, 0.51초 동안 190.00만큼 움직였어요. 위치 (0.00, 1.00, 190.00)
```
{: file="Console 출력" }

`Update`는 **프레임마다 한 번** 불려요. 0.51초 동안 190프레임이 지나갔으니 1초에 370프레임 넘게 그린 셈이에요. 매 프레임 1씩 더했으니 190만큼 날아간 거예요.

문제는 속도만이 아니에요. 프레임 수는 **컴퓨터 성능에 따라 달라져요.** 1초에 60프레임을 그리는 PC에서는 60만큼, 300프레임을 그리는 PC에서는 300만큼 움직여요. 같은 게임인데 PC마다 플레이어 속도가 다르면 안 되겠죠.

### 2-3. Input.GetKey와 친구들

키 입력을 확인하는 함수는 세 가지가 있어요.

| 함수 | true가 되는 때 | 어울리는 곳 |
|---|---|---|
| `Input.GetKey(키)` | 키를 **누르고 있는 동안** 매 프레임 | 이동처럼 계속되는 동작 |
| `Input.GetKeyDown(키)` | 키를 **누른 그 프레임**에 한 번 | 점프, 공격, 메뉴 열기 |
| `Input.GetKeyUp(키)` | 키를 **뗀 그 프레임**에 한 번 | 모아 쏘기를 놓을 때 |

이동은 누르는 내내 계속돼야 하니 `GetKey`를 써요. 만약 `GetKeyDown`으로 바꾸면 키를 누를 때마다 딱 한 칸씩만 움직여요.

> **버전 차이: Input 클래스는 예전 방식이에요**
> `Input.GetKey`는 **Input Manager**라는 예전 입력 방식에 속해요. 1편에서 본 안내 줄처럼 Unity 6는 새 방식인 **Input System 패키지**를 권하지만, 이 프로젝트는 설정(Project Settings → Player의 Active Input Handling)이 예전 방식으로 되어 있어서 그대로 동작해요. 두 방식이 어떻게 다른지는 4편에서 직접 비교해요.
{: .prompt-warning }

> **키를 눌러도 안 움직인다면**
> 플레이 중에 키 입력은 에디터가 앞에 나와 있을 때만 들어와요. 다른 창을 보다가 돌아왔다면 **Game 창을 한 번 클릭**한 뒤 키를 눌러 보세요.
{: .prompt-tip }

### 2-4. 두 번째 시도: 속도 × Time.deltaTime

프레임과 상관없이 **1초에 몇 칸**을 움직이게 바꿔요.

```csharp
using UnityEngine;

public class PlayerController : MonoBehaviour
{
    // 1초에 움직일 거리예요
    [SerializeField] float _speed = 10f;

    void Update()
    {
        // 이번 프레임에 움직일 거리 = 속도 × 지난 프레임부터 흐른 시간
        float step = _speed * Time.deltaTime;

        if (Input.GetKey(KeyCode.W))
            transform.position += Vector3.forward * step;
        if (Input.GetKey(KeyCode.S))
            transform.position += Vector3.back * step;
        if (Input.GetKey(KeyCode.A))
            transform.position += Vector3.left * step;
        if (Input.GetKey(KeyCode.D))
            transform.position += Vector3.right * step;
    }
}
```
{: file="Assets/Scripts/PlayerController.cs (두 번째 시도)" }

- **`Time.deltaTime`**: 지난 프레임부터 이번 프레임까지 흐른 **시간(초)**이에요. 1초에 370프레임이면 약 0.0027초, 60프레임이면 약 0.0167초예요.
- 속도 10에 `deltaTime`을 곱해서 매 프레임 더하면, 프레임이 많든 적든 **1초 동안 더한 값의 합은 10**이 돼요. 프레임이 많으면 조금씩 자주, 적으면 많이씩 드물게 움직일 뿐이에요.
- 2편의 `Rotator`도 `_degreesPerSecond * Time.deltaTime`으로 돌렸어요. 같은 원리예요.
- **`[SerializeField]`**: 2편에서 본 것처럼 `private` 변수를 Inspector에 보여 줘요. 속도를 플레이 중에 바꿔 보며 맞출 수 있어요.

![Inspector에 보이는 Speed](/assets/img/posts/unity-basics/3-05-speed-inspector.webp)
_Player Controller에 Speed 칸(1)이 생겼어요. 코드의 `_speed`가 Speed라는 이름으로 보여요._

이번에도 W를 0.5초쯤 눌렀어요.

```text
165프레임, 0.51초 동안 5.07만큼 움직였어요. 위치 (0.00, 1.00, 5.07)
```
{: file="Console 출력 (W)" }

0.51초 × 속도 10 = 5.1이니 거의 딱 맞아요. 이제 PC 성능과 상관없이 1초에 10칸씩 움직여요.

코드에 쓴 `Vector3.forward` 같은 이름들은 자주 쓰는 방향을 미리 만들어 둔 거예요.

| 이름 | 값 | 뜻 |
|---|---|---|
| `Vector3.forward` | (0, 0, 1) | 앞 (+Z) |
| `Vector3.back` | (0, 0, -1) | 뒤 (-Z) |
| `Vector3.right` | (1, 0, 0) | 오른쪽 (+X) |
| `Vector3.left` | (-1, 0, 0) | 왼쪽 (-X) |
| `Vector3.up` | (0, 1, 0) | 위 (+Y) |
| `Vector3.down` | (0, -1, 0) | 아래 (-Y) |
| `Vector3.zero` | (0, 0, 0) | 움직임 없음 |
| `Vector3.one` | (1, 1, 1) | Scale 기본값 |

### 2-5. 그런데 대각선은 더 빨라요

같은 플레이에서 이번에는 **W와 D를 함께** 0.5초쯤 눌렀어요.

```text
153프레임, 0.51초 동안 7.17만큼 움직였어요. 위치 (5.07, 1.00, 10.14)
```
{: file="Console 출력 (W + D)" }

같은 시간인데 5.07이 아니라 **7.17**만큼 움직였어요. 앞으로 5.07, 오른쪽으로 5.07을 **동시에** 갔기 때문이에요. 두 변이 5.07인 직각삼각형의 빗변은 5.07 × √2 ≈ 7.17이에요. 대각선으로 가면 약 1.41배 빨라지는 셈이에요.

이 문제를 고치려면 "방향"과 "길이"를 나눠서 다룰 줄 알아야 해요. 그게 바로 `Vector3`의 역할이에요.

## 파트 3. Vector3 들여다보기

### 3-1. Vector3를 직접 흉내 내 보기

`Vector3`는 숫자 세 개(x, y, z)를 묶은 **구조체(struct)**예요. 속에서 무슨 일을 하는지 보려고 비슷한 구조체를 직접 만들어 봐요.

```csharp
using UnityEngine;

// Vector3가 속에서 하는 일을 흉내 내 본 구조체예요
public struct MyVector
{
    public float x;
    public float y;
    public float z;

    public MyVector(float x, float y, float z)
    {
        this.x = x;
        this.y = y;
        this.z = z;
    }

    // 피타고라스 정리로 길이를 구해요
    public float magnitude => Mathf.Sqrt(x * x + y * y + z * z);

    // 방향은 그대로 두고 길이만 1로 맞춰요
    public MyVector normalized =>
        new MyVector(x / magnitude, y / magnitude, z / magnitude);

    public static MyVector operator +(MyVector a, MyVector b) =>
        new MyVector(a.x + b.x, a.y + b.y, a.z + b.z);

    public static MyVector operator -(MyVector a, MyVector b) =>
        new MyVector(a.x - b.x, a.y - b.y, a.z - b.z);

    public static MyVector operator *(MyVector a, float d) =>
        new MyVector(a.x * d, a.y * d, a.z * d);

    public override string ToString() => $"({x:F2}, {y:F2}, {z:F2})";
}
```
{: file="Assets/Scripts/Practice/MyVector.cs" }

- **`magnitude`**: 벡터의 **길이**예요. 원점에서 (x, y, z)까지의 거리를 피타고라스 정리로 구해요.
- **`normalized`**: 각 값을 길이로 나눠서 **길이가 1인 벡터**로 만들어요. 가리키는 방향은 그대로예요.
- **`operator +`, `-`, `*`**: `a + b`, `a - b`, `a * 2f`처럼 쓸 수 있게 해 주는 **연산자 오버로딩**이에요. `Vector3`에도 이런 연산자가 있어서 `transform.position += ...`처럼 쓸 수 있었어요.
- `=>`는 한 줄짜리 속성이나 함수를 짧게 쓰는 C# 문법이에요.

### 3-2. 위치 벡터와 방향 벡터

같은 `Vector3`라도 두 가지 뜻으로 써요.

- **위치 벡터**: "어디에 있는가". `transform.position`처럼 원점에서 본 자리예요.
- **방향 벡터**: "어느 쪽으로 얼마나". `Vector3.forward`처럼 화살표 하나예요. 화살표의 **길이(magnitude)**는 거리, **가리키는 쪽(normalized)**은 방향이에요.

`MyVector`로 확인해 봐요. `Practice` 폴더에 `VectorPractice`를 만들어 `HelloObject`에 붙이고 플레이해요.

```csharp
using UnityEngine;

public class VectorPractice : MonoBehaviour
{
    void Start()
    {
        // 1. 위치 + 이동량 = 새 위치
        MyVector pos = new MyVector(1f, 0f, 2f);
        MyVector move = new MyVector(0f, 0f, 3f);
        Debug.Log($"위치 {pos} + 이동량 {move} = {pos + move}");

        // 2. 목적지 - 내 위치 = 방향 벡터
        MyVector me = new MyVector(1f, 0f, 1f);
        MyVector target = new MyVector(4f, 0f, 5f);
        MyVector dir = target - me;
        Debug.Log($"방향 {dir}, 길이 {dir.magnitude}");

        // 3. 길이를 1로 맞추면 순수한 방향만 남아요
        MyVector unit = dir.normalized;
        Debug.Log($"normalized {unit}, 길이 {unit.magnitude}");

        // 4. 방향 * 속도 * 시간 = 이번에 움직일 양
        Debug.Log($"0.5초 동안 속도 10으로: {unit * 10f * 0.5f}");

        // 5. 같은 계산을 Vector3로
        Vector3 d = new Vector3(4f, 0f, 5f) - new Vector3(1f, 0f, 1f);
        Debug.Log($"Vector3: {d}, magnitude {d.magnitude}, " +
                  $"normalized {d.normalized}");

        // 6. 길이가 0인 벡터를 normalized 하면?
        Debug.Log($"Vector3.zero.normalized = {Vector3.zero.normalized}");
    }
}
```
{: file="Assets/Scripts/Practice/VectorPractice.cs" }

```text
위치 (1.00, 0.00, 2.00) + 이동량 (0.00, 0.00, 3.00) = (1.00, 0.00, 5.00)
방향 (3.00, 0.00, 4.00), 길이 5
normalized (0.60, 0.00, 0.80), 길이 1
0.5초 동안 속도 10으로: (3.00, 0.00, 4.00)
Vector3: (3.00, 0.00, 4.00), magnitude 5, normalized (0.60, 0.00, 0.80)
Vector3.zero.normalized = (0.00, 0.00, 0.00)
```
{: file="Console 출력" }

한 줄씩 볼게요.

1. **위치 + 방향 = 새 위치**: (1, 0, 2)에서 앞으로 3만큼 가면 (1, 0, 5)예요. `transform.position += 이동량`이 이 계산이에요.
2. **목적지 - 내 위치 = 목적지를 향하는 화살표**: (1, 0, 1)에서 (4, 0, 5)를 보면 오른쪽으로 3, 앞으로 4예요. 길이는 √(3² + 4²) = **5**로, 두 곳 사이의 거리예요.
3. **normalized**: (3, 0, 4)를 길이 5로 나누면 (0.6, 0, 0.8)이에요. 방향은 같고 길이만 1이 됐어요.
4. **방향 × 속도 × 시간**: 길이 1짜리 방향에 속도 10과 시간 0.5초를 곱하면 길이 5짜리 이동량이 나와요. 마침 목적지에 딱 닿는 양이에요.
5. **`Vector3`도 똑같아요**: 직접 만든 `MyVector`와 결과가 같아요.
6. **길이 0은 normalized 해도 0**: `Vector3`는 길이가 거의 0이면 (0, 0, 0)을 돌려줘요. 반면 우리 `MyVector`는 0을 0으로 나누게 돼서 `NaN`(숫자가 아님)이 나와요. 직접 만든 것과 실제 `Vector3`의 차이예요.

> **transform.position.x = 5f; 는 안 돼요**
> `Vector3`는 구조체라서 값이 **복사**돼요. `transform.position`을 꺼내면 복사본이 나오기 때문에 그 복사본의 `x`만 바꾸는 건 의미가 없어서, C#이 컴파일 오류(CS1612)로 막아요. 한 값만 바꾸고 싶으면 **꺼내서 고치고 다시 넣어요.**
> ```csharp
> Vector3 p = transform.position;
> p.x = 5f;
> transform.position = p;
> ```
{: .prompt-warning }

### 3-3. 세 번째 시도: 방향을 모은 뒤 normalized

이제 대각선 문제를 고쳐요. 누른 키를 **방향 하나로 모은 뒤 길이를 1로** 맞추면 어느 쪽으로 가든 속도가 같아요.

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

        // 대각선이라고 더 빨라지지 않게 길이를 1로 맞춰요
        dir = dir.normalized;
        transform.position += dir * _speed * Time.deltaTime;
    }
}
```
{: file="Assets/Scripts/PlayerController.cs (세 번째 시도)" }

- W와 D를 같이 누르면 `dir`은 (1, 0, 1)이고 길이는 √2예요. `normalized`로 (0.71, 0, 0.71)이 되어 길이가 1로 맞춰져요.
- 아무 키도 안 누르면 `dir`은 (0, 0, 0)이에요. 3-2의 6번처럼 `normalized` 해도 (0, 0, 0)이라 안전해요.
- W와 S를 같이 누르면 서로 지워져서 멈춰요.

W + D를 먼저, 이어서 W만 0.5초쯤 눌렀어요.

```text
158프레임, 0.51초 동안 5.08만큼 움직였어요. 위치 (3.59, 1.00, 3.59)
179프레임, 0.51초 동안 5.08만큼 움직였어요. 위치 (3.59, 1.00, 8.68)
```
{: file="Console 출력 (W + D, 그다음 W)" }

대각선도 직선도 **똑같이 5.08**만큼 움직였어요. 대각선일 때는 앞과 오른쪽으로 각각 3.59씩(5.08 ÷ √2) 나눠서 갔어요.

## 파트 4. 월드 좌표와 로컬 좌표

### 4-1. 플레이어를 돌려 놓으면 생기는 일

Player의 Rotation Y를 **90**으로 바꿔요. 위에서 보면 Visor가 오른쪽(+X)을 보게 돼요. 이 상태로 플레이하고 W를 눌렀어요.

![돌려 놓은 플레이어를 움직인 결과](/assets/img/posts/unity-basics/3-06-world-vs-local.webp)
_위에서 내려다본 모습이에요. 플레이어는 오른쪽을 보고 있는데(왼쪽), 지금 코드로 W를 누르면 화면 위쪽(+Z)으로 가요(가운데). 4-4의 `Translate`로 바꾸면 바라보는 오른쪽으로 가요(오른쪽)._

```text
157프레임, 0.52초 동안 5.15만큼 움직였어요. 위치 (0.00, 1.00, 5.15)
```
{: file="Console 출력 (Rotation Y 90, 세 번째 시도 코드로 W)" }

플레이어가 어디를 보든 W는 늘 +Z로 가요. `Vector3.forward`는 **씬 전체의 앞쪽**이기 때문이에요. 이렇게 씬 전체가 함께 쓰는 고정된 기준을 **월드 좌표(World)**라고 해요.

반대로 **물체마다 자기 몸을 기준으로 한 방향**도 있어요. 플레이어 입장의 "앞"은 Visor가 보는 쪽이에요. 이걸 **로컬 좌표(Local)**라고 해요. 로컬 좌표의 축은 물체를 돌리면 같이 돌아가요.

### 4-2. Scene 창에서 확인하기: Global과 Local

Scene 창 툴바 왼쪽에 **Global**이라고 쓰인 칸이 있어요. 이동 도구(`W`)의 화살표를 어느 기준으로 보여 줄지 정해요. `X` 키로도 바꿀 수 있어요.

![이동 도구 화살표의 Global과 Local](/assets/img/posts/unity-basics/3-07-handle-global-local.webp)
_같은 Player(Rotation Y 90)를 Global(왼쪽)과 Local(오른쪽)로 본 모습이에요. 툴바의 칸(1)만 바꿨는데 화살표(2)의 방향이 달라졌어요. Global에서는 빨간 화살표(X)가 씬의 오른쪽을, Local에서는 파란 화살표(Z)가 Visor가 보는 쪽을 가리켜요._

- 빨강은 X, 초록은 Y, 파랑은 Z 축이에요.
- Local로 보면 **파란 화살표가 곧 그 물체의 앞**이에요. 물체가 어디를 보는지 헷갈릴 때 Local로 바꿔 보면 바로 알 수 있어요.
- 이 설정은 화살표를 **보여 주는 방식**만 바꿔요. 코드가 움직이는 방향과는 상관없어요.

1-2에서 본 것처럼 Inspector의 Position, Rotation, Scale도 부모가 있으면 **부모 기준(로컬)** 값이에요.

### 4-3. 코드로 확인하기: 두 좌표 바꿔 보기

`Practice` 폴더에 `SpaceCheck`를 만들어 Rotation Y가 90인 `Player`에 붙이고 플레이해요.

```csharp
using UnityEngine;

// 회전한 Player를 기준으로 월드 방향과 로컬 방향을 비교해요
public class SpaceCheck : MonoBehaviour
{
    void Start()
    {
        Debug.Log($"Player 회전 {transform.eulerAngles}");

        // 로컬 앞(0, 0, 1)이 월드에서는 어느 쪽일까요?
        Vector3 localForward = Vector3.forward;
        Debug.Log("TransformDirection(forward) = " +
                  transform.TransformDirection(localForward));
        Debug.Log($"transform.forward = {transform.forward}");

        // 월드 앞(0, 0, 1)은 Player에게 어느 쪽일까요?
        Debug.Log("InverseTransformDirection(forward) = " +
                  transform.InverseTransformDirection(Vector3.forward));

        // 자식의 Position은 부모 기준(로컬)이에요
        Transform visor = transform.Find("Visor");
        Debug.Log($"Visor localPosition {visor.localPosition}, " +
                  $"position {visor.position}");
    }
}
```
{: file="Assets/Scripts/Practice/SpaceCheck.cs" }

```text
Player 회전 (0.00, 90.00, 0.00)
TransformDirection(forward) = (1.00, 0.00, 0.00)
transform.forward = (1.00, 0.00, 0.00)
InverseTransformDirection(forward) = (-1.00, 0.00, 0.00)
Visor localPosition (0.00, 0.50, 0.40), position (0.40, 1.50, 0.00)
```
{: file="Console 출력" }

| 코드 | 바꾸는 방향 | 결과의 뜻 |
|---|---|---|
| `transform.TransformDirection(v)` | 로컬 → 월드 | 플레이어의 앞(0, 0, 1)은 월드의 +X(1, 0, 0)예요 |
| `transform.forward` | (위와 같은 값) | 플레이어의 앞이 월드에서 어느 쪽인지 바로 알려 줘요 |
| `transform.InverseTransformDirection(v)` | 월드 → 로컬 | 월드의 앞(0, 0, 1)은 플레이어에게 왼쪽(-1, 0, 0)이에요 |
| `transform.localPosition` | 부모 기준 위치 | Inspector에 보이는 값 (0, 0.5, 0.4) |
| `transform.position` | 월드 위치 | 부모가 돌아서 Visor도 (0.4, 1.5, 0)으로 옮겨 갔어요 |

- `transform.Find("이름")`은 **자식 중에서** 이름으로 찾아요. 2편의 `GameObject.Find`는 씬 전체에서 찾았어요.
- `transform.right`, `transform.up`도 있어요. 각각 플레이어의 오른쪽과 위쪽이 월드에서 어느 쪽인지 알려 줘요.
- 확인한 뒤에는 Player에서 `SpaceCheck`를 빼 두세요.

### 4-4. 네 번째 시도: Translate로 바라보는 방향 기준으로

플레이어 입장의 앞으로 가게 하려면 방향을 로컬 기준으로 해석하면 돼요. `transform.Translate`가 그 일을 해요.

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

        // 대각선이라고 더 빨라지지 않게 길이를 1로 맞춰요
        dir = dir.normalized;

        // Translate는 플레이어가 바라보는 방향(로컬)을 기준으로 움직여요
        transform.Translate(dir * _speed * Time.deltaTime);
    }
}
```
{: file="Assets/Scripts/PlayerController.cs" }

Rotation Y가 90인 채로 W를, 이어서 W + D를 0.5초쯤 눌렀어요.

```text
163프레임, 0.51초 동안 5.07만큼 움직였어요. 위치 (5.07, 1.00, 0.00)
150프레임, 0.50초 동안 5.04만큼 움직였어요. 위치 (8.64, 1.00, -3.56)
```
{: file="Console 출력 (Rotation Y 90, W 그다음 W + D)" }

- W를 누르니 Visor가 보는 **+X 쪽**으로 갔어요. 위 그림의 오른쪽 장면이에요.
- W + D는 플레이어 입장에서 "앞 + 오른쪽"이에요. 플레이어의 앞은 월드 +X, 오른쪽은 월드 **-Z**라서 X는 늘고 Z는 줄었어요. 대각선이지만 거리는 여전히 약 5예요.
- `Translate(v)`는 `Translate(v, Space.Self)`와 같아요. 두 번째 값을 `Space.World`로 주면 지금까지의 `position +=`처럼 월드 기준으로 움직여요.
- 같은 일을 `transform.position += transform.TransformDirection(dir) * ...`로도 쓸 수 있어요. 4-3에서 본 로컬 → 월드 변환을 직접 한 거예요.

확인했으면 Player의 Rotation Y를 다시 0으로 돌려 두세요. 키를 눌러 방향을 **바꾸는** 것은 회전을 다루는 4편에서 해요.

> **position과 Translate, 무엇을 쓸까요?**
> 정답은 없어요. "화면 위쪽은 늘 북쪽"인 탑뷰 게임이면 월드 기준(`position +=`)이 편하고, 탱크나 자동차처럼 "보는 쪽으로 전진"하는 조작이면 로컬 기준(`Translate`)이 편해요. 중요한 건 **지금 쓰는 방향이 어느 좌표 기준인지** 늘 의식하는 거예요.
{: .prompt-tip }

## 직접 해 보기: 따라오는 큐브

파트 3의 "목적지 - 내 위치 = 방향"을 써서, 2편에서 만든 `MyCube`가 플레이어를 쫓아오게 만들어 봐요.

```csharp
using UnityEngine;

public class Chaser : MonoBehaviour
{
    [SerializeField] Transform _target;
    [SerializeField] float _speed = 3f;
    [SerializeField] float _stopDistance = 1.5f;

    void Update()
    {
        // 목적지 - 내 위치 = 목적지를 향하는 방향 벡터
        Vector3 toTarget = _target.position - transform.position;
        toTarget.y = 0f;   // 높이 차이는 무시해요

        // 충분히 가까우면 멈춰요
        if (toTarget.magnitude < _stopDistance)
            return;

        // 방향만 남기고(normalized) 속도와 시간을 곱해요
        transform.position +=
            toTarget.normalized * _speed * Time.deltaTime;
    }
}
```
{: file="Assets/Scripts/Practice/Chaser.cs" }

- **`[SerializeField] Transform _target`**: 칸의 타입이 `Transform`이라 Inspector에 물체를 끌어다 놓는 칸이 생겨요. Hierarchy의 `Player`를 이 칸으로 끌어다 놓으면 연결돼요.
- **`toTarget.y = 0f`**: 큐브(높이 0.5)와 플레이어(높이 1)의 높이 차이 때문에 큐브가 떠오르지 않게 바닥 방향만 남겨요. `toTarget`은 지역 변수라서 `y`만 바로 바꿀 수 있어요. `transform.position.y`처럼 속성에서 꺼낸 값과는 달라요.
- **`magnitude`로 거리 재기**: 1.5보다 가까우면 `return`으로 그 프레임은 아무것도 안 해요.

![Chaser를 붙인 MyCube](/assets/img/posts/unity-basics/3-08-chaser-inspector.webp)
_MyCube에 Chaser를 붙이고 Target 칸(1)에 Player를 끌어다 놓았어요. 2편의 Rotator도 그대로 붙어 있어서 돌면서 따라와요._

![Chaser를 플레이한 모습](/assets/img/posts/unity-basics/3-09-chaser-play.webp)
_플레이하면 큐브가 다가와서 1.5 거리에서 멈춰요(1). W로 앞으로 가면 거리가 벌어지고(2), 큐브가 다시 쫓아와서 멈춰요(3)._

> **더 해 볼 것**
> - Stop Distance를 0으로 바꿔 보세요. 큐브가 플레이어 안으로 파고들어요. 부딪히는 처리는 물리를 다룰 때 배워요.
> - `toTarget.y = 0f;` 줄을 지우고 플레이해 보세요. 큐브가 어떻게 움직이는지 확인해 보세요.
> - 마지막 줄을 `Vector3.MoveTowards(현재 위치, 목표 위치, 이번 프레임 최대 거리)`로 바꿔 보세요. 목표를 지나치지 않게 다가가는 함수예요.
{: .prompt-tip }

확인한 뒤에는 `MyCube`에서 Chaser를, `Player`에서 MoveLogger를 빼 두세요. 다음 편은 `PlayerController`만 붙은 상태에서 시작해요.

## 마무리

### 핵심 요약

- 3D 모델은 **메시(모양) + 머티리얼(겉모습) + 애니메이션(움직임)**이에요. 메시는 삼각형의 모음이라 와이어프레임으로 볼 수 있어요.
- 자식 게임 오브젝트의 Transform 값은 **부모 기준(로컬)**이에요. 부모를 옮기거나 돌리면 자식도 따라가요.
- `Assets/ScriptTemplates`에 기본 양식과 같은 이름의 파일을 두면 **이 프로젝트의 새 스크립트 양식**을 바꿀 수 있어요.
- `Update`는 프레임마다 불려요. 이동량에 **`Time.deltaTime`을 곱해야** PC 성능과 상관없이 1초 기준으로 움직여요.
- `Input.GetKey`는 누르는 동안, `GetKeyDown`은 누른 순간, `GetKeyUp`은 뗀 순간이에요.
- `Vector3`는 **위치**도, **방향과 거리**도 담아요. 목적지 - 내 위치 = 방향, `magnitude` = 길이, `normalized` = 길이 1짜리 방향이에요.
- 여러 방향을 더하면 길어져요. **`normalized`로 길이를 1로 맞춰야** 대각선이 빨라지지 않아요.
- `Vector3`는 구조체라 **`transform.position.x`만 바꿀 수 없어요.** 꺼내서 고치고 다시 넣어요.
- **월드 좌표**는 씬 전체의 기준, **로컬 좌표**는 물체 자신의 기준이에요. `position +=`는 월드, `Translate`는 기본이 로컬이에요.

### 자주 쓰는 단축키

이번 편에서 쓴 단축키예요. 모두 Unity 6.7의 기본 설정에서 확인했어요.

- `W` / `E` / `R`: 이동 / 회전 / 크기 도구
- `X`: 화살표 기준 Global ↔ Local 바꾸기
- `Z`: 화살표 위치 Center ↔ Pivot 바꾸기
- `F`: 선택한 물체로 화면 맞추기
- `Alt + 1` ~ `Alt + 4`: Wireframe / Shaded Wireframe / Unlit / Shaded
- `Alt + Shift + N`: 선택한 물체 아래에 빈 자식 만들기
- `Ctrl + P`: 플레이 시작 / 끝내기

### 헷갈리기 쉬운 포인트

1. **deltaTime을 빼먹으면**: 내 PC에서는 괜찮아 보여도 다른 PC에서는 속도가 달라요. 이동, 회전처럼 매 프레임 쌓이는 값에는 꼭 곱해요.
2. **Inspector의 Position은 부모 기준**: 자식의 Position이 (0, 0.5, 0.4)라도 실제 자리는 부모 위치에 따라 달라요. 코드에서 실제 자리는 `position`, Inspector 값은 `localPosition`이에요.
3. **대각선 √2배**: 방향을 더해서 쓸 때는 `normalized`를 잊지 말아요.
4. **zero를 normalized 해도 zero**: `Vector3`는 안전하지만, 직접 나눗셈으로 길이를 맞추면 `NaN`이 나올 수 있어요.
5. **position.x = 는 컴파일 오류**: 구조체 복사본이라서예요. 꺼내서 고치고 다시 넣어요.
6. **Vector3.forward와 transform.forward는 달라요**: `Vector3.forward`는 늘 월드의 앞 (0, 0, 1)이고, `transform.forward`는 그 물체가 보는 쪽이에요.
7. **Global/Local 버튼은 보기 설정**: 화살표 모양만 바뀌고 코드 동작과는 상관없어요.

### 실습 코드

이번 편의 코드는 Study 저장소에 있어요.

- [PlayerController.cs](https://github.com/jiny798/Study/blob/main/unity/MMORPG-Part3/Assets/Scripts/PlayerController.cs): WASD로 움직이는 플레이어 (네 번째 시도)
- [Practice 폴더](https://github.com/jiny798/Study/tree/main/unity/MMORPG-Part3/Assets/Scripts/Practice): `MoveLogger`, `MyVector`, `VectorPractice`, `SpaceCheck`, `Chaser`
- [ScriptTemplates 폴더](https://github.com/jiny798/Study/tree/main/unity/MMORPG-Part3/Assets/ScriptTemplates): 주석을 뺀 새 스크립트 양식

이번 편에서는 플레이어를 원하는 방향으로, 원하는 속도로 움직였어요. 하지만 아직 플레이어는 늘 같은 쪽만 봐요. 다음 편에서는 **회전(Rotation)**을 다뤄요. 각도(`eulerAngles`)와 쿼터니언(`Quaternion`)으로 플레이어가 움직이는 쪽을 바라보게 만들고, 키 입력을 한곳에서 받아 나눠 주는 **입력 매니저**를 만들어요. 2편에서 예고한 **Input Manager와 Input System 비교**도 그때 해요.
