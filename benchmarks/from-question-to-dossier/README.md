# From a question to a dossier: the runs behind the post

The evidence for "From a question to a dossier: two flows instead of one
agent". Ryzen AI Max 385, 64 GB shared memory, Linux, Vulkan.

## Collect sources (2026-12-27)

Topic: "How should prompts and system prompts for local models (Qwen,
Gemma, Mistral via Ollama) be written for tool calling and agents? Not
ChatGPT or Claude guides, nothing before 2025." Six queries, folder
`local-prompts` (the folder the later posts use too).

| Step | What happened | Where to check |
|---|---|---|
| search, candidates | 6 queries, 48 candidates after duplicates | the record, steps `search`, `candidates` |
| fetch, sources | 18 failed to load, 3 under 2,000 characters | steps `fetch`, `sources` |
| rated | gemma4:12b (`source_rater`), 27 pages in 2 min 23 s, 24 rated useful | step `rated` |
| review | 24 kept, 2 min 57 s of reading | step `review` |
| added | 24 pages into `knowledge/local-prompts/` | step `added` |

Record: [5c087644](runs/2026-12-27_collect-sources_gemma4-12b_5c087644.md) (5 min 49 s in all).

## Synthesize documents

Question: "What rules for tool calling prompts hold for local models, and
where do Qwen, Gemma and Mistral differ?", gemma4:26b (`text_summarizer`).

| Run | What happened | Record |
|---|---|---|
| before the fix (2026-12-27) | 24 documents, 61 model calls (36 parts, 24 overviews, the dossier), 3 min 40 s. 20 of the 36 part summaries said "holds nothing on the focus" (e.g. a Gemma function calling tutorial, Mistral's function calling docs): the question compares three models, each document is about one. The dossier set 13 sources aside; the check found one source neither cited nor named, and three cited and still listed as not used. | [de5560f3](runs/2026-12-27_synthesize_gemma4-26b_before-fix_de5560f3.md) |
| after the fix, but with gemma4:12b (2026-12-27) | 6 min 36 s. 29 of 36 part summaries now have content (before: 16), 2 of the 7 others copy the new rule's wording word for word. But most overviews still open with "does not contain information on…" and the dossier again names 14 sources as not used, among them pages whose overview has content. | [d9506c7d](runs/2026-12-27_synthesize_gemma4-12b_after-fix_d9506c7d.md) |
