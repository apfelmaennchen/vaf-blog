---
name: Code bench
description: A model writes a Python module for a specification, hidden tests check it, and the model gets the failures back for up to two more rounds.
session_history: false
inputs:
  - name: task_file
    type: text
    label: Specification
    description: The task as Markdown, a path in the project folder
    default: bench/chunker/TASK.md
  - name: test_file
    type: text
    label: Hidden tests
    description: A Python file with test_ functions and plain asserts, a path in the project folder (the model never sees it); .py and .json files beside it are copied along
    default: bench/chunker/test_chunker.py
  - name: module
    type: text
    label: Module name
    description: The name the tests import, e.g. chunker for "from chunker import ..."
    default: chunker
output: report
steps:
  # 1. Code, no model: the specification from the project folder
  - id: spec
    type: script
    script: load_spec
    execution_mode: python
    inputs:
      task_file: "{{ inputs.task_file }}"

  # 2. Round 1: the agent writes the module, code runs the hidden tests
  - id: write1
    type: agent
    agent_id: python_coder
    task_id: write_code
    inputs:
      spec: "{{ steps.spec }}"
  - id: test1
    type: script
    script: run_tests
    execution_mode: python
    timeout: 120
    inputs:
      answer: "{{ steps.write1 }}"
      test_file: "{{ inputs.test_file }}"
      module: "{{ inputs.module }}"
      round_no: 1
      earlier: []

  # 3. Rounds 2 and 3 only while tests fail: the agent gets its code and
  #    the failures (name, line, error), not the tests themselves
  - id: more_rounds
    type: condition
    condition: "not steps.test1.all_passed"
    then:
      - id: write2
        type: agent
        agent_id: python_coder
        task_id: fix_code
        inputs:
          spec: "{{ steps.spec }}"
          code: "{{ steps.test1.code_block }}"
          failures: "{{ steps.test1.failures }}"
      - id: test2
        type: script
        script: run_tests
        execution_mode: python
        timeout: 120
        inputs:
          answer: "{{ steps.write2 }}"
          test_file: "{{ inputs.test_file }}"
          module: "{{ inputs.module }}"
          round_no: 2
          earlier: "{{ steps.test1.rounds }}"
          previous_code: "{{ steps.test1.code }}"
      - id: round3
        type: condition
        condition: "not steps.test2.all_passed"
        then:
          - id: write3
            type: agent
            agent_id: python_coder
            task_id: fix_code
            inputs:
              spec: "{{ steps.spec }}"
              code: "{{ steps.test2.code_block }}"
              failures: "{{ steps.test2.failures }}"
          - id: test3
            type: script
            script: run_tests
            execution_mode: python
            timeout: 120
            inputs:
              answer: "{{ steps.write3 }}"
              test_file: "{{ inputs.test_file }}"
              module: "{{ inputs.module }}"
              round_no: 3
              earlier: "{{ steps.test2.rounds }}"
              previous_code: "{{ steps.test2.code }}"

  # 4. Code: the rounds and the last code as a report
  - id: report
    type: script
    script: report
    execution_mode: python
    inputs:
      first: "{{ steps.test1 }}"
      last: "{{ steps.more_rounds }}"
---

### Code bench

A coding test for local models, with the harness around it: the model
writes, code tests, the model fixes from the failures.

| Step | Shows |
|---|---|
| `spec` | inline Python reads the specification from the project folder |
| `write1`, `write2`, `write3` | the agent `python_coder` (no tools) writes or fixes the module |
| `test1`, `test2`, `test3` | inline Python runs the hidden tests in a temporary folder, in a process of its own with a time limit |
| `more_rounds`, `round3` | conditions: another round only while tests fail |
| `report` | inline Python: tests passed per round (and whether a round returned the same module), the last failures, the last code |

What a fix round is told (since 2026-12-27, from the first runs): an
assertion that failed as the test's name and line; a crash once, with
the line of the model's own module where it was raised and how many tests
it took down; a module that does not import with its error and line; and
when the answer was the same module as before, that it was unchanged. The
code comes in its own fence, inside VAF's markers for outside data.

The model never sees the test file, only the failures' names, the line
that failed and the error. The tests are plain `assert`s in `test_`
functions; no pytest needed. **The model's code runs with your rights**
(a script is no sandbox): in a temporary folder, stopped after 60 s.
Read the code in the report before you use it elsewhere.

Set the model in `agents/python_coder.md` (or pick it per run); the time
and tokens of each round are in the run record.

