# AGENTS.md

이 리포는 로컬 agent skill과 Paseo agent profile의 원본이자 백업이다. GitHub private 리포 `yuykim/my-skills`에 push해 두고, PC를 새로 세팅할 때 이 리포만으로 복구한다. 자세한 사용법은 `README.md`를 본다.

## 구조

- 스킬: `<category>/skills/<skill-name>/SKILL.md`
- Paseo agent profile: `agents/<name>.md` (`sync-agents.py`로 `~/.paseo/config.json`과 동기화)
- 연결 대상 설정: `skill-targets.json` (`both` | `claude` | `codex` | `none`)
- `~/.claude/skills`, `~/.agents/skills`에는 이 폴더를 가리키는 junction만 둔다. 설치 폴더 쪽을 직접 고치지 않는다.

## 작업 규칙

- 스킬을 추가·이동·삭제했으면 `powershell -ExecutionPolicy Bypass -File sync-skills.ps1`을 실행하고, `README.md`의 구조 표를 함께 고친다.
- agent profile은 `agents/*.md`를 고친 뒤 `python sync-agents.py apply`. 적용하려면 Paseo를 재시작해야 한다.
- `sync-skills.ps1`은 UTF-8 BOM으로 저장한다 (Windows PowerShell 5.1 한글 깨짐 방지).

## Git 규칙

- 변경을 마치면 사용자가 요청한 경우에만 커밋·push한다: `git add . && git commit -m "<요약>" && git push`
- 리포 안에 또 다른 `.git` 폴더를 두지 않는다. 외부 리포(예: `superpowers/`는 obra/superpowers의 수정본)에서 가져온 스킬은 `.git`을 지우고 일반 파일로 넣는다. 그대로 두면 submodule 링크만 커밋되어 내용이 백업되지 않는다.
- 커밋 전 비밀값(API key, 토큰)이 없는지 확인한다.
- `__pycache__/`, `node_modules/` 등은 `.gitignore`로 제외돼 있다.
