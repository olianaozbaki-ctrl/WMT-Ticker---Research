import ast
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile

reference = Path("Reference")
logs = Path("CAPSTONE_BASELINE_LOGS")
projects = ("Project 1", "Project 2")

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def manifest(root):
    result = {}
    for name in projects:
        for path in sorted((root / name).rglob("*")):
            if path.is_symlink():
                raise RuntimeError(f"Unexpected symlink: {path}")
            if path.is_file():
                result[str(path.relative_to(root))] = digest(path)
    return result

def save(name, values):
    (logs / name).write_text(json.dumps(values, indent=2) + "\n")

if sys.argv[1:] == ["verify"]:
    before = json.loads((logs / "reference-before.json").read_text())
    after = manifest(reference)
    save("reference-after.json", after)
    print(f"Reference files before={len(before)}, after={len(after)}")
    differences = [key for key in sorted(before.keys() | after.keys()) if before.get(key) != after.get(key)]
    print(f"Changed, added or missing files: {differences}")
    raise SystemExit(bool(differences))

before = manifest(reference)
save("reference-before.json", before)
work = Path(tempfile.mkdtemp(prefix="fin439-baseline-"))
(logs / "working-directory.txt").write_text(str(work) + "\n")
for name in projects:
    shutil.copytree(reference / name, work / name)
copied = manifest(work)
save("disposable-before.json", copied)
assert before == copied
print(f"Both copies match {len(before)} reference file hashes.")
root = work / "Project 1"
sources = sorted(root.glob("*.py"))
modules = {path.stem for path in sources}
missing = set()
for path in sources:
    tree = ast.parse(path.read_text(), filename=path.name)
    imports = {alias.name for n in ast.walk(tree) if isinstance(n, ast.Import) for alias in n.names}
    imports.update(n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom))
    local = imports - sys.stdlib_module_names
    missing.update(local - modules)
    print(path.name, "local imports:", ", ".join(sorted(local)) or "none")
print("Missing local imports:", sorted(missing))
assert not missing
archived = (root / "Walmart_Project1_Cold_Run.log").read_text()
hits = re.findall(r"^([^:\n]+): ([0-9a-f]{64}) -> ([0-9a-f]{64})$", archived, re.MULTILINE)
for name, old, new in hits:
    current = digest(root / name)
    print(f"Archive {name}: {'MATCH' if old == new == current else 'DIFFERS'} {current}")
for name in ("project1_fcff.py", "walmart_proforma.py"):
    print(f"{name}: {digest(root / name)}; no archived digest found")
print("Recovered walmart_proforma.py equals present walmart_project1_proforma.py:",
      digest(root / "walmart_proforma.py") == digest(root / "walmart_project1_proforma.py"))
