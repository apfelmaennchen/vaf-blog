---
title: "How the dossier flow was built: a flow that builds flows"
date: 2027-01-03
tags: [flows, build a flow, local models, how-to]
image: "builder-panel.png"
draft: true
---

The [last post](../from-question-to-dossier/) showed two flows,
*Collect sources* and *Synthesize documents*. I did not write either of
them by hand from scratch. A local model drafted both, in a flow that
comes with VAF: *Build a flow*. This post shows how you use it, what
comes back, and what I still had to do myself.

## What you do

1. In **Flows**, click ＋ for a new flow. The **Builder** panel opens
   beside the editor.
2. Describe what the flow should do. Plain language is fine.
3. Optionally give **example inputs** (a folder, a question). With them
   the builder can try the draft for real.
4. Click **Build** and wait. With qwen3.8:27b that is 10 to 20 minutes;
   the panel shows each round as it runs.
5. Read the result, then **Take over all**. The flow lands in the editor,
   unsaved, and you save it when you are happy.

![The builder panel beside the block editor: a request on top, the rounds below, the flow file at the bottom](builder-panel.png)

## What happens in those minutes

*Build a flow* is itself a flow, and you can open each step:

- **Building blocks** (code): everything the project has. Its agents,
  tasks, flows, and every tool with its arguments and what it returns.
  The model gets names instead of guessing them.
- **Draft** (model): the flow file, plus new task or agent files if it
  needs them.
- **Check** (code): does every step exist, every field, every argument?
  With example inputs, a **trial run**: the read-only tools and the
  scripts run for real, agents and anything that changes files only as
  samples.
- **Corrections** (model, up to two): the model gets its draft and the
  list of problems, and fixes only those.
- **Design review** (model, optional): a second model answers a short
  checklist. Is there an `on_error` on loops over outside data? Does
  thinking sit in the step that judges?
- **Result**: the flow, what the last check found, and the steps as
  facts: which step runs on which model, with or without thinking, where
  you review, what runs without asking.

The model only writes. Everything code can check, code checks.

## The request for Synthesize documents

This is roughly what I typed (the original was in German):

```text
A flow "Synthesize documents": a dossier on a question from all documents
of a knowledge folder.

Inputs: folder (a folder in knowledge/) and focus (the question).

Divide and conquer, no agent gets whole documents:
1. list_files lists the PDFs of the folder.
2. A script turns that into a list of paths.
3. A loop runs the existing flow summarize_document for each path,
   with on_error: collect, so one broken PDF does not stop the run.
4. A script joins the summaries under each file name; a failed document
   is named, not left out.
5. An agent without tools writes the dossier from the summaries:
   introduction, sections across the sources (a file name on every
   statement), contradictions, open questions. Nothing from outside.

Output: the dossier as Markdown.
```

That is more than "write me a dossier flow", on purpose. It names the
things a model would otherwise guess: the tools, the sub-flow, where a
run may fail. The rest is left to the builder.

Example inputs: my folder of papers on calling and job crafting, and a
question about them.

## What came back

qwen3.8:27b wrote the draft, gemma4:26b reviewed it, 11 minutes in all.
The first draft had its task file cut off. The check said so, one
correction completed it, and the last check found nothing. The flow did
what the request asked, with a sensible prompt for the dossier agent.

That was a usable flow, not yet a good one.

## From a draft to the example

1. **Run it for real and read the run record.** Eight minutes, a good
   dossier. But the dossier agent got every document's part-by-part
   summaries: almost 10,000 tokens for four PDFs. Fine for four, too much
   for fifteen. Reference lists were summarized too.
2. **Fix the parts, not the flow.** *Summarize a document* learned to
   skip reference lists, and the dossier task got a sharper line on open
   questions.
3. **Ask the builder for one change.** "Call summarize_document with
   with_parts: false … Change nothing else." One round, exactly that
   change, and the dossier agent now reads 70 % less at the same quality.
4. **Try a bigger model to run it.** gemma4:26b was faster than
   gemma4:12b and cited all four papers.
5. **Add what code can check, by hand.** The script at the end that
   checks numbers, file names and citations against the summaries: I
   wrote that myself.

*Collect sources* went the same way. Three models drafted it. gemma4:12b
forgot `on_error` (the first paywall would have stopped the run).
qwen3.8:27b added `on_error` to the search loop too, after the trial run
saw a query fail. That was the first correction that came from real data
rather than from the check.

## What I would tell you before your first build

- **Name what a model would guess.** Tools, the fields you want,
  "divide and conquer", what may fail. A vague request gets a plausible
  flow that does something slightly different.
- **Give example inputs.** Without them there is no trial run, and the
  trial finds what reading cannot: an empty search, a folder with no PDFs.
- **One change at a time, and say "change nothing else".** Small change
  requests come back exact. Big ones come back as a new flow.
- **The builder gets the mechanics right; you sharpen the prompts.**
  Loops, reviews, scripts and which step gets which model it does well.
  What counts as a source or a task in *your* work it cannot know. After
  the first real run, read what each agent was asked and add the missing
  sentence to its task.
- **Where you know the line, write it yourself.** Asking the builder to
  add one sentence to a prompt takes minutes; the task inspector takes
  seconds.
- **Try a chat first.** For a meeting transcript that fits into one
  call, a chat with thinking found as many tasks as a flow with parts.
  A flow earns its place with what a chat lacks: a review before
  anything happens, the same form every time, more items than one call
  holds.

## Which model builds

On my machine (Ryzen AI Max 385, 64 GB), **qwen3.8:27b** builds the
best flows. It is slow, 10 to 20 minutes, but it got every request right.
The faster mixture-of-experts models wrote flows that passed the check
and did not do the job. The builder also needs room: a thinking model
writing a whole flow file filled a 32k context, so VAF gives it more.

You can measure that yourself with `vaf bench-build`: it builds the same
requests with each model, overnight. More on that in a later post.

## Trying it

Open **Flows**, click ＋, describe a small job you do by hand every week,
and give it one example. Then read what comes back before you save it.

Next post: which local model for your agents, measured on your own
computer.
