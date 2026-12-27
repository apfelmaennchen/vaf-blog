# Code bench

A coding test for local models in VAF, with the harness around it: the
model writes a Python module from a specification, code runs hidden tests,
and while tests fail the model gets its code and the failures back, for up
to three rounds in all.

## The evidence behind the post

For [All tests passed. The code was wrong.](https://visualagentforge.dev/posts/code-bench/):
every run's record in `runs/chunker/` (`vaf flow record`: each round's
prompt, thinking, answer, test result, time and tokens), the code of its
answer in `solutions/chunker/`, and the scripts that scored them again.

| What the post says | Where to check |
|---|---|
| gemma4:26b passed all 24 tests of v1 with three bugs | [its record](runs/chunker/2026-12-27_gemma4-26b_default_69eee73c.md), [its code](solutions/chunker/2026-12-27_gemma4-26b_default_69eee73c.py) (`line.count('#')`, the path by list length); *Test set v2* below |
| gemma4:31b got the three right | [its record](runs/chunker/2026-12-27_gemma4-31b_default_77d9d4d8.md) |
| the 2.9 MB document: 506 wrong paths, 7,122 chunks, a crash | `python3 metrics.py chunker`; *Beyond the tests* below; `project/bench/chunker/big_document*.{py,json}` |
| gemma4:12b went 9 → 10 → 25 | [its record](runs/chunker/2026-12-27_gemma4-12b_default_7370f6eb.md) (the failures of each round in the prompts of `write2`, `write3`) |
| the coders sent back the same module | qwen2.5-coder:14b [record](runs/chunker/2026-12-27_qwen2.5-coder-14b_none_cb349bb0.md), qwen3-coder:30b [record](runs/chunker/2026-12-27_qwen3-coder-30b_none_d5bbe02b.md) (round 3's prompt identical to round 2's, read from the cache), devstral [record](runs/chunker/2026-12-27_devstral-small-2-24b_none_e87f26ab.md) (told "unchanged" and unchanged again) |
| glimmer at `xhigh`, `medium`, `low` | [xhigh](runs/chunker/2026-12-26_muse-glimmer-1.5_xhigh_145d13cd.md), [medium](runs/chunker/2026-12-27_muse-glimmer-1.5_medium_69030989.md), [low](runs/chunker/2026-12-27_muse-glimmer-1.5_low_bc34727d.md) |
| qwen4 `low` lost its 27 of 28 | [its record](runs/chunker/2026-12-27_qwen4_low_bb775a20.md) (round 3: 29,607 tokens out, the "No answer" note tested as code) |
| the four fixes to the flow | *Flow v2*, *Flow v3* below; the flow in `project/flows/code_bench.md` |
| all scores with the final 28 tests | `python3 rescore.py chunker` |

No chat sessions here: every run went through the flow.

## What is run

- `project/`: copy into a VAF project (its contents next to the project's
  `agents/`, `tasks/`, `flows/`).
  - `flows/code_bench.md`: the flow (task → write → test → fix rounds →
    report). Its one input `task` names a folder in `bench/`.
  - `agents/python_coder.md`: the agent, no tools; only `num_ctx: default`,
    so each model runs with its own default thinking unless a run says
    otherwise.
  - `tasks/write_code.md`, `tasks/fix_code.md`.
  - `bench/<task>/`: one folder per task (`bench/README.md` says how to
    add one; `bench/_template/` is the start):
    - `chunker/`: a Markdown chunker (blocks, headings and their path,
      packing whole blocks, splitting large tables with the header
      repeated); `TASK.md`, `task.json`, `test_chunker.py` with 28 hidden
      tests (test set v3, 2026-12-27; v1 had 24, v2 27, see below), and
      `big_document.py` with `big_document_expected.json` for the last
      test: a 2.9 MB document generated with a fixed seed (not stored) and
      the reference's chunks as header path and content hash.
- `references/<task>.py`: a solution of my own per task, only to check
  the tests (chunker: 28 of 28; a naive solution passed 13 of the 27 of
  v2). Not in the project: the flow copies every `.py` of a task folder.
