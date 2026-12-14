---
title: "[유니티 기초 2편] 컴포넌트와 매니저, 싱글톤으로 어디서든 꺼내 쓰는 Managers 만들기"
date: 2026-12-14 16:50:00 +0900
categories: [게임 개발, 유니티 기초]
tags: [유니티, Unity6, 컴포넌트, GameObject, MonoBehaviour, 싱글톤, DontDestroyOnLoad, 도메인리로드, CSharp]
description: 기본 큐브를 뜯어보고 빈 게임 오브젝트에 직접 조립하면서 컴포넌트가 무엇인지 확인합니다. 컴포넌트용 스크립트와 일반 C# 클래스의 차이를 실험으로 살펴보고, 보이지 않는 게임 오브젝트에 매니저를 붙인 뒤 싱글톤으로 어디서든 꺼내 쓰게 만듭니다. 도메인 리로드를 건너뛸 때 static 값이 남는 문제도 직접 재현해서 막아 봅니다.
---

> **이 글에서 배우는 것**
> 유니티의 물체는 **컴포넌트**라는 부품을 조립해서 만들어요. 이번 편에서는 기본 큐브를 뜯어보고, 빈 게임 오브젝트에 부품을 하나씩 끼워 같은 큐브를 직접 만들어 봐요. 그다음 컴포넌트용 스크립트와 일반 C# 클래스가 어떻게 다른지 실험으로 확인하고, 게임 전체에서 함께 쓰는 **매니저**를 만들어요. 마지막으로 **싱글톤 패턴**으로 매니저를 어디서든 `Managers.Instance` 한 줄로 꺼내 쓰게 만들고, 1편에서 예고한 **도메인 리로드와 `static` 값** 문제를 실제로 재현해서 막아 봐요. 화면과 출력은 모두 Unity 6.7 LTS에서 직접 실행해서 얻었어요.
{: .prompt-info }

## 시작하기 전에

### 지난 편과 이어지는 부분

1편에서는 빈 게임 오브젝트 `HelloObject`에 `HelloUnity` 스크립트를 붙여서 Console에 로그를 찍었어요. 그때 **게임 오브젝트는 빈 그릇, 컴포넌트는 그릇에 넣는 기능**이라고 했는데, 이번 편에서 그 말이 정확히 무슨 뜻인지 직접 확인해요. 실습은 1편에서 만든 `MMORPG-Part3` 프로젝트에 이어서 해요.

### 이번 편에서 할 일

1. 기본 큐브를 뜯어보며 컴포넌트 이해하기
2. 빈 게임 오브젝트에 부품을 끼워 큐브를 만들고, 스크립트로 돌리기
3. 컴포넌트용 스크립트와 일반 C# 클래스 구분하기
4. 화면에 보이지 않는 게임 오브젝트 `@Managers` 만들기
5. 싱글톤으로 어디서든 매니저 꺼내 쓰기
6. 도메인 리로드를 건너뛸 때 `static` 값이 남는 문제 막기

## 파트 1. 컴포넌트 패턴: 기능을 부품으로 나누기

### 1-1. 기능을 한 클래스에 다 넣으면

플레이어 캐릭터를 만든다고 해 볼게요. 캐릭터는 움직이고, 공격하고, 소리도 내야 해요. 이 기능을 클래스 하나에 전부 넣으면 이런 모양이 돼요.

```csharp
// 모든 기능을 한 클래스에 넣은 경우
class Player
{
    public void Update()
    {
        // 키 입력을 읽어서 위치를 바꾸고...
        // 공격 키를 눌렀으면 데미지를 계산하고...
        // 발소리와 효과음을 내고...
        // (기능이 늘 때마다 여기가 계속 길어져요)
    }
}
```
{: file="개념 예시 (한 클래스에 다 넣기)" }

처음에는 괜찮아 보이지만 기능이 늘수록 `Update` 하나가 수백, 수천 줄이 돼요. 이동 코드를 고치다가 공격 코드를 망가뜨리기 쉽고, 몬스터도 걸어 다니게 하려면 이동 코드를 통째로 복사해야 해요.

**컴포넌트 패턴**은 기능마다 부품 클래스를 따로 만들고, 물체는 필요한 부품을 골라 끼우는 방식이에요.

```csharp
// 기능마다 부품을 따로 만들어요
class MoveComponent   { public void Update() { /* 이동만 */ } }
class AttackComponent { public void Update() { /* 공격만 */ } }
class SoundComponent  { public void Update() { /* 소리만 */ } }

// 물체는 필요한 부품을 골라 끼워요
class Player
{
    MoveComponent _move = new MoveComponent();
    AttackComponent _attack = new AttackComponent();
    SoundComponent _sound = new SoundComponent();

    public void Update()
    {
        _move.Update();
        _attack.Update();
        _sound.Update();
    }
}
// 공격하지 않는 NPC는 MoveComponent만 끼우면 돼요
```
{: file="개념 예시 (부품으로 나누기)" }

이동을 고칠 때는 `MoveComponent`만 보면 되고, 새 기능은 부품을 하나 더 만들어 끼우면 돼요. **유니티는 이 방식을 엔진 전체에 적용했어요.** 게임 오브젝트가 위의 `Player`처럼 부품을 담는 그릇이고, 우리는 코드 대신 Inspector에서 부품을 끼워요. 부품들의 `Update`를 차례로 불러 주는 일도 엔진이 대신 해요.

