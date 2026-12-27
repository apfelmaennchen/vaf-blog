---
title: "All tests passed. The code was wrong."
date: 2027-01-24
tags: [benchmarks, coding, local models, flows]
draft: true
image: "time-to-28.png"
---

gemma4:26b wrote a Markdown chunker, and all 24 hidden tests passed in
the first round. Then I read the code. It counted every `#` in a heading
line as its level, so `## C# basics` became a level-3 heading. Three
bugs in total, none of them tested.

That's the short version of a two-night experiment: 17 runs, 14 local
models, one coding task, and a harness that kept learning from what went
wrong. Here's what came out of it, and how to run it yourself.

## The setup

**The task:** a Markdown chunker for a search index. Split a document
into blocks (headings, paragraphs, lists, tables, code), pack whole
blocks into chunks of up to 260 tokens, keep the heading path ("Contract
› Payment"), split oversized tables with the header row repeated. A page
of precise rules, plus an example with its exact output.

**The harness:** a VAF flow called *Code bench*.

1. A model writes the module. No tools, just the specification.
2. Code runs hidden tests on it, in a temporary folder, with a time
   limit.
3. If tests fail, the model gets its code and the failures back. Up to
   three rounds.

The model never sees the tests, only the failures: test name, the line
that failed, the error.

**My machine:** AMD Ryzen AI Max 385 with 64 GB of shared memory, Linux,
Vulkan, Ollama 0.40.26, 32k context for every model.

## The results

Scored with the final test set (28 tests, more on that below):

| Model | Thinking | Tests | Rounds | Time |
|---|---|---|---|---|
| muse-glimmer-1.5 | `low` | **28** | 1 | **1:28** |
| muse-glimmer-1.5 | `medium` | **28** | 1 | 2:20 |
| qwen4 | `high` | **28** | 1 | 5:12 |
| gemma4:31b | on | **28** | 1 | 5:58 |
| qwen3.8:27b | `medium` | **28** | 1 | 6:37 |
| mistral-5-nano | `low` | **28** | 1 | 9:15 |
| inkling-2-mini | `medium` | **28** | 1 | 9:52 |
| muse-glimmer-1.5 | `xhigh` | **28** | 1 | 11:39 |
| gemma4:26b | on | 24 | 1 (passed the old tests) | 4:06 |
| gemma4:12b | on | 25 | 3: 9 → 10 → 25 | 18:58 |
| qwen4 | `low` | 27 → 0 | 3: 13 → 27 → nothing | 14:45 |
| qwen3-coder:30b | none | 11 | 3: 11 → 11 → 11 | 1:20 |
| qwen2.5-coder:14b | none | 6 | 3: 7 → 7 → 6 | 2:27 |
| qwen2.5-coder:32b | none | 4 | 3: 4 → 4 → 4 | 5:05 |
| qwen3.5:9b | default | 0 | 3: 5 → syntax error twice | 4:19 |
| gemma4:e4b | on | 0 | 3: crashed every time | 3:40 |
| devstral-small-2:24b | none | 0 | 3: endless loop every time | 7:51 |

![Time to 28 of 28: muse-glimmer-1.5 low 1:28, medium 2:20, qwen4 high 5:12, gemma4:31b 5:58, qwen3.8:27b 6:37, mistral-5-nano low 9:15, inkling-2-mini medium 9:52, muse-glimmer-1.5 xhigh 11:39](time-to-28.svg)

One run per model and setting, so read it as observations, not a
ranking. Every run record is in the repo, linked below.

## What I learned

**1. Passing tests doesn't mean right.** gemma4:26b passed all 24 tests
of the first version. Reading the code turned up three bugs the
specification covers: the `#` counting, a stray "Root" in the path when
a document starts with `##`, and a path kept by list length instead of
level. I added a test for each. Its dense sibling, gemma4:31b, got all
three right on the first try. One run each, but a nice contrast.

**2. A big realistic input finds what small cases miss.** I generated a
2.9 MB Markdown document (400 sections, tables up to 300 rows, code
blocks) and compared every solution with my own reference, chunk by
chunk. Every solution with all small tests passed produced exactly the
reference's 2,694 chunks. The others fell apart: gemma4:26b put 506
chunks under the wrong heading path, gemma4:12b made 7,122 chunks instead
of 2,694, one coder crashed. That document is now test 28, and it tells
a failing model which chunk went wrong first.

**3. Fix rounds only help models that think.** gemma4:12b went from 9 to
10 to 25 of 28: it actually used the failures. The coding models without
thinking didn't. qwen2.5-coder and qwen3-coder sent back the exact same
module in round 2. devstral did it again even after being told its code
hadn't changed.

**4. The thinking level sets the time, not the quality.** muse-glimmer-1.5
was right at every level: 11:39 at `xhigh`, 2:20 at `medium`, 1:28 at
`low`. Same tests, an eighth of the time. Speed and length of the code
told nothing apart, by the way: every working solution chunks 2.9 MB in
30 to 50 ms, and shorter wasn't better.

**5. The harness learned more than the models.** Every failure showed a
gap in the flow, and each got fixed:

- A model returns the same code again → the next prompt says so.
- A crash shows up as 27 identical lines → now one line, with the place
  in the model's own code where it happened.
- A model runs out of context and answers with VAF's "no answer" note →
  that note was tested as Python. qwen4 `low` had 27 of 28 in round 2,
  then lost it all in round 3. Now an answer without code isn't run, and
  the best round is kept.

The models didn't change between the two nights. The results did,
because the flow around them got better. Which is kind of the point of
this whole blog.

## Try it yourself

You need VAF and Ollama ([getting started](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/getting-started.md)),
and the files from the
[benchmark folder](https://github.com/apfelmaennchen/vaf-blog/tree/main/benchmarks/code-bench).

1. Copy the contents of `project/` into a VAF project folder, next to
   its `agents/`, `tasks/` and `flows/`.
2. Set your model in `agents/python_coder.md` (`model:`), and a thinking
   level if you like (`think: low`).
3. Run it:

   ```
   vaf flow run code_bench -i task=chunker
   ```

   or from the Flows view.
4. The report shows the tests per round and the best code. The run
   record (`vaf flow record <run id>`) has time and tokens.

Want to run a whole list overnight? `night.sh` goes through models one
by one and saves every record:

```
PROJECT=<your-project> TASK=chunker bash night.sh
```

One warning: the model's code runs with your rights. It's a temporary
folder with a time limit, not a sandbox. Read the code before you use
it anywhere else.

## Add your own task

The chunker is one task. Adding another is a folder:

```
bench/<your-task>/
├── task.json      # {"module": "solution", "function": "solve", "title": "..."}
├── TASK.md        # what the model gets
└── test_*.py      # hidden tests, plain asserts
```

Copy `bench/_template/`, fill in the three files, and run
`vaf flow run code_bench -i task=<your-task>`.

What worked for the chunker:

- **Precise rules.** Name the signature, every rule the tests check, and
  give one example with its exact output.
- **A solution of your own first.** It should pass all your tests, and a
  naive one clearly fewer. Keep it out of the task folder: the flow
  copies every `.py` there into the test run.
- **One big realistic input** with your solution's output as the answer
  key. It found more than all small cases together.
- **Messages after asserts.** `assert got == want, f"... expected ..."`
  is what a fix round actually reads.

Limits for now: Python, one module, the standard library, 60 seconds for
all tests, no network.

## Join in

I'd love to see this grow beyond my one machine and my one task:

- **Run it on your hardware.** Especially with 8–16 GB, or on a Mac. Does
  gemma4:12b also need three rounds? Does glimmer stay right at `low`?
- **Bring a task.** A date parser, a calendar's free slots, a small
  expression evaluator: anything with clear rules and nasty edge cases.
  A pull request with a task folder is very welcome.
- **Tell me what's wrong.** With the tests, the flow, my reading of the
  results.

Open an issue in the
[blog repo](https://github.com/apfelmaennchen/vaf-blog), or find me in
the Reddit threads where I post these. Which model would you want to see
in the next round?

Every run behind this post, its code and how each claim maps to it: [the run records and solutions](https://github.com/apfelmaennchen/vaf-blog/tree/main/benchmarks/code-bench).

New to VAF? [Getting started](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/getting-started.md) shows how to install it and set up a first project.
