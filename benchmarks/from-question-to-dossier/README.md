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
| before the fix (2026-12-27) | 24 documents, 61 model calls (36 parts, 24 overviews, the dossier), 3 min 40 s. 29 of the 36 part summaries said only that they hold nothing on the focus (7 with content) (e.g. a Gemma function calling tutorial, Mistral's function calling docs): the question compares three models, each document is about one. The dossier set 13 sources aside; the check found one source neither cited nor named, and three cited and still listed as not used. | [de5560f3](runs/2026-12-27_synthesize_gemma4-26b_before-fix_de5560f3.md) |
| after the fix, but with gemma4:12b (2026-12-27) | 6 min 36 s. 10 of 36 part summaries with content (before: 7; an earlier count here said 29, it counted any answer longer than a line), 2 parts copy the new rule's wording word for word. But most overviews still open with "does not contain information on…" and the dossier again names 14 sources as not used, among them pages whose overview has content. | [d9506c7d](runs/2026-12-27_synthesize_gemma4-12b_after-fix_d9506c7d.md) |
| fixed line, overview starts with content, gemma4:26b (2026-12-28) | 3 min 33 s. Parts without content now say exactly "Nothing on the focus." (no copied rule), 11 of 36 with content; only 6 of 24 overviews open with what is missing. The dossier still names 12 sources as not used, 2 cited and named as not used. The parts are strict about "prompts for local models": Mistral's function calling docs and the Ollama posts on structured output count as nothing. | [286a91da](runs/2026-12-28_synthesize_gemma4-26b_fixed-line_286a91da.md) |
| broader question, gemma4:26b (2026-12-29): "How should tool calling and structured output be prompted for local models such as Qwen, Gemma and Mistral?" | 3 min 55 s. 17 of 36 parts with content, 8 sources not used, sections on Qwen, Gemma and Mistral with their formats: the comparing question was the main cause. Two headings came out in Spanish ("Contradicciones", "Fuentes no utilizadas"; the 12b run had French ones): fixed in the dossier task the same day. | [f99e2ac6](runs/2026-12-29_synthesize_gemma4-26b_broader-question_f99e2ac6.md) |
| after the heading fix, gemma4:12b (2026-12-29), the broader question | 8 min 16 s. 24 of 36 parts with content, all headings in English (Introduction, a section each for Qwen, Gemma and Mistral, general strategies, Contradictions, Open questions, Sources not used), 5 sources set aside with a reason, 2 neither cited nor named. | [ef1276b8](runs/2026-12-29_synthesize_gemma4-12b_headings-fixed_ef1276b8.md) |
| after the heading fix, gemma4:26b (2026-12-29), the broader question: the run the post describes | 3 min 56 s. 17 of 36 parts with content, all headings in English (a section each for Qwen, Gemma and Mistral, Contradictions, Open questions, Sources not used), 8 sources set aside with a reason, 1 neither cited nor named, 1 cited and also named as not used; all 7 numbers found in the summaries. | [3ead60fd](runs/2026-12-29_synthesize_gemma4-26b_headings-fixed_3ead60fd.md) |
| the same with qwen4 as summarizer (2026-12-29), for contrast | 16 min 39 s. 35 of 36 parts with content, all headings in English, 13 sections by subject instead of by model (native format, chat template, tool descriptions, structured output with grammar, schema and sampling, …); every summarized source cited, 2 cited and also named as not used, one "number" flagged that is part of a date (2024-12-06). | [245c1618](runs/2026-12-29_synthesize_qwen4_245c1618.md) |
| qwen4 with tuned settings (2026-12-29): `top_p` 0.8, `presence_penalty` 1.5, `draft_num_predict` 2, `think: false` | 15 min 47 s. 33 of 36 parts with content; sections Qwen, Gemma, Mistral plus four across them. The record cuts the result at 30,000 characters; the whole dossier with its check is [beside it](runs/2026-12-29_dossier_qwen4-tuned_07b0f65d.md): every summarized source cited, 1 cited and also named as not used, all 56 numbers in the summaries. 20 of the 24 overviews (`combine_summaries`) are in German, the part summaries almost all English, although documents, question, task and system prompt are English (gemma: none); the dossier quotes some of the German as if from the sources ("Prompting allein scheitert bei kleinen Modellen"). | [07b0f65d](runs/2026-12-29_synthesize_qwen4-tuned_07b0f65d.md) |
| the qwen4 dossier (245c1618) written and checked again with the quote check (2026-12-29) | 34 searches, one per quote and cited file, no model. 8 quotes flagged, none in a source word for word: a dropped word ("significantly enhances function-calling accuracy", the source says "enhances its"), one quote from another source than the one cited ("format this into an article"), the rest the dossier's own short forms. A first version searched the whole folder and flagged three quotes that are in their sources. | [245c1618, rerun](runs/2026-12-29_dossier-rerun_qwen4_quote-check_245c1618.md) |
| gemma4:e4b summarizes, qwen4 writes (2026-12-29) | 5 min 11 s. The dossier stops mid-sentence after about 7,000 characters ("the model responds with a `"), although qwen4 wrote 5,056 tokens: Ollama's qwen4 parser took the `<tool_call>` token in the text for a tool call and dropped the rest, without an error (reproduced with a three-line request outside VAF). The check's "neither cited nor named" list of ten sources comes from the missing sections. | [d457d5bd](runs/2026-12-29_synthesize_e4b-qwen4_cut-off_d457d5bd.md) |
| gemma4:e4b summarizes, gemma4:26b writes (2026-12-29) | 4 min 23 s (gemma4:26b for both: 3 min 56). Writes the same sentence with `<tool_call>` in full. 8 sources set aside, mostly with e4b's "does not give general guidance for the requested models"; 3 neither cited nor named, among them *Function calling and structured JSON outputs with Ollama* and *Tool Calling Breaks After a Few Turns*; "No contradictions were found". | [07c456e4](runs/2026-12-29_synthesize_e4b-26b_07c456e4.md) |

## The same question in the chat (2026-12-29)

`vaf_default` with gemma4:26b, 32k, same folder, the broader question:
two `knowledge_search` calls, two context windows, one failed
`analyze_pdf_file` on a `.md`, 48 s, 4 sources cited. Right on native
formats and Qwen's XML tags; Gemma's row a definition, Mistral a 2023
fine-tune with the official docs unopened, nothing on structured output.
[Session](sessions/2026-12-29_chat_same-question_gemma4-26b.json).

## One agent with a big context (2026-12-29)

An agent with only `list_files` and `read_file`, gemma4:26b, `num_ctx`
131072, told to read every file before writing; the
[agent file and prompt](long-context/). The documents are about 72,000
tokens (434 chunks of about 166 tokens, from the flow's records).

| Run | What happened | Where to check |
|---|---|---|
| no thinking, temperature 0.7 | `list_files`, then `read_file` on the first 5 files alphabetically, then the dossier at 20,023 tokens of prompt (round 6 of 40). 4 documents cited; the 19 unread under "Sources not used" with reasons ("too thin", "repeats information found in the Ollama guide"). | [session](sessions/2026-12-29_long-context_no-thinking_t07_gemma4-26b.json) |
| no thinking, temperature 0.3 | The same 5 files, the same order, 20,000 tokens of prompt; the same pattern of reasons for unread files. | [session](sessions/2026-12-29_long-context_no-thinking_t03_gemma4-26b.json) |
| thinking, temperature 0.3 | A numbered list of the 24 files in its thinking, "Next file: …"; 22 read, *Guaranteed JSON …* and *google-functiongemma-270m-it* not, then "I have read all 24 files"; both set aside ("only repeats others", "too thin"). 15 cited, 8 set aside; sections on structured output and format drift; no contradictions. 24 model calls, 880,644 tokens read in all, largest prompt 72,768 (+8,538 out), 4 min 42 s. | [session](sessions/2026-12-29_long-context_thinking_t03_gemma4-26b.json) |
| gemma4:e4b, thinking, temperature 0.3 | 2 min 9 s, 29 model calls, largest prompt 80,225 tokens. Numbers the files in its thinking and loses count: *Structured Output – Developer APIs* and *Structured outputs · Ollama Blog* read twice, *calebfahlgren* read again at the end as "the twentieth file" (the repeated call not run again by VAF), *Qwen3-Coder* with the folder left out of the path ("not found", said so in the dossier), *🔧 Fine-Tuning Gemma 3 1B* never opened; then "I have now read all 24 files". 11 cited, 7 set aside; as a contradiction two ways to the same goal (Ollama's `format` against Pydantic with the OpenAI client). | [session](sessions/2026-12-29_long-context_thinking_t03_gemma4-e4b.json) |
| qwen4, no thinking, temperature 0.3 | 24 of 24 files read (47 `read_file` calls, long files in parts, several calls in a round), 26 model calls, largest prompt 83,259 tokens, 5 min 56 s, 27.4 GB of VRAM. The introduction sorts the documents by kind and names where they disagree; the dossier then stops at "for Qwen, the \`" (6,074 tokens written, the rest dropped by Ollama's qwen4 parser, see the cut-off run above). VAF's notice above the answer: "The model wrote 6,074 tokens, but only about 364 arrived as text". | [session](sessions/2026-12-29_long-context_no-thinking_t03_qwen4.json) |
| the flow, gemma4:26b for both, writer with thinking | Temperature 0.7: at 0.3 the writer's thinking looped ("Wait, I should check if I used …"); that attempt is at the end of the record, cancelled. 17 cited, 8 set aside (from summaries that said "nothing on the focus", among them the Mistral docs and the OceanToken guide), none forgotten, 1 cited and also named as not used; no contradictions. Writer: 7,714 tokens in, 10,595 out, 2 min 11 s. | [923b07df](runs/2026-12-29_synthesize_gemma4-26b_thinking-writer_923b07df.md) |