> **상속보다 조합**
> "몬스터는 캐릭터를 상속하고, 날아다니는 몬스터는 몬스터를 상속하고..."처럼 상속으로만 기능을 나누면, 날 수도 있고 헤엄도 치는 몬스터처럼 갈래가 섞일 때 구조가 꼬여요. 필요한 기능을 부품으로 골라 끼우는 **조합(composition)**은 이런 경우에 훨씬 유연해요. 객체 지향 설계에서 자주 듣는 "상속보다 조합을 먼저 생각하라"는 말이 바로 이 이야기예요.
{: .prompt-tip }

### 1-2. 큐브는 부품 네 개의 묶음이에요

유니티가 기본으로 주는 큐브를 하나 만들어서 어떤 부품으로 되어 있는지 볼게요.

1. 메뉴 막대에서 **GameObject → 3D Object → Cube**를 눌러요. (Hierarchy 창의 오른쪽 클릭 메뉴에도 같은 항목이 있어요.)
2. 새로 생긴 `Cube`를 선택하고 Inspector를 봐요.
3. Game 창에서 잘 보이도록 Transform의 Position을 `(-1.2, 0, -6)`으로 바꿔 둘게요. 위치는 다음 편에서 자세히 다뤄요.

![큐브를 선택했을 때 Inspector](/assets/img/posts/unity-basics/2-01-cube-components.webp)
_큐브의 Inspector에는 Transform(1), Mesh Filter(2), Mesh Renderer(3), Box Collider(4) 네 개의 컴포넌트가 붙어 있어요. 맨 아래 공 모양은 Mesh Renderer가 쓰는 머티리얼이에요._

| 컴포넌트 | 하는 일 |
|---|---|
| **Transform** | 위치, 회전, 크기. 모든 게임 오브젝트에 꼭 하나 있어요 |
| **Mesh Filter** | 어떤 모양(메시, Mesh)인지 정해요. 여기서는 `Cube` 메시예요 |
| **Mesh Renderer** | 그 모양을 화면에 그려요. 무엇으로 칠할지(머티리얼, Material)도 여기서 정해요 |
| **Box Collider** | 부딪힘을 계산할 상자 모양 영역이에요. 충돌은 나중 편에서 다뤄요 |

즉 "큐브"라는 특별한 종류의 물체가 따로 있는 게 아니에요. **이 네 부품을 끼운 게임 오브젝트에 `Cube`라는 이름이 붙어 있을 뿐**이에요.

> **컴포넌트 머리줄 살펴보기**
> - 이름 앞의 **체크 상자**를 끄면 그 부품만 꺼져요. Mesh Renderer를 끄면 큐브가 화면에서 사라지지만, 게임 오브젝트와 다른 부품은 그대로 남아 있어요. Transform과 Mesh Filter에는 체크 상자가 없어요. 켜고 끌 수 있는 부품에만 있거든요.
> - 오른쪽 **⋮** 메뉴에는 **Reset**(기본값으로), **Remove Component**(부품 빼기), **Copy Component**(값 복사), **Paste Component As New**(복사한 부품을 새로 붙이기), **Paste Component Values**(복사한 값만 덮어쓰기)가 있어요. 바로 다음 단계에서 써 볼게요.
{: .prompt-tip }

### 1-3. 빈 게임 오브젝트로 큐브 조립하기

이번에는 아무 부품도 없는 빈 게임 오브젝트에 같은 부품을 하나씩 끼워서 큐브를 직접 만들어 볼게요.

1. `Ctrl + Shift + N`으로 빈 게임 오브젝트를 만들고 이름을 `MyCube`로 바꿔요. Position은 `(1.2, 0, -6)`으로 해서 `Cube` 오른쪽에 둘게요.
2. Inspector 아래쪽 **Add Component**를 누르고 `Mesh Filter`를 검색해서 붙여요. **Mesh** 칸 오른쪽의 동그라미 버튼을 눌러 `Cube`를 골라요.
3. 같은 방법으로 `Mesh Renderer`와 `Box Collider`도 붙여요.

![빈 게임 오브젝트에 부품을 붙인 MyCube](/assets/img/posts/unity-basics/2-02-mycube-magenta.webp)
_새로 만든 MyCube(1)가 Scene과 Game 창에 분홍색(2)으로 보여요. Mesh Renderer의 Materials(3) 칸 수는 1인데, 그 칸이 비어 있어서예요._

모양은 큐브인데 **분홍색**으로 나와요. 유니티는 칠할 머티리얼이 비어 있거나 셰이더에 문제가 있으면 일부러 눈에 확 띄는 분홍색(마젠타)으로 그려요. "뭔가 빠졌어요"라는 신호예요. 메뉴로 만든 큐브는 기본 머티리얼(`Default-Material`)이 이미 들어 있었지만, Mesh Renderer를 따로 붙이면 이 칸이 비어 있어요.

머티리얼을 채우는 가장 빠른 방법은 **잘 되는 큐브의 값을 복사해 오는 것**이에요.

1. `Cube`를 선택하고 Mesh Renderer의 **⋮ → Copy Component**를 눌러요.
2. `MyCube`를 선택하고 Mesh Renderer의 **⋮ → Paste Component Values**를 눌러요.

![머티리얼을 넣기 전과 후](/assets/img/posts/unity-basics/2-03-material-before-after.webp)
_Materials 칸이 비어 있을 때는 분홍색이고, Default-Material이 들어가면 왼쪽 Cube와 똑같이 보여요._

이제 메뉴로 만든 `Cube`와 손으로 조립한 `MyCube`는 같은 부품, 같은 값을 가진 물체예요. 둘을 구분하는 건 이름뿐이에요.

