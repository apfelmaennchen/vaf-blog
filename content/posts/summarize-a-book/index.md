---
title: "Summarizing a book with a local model"
date: 2026-12-27
tags: [flows, summaries, knowledge base, local models]
draft: true
---

Have you tried to summarize a book with a local model? I gave
*Frankenstein* (the Project Gutenberg EPUB, about 440,000 characters or
110,000 tokens) to a chat agent on gemma4:26b, with a file tool to read
it, and asked for the main themes and characters. (Its first answer was
to offer the flow this post is about. I told it to read the book
itself.)

With a 32k context it read the opening, then chapters 1, 5 and 10, about
15 % of the book, and wrote a confident summary of the whole novel. It
did not say that it had skipped most of it. When I asked about the rest,
it read chapter 11 and then described everything up to the last page:
the creature's demand for a mate, the murders of Clerval and Elizabeth,
the chase into the Arctic. It had not read any of that. It knew it,
because every model has seen *Frankenstein* in training.

With a 128k context it read more: five pieces of 48,000 characters,
about 55 % of the book, in under three minutes. It skipped most of
chapters 19 to 23: the destroyed companion, Clerval's murder, the
wedding night. And although it read chapter 17, where the creature
demands a mate, its summary never mentions the mate, the turn on which
the second half of the novel hangs.

So a classic is a bad test for reading, and a good warning. With your
own report, contract or manuscript there is no memory to fill the gaps.
The skipped part is just missing, and the summary sounds just as sure.

This post is about the other way: the flow *Summarize a document*, which
reads every part of a book, what still goes wrong when the parts are
merged, why a search over the book is not the answer, and how small a
model can be.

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

For *Frankenstein* that was 43 parts: the letters, the 24 chapters (the
long ones in two parts), and, I have to admit, two parts of the Project
Gutenberg license at the end, which the script did not yet recognize
as "says nothing" (it does now). Each part call read about 2,700 tokens. The overview
call read the 43 part summaries, 10,000 to 13,000 tokens, which fits a
32k context with room to spare.

Each call starts fresh, without the history of the calls before. That
is the other difference to the chat: in the 128k run, every round sent
everything read so far again, from 8,000 tokens in the first round to
67,000 in the last, which took a minute on its own.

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
  ("Frankenstein › Chapter 5"). That is where the part titles come from,
  and why a part is a chapter or a piece of one, not a random 4,700
  tokens.