- `runs/<task>/`, `solutions/<task>/`: each run's record and the code of
  its answer, so all can be scored again when tests are added:
  `python3 rescore.py <task>`; `python3 metrics.py <task>` for code
  lines, branches and the large input.
- `night.sh`: one flow run per model over night,
  `PROJECT=<slug> TASK=<task> bash night.sh`.

Run: `vaf flow run code_bench -i task=chunker` (the default). The model:
`model:` in `agents/python_coder.md`, the thinking level as `think:`
there.

## Setup

Ryzen AI Max 385, 64 GB shared memory, Linux, Vulkan, Ollama 0.40.26,
`num_ctx` 32768. One run per row unless noted.

## Results

| Date | Model | Thinking | Round 1 (v1, 24) | Rescored (v3, 28) | Rounds needed | Time (agent) | Tokens out | Writing | Run record |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | muse-glimmer-1.5 | default (`xhigh`) | 24 / 24 | **28 / 28** | 1 | 11 min 39 s | 19,817 | 28.5 tok/s | [145d13cd](runs/chunker/2026-12-26_muse-glimmer-1.5_xhigh_145d13cd.md) |
| 2026-12-26 | qwen4 | default (`high`) | 24 / 24 | **28 / 28** | 1 | 5 min 12 s (18.5 s loading) | 11,857 | 40.7 tok/s | [a680bb8a](runs/chunker/2026-12-26_qwen4_high_a680bb8a.md) |
| 2026-12-27 | muse-glimmer-1.5 | `medium` | 24 / 24 | **28 / 28** | 1 | 2 min 20 s (9.4 s loading) | 4,004 | 31.7 tok/s | [69030989](runs/chunker/2026-12-27_muse-glimmer-1.5_medium_69030989.md) |
| 2026-12-27 | gemma4:26b | default (`true`; gemma4 knows only on/off) | 24 / 24 | **24 / 28** | 1 (with v1) | 4 min 06 s (14.3 s loading) | 18,657 | 81.0 tok/s | [69eee73c](runs/chunker/2026-12-27_gemma4-26b_default_69eee73c.md) |
| 2026-12-27 | qwen3.8:27b | default (`medium`) | (ran with v2) | **28 / 28** | 1 | 6 min 37 s (15.5 s loading) | 11,831 | 31.4 tok/s | [7323b80e](runs/chunker/2026-12-27_qwen3.8-27b_default_7323b80e.md) |
| 2026-12-27 | gemma4:12b | default (`true`) | (ran with v2) | 25 / 28 (round 3) | 3, not solved: **9 → 10 → 25** | 18 min 58 s for 3 rounds | 58,577 (13,153 + 17,786 + 27,638) | 51–54 tok/s | [7370f6eb](runs/chunker/2026-12-27_gemma4-12b_default_7370f6eb.md) |
| 2026-12-27 | gemma4:31b | default (`true`) | (ran with v2) | **28 / 28** | 1 | 5 min 58 s (14.3 s loading) | 9,850 | 29.1 tok/s | [77d9d4d8](runs/chunker/2026-12-27_gemma4-31b_default_77d9d4d8.md) |
| 2026-12-27 | mistral-5-nano | `low` | (ran with v2) | **28 / 28** | 1 | 9 min 15 s (23.5 s loading) | 22,488 | 42.5 tok/s | [55172426](runs/chunker/2026-12-27_mistral-5-nano_low_55172426.md) |
| 2026-12-27 | gemma4:e4b | default (`true`) | (ran with v2) | 0 / 28 (round 3) | 3, not solved: 0 → 0 → 0 (the code crashes) | 3 min 40 s for 3 rounds | 21,536 (8,555 + 6,722 + 6,259) | 100–106 tok/s | [d452f452](runs/chunker/2026-12-27_gemma4-e4b_default_d452f452.md) |
| 2026-12-27 | muse-glimmer-1.5 | `low` | (v3, flow v2) | **28 / 28** | 1 | **1 min 28 s** (11.8 s loading) | 2,536 | 35.0 tok/s | [bc34727d](runs/chunker/2026-12-27_muse-glimmer-1.5_low_bc34727d.md) |
| 2026-12-27 | inkling-2-mini | `medium` | (v3, flow v2) | **28 / 28** | 1 | 9 min 52 s (12.8 s loading) | 22,909 | 39.8 tok/s | [348cfe0f](runs/chunker/2026-12-27_inkling-2-mini_medium_348cfe0f.md) |
| 2026-12-27 | qwen4 | `low` | (v3, flow v2) | 0 / 28 (round 3; round 2 had 27) | 3: 13 → **27** → 0 (context full) | 14 min 45 s for 3 rounds | 41,641 (10,032 + 2,002 + 29,607) | 45–69 tok/s | [bb775a20](runs/chunker/2026-12-27_qwen4_low_bb775a20.md) |
| 2026-12-27 | qwen3.5:9b | default | (v3, flow v2) | 0 / 28 (round 3, syntax error) | 3, not solved: 5 → 0 → 0 | 4 min 19 s for 3 rounds | 8,814 (2,641 + 2,843 + 3,330) | 36 tok/s | [9e0d8e31](runs/chunker/2026-12-27_qwen3.5-9b_default_9e0d8e31.md) |
| 2026-12-27 | qwen2.5-coder:32b | `false` (no thinking) | (v3, flow v2) | 4 / 28 (round 3) | 3, not solved: 4 → 4 → 4 | 5 min 05 s for 3 rounds | about 1,000 a round | 11.2 tok/s | [cdb79fd9](runs/chunker/2026-12-27_qwen2.5-coder-32b_none_cdb79fd9.md) |
| 2026-12-27 | devstral-small-2:24b | `false` (no thinking) | (v3, flow v2) | 0 / 28 (endless loop) | 3, not solved: 0 → 0 → 0 | 7 min 51 s for 3 rounds | 1,260 a round | 14 tok/s | [e87f26ab](runs/chunker/2026-12-27_devstral-small-2-24b_none_e87f26ab.md) |
| 2026-12-27 | qwen3-coder:30b | `false` (no thinking) | (ran with v2) | 11 / 28 (round 3) | 3, not solved: 11 → 11 → 11 | 1 min 20 s for 3 rounds | about 1,700 a round | 76–81 tok/s | [d5bbe02b](runs/chunker/2026-12-27_qwen3-coder-30b_none_d5bbe02b.md) |
| 2026-12-27 | qwen2.5-coder:14b | `false` (no thinking) | 7 / 24 | 6 / 28 (round 3) | 3, not solved: 7 → 7 → 6 | 2 min 27 s for 3 rounds | 1,060 a round | 24 tok/s | [cb349bb0](runs/chunker/2026-12-27_qwen2.5-coder-14b_none_cb349bb0.md) |

