"""Screen every commit reachable from Capstone refs before public publication."""

import argparse
import os
from pathlib import Path, PurePosixPath
import re
import shlex
import subprocess

FORBIDDEN = {
    ".git", ".capstone-git", ".aws", ".ssh", ".ds_store", "__pycache__", "reference",
    ".disposable", "working-copies", "venv", "env", ".pytest_cache", "node_modules", "dist", "build",
}
CREDENTIAL = re.compile(
    r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----"
    r"|\b(?:sk-[\w-]{20,}|gh[pousr]_[\w]{25,}|github_pat_[\w]{35,}|"
    r"(?:AKIA|ASIA)[A-Z0-9]{16}|AIza[A-Za-z0-9_-]{30,}|xox[baprs]-[\w-]{12,})\b"
    r"|(?i:https?://[^\s/:]+:[^\s/@]+@|bearer\s+[A-Za-z0-9._~-]{16,})",
)
ASSIGNMENT = re.compile(
    r"""(?im)^\s*["']?(?:[A-Za-z0-9_-]*[_-])?(?:api[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret|password)["']?\s*[:=]\s*["'][A-Za-z0-9._~+/-]{12,}["']"""
)
# This exact older blob contains the fixture-mask string in its own source.
ORIGINAL_SCANNER_BLOB = "f406e6aff2d748784627f63bd82620fef6e2ee27"
FIXTURE_BEARER = "Bearer " + "fixture-placeholder"


def git(*args):
    return subprocess.check_output(["git", *args])


def known_keys():
    keys = {os.environ.get("GENAI_API_KEY", "").strip()}
    dotenv = Path(".env")
    if dotenv.is_file():
        for line in dotenv.read_text().splitlines():
            match = re.match(r"^\s*(?:export\s+)?GENAI_API_KEY\s*=(.*)$", line)
            if match:
                try:
                    tokens = shlex.split(match[1], comments=True)
                except ValueError:
                    raise SystemExit("Cannot parse local GENAI_API_KEY for the scan. No values printed.") from None
                if len(tokens) != 1:
                    raise SystemExit("Cannot parse local GENAI_API_KEY for the scan. No values printed.")
                keys.add(tokens[0])
    return {key.encode() for key in keys if key}


def path_forbidden(path):
    parts = PurePosixPath(path.lower()).parts
    return (
        any(part in FORBIDDEN or part.startswith((".venv", ".conda", "fin439-baseline-", "secrets."))
            or part.startswith(".env") and part != ".env.example" for part in parts)
        or path.lower().endswith((".pem", ".key", ".p12", ".pfx", ".pyc", ".pyo", ".tmp", ".zip"))
        or PurePosixPath(path).name.startswith("purdue_ai_review_record")
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ref", nargs="?", default="HEAD")
    args = parser.parse_args()
    commits = git("rev-list", args.ref).decode().splitlines()
    keys = known_keys()
    checked = set()
    findings = []
    for commit in commits:
        entries = git("ls-tree", "-r", "-z", commit).split(b"\0")
        for entry in filter(None, entries):
            metadata, raw_path = entry.split(b"\t", 1)
            mode, kind, oid = metadata.decode().split()
            path = raw_path.decode()
            identity = (oid, path)
            if identity in checked:
                continue
            checked.add(identity)
            if kind != "blob" or mode == "120000" or path_forbidden(path):
                findings.append((commit, path, "excluded path or Git object"))
                continue
            raw = git("cat-file", "blob", oid)
            if any(key in raw for key in keys):
                findings.append((commit, path, "configured key"))
                continue
            text = raw.decode("utf-8", errors="replace")
            if path == "tests/test_evidence_review.py" or (
                path == "scripts/check_capstone_publication.py" and oid == ORIGINAL_SCANNER_BLOB
            ):
                text = text.replace(FIXTURE_BEARER, "Bearer <synthetic>")
            if path == "tests/test_evidence_review.py":
                text = text.replace('"GENAI_API_KEY": "fixture-placeholder"', '"GENAI_API_KEY": ""')
            if CREDENTIAL.search(text) or ASSIGNMENT.search(text):
                findings.append((commit, path, "credential pattern"))
    print(f"Screened {len(commits)} reachable commits and {len(checked)} distinct path/blob pairs.")
    for commit, path, reason in findings:
        print(f"STOP {commit[:12]} {path}: {reason}")
    if findings:
        raise SystemExit(1)
    print("No credential patterns or excluded artifacts flagged. Review public evidence contents separately.")


if __name__ == "__main__":
    main()