- **It cleans before it cuts.** Running headers and footers of a PDF
  ("page 3/10", the book's title on every page), link URLs and footnote
  marks are gone before the text is chunked. Without that, every part
  would carry a few dozen lines of noise, and a small model summarizes
  noise as faithfully as the story.
- **No overlap.** When chunks end between whole blocks, there is little
  to repeat, and overlap hurt: for the search, 80 tokens of it made 23 %
  more chunks and worse results on our test set. For a summary it would
  mean every part starts with text the part before already summarized.

The size, about 260 tokens, was measured for the search, on Wikipedia
articles and a novel: small enough that a chunk holds one topic. The
summary does not care about the size of a chunk, only about the size of
a portion, and that is a setting of the flow.

## Merging is the hard part

The map step is easy for a model: one text, one job. The reduce step is
where things get lost, and the three runs on *Frankenstein* each showed
a different way:

- **A quote that is no quote.** The part summary of chapter 10 said
  that the creature "argues that his benevolence was turned to malice by
  misery and isolation". gemma4:26b's overview turned that into a quote
  in quotation marks: "malice was turned to malice by misery and
  isolation". The book says "I was benevolent and good; misery made me a
  fiend". The overview only sees summaries, so a paraphrase can come back
  as a quote, and garbled.
- **The climax left out.** gemma4:12b's overview lists the deaths of
  William, Justine and Clerval, and never mentions Elizabeth, whose
  murder on the wedding night is the turning point of the last part. Ten
  key points out of 43 part summaries means leaving most of it out, and
  a model picks what sounds important, not always what the book stresses.
- **The order of events.** gemma4:e4b's overview has the creature
  confront Victor and *then* Victor destroy the half-made companion. In
  the book it is the other way round. Each part summary was right; the
  order got lost between them.

Two things help. The overview names the part every key point comes
from, so you can check it against the part summary. And the report keeps
the part summaries under the overview, so nothing that was read is lost,
even if the overview skips it. In all three runs, Elizabeth's death is in
the part summary of chapter 23.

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
**focus**, by default "the main points". The runs above used "the main
themes, characters and their roles". Give it "what the book says about
remote work" and every part is summarized with that in mind. A part
with nothing on it says so in one line, and the overview says which
part of the focus the book does not cover.

That is close to what a search query does, with one difference: the
whole book is still read. A focus makes the summary shorter, not
blinder.

## A book the models hardly know

*Frankenstein* lets a model cheat. So I took a book few models will have
seen: *Der kranke Hölderlin*, Wilhelm Waiblinger's account of the poet
Friedrich Hölderlin in his years of illness (written in the 1820s), with
an introduction by its editor from after 1909. It is German, from
Projekt Gutenberg, and short: about 98,000 characters, 25,000 tokens.
The same four ways:

| Setup | Read | Time | What went wrong |
|---|---|---|---|
| chat, gemma4:26b, 32k | all, in 4 calls | 1 min 58 s | the carpenter's house in Nürtingen; the editor's introduction left out, the whole book given to Waiblinger; answered in English to a German request |
| chat, gemma4:26b, 128k | all, in 3 calls | 1 min 5 s | the carpenter's house in Nürtingen |
| flow, gemma4:26b | 7 parts | 1 min 10 s | a part summary takes the narrator for "the Baron" |
| flow, qwen4 | 7 parts | 3 min 34 s | a part summary invents a "Baron von Im Hof" |

Three things stand out.

**When it fits, the chat reads it all.** Both chats read the whole book,
and both summaries are good. That is the rule from above: map-reduce is
for texts that do not fit.

**Reading everything is not the same as getting it right.** Hölderlin
lived his last 36 years in the house of a carpenter in Tübingen. The book
does not put the town next to the carpenter, but it is all around: he is
sent to the clinic in Tübingen, walks to a friend's garden at the town
gate, visits the narrator's garden house on the Österberg. Nürtingen is his mother's town, and an
editor's note mentions it. Both chats read all of that and still wrote
Nürtingen. The flow, whose parts each see one stretch of the text, got
it right with qwen4 and did not name a town with gemma4:26b.

**Without memory, a misreading stays.** Hölderlin, in his illness,
called his visitors "Herr Baron". Both flow runs took that for who the
narrator is; qwen4 made a name of it. In *Frankenstein*, a model's memory
would have caught such a slip. Here nothing does, and it reads just as
plausible. The part summaries under the overview are what let you find
it: the slip is in one part, and you can check that part against the
book.

## Which models, and how small?

The same flow, the same book and focus, on my computer (a Ryzen AI Max
with 64 GB):

| Model | Time | The overview |
|---|---|---|
| gemma4:e4b | 2 min 51 s | in order and fairly complete, but never names Victor ("the narrator", "the creator"), one pair of events reversed, the focus on themes mostly gone |
| gemma4:26b | 4 min 23 s | every main character with their role, the themes, the frame story; one garbled quote |
| gemma4:12b | 8 min 19 s | good, but leaves out Elizabeth's death |
| qwen4 | 10 min 14 s | the richest, with real quotes from the book, and it names the license parts as no narrative; but it gives a line of Victor's to the creature |

gemma4:26b is a mixture of experts with 4B parameters active per token,
so it is both bigger and faster than the 12B. qwen4 wrote part
summaries twice as long as the others, so its overview call read 22,000
tokens instead of 10,000 and took a minute. Its mistake is the same kind
as the garbled quote: the part summary of Letter 4 says correctly that
*the stranger* (Victor) calls people "unfashioned creatures, but half
made up"; the overview made it *the creature*. Between "stranger" and
"creature" the merge lost who was speaking.

How small can you go? gemma4:e4b, a model for computers with 8 to 16
GB, read the whole book in under three minutes and got the plot right
except for one pair of events. What it lost is what needs an overview
of the whole: names, order, themes. That suggests a split: the small
model for the 43 part calls, the big one for the single overview. The
flow allows that, as each step names its agent. I have not measured
that split yet.

The summarizer runs without thinking and at temperature 0.3. Thinking
takes time and adds little when the job is "say what this text says".

Two settings matter more than the model:

- **Portion size against context.** 18 chunks per part suit a 12B model
  with a 32k context. A model with a smaller context needs smaller
  portions, and more of them.
- **The same model and context size in every step.** Otherwise Ollama
  reloads the model between steps, and with 44 calls that adds up.

## Trying it

With VAF installed, add the example pack:

```
vaf examples add text
```

Download *Frankenstein* as an EPUB from Project Gutenberg, put it into a
knowledge folder and index it (*Knowledge*). Then start *Summarize a
document* from the Flows view with the file's path and a focus. Then ask
a chat agent for the same summary, and look at its tool calls: how much
of the book did it read?

Next post: [from a question to a dossier](../from-question-to-dossier/),
where this flow summarizes every document of a folder and another one
collects the documents first.
