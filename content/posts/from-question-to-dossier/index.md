---
title: "From a question to a dossier: two flows instead of one agent"
date: 2027-01-03
tags: [flows, research, knowledge base, local models]
draft: true
---

"Find out what the web says about prompts for local models and write me
a summary." A chat agent with a web search and a long enough loop could
try that. With a local model it usually goes wrong somewhere in the
middle: it reads three pages, loses the fourth to a paywall, forgets
what the first one said, and writes a summary that sounds plausible.

In VAF this job is two flows that come with the example packs:
*Collect sources* and *Synthesize documents*. Together they show what a
fixed workflow can do that one agent can't, and where a person still
has to look.

## Collect sources: from queries to a knowledge folder

You give it a **topic** (a question, with what does not belong), a few
**search queries** and a folder name. Then:

1. **Search:** one web search per query. A tool step, no model.
2. **Candidates:** a small Python script merges the hits and drops
   duplicate URLs.
3. **Fetch:** every page is read, four at a time. A paywall or a dead
   link is kept as an error entry; the run goes on.
4. **Filter:** another script drops the failures and pages under 2,000
   characters (abstracts, landing pages).
5. **Rate:** one small agent call per page: does this text help with the
   topic, and why? No tools, no thinking, a short JSON answer.
6. **Review:** you get a table of all candidates with the model's reason,
   the useful ones already ticked. You decide.
7. **Add:** the pages you kept go into the knowledge base as Markdown,
   with their headings.

Only step 5 uses a model, and it gets one page and one question at a
time. That is a job a 12B model does well: in my runs gemma4:12b rated
about 30 pages in two and a half minutes.

## Synthesize documents: from a folder to a dossier

Now the folder holds twenty or so documents, many of them longer than a
small model's context. *Synthesize documents* takes a **focus question**
and works through them:

1. **List** the documents of the folder (a tool, no model).
2. **Summarize each document** with another flow, [*Summarize a document*](../summarize-a-book/):
   it reads the document **in parts, completely**, summarizes each part
   and joins them into an overview. No passage is left to a search that
   might miss it.
3. **Write the dossier:** one agent call gets all the overviews and
   writes the dossier: an introduction, sections across the sources with
   the file name on every statement, contradictions, open questions, and
   the sources it did not use, each with why.
4. **Check by code:** a script reads the dossier and adds a short
   report. Is every number in one of the summaries? Is every cited file
   a source of this run? Is every source either cited or named with a
   reason?

My run: 20 documents, 74 model calls with gemma4:26b, about four and a
half minutes.

## Why not one agent?

- **Context.** Twenty pages of 8,000 characters do not fit into one
  call of a local model, and an agent that reads them one by one forgets
  the early ones. The flow reads each document on its own and passes on
  only the overview.
- **Completeness.** A document is read part by part to the end, every
  time. An agent decides how much it reads, and a tired loop reads less.
- **Small jobs.** Each model call has one job: rate this page,
  summarize this part, write from these overviews. Small models do small
  jobs well.
- **Checks that cannot drift.** Duplicates, short pages and citations
  are checked by code. A script does not get tired either.
- **A person where it matters.** The review sits between finding and
  keeping. Nothing lands in the knowledge base that you did not see.
- **A record.** Every step, every page and every rating is in the run
  record, so you can see why a source is in the dossier.

## What I learned on the way

**The topic is the rater's yardstick.** My first run had a short topic
and queries a model had suggested from its own training: "Llama 3 and
Mistral", for a question about Qwen and Gemma. The rater was kind and I
was lazy: I accepted the ticked list as it was, including a course, a
review of a paper on verbs and a product comparison. The dossier later
set aside 16 sources as not used.

The second run had a topic with clear exclusions ("not ChatGPT or Claude
guides, nothing before 2025"), and six short queries, one aspect each.
The rater sees the topic for every page, so the ticks were mostly right,
and the official model docs from Google and Ollama made it in.

**Short queries find more.** "agentic workflows ReAct loop prompt rules
Qwen4 Gemma4 technical report" finds what happens to contain all those
words. "Gemma function calling system prompt guide" finds the guide.

**The check finds what the model glosses over.** In my dossier it found
two file names spelled slightly wrong. It also showed me two gaps in the
check itself: sources that were cited in the text and still listed as
"not used", and a citation in brackets that was no file at all ("[General
Reasoning/Extraction Rule]"). The check reports both now.

**A dossier is as good as its sources.** Mine mixed rules for the cloud
APIs (`response_format`, `enable_thinking`) with rules for Ollama, because
the sources did. The dossier says where a rule comes from; telling which
apply to you is still your part.

## Trying it

With VAF installed, add the flows from the example packs and start
*Collect sources* from the Flows view, or ask Trico:

```
vaf examples add text
```

Give it a topic as a question with exclusions, and four to six short
queries. When it is done, run *Synthesize documents* on the same folder
with your focus question.

Next post: [how these two flows were built](../build-a-flow/), by a flow that builds flows.
