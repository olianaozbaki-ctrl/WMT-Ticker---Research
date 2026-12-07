# Stage 6B–8A transfer to the course review repository

Transfer only the files named below into the existing `Capstone Project/` folder on `capstone-import-review`. The review checkout already contains the published Stage 5B report and experiment evidence. This workflow uses the existing branch and history, with a separate local commit after review. It stops before publication.

## Copy, stage and verify in ordinary macOS Terminal

The checked starting point is `8e7ec54897ffeb27d3c7480f53ec29d55ea2cccf`. If the review checkout has another HEAD or local changes, inspect them before applying the transfer. Use this block from ordinary Terminal. It assumes a Python 3.12 interpreter and the checkout and workspace paths shown below. The lock and already published evidence are checked before copying. No market data, private reference files, downloads, virtual environments or local credentials are copied.

```zsh
(
set -eu
source_project="$HOME/Documents/Courses/AIFinance2026/Capstone Project"
review_repo="${CAPSTONE_REVIEW_DIR:-$HOME/fin439-course-review.Q9E35q/repo}"
python3.12 -B - "$source_project" "$review_repo" <<'PY'
from pathlib import Path
import importlib.util
import shutil
import subprocess
import sys

source, repo = (Path(value).resolve(strict=True) for value in sys.argv[1:])
prefix = "Capstone Project/"
target = repo / prefix
base = "8e7ec54897ffeb27d3c7480f53ec29d55ea2cccf"
lock = "32d677179edb84bc1be93c8e240bff57d75784b0"
files = (
    "README.md",
    "app.py",
    "tests/test_app.py",
    "CAPSTONE_STAGE6_AUDIT.md",
    "CAPSTONE_STAGE6B_REPORT.md",
    "CAPSTONE_STAGE7_REPORT.md",
    "CAPSTONE_STAGE8A_REPORT.md",
    "docs/VALIDATION_INDEX.md",
    "docs/validation-and-ai-use.md",
    "docs/decision-memo.md",
    "docs/launch-post.md",
    "docs/STAGE8A_REVIEW_TRANSFER.md",
    "project-submission-manifest.csv",
    "docs/evidence/stage6b/app-regression.exit",
    "docs/evidence/stage6b/app-regression.log",
    "docs/evidence/stage6b/baseline-comparison.log",
    "docs/evidence/stage6b/corporate-regression.log",
    "docs/evidence/stage6b/integrity.log",
    "docs/evidence/stage6b/walmart-legacy.log",
    "docs/evidence/stage8a/browser-download-verification.log",
)

def git(*args):
    return subprocess.check_output(["git", "-C", str(repo), *args])

def require(condition, message):
    if not condition:
        raise SystemExit(f"STOP: {message}")

require(git("branch", "--show-current").strip() == b"capstone-import-review", "wrong branch")
require(git("rev-parse", "HEAD").decode().strip() == base, "review HEAD differs from verified base")
require(not git("status", "--porcelain", "--untracked-files=all"), "review checkout is not clean")
subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", lock, "HEAD"], check=True)

def prediction(raw):
    _, delimiter, section = raw.partition(b"### Pre-Run Prediction\n")
    require(bool(delimiter), "pre-run prediction heading missing")
    section, delimiter, _ = section.partition(b"### Post-Run Results\n")
    require(bool(delimiter), "post-run results heading missing")
    return section.rstrip(b"\n")

doc = "docs/validation-and-ai-use.md"
published = git("show", f"{base}:{prefix}{doc}")
draft = (source / doc).read_bytes()
require(prediction(draft) == prediction(git("show", f"{lock}:{prefix}{doc}")), "prediction differs from lock")
require(draft.split(b"## Locked Changed-Input Record", 1)[1]
        == published.split(b"## Locked Changed-Input Record", 1)[1],
        "published Stage 5B record differs")

for directory in ("outputs", "docs/evidence/stage5a", "docs/evidence/stage5b"):
    tracked = git("ls-tree", "-r", "-z", "--name-only", base, "--", prefix + directory)
    require(bool(tracked), f"no published artifacts in {directory}")
    for raw_path in filter(None, tracked.split(b"\0")):
        path = raw_path.decode()
        blob = git("show", f"{base}:{path}")
        require((repo / path).read_bytes() == blob, f"review artifact differs at {path}")
        require((source / path.removeprefix(prefix)).read_bytes() == blob, f"local artifact differs at {path}")

spec = importlib.util.spec_from_file_location("publication_scan", source / "scripts/check_capstone_publication.py")
scanner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scanner)
# Read the configured key for exact matching in memory. Never print its value.
import os
os.chdir(source)
keys = scanner.known_keys()

for rel in files:
    origin, destination = source / rel, target / rel
    require(origin.is_file() and origin.resolve().is_relative_to(source) and not origin.is_symlink(),
            f"invalid source {rel}")
    require(destination.resolve().is_relative_to(target) and
            destination.resolve() == destination,
            f"unexpected destination link at {rel}")
    require(not scanner.path_forbidden(rel), f"excluded path {rel}")
    raw = origin.read_bytes()
    require(not any(key in raw for key in keys), f"configured key in {rel}")
    text = raw.decode("utf-8")
    require(not scanner.CREDENTIAL.search(text) and not scanner.ASSIGNMENT.search(text),
            f"credential pattern in {rel}")

for rel in files:
    destination = target / rel
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source / rel, destination)

git("add", "--", *(prefix + rel for rel in files))
staged = {entry.decode() for entry in git("diff", "--cached", "--name-only", "-z").split(b"\0") if entry}
allowed = {prefix + rel for rel in files}
require(staged == allowed, f"staged paths differ from the reviewed file list: {sorted(staged ^ allowed)}")
for rel in files:
    require(git("show", ":" + prefix + rel) == (source / rel).read_bytes(),
            f"staged bytes differ from scanned bytes at {rel}")
legacy = prefix + "docs/evidence/stage6b/walmart-legacy.log"
git("diff", "--cached", "--check", "--", ".", f":(exclude){legacy}")
# Preserve the archived log's final blank line.
git("-c", "core.whitespace=-blank-at-eof", "diff", "--cached", "--check", "--", legacy)
print(f"Verified {len(staged)} staged paths. Published Stage 5B record and frozen artifacts match.")
PY
git -C "$review_repo" diff --cached --stat
git -C "$review_repo" status --short
)
```

