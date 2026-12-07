---
name: research-scoping
description: "Use when the user is starting a research investigation - comparing papers/methods, deciding between approaches, or doing a literature review - and the question or scope isn't pinned down yet. Triggers on phrases like 조사 시작, 리서치 범위, 뭐부터 봐야 할지, 비교해보려는데, or a vague '~에 대해 알아보고 싶다' research request. First step of the research-scoping → claim-verification → research-conclusion workflow."
---

**Language:** Converse with your human partner in Korean. Domain-specific
technical terms may stay in English. Equations and formulas are written as
plain text, not LaTeX/math markup.

# Research Scoping

조사를 시작하기 전에 질문과 범위를 고정한다. 범위를 고정하지 않으면 추가
질문을 따라가다 필요 이상으로 깊어지고, 결론에 어떤 조건이 중요했는지도
흐려진다. 이 스킬은 `scope.md` 하나를 만들고, 조사 도중 범위가 흔들릴
때마다 가볍게 점검한다.

이 스킬은 research-scoping → claim-verification → research-conclusion
3단계 워크플로우의 1단계다. 각 단계는 단독으로도 실행 가능하지만, 뒤 단계는
앞 단계의 산출물(`scope.md`)을 읽어서 쓴다.

## 언제 쓰는가

- 사용자가 논문/방법을 비교하거나 무언가를 결정하기 위해 조사를 시작하려 할 때.
- 질문이 아직 느슨하거나("~에 대해 알아보고 싶다"), 범위가 안 정해졌을 때.
- 이미 조사 중인데 범위가 넓어지고 있다고 느낄 때(이 경우 drift check만 적용).

## 1단계: scope.md 작성

사용자와 짧게 대화해서 다음 항목을 채운다. 설문지처럼 한 번에 묻지 말고,
브레인스토밍처럼 한 번에 한 질문씩, 사용자가 이미 말한 내용은 다시 묻지 않는다.

