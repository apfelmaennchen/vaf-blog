"""Code metrics and a large input for every saved solution of a task: code
lines, functions, branches, deepest nesting, the time for the task's large
input (best of 3) and whether the result equals the reference solution's.
Run: python3 metrics.py [task] (default chunker). The large input comes
from project/bench/<task>/big_document.py (its function big_document());
a task without one gets the code metrics only."""
import ast, importlib.util, io, random, signal, sys, time, tokenize
from pathlib import Path

def code_lines(src):
    toks = tokenize.generate_tokens(io.StringIO(src).readline)
    lines = set()
    for t in toks:
        if t.type not in (tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER, tokenize.STRING):
            lines.add(t.start[0])
    return len(lines)

def complexity(src):
    tree = ast.parse(src)
    branches = sum(isinstance(n, (ast.If, ast.For, ast.While, ast.BoolOp, ast.IfExp, ast.ExceptHandler, ast.comprehension)) for n in ast.walk(tree))
    funcs = sum(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) for n in ast.walk(tree))
    def depth(n, d=0):
        kids = [c for c in ast.iter_child_nodes(n)]
        nest = isinstance(n, (ast.If, ast.For, ast.While, ast.With, ast.Try))
        return max([depth(c, d + nest) for c in kids], default=d + nest)
    return branches, funcs, depth(tree)

import json
from pathlib import Path as _P
HERE = _P(__file__).parent
TASK = sys.argv[1] if len(sys.argv) > 1 else "chunker"
FOLDER = HERE / "project" / "bench" / TASK
META = json.loads((FOLDER / "task.json").read_text(encoding="utf-8"))
FUNC = META.get("function")
doc = None
if (FOLDER / "big_document.py").is_file() and FUNC:
    sys.path.insert(0, str(FOLDER))
    from big_document import big_document
    doc = big_document()
sys.argv = [sys.argv[0], str(HERE / "solutions" / TASK), str(HERE / "references" / f"{TASK}.py")]
print(f"input: {len(doc):,} characters" if doc is not None else "no large input for this task")
ref_spec = importlib.util.spec_from_file_location("ref", sys.argv[2]); ref = importlib.util.module_from_spec(ref_spec); ref_spec.loader.exec_module(ref)
want = getattr(ref, FUNC)(doc) if doc is not None else None
print(f"{'solution':52} {'lines':>5} {'funcs':>5} {'branch':>6} {'nest':>4} {'ms':>7} {'chunks':>6} same")
for p in sorted(Path(sys.argv[1]).glob("*.py")):
    src = p.read_text()
    try:
        compile(src, p.name, "exec")
    except SyntaxError as e:
        print(f"{p.stem:52} {'':>5} {'':>5} {'':>6} {'':>4} {'syntax':>7} {'':>6} SyntaxError line {e.lineno}")
        continue
    spec = importlib.util.spec_from_file_location("m" + p.stem.replace("-", "_").replace(".", "_"), p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    best = None
    signal.signal(signal.SIGALRM, lambda *a: (_ for _ in ()).throw(TimeoutError("over 20 s")))
    signal.alarm(20)
    try:
        for _ in range(3):
            if doc is None:
                raise LookupError("no large input")
            t = time.perf_counter(); res = getattr(m, FUNC)(doc); dt = time.perf_counter() - t
            best = dt if best is None else min(best, dt)
        ms, n, same = f"{best*1000:7.0f}", f"{len(res):6}", "yes" if res == want else "no"
    except Exception as e:
        ms, n, same = (("hangs" if isinstance(e, TimeoutError) else "crash"), "", type(e).__name__) \
            if not isinstance(e, LookupError) else ("-", "", "")
    signal.alarm(0)
    b, f, d = complexity(src)
    print(f"{p.stem:52} {code_lines(src):5} {f:5} {b:6} {d:4} {ms:>7} {n:>6} {same}")