The second night (test set v3 and flow v2, so the fix rounds got the new
messages): muse-glimmer-1.5 and qwen4 with `think: low`, inkling-2-mini
with `medium`, qwen3.5:9b, qwen2.5-coder:32b, devstral-small-2:24b.

## Flow v2 (2026-12-27)

Three changes to what a fix round is told, from the runs so far:

1. **An unchanged module is named.** qwen2.5-coder:14b and qwen3-coder:30b
   returned the same module in round 2, and round 3 then got the very
   prompt that had failed. Now `run_tests` compares the code with the
   round before; when it is the same, the failures start with "Your last
   answer was the same module as before, unchanged: change the code where
   the failures point." The report marks such rounds.
2. **The code in its own fence.** `fix_code` had the code inside a
   ```` ```python ```` block in the task, and VAF's markers for outside data
   (`<external_data input="code">`) ended up inside that block, between
   the fence and the code. Now `run_tests` returns the code already fenced
   (`code_block`), so the markers stand around the block.
3. **A crash at its place in the model's code.** gemma4:e4b got 27 lines
   with the same `NameError`, each with the line of the test. Now an
   exception is reported once per error and place, with the line of the
   model's module where it was raised and how many tests it took down;
   a module that does not import names its error and line (a
   `SyntaxError`'s line was only in the traceback).

Checked without a model (a stand-in agent): the reference passes round 1;
qwen3-coder's module three times gives "unchanged" in rounds 2 and 3;
gemma4:e4b's module gives one line "25 test(s) crashed with NameError …,
raised at chunker.py line 53: …"; a module with a syntax error gives
"SyntaxError: '[' was never closed (chunker.py line 2: return [)".

The runs before this used flow v1; their round 1 is unaffected (the
first prompt did not change), only the fix rounds can differ.

## Flow v3 (2026-12-27): no code, and the best round

qwen4 `low` had 27 of 28 in round 2 and nothing in round 3: the context
filled up with thinking, and VAF's "No answer: the context was full"
note was tested as if it were the module. The round 2 code was lost.
Since flow v3:

- **An answer without a code block is not run.** The round counts as 0,
  the report notes "no code", and the next round is told so ("Your last
  answer held no Python code block (it began: …). If your thinking ran
  out of room, think less and answer with the complete module.") and
  gets its last module back.
- **The best round is kept.** Each test step carries the best round so
  far (the earliest of equals); the report shows its score, its
  failures and its code, and the table notes every round.

Checked without a model: 11 → 24 → no code gives "Best: round 2, 24 of
28" with round 2's code; no code first, then the reference, gives 28 of
28 in round 2 with the note in its prompt. Runs before used flow v1 or
v2; their round 1 is the same.

## Beyond the tests: length, structure, speed, a large document

`python3 metrics.py chunker` (2026-12-27): code
lines (no comments, docstrings or blank lines), functions, branches
(`if`, loops, `and`/`or`, comprehensions), deepest nesting, the time for
a generated Markdown document of 2.9 MB (400 sections with paragraphs,
lists, tables up to 300 rows, code blocks; best of 3, on this machine),
and whether its chunks are the same as the reference solution's.

| Solution | Code lines | Functions | Branches | Nesting | 2.9 MB in | Chunks | Same as reference |
|---|---|---|---|---|---|---|---|
| reference | 91 | 5 | 38 | 6 | 30 ms | 2,694 | – |
| muse-glimmer-1.5 `xhigh` | 172 | 7 | 53 | 5 | 29 ms | 2,694 | yes |
| muse-glimmer-1.5 `medium` | 204 | 11 | 54 | 4 | 30 ms | 2,694 | yes |
| qwen4 `high` | 150 | 9 | 46 | 4 | 36 ms | 2,694 | yes |
| qwen3.8:27b | 160 | 11 | 46 | 5 | 34 ms | 2,694 | yes |
| gemma4:31b | 163 | 10 | 61 | 5 | 36 ms | 2,694 | yes |
| mistral-5-nano `low` | 172 | 10 | 48 | 4 | 29 ms | 2,694 | yes |
| muse-glimmer-1.5 `low` | 183 | 11 | 57 | 4 | 30 ms | 2,694 | yes |
| inkling-2-mini `medium` | 170 | 10 | 55 | 5 | 32 ms | 2,694 | yes |
| gemma4:26b | 152 | 11 | 52 | 7 | 33 ms | 2,694 | **no** |
| gemma4:12b (round 3) | 133 | 3 | 58 | 7 | 50 ms | 7,122 | **no** |
| qwen3-coder:30b (round 3) | 154 | 5 | 43 | 5 | 42 ms | 1,716 | **no** |
| qwen2.5-coder:14b (round 3) | 125 | 5 | 32 | 6 | **crash** (IndexError) | – | – |
| qwen2.5-coder:32b (round 3) | 110 | 4 | 40 | 6 | **crash** (TypeError) | – | – |
| gemma4:e4b (round 3) | 129 | 5 | 39 | 6 | **crash** (TypeError) | – | – |
| devstral-small-2:24b (round 3) | 134 | 2 | 50 | 7 | **hangs** (over 20 s) | – | – |
| qwen3.5:9b (round 3) | – | – | – | – | **syntax error** (line 146) | – | – |

- **Speed tells nothing apart**: every working solution chunks 2.9 MB in
  30 to 50 ms, the reference too. None is quadratic in a way this input
  shows.
- **Length does, a little**: the models write 1.5 to 2.2 times the
  reference's code lines, glimmer `medium` the most (one comment per rule
  was not counted; its helpers were). Shorter is not better here: qwen4
  (150) and gemma4:26b (152) are close, and only one is right.
- **The large document is a second test**: every solution with 27 of 27
  gives exactly the reference's 2,694 chunks. gemma4:26b, at 24 of 27,
  gives the same chunks, but 506 of the 2,694 under a wrong header path; gemma4:12b
  (25 of 27) packs badly on real text (7,122 chunks); qwen2.5-coder:14b
  crashes on it. A realistic input finds what a list of small cases
  misses, cheaply: the reference solution is the answer key.
- Deep nesting (7) went with the two gemma solutions that are wrong; one
  measurement, not a rule.

## Test set v3 (2026-12-27)

The large document became a test of its own: `big_document.py` generates
it (seed 1, 400 sections, 2.9 MB), `big_document_expected.json` holds the
reference's 2,694 chunks as header path and the first 12 hex digits of
the content's SHA-256. The test names the first chunk that differs, e.g.
"chunk 0 of the large document: header_path 'Root > Section 0', expected
'Section 0'", so a fix round gets something to act on. All saved
solutions were scored again: whoever had 27 of v2 has 28; gemma4:26b,
gemma4:12b, qwen3-coder and qwen2.5-coder fail it as well. The night runs
used v2; their v3 score is the rescore.

## Test set v2 (2026-12-27)

gemma4:26b passed all 24 tests of v1 with code that keeps the header path
by the depth of a list instead of by level, and counts every `#` of a
heading line as its level. Three cases the specification covers and v1
did not test:

