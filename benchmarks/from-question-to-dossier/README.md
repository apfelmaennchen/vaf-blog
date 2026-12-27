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

To come: the run on `local-prompts` with gemma4:26b (`text_summarizer`).