```python
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

NL = chr(10)
# Three backticks, written so that they do not end this code block
FENCE = chr(96) * 3

# Runs the hidden tests in their own process: each test_ function in file
# order; a failure with its name, the failing line of the test, the error,
# and for an exception the line of the model's module where it was raised
RUNNER = '''
import json, os, sys, traceback
sys.path.insert(0, ".")
import importlib
tests = importlib.import_module(sys.argv[1])
module_file = sys.argv[2] + ".py"
funcs = [f for n, f in vars(tests).items() if n.startswith("test_") and callable(f)]
funcs.sort(key=lambda f: f.__code__.co_firstlineno)
results = []
for f in funcs:
    try:
        f()
        results.append({"name": f.__name__, "ok": True})
    except BaseException as e:
        tb = traceback.extract_tb(e.__traceback__)
        # By the exact file name: test_chunker.py ends in chunker.py too
        in_test = [fr for fr in tb if os.path.basename(fr.filename) == sys.argv[1] + ".py"]
        in_module = [fr for fr in tb if os.path.basename(fr.filename) == module_file]
        line = f"line {in_test[-1].lineno}: {in_test[-1].line}" if in_test else ""
        raised = f"{module_file} line {in_module[-1].lineno}: {in_module[-1].line}" if in_module else ""
        msg = (type(e).__name__ + (": " + str(e) if str(e) else ""))[:300]
        results.append({"name": f.__name__, "ok": False, "line": line, "raised": raised, "error": msg})
print(json.dumps(results))
'''


def load_spec(task_file):
    return Path(task_file).read_text(encoding="utf-8")


def extract_code(answer):
    """The first python block of the answer, or the whole answer. Line by
    line: the block ends at a line that is only the fence, since the code
    itself may hold three backticks in a string (a Markdown parser does)."""
    lines = str(answer).splitlines()
    start = next((i for i, l in enumerate(lines) if l.strip() in (FENCE, FENCE + "python", FENCE + "py")), None)
    if start is None:
        return str(answer).strip() + NL
    end = next((i for i in range(start + 1, len(lines)) if lines[i].strip() == FENCE), len(lines))
    return NL.join(lines[start + 1:end]).strip() + NL


def import_problem(stderr, module):
    """The error of a module that does not even import, with the line of the
    module it names (a SyntaxError's line is only in the traceback)."""
    lines = stderr.strip().splitlines() or ["no output"]
    where = ""
    for i, l in enumerate(lines):
        if f'"{module}.py"' in l.replace("/", '"').replace(chr(92), '"') and "line" in l:
            num = re.search(r"line (\d+)", l)
            src = lines[i + 1].strip() if i + 1 < len(lines) else ""
            where = f" ({module}.py line {num.group(1) if num else '?'}: {src})"
    return (lines[-1] + where)[:500]


def format_failures(results):
    """Assertion failures one line each; exceptions raised at the same line
    of the module with the same error once, with how many tests and which.
    27 lines of the same crash told a small model less than one line with
    the place in its own code."""
    lines, crashes = [], {}
    for r in results:
        if r["ok"]:
            continue
        if r.get("raised"):
            crashes.setdefault((r["error"], r["raised"]), []).append(r["name"])
        else:
            lines.append(f"- {r['name']} ({r['line']}): {r['error']}")
    for (error, raised), names in crashes.items():
        shown = ", ".join(names[:5]) + (f" and {len(names) - 5} more" if len(names) > 5 else "")
        lines.append(f"- {len(names)} test(s) crashed with {error}, raised at {raised} ({shown})")
    return NL.join(lines)


def run_tests(answer, test_file, module, round_no, earlier, previous_code=""):
    code = extract_code(answer)
    tests = Path(test_file)
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, module + ".py").write_text(code, encoding="utf-8")
        # The tests and the files beside them they read (e.g. big_document.py
        # and its expected chunks); the specification stays out
        for f in tests.parent.iterdir():
            if f.is_file() and f.suffix in (".py", ".json"):
                Path(tmp, f.name).write_bytes(f.read_bytes())
        Path(tmp, "_runner.py").write_text(RUNNER, encoding="utf-8")
        try:
            run = subprocess.run([sys.executable, "_runner.py", tests.stem, module], cwd=tmp,
                                 capture_output=True, text=True, timeout=60)
            lines = run.stdout.strip().splitlines()
            results = json.loads(lines[-1]) if run.returncode == 0 and lines else None
            problem = None if results is not None else (
                import_problem(run.stderr, module) if run.stderr.strip()
                else f"the test run ended with exit code {run.returncode}")
        except subprocess.TimeoutExpired:
            results, problem = None, "the tests did not finish within 60 s (an endless loop?)"
    if results is None:
        # The module did not import, or the run hung: every test counts as failed
        total = len(re.findall(r"^def test_", tests.read_text(encoding="utf-8"), re.M))
        failures = f"- all tests: the module could not be tested: {problem}"
        passed = 0
    else:
        total = len(results)
        passed = sum(r["ok"] for r in results)
        failures = format_failures(results)
    # The same module as the round before: say so, so the next round gets a
    # different prompt than the one that already failed (two coding models
    # returned their module unchanged, then the same prompt came again)
    unchanged = bool(previous_code) and code.strip() == str(previous_code).strip()
    if unchanged and failures:
        failures = ("Your last answer was the same module as before, unchanged: change the code where the "
                    "failures point." + NL + NL + failures)
    rounds = [*earlier, {"round": round_no, "passed": passed, "total": total, "unchanged": unchanged}]
    # The code for the next prompt, already in its fence, so that VAF's markers
    # for outside data stand around the block and not inside the code
    code_block = FENCE + "python" + NL + code.rstrip() + NL + FENCE
    return {"round": round_no, "passed": passed, "total": total, "all_passed": passed == total,
            "unchanged": unchanged, "failures": failures, "code": code, "code_block": code_block,
            "rounds": rounds}


def report(first, last):
    final = last or first
    rows = NL.join(f"| {r['round']} | {r['passed']} of {r['total']} | {'yes' if r.get('unchanged') else ''} |"
                   for r in final["rounds"])
    out = ["# Code bench", "", "| Round | Tests passed | Same module as before |", "|---|---|---|", rows, ""]
    if final["all_passed"]:
        out.append(f"All tests passed in round {final['round']}.")
    else:
        out += [f"Still failing after round {final['round']}:", "", final["failures"]]
    out += ["", "## The last code", "", FENCE + "python", final["code"].rstrip(), FENCE]
    return NL.join(out)
```