- `## C# basics` after `## Intro` gave `Lang > Intro > C# basics` (level 3
  from the `#` in the title);
- a document starting with `## B` gave the path `Root > B`;
- `# A`, `### C`, `### E` gave `A > C > E` for E.

v2 adds a test for each. All saved solutions were scored again with v2:
the other three pass 27 of 27, gemma4:26b 24 of 27. Runs from now on
use v2 (copy the new `test_chunker.py` into the project), so their fix
rounds also see these failures.

## Notes per run

**muse-glimmer-1.5** (`xhigh`): about 1,500 of the 19,817 tokens are
the code, the rest thinking (over 80,000 characters in the record). Its
thinking starts with a copy of the instruction and the specification:
Ollama formats this model in its own code (`RENDERER glimmer-1.5`,
`PARSER glimmer`, no template), the copy most likely comes from there.
The code: blocks first, then large blocks split, then chunks packed;
small helpers per kind of block; the case "heading, and the next block
does not fit beside it" exactly as specified. 19,849 MiB of graphics
memory by `amdgpu_top` (`ollama ps` says 3.3 GB).

**muse-glimmer-1.5** (`medium`): the same result in a fifth of the time
and a fifth of the tokens (4,004 against 19,817). Its thinking (about
9,000 characters) starts with its own short summary of the task, not with
a copy of it: the copy came only with `xhigh`. It weighed the one unclear
point, the heading whose next block does not fit, and chose what the
specification says. The code is plainer than at `xhigh` (blocks as dicts,
one comment per rule) and handles the same cases.