> **Paste Component As New로 조립하기**
> Mesh Filter도 같은 식으로 만들 수 있어요. `Cube`의 Mesh Filter에서 **Copy Component**를 누르고, `MyCube`의 아무 부품에서 **⋮ → Paste Component As New**를 누르면 Mesh Filter가 값까지 그대로 새로 붙어요. 여러 물체에 같은 설정의 부품을 붙일 때 편해요.
{: .prompt-tip }

### 1-4. 스크립트도 부품이에요: Rotator

이제 우리가 만든 부품을 끼워서 `MyCube`를 움직여 볼게요. `Assets/Scripts` 폴더에서 **Create → Scripting → MonoBehaviour Script**로 `Rotator`를 만들고 아래처럼 써요.

```csharp
using UnityEngine;

public class Rotator : MonoBehaviour
{
    // [SerializeField]를 붙이면 private 변수도 Inspector에 보여요
    [SerializeField] float _degreesPerSecond = 90f;

    void Update()
    {
        // 1초에 _degreesPerSecond도씩 Y축을 기준으로 돌아요
        transform.Rotate(0f, _degreesPerSecond * Time.deltaTime, 0f);
    }
}
```
{: file="Assets/Scripts/Rotator.cs" }

- **`transform`**: 이 스크립트가 붙은 게임 오브젝트의 Transform 컴포넌트예요. 모든 컴포넌트가 바로 꺼내 쓸 수 있게 미리 준비된 지름길이에요.
- **`Rotate(x, y, z)`**: 지금 회전 상태에서 주어진 각도만큼 더 돌려요.
- **`Time.deltaTime`**: 지난 프레임부터 지금까지 걸린 시간(초)이에요. 1초에 60번 그리는 PC에서는 약 0.0167, 144번 그리는 PC에서는 약 0.0069예요. 회전량에 곱해 주면 **"1프레임에 90도"가 아니라 "1초에 90도"**가 돼서, 컴퓨터 성능과 상관없이 같은 속도로 돌아요.
- **`[SerializeField]`**: `private` 변수인데도 Inspector에 보이고, 값이 씬에 저장돼요. 다른 클래스가 마음대로 바꾸지 못하게 `private`은 지키면서 에디터에서는 조절할 수 있어서, `public`보다 이 방식을 많이 써요.

저장한 뒤 Project 창의 `Rotator`를 Hierarchy의 `MyCube` 위로 끌어다 놓아요.

![Rotator를 붙인 MyCube의 Inspector](/assets/img/posts/unity-basics/2-04-rotator-inspector.webp)
_MyCube에 Rotator (Script)(1)가 붙었어요. 코드의 `_degreesPerSecond`가 Degrees Per Second라는 이름으로 보여요._

Inspector는 변수 이름을 읽기 좋게 바꿔서 보여 줘요. 앞의 `_`를 떼고, 대문자마다 띄어 쓰고, 첫 글자를 대문자로 바꿔요. 그래서 `_degreesPerSecond`가 **Degrees Per Second**가 됐어요.

`Ctrl + P`로 플레이해 볼게요.

![플레이 중에 돌아가는 MyCube](/assets/img/posts/unity-basics/2-05-rotator-play.webp)
_플레이 중(1)에는 MyCube의 Rotation Y(2) 값이 계속 바뀌고, Game 창의 MyCube(3)가 돌아가요. 왼쪽의 Cube는 Rotator가 없어서 그대로예요._

같은 모양의 큐브 두 개 중에서 **Rotator라는 부품을 끼운 쪽만** 돌아요. 이게 컴포넌트 패턴이에요. 확인했으면 플레이를 끝내고, 이제 필요 없는 `Cube`는 지워요. (`MyCube`는 남겨 둬요.)

> **코드의 기본값을 바꿨는데 Inspector 값이 그대로예요!**
> `= 90f`는 컴포넌트를 **처음 붙일 때**만 쓰이는 기본값이에요. 붙인 뒤에는 Inspector의 값이 씬에 저장되고, 그 값이 우선이에요. 코드를 `= 180f`로 바꿔도 이미 붙어 있는 Rotator는 90 그대로예요. 새 기본값을 쓰고 싶으면 컴포넌트의 **⋮ → Reset**을 누르거나 Inspector에서 직접 바꿔요.
{: .prompt-danger }

## 파트 2. 매니저 만들기

게임을 만들다 보면 소리 재생, 화면(UI) 열고 닫기, 씬 이동처럼 **게임 전체에서 함께 쓰는 기능**이 생겨요. 이런 기능을 한곳에 모아 관리하는 클래스를 **매니저(Manager)**라고 불러요. 매니저를 만들기 전에 먼저 짚고 갈 게 있어요.

### 2-1. 컴포넌트는 new로 만들 수 없어요

C#에서는 객체를 `new`로 만들죠. 그럼 `Rotator`도 `new Rotator()`로 만들 수 있을까요? 실험해 볼게요. 연습용 스크립트는 `Assets/Scripts/Practice` 폴더에 모아 둘게요.

```csharp
using System;
using UnityEngine;

public class MonoBehaviourCheck : MonoBehaviour
{
    void Start()
    {
        // Rotator부터 부모 클래스를 하나씩 따라 올라가요
        for (Type t = typeof(Rotator); t != null; t = t.BaseType)
            Debug.Log(t.FullName);

        // 컴포넌트를 new로 만들면 어떻게 될까요?
        Rotator r = new Rotator();
        Debug.Log($"r == null : {r == null}");
    }
}
```
{: file="Assets/Scripts/Practice/MonoBehaviourCheck.cs" }

