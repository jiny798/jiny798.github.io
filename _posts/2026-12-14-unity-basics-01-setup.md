---
title: "[유니티 기초 1편] 설치부터 Hello Unity까지, 유니티 에디터와 첫 만남"
date: 2026-12-14 15:00:00 +0900
categories: [게임 개발, 유니티 기초]
tags: [유니티, Unity6, 유니티허브, 유니티에디터, 게임오브젝트, MonoBehaviour, DebugLog, 씬, CSharp]
description: 유니티 허브와 Unity 6.7 LTS를 설치하고 첫 프로젝트를 만듭니다. 에디터의 여섯 가지 창과 2 by 3 레이아웃을 익히고, 빈 게임 오브젝트에 C# 스크립트를 붙여 Console에 Hello Unity를 찍은 뒤 씬을 저장하는 데까지 실제 화면으로 따라갑니다.
---

> **이 글에서 배우는 것**
> 유니티로 게임을 만들려면 먼저 **유니티 허브**와 **에디터**를 설치하고, 에디터 화면에 익숙해져야 해요. 이번 편에서는 설치부터 시작해서 첫 프로젝트를 만들고, 에디터의 창들이 각각 무슨 일을 하는지 살펴봐요. 마지막에는 C# 스크립트를 하나 만들어 Console 창에 `Hello Unity`를 찍고, 작업한 내용을 **씬**으로 저장해요. 모든 화면은 실제로 Unity 6.7 LTS에서 진행하며 찍었어요.
{: .prompt-info }

## 시작하기 전에

### 이 연재는 이렇게 진행해요

유니티의 기능을 하나씩 배우면서, 쓸모 있는 기능은 **우리가 직접 만든 관리 코드(매니저)**로 묶어 나갈 거예요. 기능을 배울 때마다 "에디터에서 손으로 하는 방법"과 "코드로 하는 방법"을 같이 보고, 반복해서 쓸 만한 것은 코드로 정리해 두는 식이에요. 그렇게 쌓인 코드로 마지막에는 작은 RPG를 만들어요.

설명은 **지금 설치하는 최신 버전(Unity 6.7 LTS)** 화면을 기준으로 해요. 예전 버전과 메뉴나 동작이 다른 곳은 따로 표시해 둘게요.

### 준비물

- **Windows 10 또는 11 PC**: 에디터와 프로젝트를 합쳐 **20GB 이상** 여유 공간이 있으면 좋아요.
- **Unity 계정**: 무료로 만들 수 있어요. 개인 학습용으로는 무료 라이선스인 **Unity Personal**이면 충분해요.
- **C# 기초 문법**: 변수, 함수, 클래스 정도만 알면 따라올 수 있어요.

### 실습 환경

이 글은 아래 환경에서 실제로 진행했어요.

| 항목 | 버전 |
|---|---|
| Unity Hub | 4.0.3 |
| Unity 에디터 | 6.7 LTS (6000.7.0f1) |
| 렌더 파이프라인 | Built-In |
| 코드 편집기 | Visual Studio 2026 |
| 운영체제 | Windows 11 |

### 이번 편에서 할 일

1. 유니티 허브와 에디터 설치하기
2. 첫 프로젝트 만들고 폴더 구조 살펴보기
3. 에디터의 창 여섯 개와 레이아웃 익히기
4. 스크립트로 Console에 `Hello Unity` 찍기
5. 씬 저장하기

## 파트 1. 유니티 허브와 에디터 설치

### 1-1. 유니티 허브는 무엇인가요

유니티는 프로그램 하나만 설치하는 게 아니라 **두 단계**로 설치해요.

- **유니티 허브(Unity Hub)**: 에디터들을 설치하고 관리하는 프로그램이에요. 어떤 버전의 에디터를 깔지, 어떤 프로젝트를 어떤 버전으로 열지 여기서 정해요.
- **유니티 에디터(Unity Editor)**: 실제로 게임을 만드는 프로그램이에요. 버전마다 따로 설치돼요.