Review the full staged patch locally. In particular, inspect the raw AI evidence already carried by the branch for publication appropriateness. The staged check compares the configured key in memory and applies the existing publication scanner's credential patterns. Automated pattern checks cannot establish that all information is appropriate for publication.

```zsh
review_repo="$HOME/fin439-course-review.Q9E35q/repo"
git -C "$review_repo" diff --cached
```

If the stat and patch are as expected, commit locally in the existing checkout. This step is for the student after review.

```zsh
git -C "$review_repo" diff --cached --check -- . ':(exclude)Capstone Project/docs/evidence/stage6b/walmart-legacy.log' &&
git -C "$review_repo" -c core.whitespace=-blank-at-eof diff --cached --check -- 'Capstone Project/docs/evidence/stage6b/walmart-legacy.log' &&
git -C "$review_repo" commit -m "Finalize Capstone dashboard, written deliverables and browser verification" &&
git -C "$review_repo" merge-base --is-ancestor 32d677179edb84bc1be93c8e240bff57d75784b0 HEAD &&
git -C "$review_repo" log -3 --oneline &&
git -C "$review_repo" status --short --branch
```

Stop after reviewing the local commit. The pending GitHub links and final revision in the manifest can be completed when authorized. [Stage 8A report](../CAPSTONE_STAGE8A_REPORT.md)