**gemma4:26b** (default thinking, `true`): the fastest writer by far (81 tokens
a second), so 4 minutes despite 18,657 tokens. Tidy-looking code with a
docstring per function, and the three hidden bugs above: the path starts
as `["Root"]` and loses or keeps it by how long the list is, and
`line.count('#')` is the level. Passed v1 in round 1, so the flow never
asked it to fix anything. The lesson for the post: 24 of 24 meant "no
test failed", not "right".

**qwen3.8:27b** (default thinking, `medium`; the first run with test set v2): 27 of
27 in round 1, so the three cases gemma4:26b got wrong were right at the
first go: the level is the number of leading `#` (`len(line) -
len(line.lstrip('#'))`), the path a list filtered by level. Between
qwen4 and glimmer `xhigh` in time, at about qwen4's tokens but writing
slower (31.4 against 40.7 a second). Plain code, all inside the one
function, a comment per step.

**gemma4:12b** (default thinking, `true`; test set v2): the first run in
which the fix rounds worked. Round 1: 9 of 27. Round 2: 10, the code
rewritten but most of the same tests still failing (17 of the 18 again).
Round 3: **25 of 27**, everything right but code blocks: a `#` inside a
fence and a blank line inside one still split it. It paid in tokens:
each round thought longer than the one before (13,153, 17,786, 27,638
tokens out), 19 minutes in all, where gemma4:26b needed 4 for one round
with hidden bugs. Only the round 3 code is complete in the record.