허브가 따로 있는 이유는 **프로젝트마다 쓰는 에디터 버전이 다를 수 있기 때문**이에요. 회사 프로젝트는 2022 버전, 공부용 프로젝트는 6.7 버전처럼 여러 버전을 한 PC에 깔아 두고 허브에서 골라 열어요.

### 1-2. 허브 설치하고 로그인하기

1. [유니티 다운로드 페이지](https://unity.com/download)에서 **Unity Hub**를 받아 설치해요.
2. 허브를 처음 실행하면 로그인 화면이 나와요. Unity 계정으로 로그인해요.
3. 라이선스를 고르라고 하면 **Unity Personal(무료)**을 선택해요.

> **명령어 한 줄로 설치하기**
> Windows에 기본으로 들어 있는 패키지 관리자 `winget`을 쓰면 PowerShell에서 한 줄로 허브를 설치할 수 있어요.
> `winget install --id Unity.UnityHub --exact`
{: .prompt-tip }

로그인하고 나면 아래처럼 프로젝트 목록 화면이 나와요. 아직 프로젝트가 없어서 비어 있어요.

![유니티 허브 첫 화면](/assets/img/posts/unity-basics/1-01-hub-projects.webp)
_허브 4 버전은 한국어 화면을 지원해요. 왼쪽 메뉴의 **설치**에서 에디터를, **프로젝트**에서 프로젝트를 관리해요._

### 1-3. 에디터 설치하기

1. 허브 왼쪽 메뉴에서 **설치**를 누르고 **에디터 설치**를 눌러요.
2. 버전 목록의 **장기 지원(LTS)** 항목에서 가장 최신 버전을 골라요. 이 글은 **6.7 LTS (6000.7.0f1)**를 사용했어요.
3. 모듈(추가 기능) 선택 화면이 나오면 필요한 것만 체크해요.
   - **Microsoft Visual Studio**: 코드 편집기예요. 이미 설치되어 있으면 체크를 해제해요.
   - **Android / iOS / WebGL Build Support**: 그 플랫폼용으로 게임을 내보낼 때 필요해요. 이번 연재에서는 PC에서만 실행하니 체크하지 않아도 돼요. 나중에 허브에서 언제든 추가할 수 있어요.
4. 설치를 시작하면 다운로드와 압축 풀기까지 인터넷 속도에 따라 꽤 걸려요. 이 글의 환경에서는 WebGL 모듈과 문서까지 넣어서 약 15.7GB를 차지했어요.

나중에 모듈이 더 필요하면 **설치** 화면에서 그 에디터의 **모듈 추가**를 누르면 돼요.

> **LTS가 뭔가요?**
> LTS는 Long Term Support(장기 지원)의 줄임말이에요. 새 기능을 계속 넣는 버전 대신, **안정화에 집중해서 2년 동안 버그 수정을 해 주는 버전**이에요. 공부할 때도, 실제 게임을 만들 때도 LTS를 쓰는 게 기본이에요.
{: .prompt-tip }

> **설치 위치 바꾸기**
> 에디터는 기본으로 `C:\Program Files\Unity\Hub\Editor`에 설치돼요. C 드라이브 공간이 부족하면 허브 오른쪽 위 **톱니바퀴(설정)**를 열고 **설치 위치**를 다른 드라이브로 바꾼 뒤 설치하세요.
{: .prompt-info }

## 파트 2. 첫 프로젝트 만들기

### 2-1. 새 프로젝트 만들기

1. 허브 왼쪽 메뉴 **프로젝트**에서 **새 프로젝트**를 눌러요.
2. 템플릿 목록에서 렌더 파이프라인이 **빌트인(Built-In)**인 **3D 템플릿**을 골라요.
3. **프로젝트 이름**과 저장 위치를 입력해요. 이 연재에서는 이름을 `MMORPG-Part3`로 했어요.
4. **프로젝트 생성**을 누르면 에디터가 열려요. 처음에는 준비 작업 때문에 몇 분 걸릴 수 있어요.

> **버전 차이: 템플릿 목록**
> 템플릿 목록에는 렌더 파이프라인이 **유니버설(URP)**이나 **고해상도(HDRP)**인 템플릿도 있어요. 요즘 유니티는 새 프로젝트에 URP를 권해요. 하지만 이번 연재는 엔진의 기본 기능을 배우는 게 목적이라, 설정이 단순한 **빌트인** 렌더 파이프라인으로 진행해요. 렌더 파이프라인은 "화면을 그리는 방식"이라서 나중에 바꿀 수도 있어요.
{: .prompt-warning }

### 2-2. 프로젝트 폴더 구조

프로젝트를 만들면 지정한 위치에 아래 폴더들이 생겨요. 에디터를 연 상태에서 실제 폴더를 열어 보면 이렇게 보여요.

```text
MMORPG-Part3/
├── Assets/            ← 우리가 만드는 모든 것(씬, 스크립트, 그림, 소리)
├── Packages/          ← 프로젝트가 쓰는 패키지 목록 (manifest.json)
├── ProjectSettings/   ← 프로젝트 설정 (입력, 물리, 에디터 버전 등)
├── UserSettings/      ← 내 PC에서만 쓰는 에디터 설정
├── Library/           ← 에디터가 자동으로 만드는 캐시 (용량 큼)
├── Logs/              ← 로그 파일
├── Temp/              ← 에디터가 켜져 있는 동안만 생기는 임시 폴더
├── MMORPG-Part3.sln   ← Visual Studio 솔루션 (자동 생성)
└── *.csproj           ← C# 프로젝트 파일 (자동 생성)
```
{: file="프로젝트 폴더" }

이 중에서 **진짜 중요한 건 `Assets`, `Packages`, `ProjectSettings` 세 폴더**예요. 나머지는 에디터가 언제든 다시 만들어요. 그래서 `Library` 폴더를 지워도 프로젝트는 망가지지 않아요. 다음에 열 때 다시 만드느라 시간이 조금 걸릴 뿐이에요.

`ProjectSettings/ProjectVersion.txt` 파일을 열어 보면 이 프로젝트를 만든 에디터 버전이 적혀 있어요. 허브는 이 파일을 보고 어떤 에디터로 열지 정해요.

```text
m_EditorVersion: 6000.7.0f1
m_EditorVersionWithRevision: 6000.7.0f1 (ea2b73bb28cf)
```
{: file="ProjectSettings/ProjectVersion.txt" }

> **Git으로 관리한다면**
> `Library`, `Temp`, `Logs`, `UserSettings` 폴더와 `.sln`, `.csproj` 파일은 올리지 않아요. 수 GB가 되기도 하고 PC마다 내용이 달라요. 유니티용 `.gitignore`를 프로젝트에 넣어 두면 알아서 빠져요. 이 연재의 실습 저장소에 쓰는 `.gitignore`는 마지막의 실습 코드 링크에서 볼 수 있어요.
{: .prompt-tip }

## 파트 3. 에디터 둘러보기

### 3-1. 에디터의 기본 화면

프로젝트를 처음 열면 아래 화면이 나와요. 번호를 붙인 곳이 앞으로 계속 쓸 창들이에요.

![유니티 에디터 기본 레이아웃](/assets/img/posts/unity-basics/1-02-editor-default.webp)
_처음 열었을 때의 기본(Default) 레이아웃이에요. 탭으로 겹쳐 있는 창(2번 Game, 6번 Console)도 있어요. Packages 아래 목록은 고른 템플릿에 따라 조금 다를 수 있어요._

1. **Scene(씬) 창**: 게임 세상을 만드는 작업대예요. 물체를 놓고, 움직이고, 돌려 보는 곳이에요.
2. **Game(게임) 창**: 플레이어가 실제로 보게 될 화면이에요. 씬에 있는 **카메라**가 비추는 모습이 나와요.
3. **Hierarchy(하이어라키) 창**: 지금 씬에 들어 있는 물체 목록이에요. 처음에는 카메라(Main Camera)와 조명(Directional Light)이 들어 있어요.
4. **Inspector(인스펙터) 창**: 선택한 물체의 자세한 정보와 설정이에요. 위치, 크기, 붙어 있는 기능들을 여기서 바꿔요.
5. **Project(프로젝트) 창**: `Assets` 폴더 안의 파일들이에요. 스크립트, 그림, 소리 같은 재료를 관리해요.
6. **Console(콘솔) 창**: 로그와 오류 메시지가 나오는 곳이에요. 코드가 잘 도는지 확인할 때 가장 많이 봐요.
7. **플레이 버튼**: 왼쪽부터 실행(Play), 일시 정지(Pause), 한 프레임씩 진행(Step)이에요.
8. **Layout 메뉴**: 창 배치를 바꾸거나 저장해요.

> **버전 차이: Input Manager 안내 줄**
> 에디터 아래쪽에 노란 안내가 보일 수 있어요.
> ![Input Manager 안내](/assets/img/posts/unity-basics/1-03-input-manager-notice.webp)
> 키보드, 마우스 입력을 받는 예전 방식인 **Input Manager**가 앞으로 없어질 예정이니, 새 방식인 **Input System 패키지**를 쓰라는 안내예요. 지금은 예전 방식도 그대로 동작해요. 입력을 다룰 때 두 방식을 같이 살펴볼게요.
{: .prompt-warning }

### 3-2. 레이아웃 바꾸기: 2 by 3

기본 레이아웃은 Hierarchy, Project, Inspector가 화면 양 끝과 아래에 흩어져 있어요. 유니티 작업은 **Project 창에서 파일을 끌어 Hierarchy나 Inspector에 놓는 일**이 아주 많아서, 이 셋이 붙어 있으면 훨씬 편해요.

오른쪽 위 **Layout** 메뉴를 열고 **2 by 3**을 고르면 아래처럼 바뀌어요.

![2 by 3 레이아웃](/assets/img/posts/unity-basics/1-04-layout-2by3.webp)
_왼쪽에 Scene(1)과 Game(2)이 위아래로, 오른쪽에 Hierarchy(3), Project(4), Inspector(5)가 나란히 놓여요. Layout 메뉴(6)에는 지금 레이아웃 이름이 보여요._

- **Scene과 Game을 동시에 볼 수 있어요.** 씬에서 물체를 옮기면 게임 화면에서 어떻게 보이는지 바로 확인돼요.
- **Hierarchy, Project, Inspector가 붙어 있어요.** 끌어다 놓는 거리가 짧아져요.
- 창 탭을 끌어서 원하는 곳에 붙일 수도 있어요. 마음에 드는 배치가 생기면 **Layout → Save Layout**으로 이름을 붙여 저장해 두세요.

> **레이아웃이 엉망이 됐을 때**
> 창을 옮기다 꼬였으면 **Layout** 메뉴에서 **Default**나 **2 by 3**을 다시 고르면 원래대로 돌아와요. 메뉴 막대의 **Window → Layouts**에도 같은 메뉴가 있어요.
{: .prompt-tip }

## 파트 4. Console에 Hello Unity 찍기

새 언어를 배우면 화면에 `Hello World`부터 찍어 보죠. 유니티에서도 똑같이 해 볼게요. 순서는 **물체 만들기 → 스크립트 만들기 → 물체에 스크립트 붙이기 → 실행**이에요.

### 4-1. 빈 게임 오브젝트 만들기

씬에 놓이는 모든 것을 **게임 오브젝트(GameObject)**라고 해요. 카메라도, 조명도, 나중에 만들 캐릭터도 전부 게임 오브젝트예요.

1. **Hierarchy** 창의 빈 곳을 오른쪽 클릭해요.
2. **Create Empty**를 눌러요. (단축키 `Ctrl + Shift + N`)
3. 새로 생긴 `GameObject`의 이름을 `HelloObject`로 바꿔요. 선택한 상태에서 `F2`를 누르면 이름을 바꿀 수 있어요.

![빈 게임 오브젝트를 만든 모습](/assets/img/posts/unity-basics/1-05-create-empty.webp)
_씬 이름 옆에 `*`(1)가 붙었어요. 저장하지 않은 변경이 있다는 뜻이에요. 새로 만든 HelloObject(2)를 선택하면 Inspector에 Transform(3)만 보여요._

**빈** 게임 오브젝트는 아무 기능 없이 **Transform** 하나만 가진 물체예요. Transform은 위치(Position), 회전(Rotation), 크기(Scale)를 담고 있어서 모든 게임 오브젝트가 반드시 하나씩 가지고 있어요. 눈에 보이는 모양도 없어서 화면에는 아무것도 안 나와요. 이렇게 **기능을 붙이기 위한 빈 그릇**으로 자주 써요.

### 4-2. C# 스크립트 만들기

1. **Project** 창에서 `Assets` 폴더를 오른쪽 클릭하고 **Create → Folder**로 `Scripts` 폴더를 만들어요. (파일이 많아져도 찾기 쉽게 종류별로 폴더를 나눠 두는 습관을 들여요.)
2. `Scripts` 폴더를 오른쪽 클릭하고 **Create → Scripting → MonoBehaviour Script**를 눌러요.
3. 이름을 `HelloUnity`로 입력하고 `Enter`를 눌러요.

> **버전 차이: 스크립트 만드는 메뉴**
> 예전 버전에서는 **Create → C# Script**였는데, Unity 6부터는 **Create → Scripting → MonoBehaviour Script**로 바뀌었어요. 만들어지는 파일은 똑같은 C# 스크립트예요.
{: .prompt-warning }

> **이름은 처음에 정확히!**
> 스크립트를 만들 때 입력한 이름이 **파일 이름**이자 **클래스 이름**이 돼요. 유니티는 파일 이름과 클래스 이름이 같아야 그 스크립트를 물체에 붙일 수 있어요. 나중에 파일 이름만 바꾸면 둘이 달라져서 오류가 나니, 이름을 바꿀 때는 코드 안의 클래스 이름도 같이 바꿔야 해요.
{: .prompt-danger }

만들어진 스크립트를 더블클릭하면 Visual Studio가 열리고, 아래 기본 코드가 들어 있어요. (긴 영어 주석은 보기 좋게 두 줄로 나눴어요.)

```csharp
using UnityEngine;

public class HelloUnity : MonoBehaviour
{
    // Start is called once before the first execution of Update
    // after the MonoBehaviour is created
    void Start()
    {

    }

    // Update is called once per frame
    void Update()
    {

    }
}
```
{: file="Assets/Scripts/HelloUnity.cs (처음 만들었을 때)" }

- **`MonoBehaviour`**: 이 클래스를 상속해야 게임 오브젝트에 붙일 수 있는 스크립트가 돼요.
- **`Start()`**: 게임이 시작되고 이 스크립트가 처음 동작할 때 **한 번** 불려요. 준비 작업을 여기에 써요.
- **`Update()`**: 게임이 돌아가는 동안 **화면이 한 번 그려질 때마다(매 프레임)** 불려요. 1초에 수십 번 불리니까 계속 확인해야 하는 일을 여기에 써요.

`Start`와 `Update`는 우리가 직접 부르지 않아요. **유니티가 알맞은 때에 알아서 불러 줘요.** 이런 함수를 유니티의 **이벤트 함수**라고 해요.

### 4-3. Hello Unity 코드 쓰기

코드를 아래처럼 바꾸고 `Ctrl + S`로 저장해요. 이번에는 `Update`가 필요 없어서 지웠어요.

```csharp
using UnityEngine;

public class HelloUnity : MonoBehaviour
{
    void Start()
    {
        Debug.Log("Hello Unity");
    }
}
```
{: file="Assets/Scripts/HelloUnity.cs" }

- **`Debug.Log("...")`**: 괄호 안의 내용을 **Console 창**에 한 줄 찍어요. C# 콘솔 프로그램의 `Console.WriteLine`과 비슷한 역할이에요.

Visual Studio에서 저장하고 유니티로 돌아오면, 유니티가 코드를 다시 컴파일해요. Project 창에서 `HelloUnity`를 선택하면 Inspector에서 코드 내용을 미리 볼 수 있어요.

![스크립트를 선택했을 때 Inspector](/assets/img/posts/unity-basics/1-06-script-inspector.webp)
_스크립트 파일을 선택하면 Inspector에 코드가 그대로 보여요. 여기서 코드가 제대로 저장됐는지 확인할 수 있어요._

> **Visual Studio가 안 열리거나 자동 완성이 안 될 때**
> 메뉴 막대의 **Edit → Preferences → External Tools**에서 **External Script Editor**가 Visual Studio로 되어 있는지 확인하세요. 여기서 **Regenerate project files**를 누르면 `.sln`, `.csproj` 파일을 다시 만들어 줘요.
{: .prompt-tip }

### 4-4. 게임 오브젝트에 스크립트 붙이기

스크립트 파일은 만들기만 해서는 아무 일도 안 해요. **게임 오브젝트에 붙여야** 동작해요.

1. Project 창의 `HelloUnity` 스크립트를 끌어서 Hierarchy의 `HelloObject` 위에 놓아요.
2. `HelloObject`를 선택하면 Inspector에 **Hello Unity (Script)**가 추가된 게 보여요.

Inspector 아래쪽 **Add Component** 버튼을 누르고 `HelloUnity`를 검색해서 붙여도 결과는 같아요.

![스크립트를 붙인 뒤 Inspector](/assets/img/posts/unity-basics/1-07-component-attached.webp)
_Transform 아래에 Hello Unity (Script)(1)가 붙었어요. Hierarchy의 HelloObject 아이콘(2)도 스크립트 모양으로 바뀌었어요._

게임 오브젝트에 붙어서 기능을 더해 주는 부품을 **컴포넌트(Component)**라고 해요. Transform도 컴포넌트이고, 우리가 만든 스크립트도 붙이는 순간 컴포넌트가 돼요. **게임 오브젝트 = 빈 그릇, 컴포넌트 = 그릇에 넣는 기능**이라고 생각하면 돼요. 이 구조는 다음 편에서 자세히 다뤄요.

### 4-5. 실행해서 확인하기

1. **Console** 창을 열어요. (단축키 `Ctrl + Shift + C`. 2 by 3 레이아웃에는 Console이 없어서, 열린 창의 탭을 끌어 Project 창 옆에 붙여 두면 편해요.)
2. 위쪽 가운데의 **▶ Play** 버튼을 눌러요. (단축키 `Ctrl + P`)

![플레이 중인 에디터와 Console](/assets/img/posts/unity-basics/1-08-play-console.webp)
_플레이 중에는 ▶ 버튼이 ■ 정지 버튼(1)으로 바뀌어요. Console(2)과 맨 아래 상태 표시줄(3)에 Hello Unity가 찍혔어요._

![Console 확대](/assets/img/posts/unity-basics/1-09-console-zoom.webp)
_Console 창을 확대한 모습이에요._

```text
[15:19:51] Hello Unity
UnityEngine.Debug:Log (object)
```
{: file="Console 출력" }

- 첫 줄의 `[15:19:51]`은 로그가 찍힌 시각이고, 그 뒤가 우리가 넘긴 문자열이에요.
- 둘째 줄은 이 로그가 **어디서 불렸는지** 알려 줘요. 로그를 더블클릭하면 그 코드 줄로 바로 이동해요.
- `Start`는 한 번만 불리니까 로그도 한 줄만 찍혀요.

확인했으면 ■ 버튼을 다시 눌러 플레이를 끝내요.

> **플레이 중에 바꾼 값은 사라져요!**
> 플레이 중에 Inspector에서 값을 바꾸거나 물체를 옮기면, **플레이를 끝내는 순간 전부 원래대로 돌아가요.** 초보 때 가장 많이 겪는 실수예요. 플레이 중이라는 걸 잘 알아보도록 **Edit → Preferences → Colors**의 **Playmode tint** 색을 눈에 띄는 색으로 바꿔 두면 좋아요. 플레이 중에는 에디터 전체가 그 색으로 물들어요.
{: .prompt-danger }

## 파트 5. 씬 저장하기

### 5-1. 씬이란

**씬(Scene)**은 게임의 한 장면을 담은 파일이에요. 타이틀 화면, 마을, 던전처럼 장면마다 씬을 하나씩 만들고, 게임은 씬을 바꿔 가며 진행돼요. 지금 작업한 내용은 `Assets/Scenes/SampleScene.unity` 씬 파일에 들어가요.

### 5-2. 저장하지 않으면 `*`가 붙어요

씬에 변경이 생기면 **Hierarchy의 씬 이름**과 **창 제목** 뒤에 `*`가 붙어요. `Ctrl + S`로 저장하면 `*`가 사라져요.

![저장 전과 저장 후](/assets/img/posts/unity-basics/1-10-save-before-after.webp)
_저장 전에는 창 제목과 씬 이름에 `*`가 붙어 있고, 저장하면 사라져요._

- **`Ctrl + S` (File → Save)**: 지금 씬을 저장해요.
- **`Ctrl + Shift + S` (File → Save As)**: 다른 이름의 **새 씬 파일**로 저장해요. 원래 씬은 그대로 남아요.

저장하지 않고 에디터를 끄려고 하면 저장할지 묻는 창이 떠요. 그래도 작업 중간중간 `Ctrl + S`를 누르는 습관을 들이는 게 가장 안전해요.

> **스크립트 저장과 씬 저장은 따로예요**
> Visual Studio에서 `Ctrl + S`를 누르는 건 **코드 파일**을 저장하는 거예요. 게임 오브젝트를 만들거나 컴포넌트를 붙인 건 **씬**에 기록되니까 유니티 에디터에서 따로 `Ctrl + S`를 눌러야 해요.
{: .prompt-warning }

## 직접 해 보기

`HelloUnity`에 `Update` 함수를 다시 넣고, 매 프레임 로그를 찍어 보세요.

```csharp
using UnityEngine;

public class HelloUnity : MonoBehaviour
{
    void Start()
    {
        Debug.Log("Hello Unity");
    }

    void Update()
    {
        Debug.Log($"Update: {Time.frameCount}번째 프레임");
    }
}
```
{: file="Assets/Scripts/HelloUnity.cs (직접 해 보기)" }

- **`Time.frameCount`**: 게임이 시작된 뒤 지금까지 그린 프레임 수예요.
- 플레이해 보면 `Start`의 로그는 한 줄, `Update`의 로그는 끝없이 쌓이는 걸 볼 수 있어요. `Update`가 얼마나 자주 불리는지 눈으로 확인하는 실험이에요.
- 확인한 뒤에는 `Update` 로그를 지워 두세요. 매 프레임 로그를 찍으면 에디터가 느려져요.

> **더 해 볼 것**
> - `Update`의 로그를 `Debug.Log("Update")`처럼 매번 같은 내용으로 바꾸고 Console 창 위쪽의 **Collapse**를 켜 보세요. 같은 로그가 한 줄로 합쳐지고 옆에 횟수가 표시돼요.
> - `Debug.LogWarning("...")`과 `Debug.LogError("...")`도 찍어 보세요. 노란색 경고, 빨간색 오류로 구분돼서 나와요.
> - **Clear** 옆 화살표 메뉴의 **Clear on Play**를 켜 두면 플레이할 때마다 이전 로그가 지워져요.
{: .prompt-tip }

## 마무리

### 핵심 요약

- **유니티 허브**는 에디터 버전과 프로젝트를 관리하고, **에디터**는 버전마다 따로 설치해요. 공부용으로는 최신 **LTS**가 기본이에요.
- 프로젝트에서 중요한 폴더는 `Assets`, `Packages`, `ProjectSettings`예요. `Library`는 에디터가 다시 만드는 캐시라서 Git에 올리지 않아요.
- 에디터 창: **Scene**(작업대), **Game**(플레이어 화면), **Hierarchy**(씬의 물체 목록), **Inspector**(선택한 물체 정보), **Project**(파일), **Console**(로그).
- **2 by 3** 레이아웃은 Scene과 Game을 같이 보고, 끌어다 놓는 거리를 줄여 줘요.
- 씬의 모든 물체는 **게임 오브젝트**이고, 기능은 **컴포넌트**로 붙여요. 스크립트도 붙이는 순간 컴포넌트가 돼요.
- `MonoBehaviour`를 상속한 스크립트의 **`Start`는 한 번**, **`Update`는 매 프레임** 유니티가 불러 줘요.
- **`Debug.Log`**로 Console에 로그를 찍어 동작을 확인해요.
- 작업은 **씬**에 저장돼요. `*`가 보이면 `Ctrl + S`.

### 자주 쓰는 단축키

- `Ctrl + P`: 플레이 시작 / 끝내기
- `Ctrl + Shift + P`: 일시 정지
- `Ctrl + S`: 씬 저장, `Ctrl + Shift + S`: 다른 이름으로 저장
- `Ctrl + Shift + C`: Console 창 열기
- `Ctrl + Shift + N`: 빈 게임 오브젝트 만들기
- `F2`: 이름 바꾸기, `Ctrl + D`: 복제, `Ctrl + Z`: 되돌리기
- `F`: Hierarchy에서 선택한 물체로 Scene 창 시점 이동

### 헷갈리기 쉬운 포인트

1. **파일 이름 = 클래스 이름**: 둘이 다르면 스크립트를 게임 오브젝트에 붙일 수 없어요. 이름은 만들 때 정확히 입력해요.
2. **스크립트는 붙여야 동작해요**: Project 창에 파일만 있으면 아무 일도 안 일어나요. 게임 오브젝트에 컴포넌트로 붙여야 `Start`, `Update`가 불려요.
3. **플레이 중 변경은 사라져요**: 플레이 중에 바꾼 값은 플레이를 끝내면 되돌아가요. 값을 바꿀 때는 플레이를 끄고 바꿔요.
4. **코드 저장 ≠ 씬 저장**: Visual Studio의 저장과 유니티 에디터의 씬 저장은 따로예요.
5. **허브의 템플릿 기본값**: 최신 허브는 URP 템플릿을 먼저 권해요. 이 연재처럼 Built-In으로 따라오려면 템플릿을 직접 골라야 해요.
6. **플레이 모드 설정이 예전과 달라요**: 이 프로젝트의 `ProjectSettings/EditorSettings.asset`을 보면 `m_EnterPlayModeOptionsEnabled: 1`, `m_EnterPlayModeOptions: 1`로 되어 있어요. 플레이를 빨리 시작하려고 **도메인 리로드(스크립트 상태 초기화)를 건너뛰는** 설정이에요. 에디터에서는 **Edit → Project Settings → Editor**의 **Enter Play Mode Settings**에서 **When entering Play Mode**가 **Reload Scene only**로 보여요. 그래서 `static` 변수는 플레이를 다시 시작해도 값이 남아 있을 수 있어요. 나중에 `static`을 쓰는 싱글톤을 만들 때 다시 살펴볼게요.

### 실습 코드

이번 편에서 만든 프로젝트는 [Study 저장소의 unity/MMORPG-Part3](https://github.com/jiny798/Study/tree/main/unity/MMORPG-Part3) 폴더에 있어요. 유니티용 `.gitignore`는 [unity/.gitignore](https://github.com/jiny798/Study/blob/main/unity/.gitignore)에서 볼 수 있어요.

설치와 첫 프로젝트, 에디터의 창들, 그리고 첫 스크립트까지 해 봤어요. 다음 편에서는 이번에 잠깐 나온 **게임 오브젝트와 컴포넌트**의 관계를 더 깊이 살펴보고, 여러 곳에서 함께 쓰는 **매니저**를 코드로 만들어 볼게요.
