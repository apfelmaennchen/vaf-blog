---
title: "Summarizing a book with a local model"
date: 2026-12-27
tags: [flows, summaries, knowledge base, local models]
draft: false
image: "run-hoelderlin.png"
---

Ever tried to get a local model to summarize a whole book? I did, with
*Frankenstein*: the Project Gutenberg EPUB, about 110,000 tokens. A chat
agent on gemma4:26b, a file tool to read with, and the request "main
themes, characters and their roles".

Its first answer was to suggest running a flow that comes with VAF
instead. Fair enough: that flow is what this post is about. I told it
to read the book itself.

**With a 32k context**, it read the opening and chapters 1, 5 and 10.
That's about 15 % of the book. Then it wrote a confident summary of the
whole novel, without a word about the 85 % it skipped. I asked: "What
about the rest?" It read chapter 11 and told me everything up to the
last page: the mate the creature demands, Clerval and Elizabeth
murdered, the chase across the Arctic ice. Correct, every bit of it. And
not one line of it read. It didn't need to: every model has seen
*Frankenstein* many times in training.

**With a 128k context**, it read five big pieces, about 55 % of the
book, in under three minutes. It skipped most of chapters 19 to 23: the
destroyed companion, Clerval's murder, the wedding night. And here's the
odd part: it *did* read chapter 17, where the creature demands a mate,
and the mate still isn't in the summary. That's the turn the whole
second half hangs on.

![How much of Frankenstein was read: the chat with a 32k context 15 %, with a 128k context 55 %, the flow 100 %](how-much-was-read.svg)

So a famous book is a bad test for reading. But it's a good warning.
With your own report, contract or manuscript, there's no memory to fill
the gaps. The skipped parts are just gone, and the summary sounds
exactly as sure of itself.

**Update, 27 December.** A reader suggested the obvious control: ask the
same model without the book. I did, and ran the 32k chat once more with
it.

- **Without the book:** 24 seconds, a clean overview of the themes and
  characters, all from memory, nothing wrong. For this question, better
  than either chat that had the book.
- **With the book, again:** this time it read in order, ten calls, 66 %
  of the book, nothing skipped. Then it hit VAF's limit of ten tool
  rounds. And its context had stayed at about 27,000 tokens since the
  fourth call, because older tool results get shortened to fit 32k: by
  the time it wrote, the early chapters were gone. The answer covered
  chapters 11 to 18, about a quarter of the book. No Walton, no creation,
  no ending. And again, no word that anything was missing.

So this time the model wasn't the problem: it read diligently. The
harness around it was: a cap on tool rounds and a context that forgets
the start. That's the case for a flow, where every call starts small and
fresh. What stays the model's fault: it never said it hadn't finished.

The rest of this post is about doing it properly: a flow that reads
every page, what still goes wrong, why search isn't the answer, and how
small a model you can get away with.

## Cut it up, read it all

The trick is old: map-reduce. Summarize every part on its own, then
write one summary from the part summaries. In VAF that's the flow
*Summarize a document*, five steps:

1. **Cut along the chapters.** The book goes into the knowledge base
   first, where indexing cuts it into small chunks. A tool step (no
   model) groups them into reading portions of up to 4,700 tokens. Short
   sections share a portion, long chapters get split, and every portion
   keeps its chapter title.
2. **Skip what says nothing.** A short script drops reference lists and
   the Project Gutenberg license. No point paying model calls for those.
3. **Read every portion, in order.** One model call per portion: "3 to 8
   bullet points, with the facts." The model doesn't decide how much to
   read. Nobody gets tired in chapter 14.
4. **Glue it by code.** A script stacks the part summaries under their
   chapter titles. Gluing text doesn't need a model.
5. **One overview.** A last call reads all part summaries and writes the
   overview, with the part each key point comes from.

![The flow Summarize a document in the block editor: the inputs, a tool step that plans the parts, a script, the loop over the parts; the flow file beside it](flow-editor.png)

For *Frankenstein* that's 43 parts (the letters, the chapters, and,
embarrassingly, two parts of Gutenberg's license, which the script
skips now). Each call reads about 2,700 tokens. The overview reads all
43 summaries, 10,000 to 13,000 tokens. That fits a 32k context easily.

