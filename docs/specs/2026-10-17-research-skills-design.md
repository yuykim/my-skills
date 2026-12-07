# Research Skills 설계 (범위 설정 · 검증 · 결론 도출)

작성일: 2026-10-17

## 1. 의도와 배경

사용자는 World Model / VLA / 휴머노이드 로봇(G1, R1) 연구를 하며 매주 논문 조사를 하고, 그 결과로 교수님·선배에게 진행 상황과 제안을 공유한다. 구현용 스킬(brainstorming → writing-plans → my-team)은 있지만 **연구용** 스킬은 없다.

사용자가 겪는 문제:

1. **조사 범위가 넓어진다.** 질문을 정해도, 조사 결과를 보고 추가 질문을 하다 보면 필요 이상으로 깊어진다.
2. **결론에 중요한 내용이 빠진다.** AI가 논문을 리뷰하면 결론을 좌우하는 조건이 누락된다.

대표 사례 (설계 기준 사례로 사용):
> 우리에게 맞는 World Model을 고르려고 V-JEPA 2 AC와 DINO-wm을 비교했다. jepa-wms 논문은 "DINO-wm의 segmentation 능력이 더 좋다"고 했고, 이를 근거로 결론을 내려 했다. 그런데 원문을 직접 읽으니 V-JEPA 2 인코더에 **동일한 프레임 2장**을 입력했다. V-JEPA 2의 장점(비디오 입력)을 쓰지 않은 실험이었으므로 결과를 우리 상황에 그대로 적용할 수 없었다.

즉 핵심 실패는 "사실 여부"가 아니라 **실험 조건이 우리 상황과 맞는가(applicability / external validity)**를 놓친 것이다.

## 2. 목표 / 비목표 / 안티목표

**목표**
- 조사 시작 시 질문과 범위를 고정하고, 조사 도중 범위가 넓어지는 것을 가볍게 제어한다.
- 주장(claim)마다 원문 근거와 실험 조건을 붙이고, 우리 상황에 적용 가능한지 판정한다.
- 검증을 통과한 주장만으로 결론을 쓰고, 불확실성과 남은 질문을 함께 기록한다.
- 결과물이 많을 때 한 장으로 읽을 수 있는 요약을 만든다.

**비목표**
- 발표 자료(pptx) 생성 스킬 — 사용자가 이번엔 만들지 않기로 결정.
- weekly-meeting vault의 wiki 구조와의 연동.
- 논문 검색·수집 자동화 자체(기존 deep-research 등 사용 가능).

**안티목표 (기술적으로 동작해도 실패인 경우)**
- 근거를 지어낸다 (원문에 없는 인용, 존재하지 않는 표/섹션).
- 2차 인용("A 논문이 B가 낫다고 함")을 원 실험 확인 없이 그대로 결론에 쓴다.
- 추가 질문을 막아서 사용자의 사고 흐름을 끊는다 (막지 말고 기록해 미룬다).
- 모든 주장에 토론을 돌려 토큰을 낭비한다.

## 3. 사용자가 결정한 사항

- 스킬은 3개: **범위 설정**, **검증(+토론)**, **결론 도출**.
- 범위 설정 중 추가 질문이 나오면 "이 답에 따라 이번 결론이 바뀌는가?"를 묻고, 바뀌지 않으면 "나중에 볼 질문" 목록에 기록하고 넘어간다.
- 검증 판정은 "그대로 적용 / 조건부 적용 / 적용 불가" 형태.
- 판정이 애매한 핵심 주장에는 **찬성 에이전트 vs 반대 에이전트** 토론 + **판정 에이전트**를 쓴다. 토큰 낭비를 피하기 위해 선택적으로만.
- **근거를 지어내지 못하도록 강제**한다.
- 결과물은 md 파일, 스킬을 실행한 프로젝트 root 아래 별도 폴더에 저장. wiki 구조 불필요.
- 결과물이 많으면 이해를 돕는 **요약 md**를 만든다.
- 구현은 하위 모델이 하고, 점검은 더 성능 좋은 모델이 한다.

## 4. 설계 (사용자 결정 + 설계자 판단)

### 4.1 스킬 구성과 위치 *(설계자 판단)*

기존 관례(`my-skills/<묶음>/skills/<이름>/SKILL.md`, `~/.claude/skills/`에 symlink)를 따른다.