`HelloObject`에 붙이고 플레이하면 Console에 이렇게 찍혀요.

![MonoBehaviourCheck 실행 결과](/assets/img/posts/unity-basics/2-06-monobehaviour-check.webp)
_부모 클래스를 따라 올라간 결과(1), new로 만들 때 나온 노란 경고(2), 그리고 `r == null`이 True(3)라는 결과예요._

```text
Rotator
UnityEngine.MonoBehaviour
UnityEngine.Behaviour
UnityEngine.Component
UnityEngine.Object
System.Object
r == null : True
```
{: file="Console 출력 (경고 줄은 아래에 따로)" }

노란 경고는 한 줄로 길게 나오는데, 문장마다 나눠 보면 이래요.

```text
You are trying to create a MonoBehaviour using the 'new' keyword.
This is not allowed.
MonoBehaviours can only be added using AddComponent().
Alternatively, your script can inherit from ScriptableObject
or no base class at all
```
{: file="Console 경고 (문장마다 줄을 나눴어요)" }

**"MonoBehaviour는 new로 만들 수 없고, AddComponent()로만 붙일 수 있다"**는 뜻이에요. 게다가 `new`로 만든 `r`은 null이 아닌데도 `r == null`이 `True`로 나왔어요. 이유는 부모 클래스 줄을 보면 알 수 있어요.

| 부모 클래스 | 물려주는 것 |
|---|---|
| `MonoBehaviour` | `Start`, `Update` 같은 이벤트 함수를 유니티가 불러 주는 기능 |
| `Behaviour` | 켜고 끄는 `enabled`. Inspector의 **체크 상자**가 바로 이거예요 |
| `Component` | 게임 오브젝트에 붙는 모든 부품의 부모. `gameObject`, `transform`, `GetComponent`가 여기서 와요 |
| `UnityEngine.Object` | 게임 오브젝트, 컴포넌트, 에셋처럼 **유니티 엔진이 관리하는 모든 것**의 부모. `name`, `Destroy`, `Instantiate`가 여기 있어요 |

유니티가 관리하는 객체는 우리가 보는 **C# 쪽 객체**와 엔진 안의 **실제 객체(C++ 쪽)**가 한 쌍으로 움직여요. 컴포넌트는 게임 오브젝트에 붙을 때 엔진 쪽 짝이 함께 만들어지는데, `new`로 만들면 C# 껍데기만 생기고 짝이 없어요. 그래서 유니티가 경고를 띄우고, 유니티의 `==` 비교는 "짝이 없는 객체는 null과 같다"고 답해요. 컴포넌트는 항상 이렇게 만들어요.

```csharp
Rotator r = gameObject.AddComponent<Rotator>();
```
{: file="컴포넌트를 코드로 붙이는 방법" }

### 2-2. 컴포넌트용 스크립트와 일반 C# 클래스

C# 파일이라고 다 같은 게 아니에요. 용도에 따라 두 종류로 나눠서 생각하면 헷갈리지 않아요.

| | `MonoBehaviour`를 상속한 스크립트 | 일반 C# 클래스 |
|---|---|---|
| 만드는 법 | Inspector에서 붙이거나 `AddComponent<T>()` | `new` |
| `Start`, `Update` | 유니티가 알아서 불러 줘요 | 누군가 직접 불러 줘야 해요 |
| Inspector | 보이고, 값이 씬에 저장돼요 | 혼자서는 안 보여요 |
| 어울리는 일 | 씬 안에서 동작하는 기능 (회전, 이동, 매니저) | 계산, 데이터, 규칙 |

매니저를 일반 C# 클래스로 만들면 `new`로 쉽게 만들 수 있지만, 게임이 시작될 때 누군가 초기화 함수를 불러 주고 매 프레임 `Update`도 대신 불러 줘야 해요. 그래서 **매니저는 `MonoBehaviour`로 만들고, 씬에 둔 게임 오브젝트에 붙여서** 유니티가 알아서 불러 주게 할 거예요. 나중에 매니저 안에 들어갈 세부 기능(입력, 리소스 등)은 일반 C# 클래스로 만들고, 이 매니저가 대신 불러 주는 구조로 키워 갈게요.

### 2-3. 보이지 않는 물체에 매니저 붙이기: @Managers

씬에 놓는 게임 오브젝트가 꼭 눈에 보이는 물체일 필요는 없어요. **아무 모양 없는 빈 게임 오브젝트를 코드를 담는 그릇으로** 쓸 수 있어요.

1. `Assets/Scripts` 아래에 `Managers` 폴더를 만들고, 그 안에 `Managers` 스크립트를 만들어요. 아직은 빈 클래스예요.
2. `Ctrl + Shift + N`으로 빈 게임 오브젝트를 만들고 이름을 `@Managers`로 바꿔요.
3. `Managers` 스크립트를 `@Managers`에 붙여요.

```csharp
using UnityEngine;

public class Managers : MonoBehaviour
{
}
```
{: file="Assets/Scripts/Managers/Managers.cs (처음 만들었을 때)" }

![@Managers와 폴더 구조](/assets/img/posts/unity-basics/2-07-managers-setup.webp)
_Hierarchy의 @Managers(1)에 Managers 스크립트를 붙였어요. 매니저 코드는 Scripts/Managers(2)에, 연습용 스크립트는 Scripts/Practice(3)에 모았어요._