And every call starts fresh. The 128k chat, by contrast, sent everything
it had read so far again in each round: 8,000 tokens in the first, 67,000
in the last. That last round alone took a minute.

## Chunks that know where they are

Most chunkers cut every N tokens, add some overlap in case a sentence got
sliced in half, and keep a page number if you're lucky. VAF's chunker
was built for the knowledge search, and does a few things differently
that pay off here:

- **It cuts at the structure.** EPUB chapters, PDF headings (found by
  font size), paragraphs, tables. A chunk is filled with whole blocks,
  and a heading always starts a new one. So no chunk has the end of
  chapter 4 and the start of chapter 5.
- **Every chunk knows its place**, as a heading path like "Frankenstein ›
  Chapter 5". That's where the part titles come from.
- **It cleans before it cuts.** Page headers, footers, link URLs and
  footnote marks go first. Otherwise every part would carry its share of
  "page 3/10", and a small model summarizes noise as faithfully as the
  story.
- **No overlap.** When chunks end between whole paragraphs, there's
  little to repeat. And in the search tests, overlap made things worse.

## Where it goes wrong: the merge

Summarizing one part is easy for a model: one text, one job. Merging 43
summaries into one overview is where things slip. Each of my runs on
*Frankenstein* slipped differently:

- **A quote that isn't one.** The chapter 10 summary said the creature
  "argues that his benevolence was turned to malice by misery". In
  gemma4:26b's overview that became a quote, in quotation marks:
  "malice was turned to malice by misery and isolation". The book says
  "I was benevolent and good; misery made me a fiend." The overview
  never saw the book, only summaries, so a paraphrase came back as a
  quote. Garbled, too.
- **No climax.** gemma4:12b lists the deaths of William, Justine and
  Clerval, and forgets Elizabeth, murdered on her wedding night. Ten key
  points from 43 summaries means dropping a lot, and the model drops by
  what *sounds* important.
- **Wrong order.** gemma4:e4b has the creature confront Victor first and
  Victor destroy the half-made companion after. In the book it's the
  other way round. Every part summary was right; the order got lost in
  between.
- **Wrong speaker.** qwen4's chapter summary says correctly that *the
  stranger* (Victor) calls people "unfashioned creatures, but half made
  up". Its overview gives the line to *the creature*.

The fix isn't a smarter overview. I tried a second pass that compares
parts, on meeting transcripts, and it made things worse. What helps is
being able to check: every key point names its part, and the report
keeps all part summaries under the overview. Elizabeth's death is right
there in the summary of chapter 23, in all runs.

And if the text fits the context: don't cut it at all. One call that
sees everything beats any split. Map-reduce is for texts that don't fit,
not a better way to summarize.

## Why not just use RAG?

VAF has a knowledge search: ask a question, get the best matching
chunks. For "what does the contract say about notice periods?" that's
exactly right.

For a summary it's exactly wrong. No question matches a whole book. A
search for "main points" returns ten chunks that happen to *sound* like
main points: about 2 % of the book, and a summary that sounds just as
sure. So the flow uses the index only to cut the book, and reads all of
it.

## Telling it what you care about

You rarely want "everything". The flow takes a **focus**: "the main
points" by default, "the main themes, characters and their roles" in my
runs, or "what the book says about remote work". Every part is
summarized with that in mind, and a part with nothing on it says so in
one line.

It's like a search query, except the whole book still gets read. A focus
makes the summary shorter, not blinder.

## A book the models don't know

*Frankenstein* lets a model cheat. So I picked something few models will
have seen: *Der kranke Hölderlin*, Wilhelm Waiblinger's account of the
poet Friedrich Hölderlin in his years of illness, written in the 1820s,
with an introduction from after 1909. German, from Projekt Gutenberg,
and short: about 25,000 tokens.

