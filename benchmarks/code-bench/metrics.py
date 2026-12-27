"""Code metrics and a large input for every saved solution: code lines,
functions, branches, deepest nesting, time for a 2.9 MB Markdown document
(best of 3) and whether its chunks equal the reference solution's.
Run: python3 metrics.py solutions reference/chunker.py"""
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

def big_doc(seed=1, sections=400):
    r = random.Random(seed); out = []
    for s in range(sections):
        out.append("#" * r.randint(1, 4) + f" Section {s}")
        for _ in range(r.randint(1, 6)):
            k = r.random()
            if k < 0.5: out.append(" ".join(f"word{r.randint(0,999)}" for _ in range(r.randint(20, 400))))
            elif k < 0.7: out.append("\n".join(f"- item {i} " + "x" * r.randint(5, 60) for i in range(r.randint(2, 30))))
            elif k < 0.85: out.append("| a | b |\n|---|---|\n" + "\n".join(f"| r{i} | {'v' * r.randint(5, 80)} |" for i in range(r.randint(3, 300))))
            else: out.append("```python\n" + "\n".join(f"# line {i}\nx = {i}" for i in range(r.randint(2, 40))) + "\n```")
    return "\n\n".join(out)

doc = big_doc()
print(f"input: {len(doc):,} characters")
ref_spec = importlib.util.spec_from_file_location("ref", sys.argv[2]); ref = importlib.util.module_from_spec(ref_spec); ref_spec.loader.exec_module(ref)
want = ref.chunk_markdown(doc)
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
            t = time.perf_counter(); res = m.chunk_markdown(doc); dt = time.perf_counter() - t
            best = dt if best is None else min(best, dt)
        ms, n, same = f"{best*1000:7.0f}", f"{len(res):6}", "yes" if res == want else "no"
    except Exception as e:
        ms, n, same = ("hangs" if isinstance(e, TimeoutError) else "crash"), "", type(e).__name__
    signal.alarm(0)
    b, f, d = complexity(src)
    print(f"{p.stem:52} {code_lines(src):5} {f:5} {b:6} {d:4} {ms:>7} {n:>6} {same}")