**gemma4:31b** (default thinking, `true`; test set v2; night run): the
dense sibling of gemma4:26b, and right where the 26B was not: 27 of 27
in round 1, the level counted from the leading `#` only, the path kept
by level (a stack popped while its top is as deep or deeper). Fewer
tokens than the 26B (9,850 against 18,657), but a dense model writes
slowly here (29.1 against 81.0 tokens a second), so 6 minutes against 4.
Same family, same thinking: the dense model got the details right that
the mixture of experts got wrong, in one run each.

**mistral-5-nano** (`think: low`; test set v2; night run): 28 of 28
(rescored) in round 1, and on the large document exactly the reference's
chunks. The most thinking of all runs at `low`: 22,488 tokens out
(about 95,000 characters of thinking, it weighed each unclear point of
the specification, e.g. blank lines inside code blocks), so 9 minutes
despite 42.5 tokens a second. Tidy code: a small `_Block` class with
`__slots__`, the chunk's text kept as it grows instead of joined again
for every block. The best builder of the earlier benchmark is also
right here, and the slowest of the right ones but glimmer `xhigh`.

**gemma4:e4b** (default thinking, `true`; test set v2; night run): 0 of
27 in every round, because the module never ran through: round 1 crashed
on every input (`IndexError`, `TypeError: sequence item 0: expected str
instance, list found`), rounds 2 and 3 with a closure bug (`NameError:
cannot access free variable 'line'`). The fastest writer of all (about
100 tokens a second), so three rounds in under 4 minutes. A thinking
model that got worse feedback than it needed: 27 lines with the same
error and the line of each *test*, never the line in *its* module where
it crashed.

That points at a change to the flow (not made yet, the runs stay
comparable): when tests fail with an exception, name the line of the
model's module where it was raised, once, instead of 27 test lines with
the same error.

**Second night** (test set v3, flow v2):

- **muse-glimmer-1.5 `low`**: 28 of 28 in **1 min 28 s** with 2,536
  tokens, the fastest right run of all. Glimmer was right at every
  level: `xhigh` 11:39, `medium` 2:20, `low` 1:28.
- **inkling-2-mini `medium`**: 28 of 28 in round 1, 9:52 with 22,909
  tokens.
- **qwen4 `low`**: the run that shows a gap in the flow. Round 1: 13 of
  28. Round 2: **27 of 28**, only the large document wrong (tables cut
  into pieces of one row each; the test named chunk 1 and its start).
  Round 3 then thought 29,607 tokens, filled the 32k context and gave
  no code at all: VAF's note "No answer: the context was full …" went
  into the tests as the module and failed as a syntax error. The round 2
  code, the best of the run, is lost: the report keeps only the last
  round, and the record shows it cut short. At `high` it was 28 of 28 in
  round 1.
- **qwen3.5:9b** (default): 5, then a syntax error twice (0, 0). The new
  message named the line (`chunker.py line 146`); round 3 broke it again.
- **qwen2.5-coder:32b** (no thinking): 4 of 28 in every round; round 3
  returned round 2's module unchanged. Size did not help the old coder
  (the 14B had 7).