- **핵심 질문**: 1개. 열려 있는 질문이 아니라, 답하면 바로 결정을 내릴 수
  있는 형태로 좁힌다. ("World Model을 더 알아보고 싶다" → "G1/R1 로봇의
  manipulation task에 V-JEPA 2 AC와 DINO-wm 중 어느 것을 쓸 것인가?")
- **결정에 쓰일 곳**: 이 조사 결과로 무엇을 결정하는가. (예: "World Model
  후보 1개 선택", "다음 실험에 쓸 아키텍처 확정")
- **우리 조건**: 조사 결과를 우리 상황에 적용할 수 있는지 판단할 기준이 되는
  환경·제약. 로봇/센서/입력 형태, 보유 데이터, 계산 자원, 이미 정해진 제약
  등 구체적으로 적는다. 이 항목은 다음 단계인 claim-verification 스킬에서
  "그대로 적용 / 조건부 적용 / 적용 불가"를 판정하는 기준으로 그대로
  쓰이므로, 추상적인 표현("성능이 좋아야 한다") 대신 검증 가능한 조건으로
  적는다. (예: "입력은 비디오 2초 분량, 동일 프레임 반복 아님", "RTX 4090
  1대, inference latency 100ms 이내")
- **In-scope / Out-of-scope**: 이번 조사가 다루는 것과 다루지 않는 것을
  나눠 적는다. Out-of-scope는 "나중에 볼 질문"과 다르다 — out-of-scope는
  이번 핵심 질문과 관련 없어서 처음부터 안 보는 것이고, "나중에 볼 질문"은
  관련 있지만 이번 결론을 바꾸지 않아서 미룬 것이다.
- **종료 조건**: 무엇을 알게 되면 조사를 멈추는가. ("두 모델의 segmentation
  성능 차이가 우리가 쓰는 입력 조건에서도 유지되는지 확인되면 종료")

### 산출물

경로: `<project root>/research/YYYY-MM-DD-<topic-slug>/scope.md`

- `YYYY-MM-DD`는 스킬 실행일(오늘 날짜).
- `<topic-slug>`는 핵심 질문을 영문 kebab-case 3~5단어로 요약한다. 소문자,
  공백은 하이픈, 특수문자 제거. 고유 모델/논문명은 원형 유지. (예: 핵심
  질문이 "G1/R1에 V-JEPA 2 AC와 DINO-wm 중 뭘 쓸까"라면
  `vjepa2-vs-dinowm-world-model`.)
- 같은 날 같은 slug 폴더가 이미 있으면 새 폴더를 만들지 말고 기존
  `scope.md`를 이어서 쓴다(사용자에게 먼저 확인).

### 템플릿

```markdown
# <핵심 질문>

- 생성일: YYYY-MM-DD

## 핵심 질문

<질문. 답하면 바로 결정할 수 있는 형태로.>

## 결정에 쓰일 곳

<이 조사 결과로 무엇을 결정하는가>

## 우리 조건

<조사 결과를 우리 상황에 적용할 수 있는지 판단하는 기준. claim-verification
단계의 applicability 판정에 그대로 쓰인다. 구체적·검증 가능하게.>

- 조건 1
- 조건 2

## In-scope

- 항목

## Out-of-scope

- 항목 (왜 제외했는지 한 줄)

## 종료 조건

<무엇을 알면 조사를 멈추는가>

## 나중에 볼 질문

<drift check에서 "이번 결론을 바꾸지 않는다"고 판단된 질문을 여기 쌓는다.
처음엔 빈 상태로 둔다.>

- (아직 없음)
```

작성 후 사용자에게 전체를 보여주고, 특히 "우리 조건"과 "핵심 질문"이
맞는지 확인받는다. 이 둘은 뒤 단계 전체에 영향을 준다.

## 2단계: Drift check (조사 중 범위 점검)

scope.md를 쓴 뒤, 같은 대화(또는 그 대화에서 fork된 대화) 안에서 사용자가
조사 결과를 보고 추가 질문을 할 때마다 적용한다. 세션을 넘어가는 지속성이나
hook은 만들지 않는다 — 대화가 끝나면 이 점검도 끝난다.

사용자가 추가 질문을 하면, 답하기 전에 한 줄로 묻는다:

> "이 답에 따라 이번 결론이 바뀌나요?"

- **바뀐다** → 핵심 질문이나 우리 조건에 영향이 있다는 뜻이므로, 평소처럼
  조사해서 답한다. 필요하면 scope.md의 핵심 질문/우리 조건을 갱신할지
  사용자에게 확인한다.
- **바뀌지 않는다** (또는 사용자가 "아니, 그냥 궁금해서"라고 답함) →
  scope.md의 "나중에 볼 질문"에 한 줄로 추가하고, 그래도 질문에는
  답한다. 조사를 막지 않는다.
- **애매하다** → 사용자에게 판단을 맡긴다. 짧게 이유를 들어 추천은 하되
  결정은 사용자가 한다.

이 점검은 질문을 거부하는 장치가 아니라 기록하는 장치다. 모든 추가 질문에는
답하고, 다만 이번 결론에 꼭 필요한 것인지만 분류해 둔다. 매 질문마다
한 줄로 가볍게 하고, 토론으로 늘리지 않는다.

## 다음 단계로

scope.md가 준비되면 사용자가 직접 조사(논문 읽기, 자료 수집)를 진행한다.
주장의 근거와 적용 가능성을 검증할 준비가 되면 `claim-verification`
스킬로 넘어간다. 그 스킬은 이 scope.md의 "우리 조건"을 applicability
판정 기준으로 읽어간다.

## 출처

설계 문서: `docs/specs/2026-10-17-research-skills-design.md` 4.3절. drift check 질문("이 답에 따라 이번 결론이 바뀌나요?")은 사용자 결정 사항이다.
