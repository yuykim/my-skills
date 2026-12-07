---
name: lets-design
description: "Use as the entry point for UI and web design work: creating pages or components, improving an existing interface, refining animation, or reviewing accessibility and usability. Identify the design need and route to the relevant available skills: frontend-design, ui-ux-pro-max, hallmark, emil-design-eng, and web-design-guidelines."
---

**Language:** Converse in Korean. Use English for domain-specific technical terms where standard.

# Let's Design

디자인 요청을 받으면 바로 구현하지 말고, 필요한 디자인 작업을 확인한 뒤 아래 skill 중 필요한 것만 선택해 순서대로 진행한다.

| Skill | 역할 |
|---|---|
| frontend-design | 주제에 맞는 시각적 방향 설정 |
| ui-ux-pro-max | 색상, 타이포그래피, spacing 등 디자인 시스템 구성 |
| hallmark | 흔한 AI 스타일 구성 점검 및 재설계 |
| emil-design-eng | 애니메이션의 easing과 duration 개선 |
| web-design-guidelines | 접근성 및 사용성 점검 |

## 1단계: 요구 파악

상황(새로 제작, 기존 UI 개선, 애니메이션만 수정, 점검만), 대상과 분위기, 제약(기존 디자인 시스템, 프레임워크, 참고 자료)을 파악한다. 사용자가 이미 답한 내용은 다시 묻지 않는다. 빠진 정보가 결과에 영향을 줄 때만 질문하고, 가능하면 질문을 한 번에 최대 3개까지 묶는다.

## 2단계: 사용 가능한 skill 확인

현재 대화에서 skill 목록과 callable tool을 확인한다. 다음 skill이 실제로 노출되어 있으면 해당 skill을 직접 사용한다: `frontend-design`, `ui-ux-pro-max`, `hallmark`, `emil-design-eng`, `web-design-guidelines`.

Codex는 Claude Code의 `~/.claude/skills` 경로를 자동으로 사용한다고 가정하지 않는다. 노출된 skill이나 도구가 없으면 저장소/프로젝트 안의 `.agents/skills/<name>/SKILL.md` 및 `$HOME/.agents/skills/<name>/SKILL.md`를 확인한다. 지침 파일을 읽을 수 있으면 그 지침을 현재 작업에 적용한다. 실행할 수 없는 skill을 실행했다고 말하지 말고, 필요한 경우 사용 가능한 작업 경로와 한계를 간단히 알린다. 승인 없이 skill을 설치하거나 외부 명령을 실행하지 않는다.

## 3단계: 경로 선택

요구에 맞는 최소 경로를 고르고, 각 단계의 목적을 한 줄씩 사용자에게 알린다.

| 상황 | 기본 경로 |
|---|---|
| 새로 제작 | frontend-design → ui-ux-pro-max(기존 디자인 시스템이 없을 때) → 구현 → hallmark audit → emil-design-eng(모션이 있을 때) → web-design-guidelines |
| 참고 사이트를 반영해 새로 제작 | hallmark study → frontend-design → ui-ux-pro-max(필요할 때) → 구현 → hallmark audit → emil-design-eng(필요할 때) → web-design-guidelines |
| 기존 UI가 뻔하거나 완성도가 낮음 | hallmark audit → hallmark redesign(필요할 때) → emil-design-eng(모션이 있을 때) → web-design-guidelines |
| 디자인 시스템만 구성 | ui-ux-pro-max → web-design-guidelines(구현 UI도 함께 점검할 때) |
| 애니메이션만 개선 | emil-design-eng |
| 출시 전 점검만 | hallmark audit → web-design-guidelines |

frontend-design과 hallmark의 build/redesign은 모두 시각적 방향을 정할 수 있으므로 새로 제작할 때는 중복 적용하지 않는다. 새 제작은 frontend-design이 방향을 맡고 hallmark는 audit에 사용한다. 이미 확정된 디자인 시스템이 있으면 ui-ux-pro-max를 생략한다. 정적 UI면 emil-design-eng를 생략한다.

생성 또는 변경 단계가 포함되면, 사용자가 요청 범위를 이미 분명히 승인한 경우 그대로 진행한다. 요청이 불명확하고 경로에 큰 변경이 포함되면, 변경 전에 범위와 경로를 확인한다. 점검만 요청한 경우 수정하지 않는다.

## 4단계: 실행과 점검

- 각 사용 가능한 skill의 `SKILL.md`를 읽고 지침을 따른다. 앞 단계의 결과를 다음 단계에 전달한다.
- UI 코드나 파일을 실제로 바꾸는 작업은 사용자의 요청 범위 안에서 수행한다.
- 점검에서 critical/major 문제가 나오면, 요청 범위에 해당 수정이 포함되지 않은 경우 수정 전에 범위를 확인한다. minor 문제는 요청 범위 내에서 수정하고 변경 사항을 보고한다.
- 사용자가 목록만 원하거나 점검만 요청하면 파일을 수정하지 않는다. 수정 여부와 관계없이 선택한 점검 경로는 끝까지 실행한다.
- `ui-ux-pro-max` 지침의 스크립트 경로를 사용할 수 없으면 설치 디렉터리에서 실제 경로를 찾는다. 찾지 못하면 실행을 가장하지 말고 한계를 알린다.

## 5단계: 마무리

실행한 skill과 순서, 확정한 디자인 방향/시스템의 핵심, 변경한 파일, 남은 점검 항목을 간결하게 보고한다.
