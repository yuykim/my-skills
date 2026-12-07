# my-skills

로컬 agent skill의 원본 저장소. `~/.claude/skills`(Claude Code)와 `~/.agents/skills`(Codex 등)에는 이 폴더를 가리키는 junction만 둔다.

## 새 PC에서 복구

Windows 기준. git, Python 3이 설치돼 있어야 한다.

```powershell
# 1. 클론 (위치는 자유. 스크립트가 자기 위치를 기준으로 동작한다)
git clone https://github.com/yuykim/my-skills.git "D:\PARA\0. Project\Personal\my-skills"
cd "D:\PARA\0. Project\Personal\my-skills"

# 2. 스킬 연결: ~/.claude/skills, ~/.agents/skills 에 junction 생성
powershell -ExecutionPolicy Bypass -File sync-skills.ps1

# 3. Paseo agent profile 복원 (Paseo를 한 번 실행해 ~/.paseo/config.json이 생긴 뒤)
python sync-agents.py apply
# 이후 Paseo 재시작
```

- 2단계 전에 두 설치 폴더에 같은 이름의 실제 폴더가 있으면 지우거나 옮긴다 (sync가 건너뛴다).
- `paseo`, `paseo-*` 스킬과 Claude 플러그인 스킬(`anthropic-skills:`)은 이 리포에 없다. 각 앱이 설치한다.
- `superpowers/`는 [obra/superpowers](https://github.com/obra/superpowers)를 가져와 수정한 사본이다. 원본 git 이력은 포함하지 않는다. (원본 이력 백업: `D:\PARA\0. Project\Personal\superpowers.git-backup`)

## 변경 사항 백업 (git)

GitHub private 리포 `yuykim/my-skills`에 백업한다. 스킬이나 agent profile을 바꾼 뒤 이 폴더에서 실행한다 (cmd, PowerShell, Git Bash 모두 동작):

```
git add .
git commit -m "변경 내용 요약"
git push
```

- agent profile을 Paseo 앱에서 수정했다면 먼저 `python sync-agents.py export`로 md에 반영한 뒤 커밋한다.
- 리포 안에 또 다른 `.git` 폴더를 두지 않는다. 외부 리포에서 가져온 스킬은 `.git`을 지우고 일반 파일로 넣는다. 그대로 두면 내용 없이 링크로만 커밋되어 백업에서 빠진다.
- API key, 토큰 같은 비밀값은 커밋하지 않는다.

## 구조

```
<category>/skills/<skill-name>/SKILL.md
```

| category | skills |
|---|---|
| superpowers | brainstorming, writing-plans, my-team, systematic-debugging, verification-before-completion |
| research | research-scoping, claim-verification, research-conclusion, research-partner |
| design | lets-design, frontend-design, hallmark, ui-ux-pro-max, emil-design-eng, web-design-guidelines |
| documents | docs, docx, pdf, pptx, xlsx, google-workspace, pdf-to-markdown |
| personal | morning, import-memory |
| tools | imagegen, openai-docs, plugin-creator, skill-creator, skill-installer, review-agent, find-skills |
| orca | computer-use, orca-cli, orchestration |

여기서 관리하지 않는 것:
- `paseo`, `paseo-*`: Paseo가 직접 설치·갱신한다 (`.paseo-managed-files.json`).
- `~/.claude/skills/synced`: Claude 앱 동기화 폴더.

## 사용법

스킬 추가·이동·삭제 후 실행:

```powershell
powershell -ExecutionPolicy Bypass -File sync-skills.ps1          # 연결
powershell -ExecutionPolicy Bypass -File sync-skills.ps1 -DryRun  # 미리보기
```

- 새 스킬은 `<category>/skills/<name>/` 아래에 두고 sync를 실행한다.
- 연결 대상은 `skill-targets.json`에서 스킬별로 정한다 (`both` | `claude` | `codex` | `none`, 기본 `both`). Claude 플러그인(`anthropic-skills:`)과 겹치는 스킬은 Claude에 연결하지 않는다.
- 두 설치 폴더에 같은 이름의 실제 폴더가 있으면 sync가 건너뛰고 경고한다. 그 폴더를 여기로 옮긴 뒤 다시 실행한다.
- `npx skills add/update`로 외부 스킬을 설치하면 실제 폴더가 생길 수 있다. 이 경우도 여기로 옮기고 sync한다.
- `sync-skills.ps1`은 UTF-8 BOM으로 저장해야 Windows PowerShell 5.1에서 한글이 깨지지 않는다.

# Paseo agent profiles

`agents/<name>.md` 하나가 Paseo agent profile 하나다. 원본 저장 위치는 `~/.paseo/config.json`의 `daemon.agentProfiles`이고, `sync-agents.py`로 양방향 동기화한다.

```
python sync-agents.py          # 바뀐 쪽을 감지해 자동 동기화
python sync-agents.py status   # 어느 쪽이 바뀌었는지 확인
python sync-agents.py export   # Paseo -> md (강제)
python sync-agents.py apply    # md -> Paseo (강제)
```

- frontmatter에는 설정값(model, modeId 등)을, 본문에는 notes를 쓴다.
- 새 profile은 `id` 없이 md 파일만 만들면 된다. apply할 때 id가 생성된다.
- md 파일을 지우면 apply할 때 해당 profile도 지워진다.
- 양쪽이 모두 바뀌었으면 멈춘다. `export`나 `apply`로 어느 쪽을 우선할지 직접 정한다.
- apply 전에 `~/.paseo/config.json.bak-agents-<시각>`으로 백업한다.
- `Opus-Researcher`는 사용자가 직접 여는 연구 논의 profile이다 (`research-partner` 스킬 사용). Lead가 작업을 맡기지 않는다.
- **Paseo는 실행 중에 config.json을 다시 읽지 않는다.** apply한 뒤에는 Paseo를 재시작해야 반영된다. 재시작 전에 Paseo 앱에서 profile을 수정하면 apply한 내용이 덮어써진다.
