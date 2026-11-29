"""릴리스 도우미.

  python tools/release.py 2.0.3     VS Code 작업 "릴리스": 확인 → 검사 → 태그 v2.0.3 push
  python tools/release.py --ci      GitHub Actions 전용: module.json 채우고 module.zip 만들기

태그가 올라가면 .github/workflows/release.yml 이 릴리스를 만듭니다.
module.zip 에는 module.json, lang/ko.json, LICENSE, README.md 만 들어갑니다.
"""
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ["module.json", "lang/ko.json", "LICENSE", "README.md"]
VER = re.compile(r"^\d+\.\d+\.\d+$")


def stop(msg):
    print(f"[중단] {msg}")
    sys.exit(1)


def git(*args):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def parse(v):
    v = v[1:] if v.startswith("v") else v
    return tuple(int(x) for x in v.split(".")) if VER.match(v) else None


def newest(tags, skip=None):
    vs = [parse(t) for t in tags if t != skip]
    vs = [v for v in vs if v]
    return max(vs) if vs else None


def default_branch():
    code, out, _ = git("symbolic-ref", "--short", "refs/remotes/origin/HEAD")
    return out.split("/", 1)[1] if code == 0 and "/" in out else "main"


def local(version):
    version = version.strip().lstrip("v")
    if not VER.match(version):
        stop(f"버전은 숫자.숫자.숫자 로 적어 주세요 (받은 값: {version or '없음'})")
    tag = f"v{version}"

    code, out, _ = git("status", "--porcelain")
    if code != 0:
        stop("git 저장소가 아닙니다.")
    if out:
        stop("커밋하지 않은 변경이 있습니다. 먼저 커밋·push 하세요.")
    code, _, err = git("fetch", "--tags", "origin")
    if code != 0:
        stop(f"GitHub 에서 받아 오지 못했습니다: {err}")
    if git("rev-parse", "--abbrev-ref", "@{u}")[0] != 0:
        stop("이 브랜치를 아직 GitHub 에 push 하지 않았습니다.")
    ahead = int(git("rev-list", "--count", "@{u}..HEAD")[1] or 0)
    behind = int(git("rev-list", "--count", "HEAD..@{u}")[1] or 0)
    if ahead:
        stop(f"push 하지 않은 커밋이 {ahead}개 있습니다. 먼저 push 하세요.")
    if behind:
        stop("GitHub 쪽에 새 커밋이 있습니다. 먼저 pull 하세요.")

    tags = git("tag", "-l", "v*")[1].split()
    if tag in tags:
        stop(f"{tag} 태그가 이미 있습니다.")
    branch = git("rev-parse", "--abbrev-ref", "HEAD")[1]
    top = newest(tags)
    if branch == default_branch() and top and parse(version) <= top:
        stop(f"{branch} 의 새 버전은 지금 최신 v{'.'.join(map(str, top))} 보다 높아야 합니다.")

    print("검사 중…")
    if subprocess.run([sys.executable, str(ROOT / "tools" / "l10n.py"), "check"], cwd=ROOT).returncode != 0:
        stop("검사에서 오류가 나왔습니다. 고친 뒤 다시 하세요.")

    if git("tag", tag)[0] != 0:
        stop(f"{tag} 태그를 만들지 못했습니다.")
    code, _, err = git("push", "origin", tag)
    if code != 0:
        git("tag", "-d", tag)
        stop(f"태그를 올리지 못했습니다: {err}")
    url = json.loads((ROOT / "module.json").read_text(encoding="utf-8")).get("url", "").rstrip("/")
    print(f"{tag} 을 올렸습니다. 1~2분 뒤 릴리스가 생깁니다: {url}/actions")


def ci():
    tag = os.environ.get("TAG", "")
    repo = os.environ.get("REPO", "")
    main = os.environ.get("DEFAULT_BRANCH", "main")
    version = tag[1:] if tag.startswith("v") else ""
    if not VER.match(version):
        stop(f"태그는 v숫자.숫자.숫자 여야 합니다: {tag}")
    if not repo:
        stop("REPO 가 없습니다.")

    on_main = git("merge-base", "--is-ancestor", "HEAD", f"origin/{main}")[0] == 0
    top = newest(git("tag", "-l", "v*")[1].split(), skip=tag)
    if on_main and top and parse(version) <= top:
        stop(f"{main} 의 새 버전은 지금 최신 v{'.'.join(map(str, top))} 보다 높아야 합니다.")

    path = ROOT / "module.json"
    m = json.loads(path.read_text(encoding="utf-8"))
    base = f"https://github.com/{repo}"
    m.update(version=version, url=base,
             manifest=f"{base}/releases/latest/download/module.json",
             download=f"{base}/releases/download/{tag}/module.zip")
    path.write_text(json.dumps(m, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")

    missing = [f for f in PACK if not (ROOT / f).is_file()]
    if missing:
        stop(f"없는 파일: {', '.join(missing)}")
    with zipfile.ZipFile(ROOT / "module.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in PACK:
            z.write(ROOT / f, f)

    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(f"latest={'true' if on_main else 'false'}\n")
    print(f"{tag} · {'Latest' if on_main else f'{main} 아님 → Latest 아님'} · module.zip: {', '.join(PACK)}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--ci"]:
        ci()
    elif len(a) == 1 and not a[0].startswith("--"):
        local(a[0])
    else:
        print(__doc__)
        sys.exit(1)
