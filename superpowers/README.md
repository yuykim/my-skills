# superpowers (yuykim custom)

Fork of [obra/superpowers](https://github.com/obra/superpowers), trimmed to one workflow:

```
러프한 설명 → brainstorming → (규모가 크면) writing-plans → my-team (wave 단위 병렬 구현)
```

| skill | 역할 |
|---|---|
| brainstorming | 러프한 설명을 질문으로 구체화. design + task breakdown(wave) 작성 |
| writing-plans | 큰 작업만. task별 파일·interface·wave를 정한 plan 작성 |
| my-team | Paseo worker에게 wave 단위로 병렬 위임 |
| verification-before-completion | 완료 전 검증. 남은 usage에 따라 depth 조절 |
| systematic-debugging | 어려운 bug에만 사용 |

## 설치

각 skill 폴더를 `~/.agents/skills/` (Codex)와 `~/.claude/skills/` (Claude Code)에 링크한다.

## Upstream

```
git remote add upstream https://github.com/obra/superpowers.git
git fetch upstream && git merge upstream/main
```
