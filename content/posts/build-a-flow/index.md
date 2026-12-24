---
title: "Teaching a flow to find papers: a flow that builds flows"
date: 2027-01-10
tags: [flows, build a flow, local models, how-to]
image: "builder-panel.png"
draft: true
---

[*Collect sources*](../from-question-to-dossier/) searches the web. For
a lot of questions that's fine. For anything with research behind it,
it's not: a web search finds blogs about a study far more readily than
the study itself.

VAF has a tool for that, `openalex_search`. OpenAlex is a free catalogue
of scholarly papers, and the tool searches its titles and abstracts,
open access only, PDF link first. A chat agent can use it today. The
flow can't, because nobody put it in.

So let's put it in. Not by hand, though: VAF comes with a flow that
writes and changes flows, *Build a flow*, and a local model does the
work. This post walks through that one change: what I asked for, what
the builder did in those minutes, what came back, and what I'd tell you
before your first build.

## Opening the builder

1. Open *Collect sources* in **Flows**, switch to **Edit**, click
   **Builder**. The panel opens beside the editor, and the flow as it is
   goes along with your request.
2. Describe the change. Plain language is fine.
3. Give **example inputs**. With them the builder can try its draft for
   real.
4. Click **Build** and wait. The panel shows every round as it runs.
5. Read what comes back, then **Take over all**. The flow lands in the
   editor, unsaved. You save it when you're happy.

![The builder panel beside the block editor: a request on top, the rounds below, the flow file at the bottom](builder-panel.png)

## The request

Roughly this:

```text
Add scholarly papers from OpenAlex as a second source.

- Two optional inputs: paper_query (an English phrase in quotes) and
  year_from.
- Only when paper_query is set: a tool step openalex_search.
- Its hits join the web search's candidates before the pages are read:
  the pdf_url, else the url; a URL found twice only once; keep where each
  candidate came from.
- Reading, rating, review and adding stay as they are (scrape_website
  reads PDFs).
- The review table gets a column Source: web or paper.
```

That's more than "add papers to it", on purpose. It names what a model
would otherwise guess: the tool, the inputs, where the new hits go in,
what must not change, and how I want to see the result. The rest is the
builder's job.

The example inputs got a `paper_query` too, so the trial would call
OpenAlex for real.

## What happens in those minutes

*Build a flow* is a flow itself, and you can open every step:

- **Building blocks** (code): everything the project has. Its agents,
  tasks and flows, and every tool with its arguments and what it
  returns. For `openalex_search` that means its fields: `title`, `year`,
  `pdf_url`, `url`, `abstract` and so on. The model gets names instead
  of guessing them.
- **Draft** (model): the changed flow file, plus task or agent files if
  it needs new ones.
- **Check** (code): does every step exist, every field, every argument?
  With example inputs, a **trial run**: read-only tools and scripts run
  for real, agents and anything that changes something only as samples.
- **Corrections** (model, up to two): the model gets its draft and the
  list of problems and fixes just those.
- **Design review** (model, optional): a second model answers a short
  checklist. An `on_error` on loops over outside data? Thinking where
  something is judged?
- **Result**: the flow, what the last check found, and the steps as
  plain facts: which step runs on which model, where you review, what
  runs without asking.

The model only writes. Whatever code can check, code checks.

## What came back

qwen3.8:27b got it right in the first draft, in 13 and a half minutes:

- the two inputs, both optional;
- a condition that runs `openalex_search` only when `paper_query` is
  set;
- a script that joins the paper hits with the web hits, with the PDF
  link first and the origin attached to every candidate;
- the origin carried all the way through to the review table, as a
  column *Source*.

The trial called OpenAlex for real, and the papers turned up among the
candidates.

The mistake I expected didn't happen. The classic one with a new tool is
a script that reads its results with the field names of the *old* tool:
`openalex_search`'s hits under the names `websearch` uses. That's where
the tool's description pays off: every tool in VAF comes with a short
note on what it returns in a flow, and the builder gets that note. No
note, no chance.

A second trial without `paper_query` is worth the minute: the flow has
to run exactly as before when nobody asks for papers.

## What I'd tell you before your first build

- **Name what a model would guess.** Tools, fields, what may fail, what
  must not change. A vague request gets a plausible flow that does
  something slightly different.
- **Give example inputs.** Without them there's no trial, and the trial
  finds what reading can't: an empty search, a folder with no PDFs, a
  field that isn't there.
- **One change at a time, and say "change nothing else".** Small requests
  come back exact. Big ones come back as a new flow.
- **The builder gets the mechanics right; you sharpen the prompts.**
  Loops, reviews, scripts, which step gets which model: it does those
  well. What counts as a good source in *your* field, it can't know.
  After the first real run, read what each agent was asked and add the
  missing sentence yourself.
- **Where you know the line, type it yourself.** Asking the builder to
  add one sentence to a prompt takes minutes. The task inspector takes
  seconds.

The flows from the last post came about the same way. The builder
drafted both *Collect sources* and *Synthesize documents*. I ran them,
read the run records, and then fixed the parts: a sharper line in a
prompt, a sub-flow that returns less. The script that checks the
dossier's citations at the end I wrote by hand.

## Which model builds?

On my machine (Ryzen AI Max 385, 64 GB), three build requests, each
built twice, and judged by whether the flow actually does the job, not
just whether it passes the check:

- **qwen3.8:27b**: 6 of 6 right. Slow: 38 to 56 minutes for the three.
- **mistral-5-nano**: 6 of 6, about 20 minutes for the three. Needs
  about 51 GB.
- **inkling-2-mini**: 5 of 6.
- **muse-glimmer-1.5**: 4 of 6, and by far the fastest.

"No errors" doesn't mean right: fast models have written flows that
passed every check and didn't do what was asked. And a builder needs
room: a thinking model writing a whole flow file fills a 32k context, so
VAF gives it more.

You don't need the big model every day, though. A flow built on a big
computer runs on a small one: the builder is needed once, the flow every
day.

You can measure your own models with `vaf bench-build`: it builds the
same requests with each, overnight. More on that in the next post.

## Try it yourself

Open a flow you use, click **Builder**, and ask for one small change
with one example input. Then read what comes back before you save it.

New to VAF? [Getting started](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/getting-started.md) shows how to install it and set up a first project.

Next post: which local model for your agents, measured on your own
computer.
