"""Paseo agent profile <-> my-skills/agents/*.md 양방향 동기화.

  python sync-agents.py           # 바뀐 쪽을 감지해 자동 동기화
  python sync-agents.py status    # 어느 쪽이 바뀌었는지만 확인
  python sync-agents.py export    # config.json -> agents/*.md (강제)
  python sync-agents.py apply     # agents/*.md -> config.json (강제)

파일 형식 (agents/<name>.md):
  ---
  name: Opus-Lead
  provider: claude
  ...
  ---
  <notes 본문>

- id가 없는 새 파일은 apply 시 id를 새로 만든다.
- md 파일을 지우면 apply 시 해당 profile도 지워진다.
- 양쪽이 모두 바뀌었으면 멈춘다. export 또는 apply로 방향을 직접 정한다.
- apply 전에 config.json을 ~/.paseo/config.json.bak-agents-<시각> 으로 백업한다.
"""

import hashlib
import json
import random
import re
import shutil
import string
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AGENTS_DIR = ROOT / "agents"
STATE_FILE = AGENTS_DIR / ".last-sync.json"
CONFIG = Path.home() / ".paseo" / "config.json"

FIELD_ORDER = ["name", "id", "provider", "model", "modeId", "thinkingOptionId", "icon", "color"]


def load_config():
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def save_config(cfg):
    stamp = time.strftime("%Y%m%d-%H%M%S")
    shutil.copy2(CONFIG, CONFIG.with_name(f"config.json.bak-agents-{stamp}"))
    tmp = CONFIG.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(CONFIG)


def digest(profiles):
    return hashlib.sha256(json.dumps(profiles, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def safe_filename(name):
    return re.sub(r'[<>:"/\\|?*]', "_", name).strip() or "unnamed"


def to_md(p):
    keys = [k for k in FIELD_ORDER if k in p] + sorted(k for k in p if k not in FIELD_ORDER and k != "notes")
    lines = ["---"]
    for k in keys:
        v = p[k]
        lines.append(f"{k}: {v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}")
    lines.append("---")
    body = p.get("notes", "")
    # 파일 끝 줄바꿈 1개는 형식용이고 from_md에서 1개만 제거한다.
    return "\n".join(lines) + "\n" + body + ("\n" if body else "")


def from_md(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n?(.*)\Z", text, re.S)
    if not m:
        raise SystemExit(f"형식 오류 (frontmatter 없음): {path.name}")
    p = {}
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        k, sep, v = line.partition(":")
        if not sep:
            raise SystemExit(f"형식 오류: {path.name}: {line!r}")
        v = v.strip()
        if v[:1] in "{[" or v in ("true", "false", "null"):
            v = json.loads(v)
        p[k.strip()] = v
    if "name" not in p:
        raise SystemExit(f"name 없음: {path.name}")
    notes = m.group(2)
    if notes.endswith("\n"):
        notes = notes[:-1]
    if notes:
        p["notes"] = notes
    return p


def read_md_profiles():
    files = sorted(AGENTS_DIR.glob("*.md"))
    order = {}
    if STATE_FILE.exists():
        order = {pid: i for i, pid in enumerate(json.loads(STATE_FILE.read_text(encoding="utf-8")).get("order", []))}
    profiles = [from_md(f) for f in files]
    # 기존 순서 유지, 새 profile은 뒤에
    profiles.sort(key=lambda p: order.get(p.get("id"), len(order)))
    names = [p["name"] for p in profiles]
    dup = {n for n in names if names.count(n) > 1}
    if dup:
        raise SystemExit(f"중복 name: {dup}")
    return profiles


def normalize(p):
    """config에 쓰는 형태와 같은 key 순서로 맞춘다 (hash 비교용)."""
    keys = ["id", "name", "icon", "color", "provider", "model", "modeId", "thinkingOptionId"]
    out = {k: p[k] for k in keys if k in p}
    out.update({k: v for k, v in p.items() if k not in keys and k != "notes"})
    if "notes" in p:
        out["notes"] = p["notes"]
    return out


def new_id():
    rnd = lambda n: "".join(random.choices(string.ascii_lowercase + string.digits, k=n))
    return f"agent_profile_{rnd(8)}_{rnd(11)}"


def write_state(profiles):
    STATE_FILE.write_text(
        json.dumps({"hash": digest(profiles), "order": [p["id"] for p in profiles]}, indent=2) + "\n",
        encoding="utf-8",
    )


def do_export(cfg_profiles):
    AGENTS_DIR.mkdir(exist_ok=True)
    keep = set()
    for p in cfg_profiles:
        f = AGENTS_DIR / f"{safe_filename(p['name'])}.md"
        f.write_text(to_md(p), encoding="utf-8", newline="\n")
        keep.add(f.name)
    for f in AGENTS_DIR.glob("*.md"):
        if f.name not in keep:
            f.unlink()
            print(f"  삭제 {f.name}")
    write_state(cfg_profiles)
    print(f"export 완료: config.json -> agents/ ({len(cfg_profiles)}개)")


def do_apply(cfg):
    profiles = []
    for p in read_md_profiles():
        if not p.get("id"):
            p["id"] = new_id()
            print(f"  새 profile: {p['name']} ({p['id']})")
        profiles.append(normalize(p))
    cfg["daemon"]["agentProfiles"] = profiles
    save_config(cfg)
    do_export(profiles)  # 새 id를 md에 반영하고 state 갱신
    print("apply 완료: agents/ -> config.json")
    print("Paseo 앱에 바로 반영되지 않으면 Paseo를 재시작하세요.")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sync"
    cfg = load_config()
    cfg_profiles = cfg["daemon"].get("agentProfiles", [])

    if cmd == "export":
        return do_export(cfg_profiles)
    if cmd == "apply":
        return do_apply(cfg)
    if cmd not in ("sync", "status"):
        raise SystemExit(__doc__)

    if not STATE_FILE.exists():
        print("첫 실행: config.json 기준으로 export합니다.")
        return do_export(cfg_profiles)

    last = json.loads(STATE_FILE.read_text(encoding="utf-8"))["hash"]
    md_profiles = [normalize(p) for p in read_md_profiles()]
    cfg_changed = digest(cfg_profiles) != last
    md_changed = digest(md_profiles) != last

    if cmd == "status":
        print(f"config.json 변경: {'예' if cfg_changed else '아니오'}")
        print(f"agents/*.md 변경: {'예' if md_changed else '아니오'}")
        return
    if cfg_changed and md_changed:
        raise SystemExit("양쪽 모두 바뀌었습니다. 'export'(Paseo 쪽 우선) 또는 'apply'(md 쪽 우선)를 직접 실행하세요.")
    if cfg_changed:
        return do_export(cfg_profiles)
    if md_changed:
        return do_apply(cfg)
    print("변경 없음")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
