# Posts: what is planned

Short posts; a bigger subject becomes a series. Drafts are in `content/posts/` with `draft: true`.

## Order
1. Why I built Visual Agent Forge, and a first pre-release
2. Summarizing a book with a local model: Summarize a document, map-reduce, why not RAG (draft)
3. From a question to a dossier: Collect sources and Synthesize documents (draft)
4. Teaching Collect sources to find papers: Build a flow, with the OpenAlex extension as the example (draft)
5. Which local model for your agents? Measure it on your own computer (`vaf bench`, draft)

Later: Teaching a local model to draw a giraffe (draft).

## Benchmarks (each with how to run it yourself)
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
