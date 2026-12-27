"""Runs the current hidden tests of a task on every saved solution of it,
e.g. after tests were added: python3 rescore.py [task] (default chunker;
needs pytest). Reads project/bench/<task>/ and solutions/<task>/; checks
references/<task>.py first, if there is one."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
TASK = sys.argv[1] if len(sys.argv) > 1 else "chunker"
FOLDER = HERE / "project" / "bench" / TASK
META = json.loads((FOLDER / "task.json").read_text(encoding="utf-8"))
TESTS = FOLDER / META["tests"] if META.get("tests") else next(FOLDER.glob("test_*.py"))
REFERENCE = HERE / "references" / f"{TASK}.py"


def score(solution: Path) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(solution, Path(tmp) / (META["module"] + ".py"))
        for f in FOLDER.iterdir():  # the tests and their data, as the flow copies them
            if f.is_file() and f.suffix in (".py", ".json"):
                shutil.copy(f, Path(tmp) / f.name)
        try:
            out = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", TESTS.name],
                                 cwd=tmp, capture_output=True, text=True, timeout=60).stdout.strip().splitlines()
        except subprocess.TimeoutExpired:
            out = ["did not finish within 60 s (an endless loop)"]
        return out[-1] if out else "no output"


if REFERENCE.is_file():
    print(f"{'reference':50} {score(REFERENCE)}")
for solution in sorted((HERE / "solutions" / TASK).glob("*.py")):
    print(f"{solution.stem:50} {score(solution)}")