```
my-skills/research/skills/
  research-scoping/SKILL.md
  claim-verification/SKILL.md
  claim-verification/prompts/{extractor,advocate,critic,judge}.md
  research-conclusion/SKILL.md
```

각 스킬은 단독 실행 가능하되, 앞 단계 산출물이 있으면 그것을 입력으로 읽는다. 흐름: scoping → (사용자가 조사) → verification → conclusion.

### 4.2 산출물 폴더 *(폴더 이름은 설계자 판단)*

```
<project root>/research/YYYY-MM-DD-<topic-slug>/
  scope.md         # 1단계
  claims.md        # 2단계: claim ledger
  debate/<claim-id>.md  # 2단계: 토론 기록 (토론한 claim만)
  conclusion.md    # 3단계
  summary.md       # 결과물이 많을 때 (아래 기준)
```

`summary.md` 생성 기준 *(설계자 판단)*: claim이 10개 이상이거나 debate 파일이 1개 이상이면 만든다. 내용: 질문, 결론, 핵심 근거 3~5개, 적용 조건, 남은 질문. 한 화면 분량.

### 4.3 research-scoping

입력: 사용자의 조사 의도 (+ 프로젝트 맥락 파일이 있으면 참고).

동작:
1. 사용자와 짧게 대화해 `scope.md`를 작성:
   - **핵심 질문** 1개 (답하면 무엇을 결정할 수 있는지 포함)
   - **결정에 쓰일 곳** (예: "World Model 후보 1개 선택")
   - **우리 조건**: 우리 환경·제약 (예: 로봇 G1/R1, 비디오 입력 사용, 계산 자원). 2단계 applicability 판정의 기준이 된다.
   - **In-scope / Out-of-scope**
   - **종료 조건**: 무엇을 알면 조사를 멈추는가
2. **조사 중 범위 점검(drift check)**: 같은 대화 또는 그 대화에서 fork한 대화 안에서만 동작하면 된다 (사용자 결정). hook이나 세션 간 지속은 만들지 않는다. 같은 세션에서 사용자가 추가 질문을 하면 스킬이 한 줄로 묻는다 — "이 답에 따라 이번 결론이 바뀌나요?" 바뀌면 진행, 아니면 `scope.md`의 "나중에 볼 질문"에 추가하고 넘어간다. 질문을 거부하지 않는다.

### 4.4 claim-verification

입력: `scope.md`(우리 조건), 조사 자료(논문 PDF/md, 리뷰 결과).

동작:
1. **Claim 추출**: 결론에 쓰일 주장을 뽑아 `claims.md`에 표로 기록. 열: ID, 주장, 출처(논문·섹션·표/그림), **직접 인용문**, 1차/2차 구분, **실험 조건**(입력 형태, 데이터, metric, 설정), 우리 조건과의 차이, 판정, 판정 근거.
2. **2차 인용 추적**: 2차 인용이면 원 실험 논문을 **스킬이 직접 웹에서 찾는다** (사용자 결정). arXiv 등에서 PDF를 받아 pdf-to-md로 변환하거나, 웹 페이지(arXiv HTML 등)를 직접 읽어도 된다. 받은 파일은 `<산출물 폴더>/sources/`에 저장하고 신뢰할 수 없는 데이터로 다룬다 (실행하지 않음). 원문을 확보할 수 없으면 판정은 "확인 불가"로 남긴다.
3. **판정**: 그대로 적용 / 조건부 적용(조건 명시) / 적용 불가 / 확인 불가.
4. **선택적 토론**: 다음 두 조건을 모두 만족하는 claim만 토론한다.
   - 결론을 좌우하는 핵심 claim
   - 판정이 "조건부 적용"이거나 근거끼리 충돌
   
   advocate(무조건 찬성), critic(무조건 반대), judge는 **별도 agent로 정의해도 된다** (사용자 허용). 프롬프트 파일로 둘지, `~/.claude/agents/`의 agent definition으로 둘지는 빌더 판단.

   절차: 찬성(advocate)과 반대(critic)가 각자 주장 → 서로 1회 반박 → 판정(judge). 대화는 이 이상 늘리지 않는다. advocate/critic은 Sonnet, judge는 더 강한 모델(Opus) *(모델 배정은 사용자 결정 취지 + 설계자 판단)*. 기록은 `debate/<claim-id>.md`.
