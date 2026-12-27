"""Runs the current hidden tests on every saved solution, e.g. after tests
were added: python3 rescore.py (needs pytest)."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
TESTS = HERE / "project/bench/chunker/test_chunker.py"

for solution in sorted((HERE / "solutions").glob("*.py")):
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(solution, Path(tmp) / "chunker.py")
        for f in TESTS.parent.iterdir():  # the tests and their data (big_document*)
            if f.is_file() and f.suffix in (".py", ".json"):
                shutil.copy(f, Path(tmp) / f.name)
        try:
            out = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", TESTS.name],
                                 cwd=tmp, capture_output=True, text=True, timeout=60).stdout.strip().splitlines()
        except subprocess.TimeoutExpired:
            out = ["did not finish within 60 s (an endless loop)"]
        print(f"{solution.stem:50} {out[-1] if out else 'no output'}")