이름 앞의 `@`는 기능이 있는 게 아니라 **이름 규칙**이에요. "모양은 없지만 지우면 안 되는 관리용 물체"라는 걸 한눈에 알아보도록 붙였어요. 앞으로 매니저 코드가 늘어나면 모두 `Scripts/Managers` 폴더에 모을 거예요.

### 2-4. 다른 스크립트에서 매니저 찾기: Find

이제 다른 스크립트에서 이 매니저를 찾아서 써 볼게요. `Practice` 폴더에 `ManagersTest`를 만들어 `HelloObject`에 붙여요.

```csharp
using UnityEngine;

public class ManagersTest : MonoBehaviour
{
    void Start()
    {
        GameObject go = GameObject.Find("@Managers");
        Managers mgr = go.GetComponent<Managers>();
        Debug.Log($"Find로 찾았어요: {mgr.name}");
    }
}
```
{: file="Assets/Scripts/Practice/ManagersTest.cs (Find로 찾기)" }

```text
Find로 찾았어요: @Managers
```
{: file="Console 출력" }

- **`GameObject.Find("이름")`**: 씬에서 그 이름을 가진 게임 오브젝트를 찾아요. 꺼져 있는(비활성) 게임 오브젝트는 찾지 못해요.
- **`GetComponent<T>()`**: 그 게임 오브젝트에 붙은 `T` 컴포넌트를 꺼내요.

에디터에서 손으로 하는 일은 대부분 코드로도 할 수 있어요. 이번 편에 나온 것만 짝지어 보면 이래요.

| 에디터에서 | 코드로 |
|---|---|
| Hierarchy에서 이름으로 찾기 | `GameObject.Find("이름")` |
| Inspector에서 부품 보기 | `GetComponent<T>()` |
| Create Empty | `new GameObject("이름")` |
| Add Component | `AddComponent<T>()` |
| 지우기 (`Delete` 키) | `Destroy(대상)` |

그런데 이 방법에는 약점이 있어요. `@Managers`의 이름을 `Managers`로 바꾸고 다시 플레이해 볼게요.

![이름을 바꾸자 Find가 실패한 모습](/assets/img/posts/unity-basics/2-08-find-nullref.webp)
_이름을 Managers(1)로 바꿨더니 Console에 빨간 오류(2)가 떴어요._

```text
NullReferenceException: Object reference not set to an instance
of an object
ManagersTest.Start () (at Assets/Scripts/Practice/ManagersTest.cs:8)
```
{: file="Console 출력 (긴 첫 줄은 나눴어요)" }

`Find`가 `@Managers`를 못 찾아서 `go`가 null이 됐고, 8번째 줄의 `go.GetComponent`에서 오류가 났어요. 정리하면 `Find`에는 이런 약점이 있어요.

- **이름에 묶여 있어요.** 누가 이름을 바꾸거나 오타가 나면 실행해 봐야 알 수 있어요.
- **느려요.** 씬의 게임 오브젝트를 이름으로 뒤져서 찾기 때문에, 매 프레임 부르는 곳에 쓰면 안 돼요. (얼마나 차이 나는지는 "직접 해 보기"에서 재 봐요.)
- **쓰는 곳마다 같은 코드를 반복해야 해요.**

확인했으면 이름을 다시 `@Managers`로 돌려 놓아요.

## 파트 3. 싱글톤 패턴

### 3-1. 싱글톤이란

**싱글톤(Singleton)**은 이름처럼 **객체가 딱 하나만 있도록** 하고, **어디서든 그 하나를 꺼내 쓸 수 있게** 만드는 설계 방법이에요. 매니저는 게임 전체에 하나만 있어야 하고 여기저기서 불러 써야 하니까 딱 맞아요.

### 3-2. 첫 번째 시도: static 변수에 자기 자신 넣기

`static` 변수는 객체마다 따로 있는 게 아니라 **클래스에 딱 하나** 있어요. 그래서 `클래스이름.변수`로 어디서든 접근할 수 있어요. 여기에 매니저 자신을 넣어 두면 될 것 같아요.

```csharp
public class Managers : MonoBehaviour
{
    static Managers s_instance;   // 클래스에 하나뿐인 칸

    void Awake()
    {
        s_instance = this;        // 나 자신을 넣어 둬요
    }

    public static Managers GetInstance()
    {
        return s_instance;
    }
}
```
{: file="첫 번째 시도 (문제가 있는 버전)" }

`Awake`는 `Start`보다 먼저, 게임 오브젝트가 만들어질 때 한 번 불리는 이벤트 함수예요. 이제 `Managers.GetInstance()`로 어디서든 꺼낼 수 있지만, 아직 구멍이 있어요.

1. 씬에 `@Managers`를 깜빡 안 놓으면 `s_instance`가 계속 null이에요.
2. 다른 스크립트의 `Awake`에서 먼저 부르면 아직 null일 수 있어요. 여러 게임 오브젝트의 `Awake`가 어떤 순서로 불릴지는 정해져 있지 않아요. (같은 씬의 `Awake`가 모두 끝난 뒤에 `Start`들이 불리니까, `Start`에서 부르는 건 괜찮아요.)
3. 다른 씬으로 넘어가면 `@Managers`도 같이 사라져요.
4. 실수로 `@Managers`가 두 개 생기면 나중에 `Awake`가 불린 쪽이 앞의 것을 덮어써요. "하나만"이라는 약속이 깨져요.

### 3-3. 완성: 없으면 찾고, 그래도 없으면 만들기

구멍을 하나씩 막은 완성본이에요.