- **devstral-small-2:24b** (no thinking): its module never finished:
  every round ran into the 60 s limit of the tests (an endless loop), and
  rounds 2 and 3 returned the same module, round 3 even after being told
  it was unchanged.

The new messages of flow v2 did not turn a failing run into a passing
one: what failed without thinking failed with better feedback too. They
made the failures readable (one line per crash, with the line in the
module).

**qwen3-coder:30b** (no thinking; test set v2; the first run of the
night script): fast, 1 min 20 s for all three rounds at about 80 tokens
a second, and wrong in the same way three times: 11 of 27. Even the
example in the specification fails: it drops the `#` from heading lines
(`"Contract"` instead of `"# Contract"`) and makes every block a chunk of
its own, so nothing is packed. Round 2 returned the **same module** as
round 1 (the round 3 prompt was identical, read from the cache at
167,130 tokens a second); round 3 changed 23 tokens and nothing that a
test sees. The same pattern as qwen2.5-coder:14b: a coding model without
thinking does not act on the failures.

**qwen2.5-coder:14b** (`false`, no thinking; still test set v1): the first run
with fix rounds, and they did nothing. Round 1: 7 of 24. Round 2 returned
the **same module, character for character**: the round 3 prompt was
identical to round 2's (2,856 tokens, read from the cache at 58,786 a
second). Round 3, the same prompt again, gave a shorter module: 6 of 24.
The code reads only `# ` as a heading (so `## B` is a paragraph) and lets
a heading swallow the lines after it. Seventeen failures at once, each a
test name and an assert line, were more than it could act on. Only the
round 3 code is complete in the record (`solutions/chunker/…_round3.py`, 6 of 27
with v2).

Two things the run shows about the flow (qwen3-coder:30b did the same;
gemma4:e4b adds a third, see its note):
when the fixed code equals the code before, another round with the same
prompt is wasted (a check could
say "unchanged" or stop); and in `fix_code` the code sits inside a
```` ```python ```` block and VAF's markers for outside data
(`<external_data input="code">`), which a weak model may read as part of
the code. Not changed yet: the runs so far stay comparable.

**qwen4** (`high`): twice as fast as glimmer, with less thinking and
faster writing. Tidy code (docstrings, a `NamedTuple` per block). One
oddity at the end: the signature says `List[dict]`, and a last line
patches the annotation to the specified `list[dict[str, str]]`
(`chunk_markdown.__annotations__["return"] = ...`) instead of writing it
in the signature.

## So far

- glimmer (at every level), qwen4 (`high`), qwen3.8:27b, gemma4:31b,
  mistral-5-nano and inkling-2-mini solve it in round 1;
  gemma4:26b looked as good with v1 and is not (its dense sibling 31B
  is). Hidden tests are only as
  good as their cases: reading the code found what the tests missed.
- The fix rounds: both coding models without thinking (qwen2.5-coder:14b,
  qwen3-coder:30b) returned their module unchanged in round 2 and did not
  get better; gemma4:12b (thinking) went from 9 to 10 to 25 of 27. With
  thinking, a small model used the failures; without, none did. Rounds
  cost time: gemma4:12b took 19 minutes for three.
- Time is where they differ, and the thinking level decides most of it:
  muse-glimmer-1.5 took 11 min 39 s at `xhigh` and 2 min 20 s at
  `medium`, both 24 of 24; qwen4 at its default `high` 5 min 12 s. At
  `medium`, glimmer is the fastest so far, even writing slower (31.7
  against 40.7 tokens a second), because it writes a third of qwen4's
  tokens.

## Adding a run

1. Run the flow, then `vaf flow record <run id>` (or *Run record* in the
   run view).
2. Save the record as `runs/<task>/<date>_<model>_<thinking>_<run id prefix>.md`.
3. Save the code of the answer (the code block at the end of the record)
   as `solutions/<task>/<same name>.py` and run `python3 rescore.py <task>`.
4. Add a row to the table and a note; check the record for anything
   private (paths, names) before committing. When tests are added, rescore
   all solutions and add a column.
