# Posts: what is planned

Short posts; a bigger subject becomes a series. Drafts are in `content/posts/` with `draft: true`.

## Order
1. Why I built Visual Agent Forge, and a first pre-release
2. Summarizing a book with a local model: Summarize a document, map-reduce, why not RAG (draft)
3. From a question to a dossier: Collect sources and Synthesize documents (draft)
4. Teaching Collect sources to find papers: Build a flow, with the OpenAlex extension as the example (draft)
5. RAG with a local model: asking the knowledge base (plan below, not written yet)
6. The chat and Trico (plan below, not written yet)
7. Which local model for your agents? Measure it on your own computer (`vaf bench`, draft)

Later: Teaching a local model to draw a giraffe (draft).

## Across the series

- **One topic, one project.** Posts 3 to 6 work on the same knowledge folder: prompts for local
  models. Post 3 collects it (*Collect sources*, *Synthesize documents*), post 4 extends the flow
  with OpenAlex and adds papers to it, post 5 asks questions against it (RAG), post 6 asks Trico
  about it. The runs for these posts are made on that folder, so the reader sees one project grow.
  Post 2 (the book) stands apart: a book is the clearer test for reading everything.
- **Getting started from the VAF docs, not the blog.** Each post that says "try it" links to
  [Getting started](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/getting-started.md)
  for installing VAF and the first project, in one line near its end ("New to VAF? Getting started shows how to
  install it and set up a first project."; no time, it is not measured); the posts themselves only name the steps of their own example.

- **Evidence in the repo.** Every post's runs go into `benchmarks/<post or benchmark>/`: run
  records (`vaf flow record`), chat sessions (*Dashboard › Sessions*, ⬇), reports, with a README
  that maps them to what the post says; the post links that folder near its end. Checked for private
  data (paths, names, addresses) before committing.

## Benchmarks (each with how to run it yourself)
0. **Code bench** (drafted: `content/posts/code-bench/`, "All tests passed. The code was wrong."): a
   model writes a Python module from a specification, hidden tests check it, failures go back for up
   to two more rounds; 17 runs, what the harness learned, how to run it and add a task. Evidence and
   results in `benchmarks/code-bench/`.
1. Measure your own models: `vaf bench` (drafted)
2. Which local model can build a workflow? `vaf bench-build`: the requests, how long, how often right,
   what more thinking, a bigger model and a planner did not change
3. Models in a real flow: `vaf bench-flow`, meeting minutes counted against a key
4. Memory: what `ollama ps` says and what the card holds; the KV cache setting

## Building flows with a flow
1. What Build a flow does: draft, check, trial, design review, take over
2. The builder gets the mechanics right, you sharpen the prompts (with the review)
3. A planner does not help a strong model (the experiment of 2026-12-10/11)
4. Rules for a builder skill: general, not tuned to the bench

## Others
- Two bugs a side quest found (the giraffe)
- Why flows, not one agent: what local models do wrong in long loops

## Plan: RAG with a local model (post 5)

Picks up where the posts before end: the knowledge folder *Collect sources* filled (papers on
prompts for local models, with the OpenAlex extension). Same light style; measured, with how to
repeat it. The book post said what RAG is not for (summaries); this one is what it is for.

- **Opening:** a question about one detail ("what does the Gemma guide say about the system
  prompt?") against the folder: the right paragraph in seconds, with file and heading. And a
  question it gets wrong, to show where it ends.
- **What happens to a document:** converting (PDF headings by font size, EPUB chapters, web pages
  with headings), cleaning (a Wikipedia article printed to PDF was 29 % link URLs), the chunker
  (link to the book post, not again in full), embedding with a multilingual model.
- **Two searches, one list:** meaning (vectors) and keywords (BM25 on trigrams), fused by rank.
  The examples: "Bodenproben" found by keywords when the meaning side drowns it; compounds
  ("Proben" finds "Bodenproben"); why a weak keyword hit is cut (a novel's chunks sharing "wurden").
- **Reranking:** a small model reorders the top hits; the measurement (Raumfahrt set: top 1 from
  36 to 53 of 68, 66 in the top 5); a decision model (d3:2b, 0.9 s) as reranker, gemma4:e2b as
  good as a dedicated 0.6B reranker.
- **Measure your own:** `vaf knowledge eval` with 20–30 real questions; chunk size, overlap (made
  it worse) and reranking measured, not guessed.
- **Several languages:** German documents, an English question; the agent searches with
  `alternatives` in each language.
- **What the agent does with it:** five tools, each for one purpose (search, context window,
  outline, chunks); a hit names file, heading and language; the inspector shows the chunks the
  agent read.
- **Where RAG ends:** summaries (link to the book post), counting and lists across documents
  (spreadsheets, a flow), a question whose words are in no document.
- Material: `docs/concepts/knowledge.md` (How it works, Measuring the search, Weighting the two
  sides), `docs/reference/model_benchmarks.md` (Reranking, 2026-11-16), the test sets in
  `tests/data/`. To measure before writing: a few questions on the folder from post 3, with and
  without reranking, and one in English against German documents.

## Plan: the chat and Trico (post 6)

The flows posts all said "or ask Trico"; this one introduces the chat itself. Light style, with
sessions to show.

- **Opening:** the moment from the book post: asked to summarize a book, the chat agent offered
  the flow instead. Trico knows the project: its flows, agents, knowledge, and VAF's own docs.
- **Who is who:** `vaf_default` (the chat agent with tools) and Trico (the built-in assistant
  that knows VAF and the project); when to take which.
- **What a chat turn is:** tool rounds, approvals for what changes something, sub-agents that
  keep the context small (market data, images), attachments (a file shows in the inspector).
- **When the model stumbles:** an answer Ollama stops (unknown tool, broken JSON, a repeat loop)
  is dropped and the model is told why; long sessions: older tool results shortened to
  outlines; the context is shown on every card.
- **Memory:** facts and rules it keeps (private by default), what it forgets on purpose.
- **Chat or flow:** Trico looks at the project's flows before a job of several steps; one call
  wins while it fits (meetings), a flow when it doesn't or when you want a review, the same form
  every time, a record.
- **Models for the chat:** gemma4:26b for German, mistral-5-nano "the first that feels like a
  cloud model" (its thinking costs time), qwen4 fast but sloppy German; from the benchmarks.
- Material: `docs/concepts/agents.md` (tool rounds, what the model is told), `builtin_agents/trico.md`,
  `docs/getting-started.md` (first chat), the test plan §174–178, the market-data and image
  sessions of 2026-12-20/21 (no private data: no portfolio contents).