```csharp
using UnityEngine;

public class Managers : MonoBehaviour
{
    static Managers s_instance;

    // 어디서든 Managers.Instance로 꺼내 써요
    public static Managers Instance
    {
        get
        {
            Init();
            return s_instance;
        }
    }

    void Awake()
    {
        if (s_instance == null)
        {
            s_instance = this;
            DontDestroyOnLoad(gameObject);
        }
        else if (s_instance != this)
        {
            // 이미 매니저가 있으면 나중에 생긴 쪽을 지워요
            Debug.LogWarning($"{name}: 매니저가 이미 있어서 지웠어요");
            Destroy(gameObject);
        }
    }

    static void Init()
    {
        if (s_instance != null)
            return;

        // 씬에 놓아 둔 @Managers를 찾고, 없으면 새로 만들어요
        GameObject go = GameObject.Find("@Managers");
        if (go == null)
            go = new GameObject("@Managers");

        Managers mgr = go.GetComponent<Managers>();
        if (mgr == null)
            mgr = go.AddComponent<Managers>();

        s_instance = mgr;
        DontDestroyOnLoad(go);   // 씬이 바뀌어도 지워지지 않아요
    }

    // 도메인 리로드를 건너뛰는 설정에서도
    // 플레이를 시작할 때마다 static 값을 비워요
    [RuntimeInitializeOnLoadMethod(
        RuntimeInitializeLoadType.SubsystemRegistration)]
    static void ResetStatics()
    {
        s_instance = null;
    }
}
```
{: file="Assets/Scripts/Managers/Managers.cs" }

- **`Instance` 프로퍼티**: `GetInstance()` 함수 대신 프로퍼티로 만들어서 `Managers.Instance`처럼 변수 읽듯이 써요. 꺼낼 때마다 `Init()`을 먼저 부르니까, 아직 준비가 안 됐으면 그 자리에서 준비해요. (구멍 1, 2)
- **`Init()`**: 이미 있으면 바로 끝나요. 없으면 씬에서 `@Managers`를 찾고, 그래도 없으면 **코드로 새로 만들어요**. `Find`는 처음 한 번만 쓰이고, 그 뒤로는 `s_instance`를 바로 돌려줘요.
- **`DontDestroyOnLoad(go)`**: 다른 씬으로 넘어가도 이 게임 오브젝트를 지우지 않게 해요. (구멍 3)
- **`Awake`의 검사**: 이미 매니저가 있는데 또 생기면 나중에 생긴 쪽이 스스로 지워져요. (구멍 4)
- **`ResetStatics()`**: 파트 4에서 설명해요.

`ManagersTest`도 `Find` 대신 `Instance`를 쓰도록 바꿔요.

```csharp
using UnityEngine;

public class ManagersTest : MonoBehaviour
{
    void Start()
    {
        Managers mgr = Managers.Instance;
        Debug.Log($"Instance로 꺼냈어요: {mgr.name}");
    }
}
```
{: file="Assets/Scripts/Practice/ManagersTest.cs" }

```text
Instance로 꺼냈어요: @Managers
```
{: file="Console 출력" }

플레이 중에 Hierarchy를 보면 재미있는 게 보여요. 그리고 씬에서 `@Managers`를 아예 지운 뒤에도 플레이해 봤어요.

![DontDestroyOnLoad로 옮겨진 @Managers](/assets/img/posts/unity-basics/2-09-dontdestroyonload.webp)
_플레이 중에는 DontDestroyOnLoad라는 칸(1)이 생기고 @Managers가 그 안으로 옮겨져요. 씬에 @Managers가 없을 때(오른쪽)도 Instance가 새로 만들어서 같은 자리에 둬요._

`DontDestroyOnLoad`를 부른 게임 오브젝트는 원래 씬에서 빠져서 **DontDestroyOnLoad라는 특별한 칸**으로 옮겨져요. 씬이 바뀌어도 이 칸에 있는 것은 남아요. 씬을 바꾸는 방법은 나중 편에서 다뤄요.

### 3-4. 매니저가 두 개라면?

`@Managers`를 선택하고 `Ctrl + D`로 복제해서 `@Managers (1)`을 만든 뒤 플레이해 봤어요.

```text
@Managers: 매니저가 이미 있어서 지웠어요
Instance로 꺼냈어요: @Managers (1)
```
{: file="Console 출력 (Hello Unity 줄은 뺐어요)" }

이번 실행에서는 복제한 `@Managers (1)`의 `Awake`가 먼저 불려서 매니저 자리를 차지했고, 원래 있던 `@Managers`가 지워졌어요. 앞에서 말했듯 `Awake` 순서는 정해져 있지 않아서 **어느 쪽이 남을지는 그때그때 달라질 수 있어요.** 중요한 건 **항상 하나만 남는다**는 점이에요. 이 검사는 나중에 `@Managers`가 놓인 씬을 여러 번 불러올 때 진짜로 쓸모가 있어요. 확인했으면 복제한 쪽은 지워요.

## 파트 4. 도메인 리로드와 static 값 (1편에서 예고한 내용)

### 4-1. 플레이할 때마다 static이 처음 값으로 돌아갈까?

1편 마지막에 이 프로젝트는 **Edit → Project Settings → Editor**의 **Enter Play Mode Settings**에서 **When entering Play Mode**가 **Reload Scene only**로 되어 있다고 했어요.

**도메인 리로드(Domain Reload)**는 플레이를 시작할 때 스크립트의 상태를 처음으로 되돌리는 작업이에요. `static` 변수도 이때 처음 값으로 돌아가요. Reload Scene only는 이 작업을 건너뛰어서 플레이가 빨리 시작되는 대신, **`static` 변수가 지난 플레이의 값을 그대로 들고 있어요.** 직접 확인해 볼게요.