| Setup | Read | Time | What went wrong |
|---|---|---|---|
| chat, gemma4:26b, 32k | all, in 4 calls | 1 min 58 s | carpenter's house in Nürtingen; the introduction left out; answered in English to a German request |
| chat, gemma4:26b, 128k | all, in 3 calls | 1 min 5 s | carpenter's house in Nürtingen |
| flow, gemma4:26b | 7 parts | 1 min 10 s | takes the narrator for "the Baron" |
| flow, qwen4 | 7 parts | 3 min 34 s | invents a "Baron von Im Hof" |

**When it fits, the chat reads it all.** Both chats read every page, and
both summaries are good. That's the rule from above.

**Reading it all isn't getting it all right.** Hölderlin spent his last
36 years in a carpenter's house in Tübingen. The book never puts the town
right next to the carpenter, but it's everywhere around it: the clinic
in Tübingen, a friend's garden by the town gate, the narrator's garden
house on the Österberg. Nürtingen is where his mother lived. Both chats
read all of it and wrote Nürtingen anyway. The flow got it right with
qwen4 and named no town with gemma4:26b.

**Without memory, a slip stays.** In his illness, Hölderlin addressed
his visitors as "Herr Baron". Both flow runs took that for who the
narrator *is*; qwen4 even made a name of it. With *Frankenstein*, the
model's memory would have caught a slip like that. Here nothing does,
and it reads perfectly plausible. You find it because the part summaries
are there: the slip is in one part, and one part is quick to check
against the book.

![A run of the flow on Der kranke Hölderlin: one read and one summary per part, each call using 8 to 20 % of a 32k context; the overview on the right](run-hoelderlin.png)

## Which model, and how small?

The flow on *Frankenstein*, on my computer (a Ryzen AI Max with 64 GB):

| Model | Time | The overview |
|---|---|---|
| gemma4:e4b | 2 min 51 s | in order and fairly complete, but never names Victor ("the narrator"), one pair of events reversed, themes mostly gone |
| gemma4:26b | 4 min 23 s | every main character with their role, the themes, the frame story; one garbled quote |
| gemma4:12b | 8 min 19 s | good, but no Elizabeth |
| qwen4 | 10 min 14 s | the richest, with real quotes; one line given to the wrong speaker |

Yes, the 26B is twice as fast as the 12B. It's a mixture of experts with
only 4B parameters active per token. qwen4 is bigger still: about 56B in
Ollama's Q4 build, also a mixture of experts, judging by its pace with
about 3B active (Ollama doesn't say). It isn't slow per token; it writes
twice as much per part, so its overview has twice as much to read.

How small can you go? gemma4:e4b runs on computers with 8 to 16 GB. It
read the whole book in under three minutes and got the plot right,
apart from one swapped pair. What it lost is what needs the big picture:
names, order, themes. So the obvious next try is a split: the small
model for the 43 part calls, a bigger one for the single overview. The
flow allows that, since each step names its own agent. I haven't
measured it yet.

Two more things matter more than the model:

- **Portion size against context.** 4,700-token portions suit a 32k
  context. Smaller context, smaller portions.
- **Don't switch models back and forth.** Ollama reloads a model when
  the model or the context size changes. The split above reloads once,
  before the overview, which is fine. Alternating models inside the loop
  would reload 43 times.

The summarizer runs without thinking, at temperature 0.3. "Say what this
text says" doesn't need much thinking.

## Try it yourself

With VAF installed, add the example pack:

```
vaf examples add text
```

Grab *Frankenstein* as an EPUB from Project Gutenberg, drop it into a
knowledge folder and index it (*Knowledge*). Start *Summarize a
document* from the Flows view with the file's path, as *Knowledge ›
Files* shows it (e.g. `books/pg84-images-3.epub`), and a focus.

Then ask a chat agent for the same summary, and look at its tool calls.
How much of the book did it actually read?

Every run and chat behind this post, with what was read and when: [the run records and sessions](https://github.com/apfelmaennchen/vaf-blog/tree/main/benchmarks/summarize-a-book).

New to VAF? [Getting started](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/getting-started.md) shows how to install it and set up a first project.

Next post: [from a question to a dossier](../from-question-to-dossier/), where this flow
summarizes every document in a folder, and another one collects the
documents first.
