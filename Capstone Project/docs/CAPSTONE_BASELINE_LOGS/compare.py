import difflib
import hashlib
import json
from pathlib import Path
import re

logs = Path("CAPSTONE_BASELINE_LOGS")
root = Path((logs / "working-directory.txt").read_text().strip())
reference = Path("Reference")

def stable_cold_run(text):
    text = re.sub(r"^Run timestamp \(UTC\): .+\n", "", text, flags=re.MULTILINE)
    return re.sub(r"/bin/python3(?:\.12)?(?=\)|\s)", "/bin/python3", text).strip()

archive1 = (reference / "Project 1/Walmart_Project1_Cold_Run.log").read_text()
actual1 = (logs / "project1-cold-run.log").read_text()
print("Project 1 archive match after timestamp, interpreter spelling and trailing whitespace normalization:",
      stable_cold_run(archive1) == stable_cold_run(actual1))
print("Cold-run command exits:", re.findall(r"^Exit code: (\d+)$", actual1, flags=re.MULTILINE))

names = ("phase2_results.json", "phase2_results.md",
         "phase4a_decision_support.json", "phase4a_decision_support.md")
for name in names:
    archived = (reference / "Project 2/outputs" / name).read_bytes()
    actual = (root / "Project 2/outputs" / name).read_bytes()
    (logs / f"reproduced-{name}").write_bytes(actual)
    print(f"{name}: byte match={archived == actual}, actual SHA-256={hashlib.sha256(actual).hexdigest()}")
    if archived != actual:
        diff = difflib.unified_diff(archived.decode().splitlines(keepends=True),
                                    actual.decode().splitlines(keepends=True),
                                    "archived", "reproduced")
        (logs / f"diff-{name}.log").write_text("".join(diff))
    if name == "phase2_results.json":
        for label, blob in (("Archived", archived), ("Actual", actual)):
            data = json.loads(blob)
            base = next(s for s in data["stress_matrix"]["scenarios"]
                        if s["scenario"] == "baseline_full_window")
            print(label, {key: base[key] for key in (
                "weights", "annual_expected_return", "net_expected_return",
                "annual_volatility", "status")})
            print(label, {key: data[key] for key in (
                "market_data_as_of", "monthly_return_observations", "provisional_after_cost_hurdle")})
    if name == "phase4a_decision_support.md":
        for label, blob in (("Archived", archived), ("Actual", actual)):
            disposition = next(line for line in blob.decode().splitlines() if "Model-generated disposition:" in line)
            print(label, disposition)
