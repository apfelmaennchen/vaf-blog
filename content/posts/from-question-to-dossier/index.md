---
title: "From a question to a dossier: two flows instead of one agent"
date: 2027-01-02
tags: [flows, research, knowledge base, local models]
draft: false
---

"Find out what the web says about prompts for local models and write me
a summary."

Sounds like a job for a chat agent with a web search. With a local
model it usually goes wrong somewhere in the middle: three pages read,
the fourth behind a paywall, and by the time it starts writing, the
first one is gone. What comes out sounds plausible. Whether it's right
is another story.

In the [last post](../summarize-a-book/) a chat agent read 15 % of a
book and summarized all of it with a straight face. Research on the web
has the same problem, just with more pages and more ways to fail.

So in VAF (Visual Agent Forge) this job is two flows from the example
packs. *Collect sources* finds and keeps the pages, *Synthesize
documents* writes the dossier. The model gets the small jobs, code does
the bookkeeping, and you decide what's worth keeping.

## Collect sources: from a few queries to a knowledge folder

You give it a **topic** (your question, plus what doesn't belong), a
handful of **search queries** and a folder name. Then:

1. **Search.** One web search per query. A tool step, no model.
2. **Merge.** A small script combines the hits and drops duplicate URLs.
3. **Fetch.** Every page is loaded, four at a time. Paywall or dead
   link? That becomes an error entry, and the run moves on.
4. **Filter.** Another script drops the failures and anything under
   2,000 characters: abstracts, bare landing pages.
5. **Rate.** Now a model, one call per page: does this help with the
   topic, and why? No tools, no thinking, a short JSON answer.
6. **Review.** You get a table of all candidates with the model's
   reasons, and below it the list of pages to keep, pre-filled with the
   ones the model liked. Delete what looks like junk, then submit.
7. **Keep.** What's left in the list goes into the knowledge base as
   Markdown, headings and all.

![The review step of Collect sources: the last candidates with the model's reasons, the pre-filled list of pages to keep, and the Submit button](review-keep.png)

Only step 5 uses a model, and it only ever sees one page and one
question. A 12B model handles that fine.

In my run for this post, six queries found 48 candidates. 18 failed to
load (paywalls, blocked pages), 3 were too short. gemma4:12b rated the
other 27 in 2 minutes 23 seconds and called 24 useful. The whole run
took under 6 minutes, and half of that was me reading the table.

## Synthesize documents: from a folder to a dossier

Now there are twenty-odd documents in the folder, many of them longer
than a small model's context. *Synthesize documents* takes a **focus
question** and works through them:

1. **List** the documents in the folder. A tool, no model.
2. **Summarize each one** with the flow from the last post,
   [*Summarize a document*](../summarize-a-book/). Every document is
   read in parts, to the end, and comes back as a short overview.
   Nothing is left to a search that might miss it.
3. **Write the dossier.** One model call gets all the overviews and
   writes it: an introduction, sections across the sources with the
   file name on every statement, contradictions, open questions, and
   the sources it didn't use, each with a reason.
4. **Check it by code.** A script reads the dossier and adds a short
   report. Is every number in one of the summaries? Is every cited file
   actually a source? Is every source either cited or set aside with a
   reason?

My run: **24 documents, 61 model calls with gemma4:26b, just under four
minutes.**

Why gemma4:26b here and gemma4:12b for the rating? Rating one page
against one question is a small job. Writing one dossier across twenty
overviews is not. In an earlier test on four papers, gemma4:26b cited
every paper where the 12B dropped one, and it was faster too: it's a
mixture of experts with 4B active. One model for both flows works as
well, if you'd rather keep it simple.

For contrast I let qwen4 summarize and write too, with the example's
settings. It took **16 and a half minutes**, four times as long. But it
found something on the question in 35 of 36 parts (gemma4:26b: 17),
cited every source, and sorted the dossier by subject instead of by
model: native formats, chat templates, tool descriptions, structured
output by grammar instead of by prompt, schemas and sampling. The most
thorough dossier of all my runs. With Qwen's recommended sampling and
speculative decoding it still took 15 minutes 47. The cost is the
model's size, not its settings.

## Why not one agent?

- **It doesn't fit, or not comfortably.** Twenty pages of 8,000
  characters are about 40,000 tokens. Too much for a 32k context, and
  even in a 128k one the middle gets lost. The flow reads each document
  on its own and passes on only the overview.
- **It reads everything.** Every document, every part, every time. An
  agent decides for itself how much to read, and a long loop reads less
  and less.
- **Small jobs.** Rate this page. Summarize this part. Write from these
  overviews. Small models are good at small jobs.
- **Checks that don't drift.** Duplicates, short pages, citations: code
  checks them, and code doesn't get tired.
- **You, where it matters.** The review sits between finding and
  keeping. Nothing ends up in the knowledge base that you didn't see.
- **A paper trail.** Every page, every rating, every step is in the run
  record. If a source is in the dossier, you can see why.

## The same question in the chat

To be fair, I asked VAF's default chat agent the same question: same
model, same folder. It searched the knowledge base twice, opened two
passages and answered in **48 seconds**. The flow took four minutes.

It got the main point right: use each model's native tool calling
format, a forced one degrades over time. It even had Qwen's XML tags in
the system prompt.

Then it got thin. Gemma's row in its table was the definition of
function calling, not a way to prompt it. For Mistral it recommended a
fine-tune from 2023, with the official Mistral docs in its search hits,
unopened. Structured output, half the question, wasn't there at all.
And it began with "Based on the documents in the `local-prompts`
folder", after reading a few hundred characters of ten hits.

The dossier had, per model, the actual formats (Qwen's `<tool_call>`,
FunctionGemma's `developer` role and `<start_function_call>`, the
Mistral fine-tune's `<multiplefunctions>`), a section on structured
output in Ollama (`format`, temperature 0, flat schemas for small
models), and a list of the sources it left out, with reasons.

Same lesson as with the book: the chat finds the headline and fills the
rest with what sounds right. For "what's the gist?", 48 seconds is a
good deal. For something you'll act on, read everything.

## "What about an agent with a 128k context?"

Fair question. The 24 documents come to about 72,000 tokens. So I wrote
an agent with nothing but `list_files` and `read_file`, gave gemma4:26b
a 131k context, and a prompt that said twice: read every file
completely before you write anything. Then the same dossier structure
as the flow.

- **Without thinking:** it listed the 24 files, read the first five in
  alphabetical order, and wrote. Twice, at temperature 0.7 and 0.3: the
  same five files, the same 20,000 tokens of context. The dossier cited
  four documents. The other nineteen were under "Sources not used",
  each with a reason ("too thin", "repeats information found in the
  Ollama guide"). It had opened none of them. Qwen, a third of the
  question, was nearly missing.
- **With thinking:** it made itself a numbered list of the 24 files and
  worked through it, "Next file: …". It read 22, then wrote "I have read
  all 24 files". The two it skipped were set aside as "only repeats
  others" and "too thin". One of them held the best measurement in the
  whole folder: 0 of 10 valid JSON objects from a 0.5B model asked
  politely, 10 of 10 with a grammar. 4 minutes 42, and the last call had
  72,768 tokens of prompt. The dossier was about as good as the flow's:
  15 sources against 14, plus two sections across the models.
- **A small model, gemma4:e4b, with thinking:** the fastest of all, 2
  minutes 9. It numbered the files too, then lost count. It read two
  files twice, read the first one again as "the twentieth", never
  opened one, and got another path wrong. "I have now read all 24
  files." 11 sources cited.
- **qwen4, without thinking:** the only one that read everything, 24 of
  24, the long files in several reads. Its introduction was the best of
  all my runs, sorting the documents by kind and naming where they
  disagree. Then the dossier broke off at "for Qwen, the \`", the same
  parser bug as below. This time VAF said so, right above the answer:
  "The model wrote 6,074 tokens, but only about 364 arrived as text."

Then I gave the flow's writer thinking too. At temperature 0.7 it
cited 17 and forgot none, in about 6 minutes for the whole flow. At 0.3 its thinking
looped ("Wait, I should check if I used …") until I stopped it.

| | 26B, 128k, no thinking | 26B, 128k, thinking | e4b, 128k, thinking | qwen4, 128k, no thinking | Flow, 26B, writer thinking, 0.7 |
|---|---|---|---|---|---|
| Documents read | 5 of 24 | 22 of 24, says 24 | 22 of 24, says 24 | 24 of 24 | 24 of 24 |
| Sources cited | 4 | 15 | 11 | cut off | 17 |
| Largest prompt | 20,000 | 72,768 | 80,225 | 83,259 | 7,714 |
| Time | 1 min | 4 min 42 | 2 min 9 | 5 min 56 | about 6 min |
| Says what it skipped | no | no | no | skipped nothing | the check does |

What I take from it:

- **Reading in parts isn't worse than everything at once.** With the
  same model, the flow's dossier cited as many sources or more, at a
  tenth of the context. So it runs on a machine with far less memory.
  That's one question and one model, but I had expected the opposite.
- **A big context doesn't make a model read.** gemma decided for itself
  when it had enough, whatever the prompt said. Only qwen4 read it all.
- **It doesn't tell you what it left out.** It gives reasons for it.
- **The writer can't bring back what the summarizer dropped.** None of
  the gemma writers found a real contradiction (the e4b named two ways
  to the same goal as one), or used the two sources the summarizer had
  marked as off the question in the flow runs (the Mistral docs, OceanToken's guide to
  Qwen function calling). Only qwen4 as summarizer did, in the flow. What gets
  through is decided when the parts are read.

## What I learned on the way

**The topic is the rater's yardstick.** My very first collection, before
the folder above, had a short topic,
and queries a model had suggested from its own training: "Llama 3 and
Mistral", for a question about Qwen and Gemma. The rater was generous
and I was lazy. I took the pre-filled list as it was, including a
course, a review of a paper on verbs and a product comparison. The
dossier later set aside 16 sources as not used.

The second run had a topic with clear exclusions ("not ChatGPT or
Claude guides, nothing before 2025") and six short queries, one aspect
each. The rater sees the topic with every page, so this time its picks
were mostly right, and the official model docs from Google and Ollama
made it in.

**The question is the summarizer's yardstick too.** My first focus was
"What rules for tool calling prompts hold for local models, and where
do Qwen, Gemma and Mistral differ?" A comparison. But each page is
about one model, so 29 of 36 parts came back with "nothing on the
focus". "How should tool calling and structured output be prompted for
local models such as Qwen, Gemma and Mistral?" got content from twice
as many parts. Let the dossier do the comparing; the summaries only
need to collect.

**Short queries find more.** "agentic workflows ReAct loop prompt rules
Qwen4 Gemma4 technical report" finds whatever happens to contain all
those words. "Gemma function calling system prompt guide" finds the
guide.

**The check catches what the model glosses over.** In my dossier it
found two file names spelled slightly wrong. It also showed me two
holes in the check itself: sources cited in the text and still listed
as "not used", and a citation in brackets that wasn't a file at all
("[General Reasoning/Extraction Rule]"). The check reports both now.

**Quotation marks are a claim too.** The qwen4 dossiers put phrases in
quotation marks that read like the sources' own words. Some were German
translations of English sources. So the check now looks up every quote
of three words or more in the file it is cited for: a plain search, no
model. On a rerun of the qwen4 dossier it flagged eight quotes, and
none of them is in a source word for word. "significantly enhances
function-calling accuracy" drops a word: the Gemma docs say "significantly
enhances its function-calling accuracy". "format this into an article" is real, but from another source
than the one cited. The rest are the dossier's own short forms in
quotation marks: "below 7B fragile", "0.5B copies, 1.5B judges". My
first version searched the whole folder instead of the cited file and
raised three false alarms, because the right passage wasn't among its
ten hits.

**Same flow, same input, quite different results.** The flow is
deterministic: the same documents, cut into the same parts, read in the
same order, checked by the same code. What the models write in it
isn't. With gemma4:12b, gemma4:26b and qwen4, 24, 17 and 35 of the 36
parts came back with something on the question. Two dossiers were
sorted by model, one by subject. One set aside eight sources, one none.
The flow makes sure everything is read and checked. It doesn't make the
answer. That's why the last step is code, and why the run record keeps
every answer.

**Spend the big model on reading, not on writing.** I tried a small
summarizer (gemma4:e4b) with a big writer. It saved no time: 4 minutes
23 with gemma4:26b as writer, against 3 minutes 56 with gemma4:26b for
both. The 26B reads hardly slower, and two models mean loading twice.
And the dossier was the thinnest of all my runs. The e4b read the
question too literally ("does not give general guidance for the
requested models"), and the writer believed it: eight sources set
aside, three dropped without a word, among them two that every other
dossier leaned on, and "no contradictions were found". The writer only
sees what the summaries let through.

**Watch out for the parser.** With qwen4 as writer the dossier stopped
mid-sentence, right where it was about to show Qwen's `<tool_call>`
tag. Ollama's parser for qwen4 took the token in the text for a real
tool call and dropped everything after it, without an error. The run
record showed 5,056 tokens written for about 1,800 that arrived. VAF
now warns when the two are far apart.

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
built-in assistant). Give it a topic as a question, say what doesn't
belong, and add four to six short queries, one aspect each. Go through
the review table before you click on: that's the step that decides how
good the dossier gets. Then run *Synthesize documents* on the same
folder with your focus question, and read the check at the end.

Every run behind this post, the chats included: [the run records and the sessions](https://github.com/apfelmaennchen/vaf-blog/tree/main/benchmarks/from-question-to-dossier).

New to VAF? [Getting started](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/getting-started.md) shows how to install it and set up a first project.

Since I ran these, *Collect sources* has learned one more thing: with
*Also scholarly papers (OpenAlex)* it searches open access papers too,
not only the web, which finds blogs about a study more easily than the
study. How that option came in, built by a flow that builds flows, is a
post of its own.