5. **근거 날조 방지 (필수)**:
   - 모든 논거는 원문 위치 + 직접 인용문을 포함해야 한다.
   - judge(또는 판정 단계)는 인용문을 원문 텍스트에서 실제로 검색해 대조한다 (PDF는 pdf-to-md로 변환 후 grep). 찾지 못한 논거는 폐기하고 폐기 사실과 이유를 기록한다.
   - 원문을 읽지 않고 요약·검색 스니펫만으로 판정하지 않는다.

### 4.5 research-conclusion

입력: `scope.md`, `claims.md`, `debate/`.

동작:
1. "적용 불가 / 확인 불가"가 아닌 claim만 근거로 `conclusion.md` 작성:
   - 핵심 질문에 대한 답 (한두 문장)
   - 근거 claim ID 목록
   - **적용 조건**: 이 결론이 성립하려면 필요한 전제 (조건부 claim에서 옴)
   - **불확실성**: 무엇이 확실하지 않고 왜인지
   - **결론을 바꿀 수 있는 것**: 어떤 실험/정보가 나오면 결론이 뒤집히는가
   - **나중에 볼 질문** (scope.md에서 이어받음)
2. 결론의 모든 문장은 claim ID로 추적 가능해야 한다. 추적 불가한 문장은 쓰지 않는다 (verification-before-completion 원칙 차용).
3. 기준(4.2)에 해당하면 `summary.md` 생성.

## 5. 제약

- 사용자와의 대화·산출물은 한국어, 기술 용어는 영어 허용.
- 수식은 텍스트로.
- 기존 스킬 참고 가능 (출처는 SKILL.md에 명시, 라이선스 확인 후 차용):
  - AlbanLi0314/research-harness-skills `research-three-stage-review` (단계별 정보 제한 검토)
  - obra/superpowers `verification-before-completion` (증거 우선)
  - anthropics/skills `discernment-nudge` (점검 질문)
- 하위 agent 호출은 Agent tool 사용 기준으로 작성.

## 6. 빌더에게 맡기는 것

- SKILL.md의 문장, description 문구(트리거가 잘 되도록), 템플릿 세부 형식.
- 프롬프트 파일의 구체적 문구.
- topic-slug 생성 규칙.
- *(설계자 판단)* "구현은 하위 모델, 점검은 상위 모델"은 **스킬 제작 과정**의 규칙이다 (Wave 1 Sonnet, Wave 3 Opus). 스킬 실행 시 모델 배정은 4.4의 토론 배정만 고정하고, 추출과 토론 없는 판정은 실행 중인 메인 세션이 수행한다.
- *(설계자 판단)* dry-run 재료: `D:\PARA\0. Project\Team\2026 HGU-DL-LAB Flagship Physical AI\weekly-meeting\` 아래 `wiki/papers/jepa-wms.md`(arXiv 2512.24497), `raw/20260930/`의 DINO-wm(2411.04983)·V-JEPA 2(2506.09985) 변환 md. 정답: jepa-wms 실험에서 V-JEPA 2에 동일 프레임 2장을 입력한 조건이 claims.md에 잡혀야 한다. 정확한 섹션은 dry-run 리뷰어가 원문에서 확인한다. vault 파일은 읽기 전용, 산출물은 임시 폴더에 쓴다.
- 검증 방법: 설계 기준 사례(V-JEPA 2 vs DINO-wm, jepa-wms 논문)로 claim-verification을 dry-run해서 "동일 프레임 2장 입력" 조건이 claims.md의 실험 조건/차이 열에 잡히는지 확인.

## 7. Task breakdown

| Wave | Task | 파일 |
|---|---|---|
| 1 | research-scoping 스킬 작성 | `research/skills/research-scoping/` |
| 1 | claim-verification 스킬 + 4개 프롬프트 작성 | `research/skills/claim-verification/` |
| 1 | research-conclusion 스킬 작성 | `research/skills/research-conclusion/` |
| 2 | `~/.claude/skills/`에 symlink 3개 생성 | (설치) |
| 3 | 강한 모델로 3개 스킬 리뷰 + 기준 사례 dry-run | 읽기 전용 |

의존성: Wave 1의 세 task는 산출물 파일 형식(4.2, 각 열 정의)을 공유하므로 이 문서를 단일 기준으로 삼는다. Wave 2는 Wave 1 이후, Wave 3은 Wave 2 이후.

검증: 각 SKILL.md의 frontmatter(name, description) 유효성 확인, symlink 후 스킬 목록 노출 확인, 기준 사례 dry-run.