```csharp
using UnityEngine;

public class PlayCounter : MonoBehaviour
{
    static int s_playCount;

    void Start()
    {
        s_playCount++;
        Debug.Log($"플레이 {s_playCount}번째");
    }
}
```
{: file="Assets/Scripts/Practice/PlayCounter.cs (처음 만들었을 때)" }

`HelloObject`에 붙이고 **플레이 → 정지 → 다시 플레이**를 했어요. 두 번의 플레이에서 찍힌 줄만 모으면 이래요.

```text
플레이 1번째
플레이 2번째
```
{: file="Console 출력 (첫 번째, 두 번째 플레이)" }

정지했다가 다시 시작했는데 `2번째`가 나왔어요. 지난 플레이의 `s_playCount`가 남아 있었던 거예요. 점수, 목록, 이벤트처럼 `static`에 담은 값이 플레이마다 쌓이면 찾기 어려운 버그가 돼요.

> **스크립트를 고치면 다시 1부터예요**
> 코드를 고치고 저장하면 다시 컴파일되면서 도메인 리로드가 일어나요. 그래서 고친 직후 첫 플레이는 1부터 시작해요. "아까는 됐는데 지금은 안 되는" 헷갈리는 상황이 이래서 생겨요.
{: .prompt-warning }

### 4-2. 플레이를 시작할 때마다 static 비우기

`static` 값을 플레이마다 직접 비워 주면 돼요.

```csharp
using UnityEngine;

public class PlayCounter : MonoBehaviour
{
    static int s_playCount;

    void Start()
    {
        s_playCount++;
        Debug.Log($"플레이 {s_playCount}번째");
    }

    // 플레이를 시작할 때마다 (씬을 불러오기 전에) 한 번 불려요
    [RuntimeInitializeOnLoadMethod(
        RuntimeInitializeLoadType.SubsystemRegistration)]
    static void ResetStatics()
    {
        s_playCount = 0;
    }
}
```
{: file="Assets/Scripts/Practice/PlayCounter.cs" }

```text
플레이 1번째
플레이 1번째
```
{: file="Console 출력 (첫 번째, 두 번째 플레이)" }

- **`[RuntimeInitializeOnLoadMethod]`**: 이 표시를 붙인 `static` 함수는 플레이를 시작할 때 유니티가 불러 줘요. 도메인 리로드를 건너뛰어도 불려요.
- **`RuntimeInitializeLoadType.SubsystemRegistration`**: 여러 시점 중 가장 이른 때, **씬을 불러오기 전**에 불러 달라는 뜻이에요. 씬의 `Awake`보다 먼저 비워져야 하니까 이 시점을 써요.

`Managers`의 `ResetStatics()`도 같은 이유로 넣었어요. 지금은 `s_instance` 하나지만, 앞으로 매니저에 `static` 값이 늘어나면 여기서 같이 비워 줄 거예요.

> **유니티 객체의 "가짜 null"**
> 사실 `s_instance`처럼 **유니티 객체를 담은** `static` 변수는 조금 다르게 보여요. 확인해 보니 지난 플레이에서 지워진 객체를 담은 변수는 `== null`로 물으면 `True`인데, C#의 `ReferenceEquals(변수, null)`로 물으면 `False`였어요. C# 껍데기는 남아 있지만 엔진 쪽 짝이 사라져서, 유니티의 `==`가 "null과 같다"고 대답해 주는 거예요. 2-1의 `r == null : True`와 같은 현상이에요. 그래서 유니티 객체는 **`== null`이나 `if (obj)`로 검사**하고, C#의 `?.`, `??`, `is null`은 쓰지 않는 게 안전해요. 이 연산자들은 유니티의 `==`를 거치지 않아서 지워진 객체를 null로 알아보지 못해요.
{: .prompt-warning }

## 직접 해 보기

`Find`와 `Instance`가 얼마나 차이 나는지 재 볼게요. `Practice` 폴더에 `FindBenchmark`를 만들어 `HelloObject`에 붙이고 플레이해요.

```csharp
using System.Diagnostics;
using UnityEngine;
using Debug = UnityEngine.Debug;

public class FindBenchmark : MonoBehaviour
{
    const int Count = 100000;

    void Start()
    {
        var sw = Stopwatch.StartNew();
        for (int i = 0; i < Count; i++)
            GameObject.Find("@Managers");
        long findMs = sw.ElapsedMilliseconds;

        sw.Restart();
        for (int i = 0; i < Count; i++)
            _ = Managers.Instance;
        long instanceMs = sw.ElapsedMilliseconds;

        Debug.Log($"Find {Count}번: {findMs}ms");
        Debug.Log($"Instance {Count}번: {instanceMs}ms");
    }
}
```
{: file="Assets/Scripts/Practice/FindBenchmark.cs" }

```text
Find 100000번: 10ms
Instance 100000번: 0ms
```
{: file="Console 출력 (내 PC에서)" }

- **`Stopwatch`**: 시간을 재는 C# 도구예요. 유니티에도 `Debug`라는 이름이 있어서 `using Debug = UnityEngine.Debug;`로 어느 쪽인지 정해 줬어요.
- 지금 씬에는 게임 오브젝트가 다섯 개뿐이라 `Find`도 10만 번에 10ms로 빨라 보여요. 그래도 `Instance`는 1ms도 안 걸렸어요. 게임 오브젝트가 수백, 수천 개로 늘면 `Find`가 뒤져야 할 대상도 늘어나요.
- 확인한 뒤에는 `HelloObject`에서 FindBenchmark를 빼 두세요.

