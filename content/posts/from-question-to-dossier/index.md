---
title: "From a question to a dossier: two flows instead of one agent"
date: 2027-01-03
tags: [flows, research, knowledge base, local models]
draft: true
---

"Find out what the web says about prompts for local models and write me
a summary." Sounds like a job for a chat agent with a web search. With a
local model it tends to go wrong somewhere in the middle: three pages
read, the fourth behind a paywall, the first one forgotten by the time
it writes. What comes out sounds plausible. Whether it's right is
another matter.

The [last post](../summarize-a-book/) showed a chat agent reading 15 %
of a book and summarizing all of it with a straight face. Research on
the web has the same problem, only with more pages and more ways to
fail. So in VAF this job is two flows from the example packs: *Collect
sources* finds and keeps the pages, *Synthesize documents* writes the
dossier. A model does the small jobs, code does the bookkeeping, and you
decide what's worth keeping.

## Collect sources: from a few queries to a knowledge folder

You give it a **topic** (a question, plus what doesn't belong), a few
**search queries** and a folder name. Then:

1. **Search.** One web search per query. A tool step, no model.
2. **Merge.** A small script combines the hits and drops duplicate URLs.
3. **Fetch.** Every page is read, four at a time. A paywall or a dead
   link becomes an error entry, and the run moves on.
4. **Filter.** Another script drops the failures and anything under
   2,000 characters: abstracts, landing pages.
5. **Rate.** One model call per page: does this help with the topic,
   and why? No tools, no thinking, a short JSON answer.
6. **Review.** You get a table of all candidates with the model's
   reason, and below it the list of pages to keep, pre-filled with the
   ones the model rated useful. Delete what you don't want, then submit.
7. **Keep.** The pages left in the list go into the knowledge base as
   Markdown, headings and all.

![The review step of Collect sources: the last candidates with the model's reasons, the pre-filled list of pages to keep, and the Submit button](review-keep.png)

Only step 5 uses a model, and it only ever sees one page and one
question. That's a job a 12B model does well. In the run for this post,
six queries found 48 candidates; 18 failed to load (paywalls, blocked
pages) and 3 were too short; gemma4:12b rated the other 27 in 2 minutes
23 seconds and called 24 useful. The whole run took under 6 minutes,
half of it me reading the table.

## Synthesize documents: from a folder to a dossier

Now there are twenty-odd documents in the folder, many of them longer
than a small model's context. *Synthesize documents* takes a **focus
question** and works through them:

1. **List** the documents in the folder. A tool, no model.
2. **Summarize each one** with the flow from the last post,
   [*Summarize a document*](../summarize-a-book/): every document is read
   in parts, to the end, and comes back as a short overview. Nothing
   is left to a search that might miss it.
3. **Write the dossier.** One model call gets all the overviews and
   writes it: an introduction, sections across the sources with the file
   name on every statement, contradictions, open questions, and the
   sources it didn't use, each with a reason.
4. **Check it by code.** A script reads the dossier and adds a short
   report. Is every number in one of the summaries? Is every cited file
   actually a source? Is every source either cited or set aside with a
   reason?

My run: 20 documents, 74 model calls with gemma4:26b, about four and a
half minutes.

Why gemma4:26b here and gemma4:12b for the rating? Rating one page
against one question is a small job, and the 12B does it fine. Writing
one dossier across twenty overviews is not. In an earlier test on four
papers, gemma4:26b cited every paper where the 12B dropped one, and was
faster too: it's a mixture of experts with 4B active. One model for both
flows works as well, if you'd rather keep it simple.

## Why not one agent?

- **It doesn't fit, or not comfortably.** Twenty pages of 8,000
  characters are about 40,000 tokens: too much for a 32k context, and
  even in a 128k one the middle gets lost. An agent reading them one
  after another forgets the early ones. The flow reads each document on its own and
  passes on only the overview.
- **It reads everything.** Every document, every part, every time. An
  agent decides how much to read, and a long loop reads less and less.
- **Small jobs.** Rate this page. Summarize this part. Write from these
  overviews. Small models are good at small jobs.
- **Checks that don't drift.** Duplicates, short pages, citations: code
  checks them, and code doesn't get tired.
- **You, where it matters.** The review sits between finding and
  keeping. Nothing ends up in the knowledge base that you didn't see.
- **A paper trail.** Every page, every rating, every step is in the run
  record. If a source is in the dossier, you can see why.

## What I learned on the way

**The topic is the rater's yardstick.** My first run had a short topic,
and queries a model had suggested from its own training: "Llama 3 and
Mistral", for a question about Qwen and Gemma. The rater was generous
and I was lazy. I took the pre-filled list as it was, including a course, a
review of a paper on verbs and a product comparison. The dossier later
set aside 16 sources as not used.

The second run had a topic with clear exclusions ("not ChatGPT or Claude
guides, nothing before 2025") and six short queries, one aspect each.
The rater sees the topic with every page, so this time its picks were
mostly right, and the official model docs from Google and Ollama made
it in.

**Short queries find more.** "agentic workflows ReAct loop prompt rules
Qwen4 Gemma4 technical report" finds whatever happens to contain all
those words. "Gemma function calling system prompt guide" finds the
guide.

**The check catches what the model glosses over.** In my dossier it
found two file names spelled slightly wrong. It also showed me two holes
in the check itself: sources cited in the text and still listed as "not
used", and a citation in brackets that wasn't a file at all ("[General
Reasoning/Extraction Rule]"). The check reports both now.

**A dossier is only as good as its sources.** Mine mixed rules for the
cloud APIs (`response_format`, `enable_thinking`) with rules for Ollama,
because the sources did. The dossier says where each rule comes from.
Which ones apply to you is still your call.

## Try it yourself

With VAF installed, add the example pack:

```
vaf examples add text
```

Start *Collect sources* from the Flows view, or just ask Trico (VAF's
built-in assistant). Give it
a topic as a question, say what doesn't belong, and add four to six
short queries, one aspect each. Go through the review table before you
click on: that's the step that decides how good the dossier gets. Then
run *Synthesize documents* on the same folder with your focus question,
and read the check at the end.

New to VAF? [Getting started](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/getting-started.md) shows how to install it and set up a first project.

One thing *Collect sources* doesn't do yet: look for scholarly papers.
The web search finds blogs about a study more easily than the study.
Next post: [teaching it to find papers](../build-a-flow/), with a flow
that builds flows.
