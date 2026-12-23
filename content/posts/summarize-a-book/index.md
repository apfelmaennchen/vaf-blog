---
title: "Summarizing a book with a local model"
date: 2026-12-27
tags: [flows, summaries, knowledge base, local models]
draft: true
---

Have you tried to summarize a book with a local model? Paste it into a
chat and one of two things happens. Either the book does not fit the
context and is cut off without a word, or it fits on paper and the model
summarizes the first chapters and the last one and glosses over the
middle. A 300-page book is about 120,000 tokens. A 12B model on a normal
computer runs with 32,000.

So the book has to be cut up. This post is about how VAF does that with
the flow *Summarize a document*, what goes wrong when you merge the
parts, and why a search over the book is not the answer.

## Divide and conquer

The idea is old: map-reduce. Summarize each part on its own (map), then
write one summary from the part summaries (reduce). The details decide
whether it works:

1. **Cut along the book's structure.** The document has to be in the
   knowledge base first: indexing cuts it into chunks of about 260
   tokens, and the flow reads those chunks (more on the chunker below).
   A tool step (no model) groups them into reading portions of at most
   18 chunks, about 4,700 tokens. Small sections share a portion, a long
   chapter is split. Every portion keeps its chapter title.
2. **Leave out what says nothing.** A short script drops portions that
   are only a reference list: model calls that say nothing about the
   book.
3. **Read every portion, in order.** A loop reads one portion with a
   tool and hands it to an agent without tools: "Summarize this part,
   3 to 8 bullet points, with the facts and numbers." No model decides
   how much to read. A part that fails is named in the result, not left
   out.
4. **Join by code.** A script puts the part summaries under their
   chapter titles in document order. No model is needed to glue text
   together.
5. **One overview.** A last agent call gets all part summaries and
   writes the overview: a few sentences, the key points with the part
   each comes from, and what the document leaves open.

The arithmetic for the 300-page book: about 460 chunks, so about 26
portions, so 27 model calls. Each part summary is a few hundred tokens,
so the reduce step reads about 7,000 tokens. That fits a small model's
context with room to spare. Each call starts fresh, without the history
of the calls before, so none of them gets slower as the book goes on.

## What the chunker does for the summary

Most off-the-shelf chunkers cut a text every N characters or tokens,
with some overlap so a sentence cut in two appears in both halves, and
keep at best a page number. VAF's chunker was built to do better than
that for the knowledge search, and the same choices make the parts of a
summary work:

- **It cuts along the structure, not at a count.** The book is first
  turned into Markdown: an EPUB keeps its chapters, a PDF gets its
  headings back from the font size, and a line that is only bold text
  becomes a heading. The chunker then reads that Markdown as blocks
  (paragraphs, lists, tables, code) and fills a chunk with whole blocks
  up to about 260 tokens. A heading always starts a new chunk, so no
  chunk holds the end of one chapter and the start of the next. A
  paragraph is not cut to fill a chunk; only a block too large for any
  chunk is split, at its line breaks, and its pieces join the text
  around them (a long quote stays with its "— Carl Sagan"). A large
  table is split into pieces that each repeat the header row.
- **Every chunk knows where it is.** Each one keeps its heading path
  ("Chapter 3 › The Storm"). That is where the part titles come from,
  and why a part is a chapter or a piece of one, not a random 4,700
  tokens.
- **It cleans before it cuts.** Running headers and footers of a PDF
  ("page 3/10", the book's title on every page), link URLs and footnote
  marks are gone before the text is chunked. Without that, every part
  would carry a few dozen lines of noise, and a small model summarizes
  noise as faithfully as the story.
- **No overlap.** When chunks end between whole blocks, there is little
  to repeat, and overlap hurt: for the search, 80 tokens of it made 23 %
  more chunks and worse results on our test set. For a summary it would mean every part starts
  with text the part before already summarized.

The size, about 260 tokens, was measured for the search, on Wikipedia
articles and a novel: small enough that a chunk holds one topic. The
summary does not care about the size of a chunk, only about the size of
a portion, and that is a setting of the flow.

## Merging is the hard part

The map step is easy for a model: one text, one job. The reduce step is
where things get lost.

- **What crosses parts.** A character introduced in chapter 2 and
  explained in chapter 11 is two unrelated bullet points in two part
  summaries. The reduce step only sees the bullets, not the connection.
- **Duplicates.** The same point made in three chapters can come back
  three times, or be counted as three findings.
- **The model's own priorities.** Ten key points out of 26 part
  summaries means leaving most of it out. A model picks what sounds
  important, not always what the book stresses.

Two things help. The overview names the part every key point comes
from, so you can check it against the part summary. And the report can
keep the part summaries under the overview, so nothing that was read is
lost, even if the overview skips it.

What does not help: a second pass that compares parts. I tried that on
meeting transcripts, where it is easy to count, and it made the result
worse, not better.

And when the text fits the context, don't cut it. On meeting
transcripts one call with the whole text beat any split into parts: the
model sees the correction in minute 40 next to the statement in minute
5. Map-reduce is for texts that do not fit, not a better way to
summarize.

## Why not RAG?

VAF has a knowledge search: ask a question, get the chunks that match
it best. That is RAG, and for a question like "what does the contract
say about notice periods?" it is the right tool.

For a summary it is the wrong one. There is no question that matches
the whole book. A search for "main points" returns the ten chunks that
happen to sound like main points, about two percent of the book. The
rest is never read, and the summary sounds just as confident.

So the flow does not search. It uses the same index, but only for the
chunks and their headings, and reads them all.

## Steering the summary: a focus

A summary of everything is rarely what you need. The flow takes a
**focus**, by default "the main points". Give it "what the book says
about remote work" and every part is summarized with that in mind. A
part with nothing on it says so in one line, and the overview says which
part of the focus the book does not cover.

That is close to what a search query does, with one difference: the
whole book is still read. A focus makes the summary shorter, not
blinder.

## Which models, and how small?

The test case I have numbers for: four scientific papers, 30 parts and
4 overviews, then a dossier across them.

- **gemma4:12b** did it in about 7 minutes, but one of the four papers
  never made it into the dossier.
- **gemma4:26b** (the MoE build, 4B active) took 3 minutes 44 seconds
  and was better: every paper cited, the numbers exact. Faster *and*
  bigger, because only a part of the model works per token.

The summarizer runs without thinking and at temperature 0.3. Thinking
takes time and adds little when the job is "say what this text says".

How small can you go? For summaries I have not measured it yet. On
meeting transcripts the small gemma4:e4b and e2b did one part well and
failed at what crosses parts. That suggests a split: a small model for
the map step, where each call sees one part, and a bigger one for the
single reduce call. The flow allows that, as each step names its agent.
Whether it holds for books is the next thing to measure.

Two settings matter more than the model:

- **Portion size against context.** 18 chunks per part suit a 12B model
  with a 32k context. A model with a smaller context needs smaller
  portions, and more of them.
- **The same model and context size in every step.** Otherwise Ollama
  reloads the model between steps, and with 27 calls that adds up.

## Trying it

With VAF installed, add the example pack:

```
vaf examples add text
```

Put the book into a knowledge folder and index it (*Knowledge*). Then
start *Summarize a document* from the Flows view with the file's path
and a focus. A book takes a few minutes: one model call per part plus
one.

Next post: [from a question to a dossier](../from-question-to-dossier/),
where this flow summarizes every document of a folder and another one
collects the documents first.