> **더 해 볼 것**
> - `MyCube`를 `Ctrl + D`로 수백 개 복제한 뒤 다시 재 보세요. `Find`의 시간이 어떻게 바뀌는지 확인해 보세요.
> - `Rotator`의 Degrees Per Second를 플레이 중에 바꿔 보세요. 바로 빨라지지만, 플레이를 끝내면 원래 값으로 돌아가요.
> - MyCube의 Rotator 체크 상자를 꺼 보세요. 회전이 멈춰요. 체크 상자는 `Behaviour`의 `enabled`라서 코드로 `GetComponent<Rotator>().enabled = false;`라고 써도 똑같아요.
{: .prompt-tip }

> **버전 차이: FindObjectOfType**
> 예전 자료에서는 타입으로 찾는 `FindObjectOfType<T>()`를 자주 볼 수 있어요. Unity 6에서는 이 함수가 사용 중단(deprecated)되어서 `FindAnyObjectByType<T>()`를 쓰라는 안내가 나와요. 이름 대신 타입으로 찾을 때는 이쪽을 쓰세요.
{: .prompt-warning }

## 마무리

### 핵심 요약

- 게임 오브젝트는 **부품(컴포넌트)을 담는 그릇**이에요. 기본 큐브도 Transform, Mesh Filter, Mesh Renderer, Box Collider 네 부품의 묶음이에요.
- **분홍색** 물체는 머티리얼이나 셰이더가 빠졌다는 신호예요.
- `MonoBehaviour` 스크립트도 부품이에요. **`new`로 만들 수 없고** Inspector나 `AddComponent<T>()`로 붙여요.
- `[SerializeField]`로 `private` 변수를 Inspector에 보여 줄 수 있고, 붙인 뒤에는 **Inspector 값이 코드의 기본값보다 우선**이에요.
- `Time.deltaTime`을 곱하면 프레임 수와 상관없이 **1초 기준**으로 움직여요.
- 매니저는 **빈 게임 오브젝트(`@Managers`)에 붙인 `MonoBehaviour`**로 만들어요.
- `GameObject.Find`는 이름에 묶이고 느려요. **싱글톤**으로 한 번만 찾고 `Managers.Instance`로 꺼내 써요.
- `DontDestroyOnLoad`를 부른 게임 오브젝트는 씬이 바뀌어도 남아요.
- 도메인 리로드를 건너뛰면 **`static` 값이 플레이 사이에 남아요.** `[RuntimeInitializeOnLoadMethod]`로 플레이마다 비워 줘요.

### 자주 쓰는 단축키

- `Ctrl + Shift + N`: 빈 게임 오브젝트 만들기
- `Ctrl + D`: 복제
- `F2`: 이름 바꾸기, `Delete`: 지우기
- `Ctrl + P`: 플레이 시작 / 끝내기

### 헷갈리기 쉬운 포인트

1. **분홍색은 고장 신호**: 물체가 분홍색이면 Mesh Renderer의 머티리얼 칸부터 확인해요.
2. **코드 기본값 ≠ Inspector 값**: 이미 붙인 컴포넌트는 Inspector에 저장된 값을 써요. 코드의 `= 90f`를 바꿔도 그대로예요.
3. **MonoBehaviour는 new 금지**: `new`로 만들면 경고가 뜨고 `== null`이 `True`가 돼요. `AddComponent<T>()`를 써요.
4. **Find는 켜진 물체만, 이름이 같아야**: 꺼진 게임 오브젝트는 못 찾고, 이름이 바뀌면 null이 돼요.
5. **Awake 순서는 보장되지 않아요**: 다른 게임 오브젝트의 준비가 필요하면 `Start`에서 쓰거나, 이번 `Instance`처럼 꺼낼 때 준비하게 만들어요.
6. **Reload Scene only와 static**: 플레이를 다시 시작해도 `static` 값이 남아요. 스크립트를 고친 직후에만 초기화돼서 더 헷갈려요.
7. **가짜 null**: 지워진 유니티 객체는 `== null`이 `True`지만 C# 입장에서는 null이 아니에요. `?.`, `??`를 쓰지 않아요.

### 실습 코드

이번 편의 코드는 Study 저장소에 있어요.

- [Managers.cs](https://github.com/jiny798/Study/blob/main/unity/MMORPG-Part3/Assets/Scripts/Managers/Managers.cs): 완성한 싱글톤 매니저
- [Rotator.cs](https://github.com/jiny798/Study/blob/main/unity/MMORPG-Part3/Assets/Scripts/Rotator.cs): 큐브를 돌리는 컴포넌트
- [Practice 폴더](https://github.com/jiny798/Study/tree/main/unity/MMORPG-Part3/Assets/Scripts/Practice): `MonoBehaviourCheck`, `ManagersTest`, `PlayCounter`, `FindBenchmark`

이번 편에서는 컴포넌트로 물체를 조립하고, 게임 전체에서 쓸 매니저의 뼈대를 만들었어요. 다음 편에서는 **Transform**을 본격적으로 다뤄요. 플레이어를 씬에 놓고 위치(Position), 방향과 크기를 담는 `Vector3`, 회전(Rotation)을 코드로 다루고, 키보드로 움직여 볼게요. 1편에서 예고한 **Input Manager와 Input System 비교**도 그때 할게요.
