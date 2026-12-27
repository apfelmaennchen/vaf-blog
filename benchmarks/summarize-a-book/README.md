# Summarizing a book: the runs behind the post

The evidence for [Summarizing a book with a local model](https://visualagentforge.dev/posts/summarize-a-book/):
every flow run as its run record (`vaf flow record`), every chat as its
session download (*Dashboard › Sessions*, ⬇). Ryzen AI Max 385, 64 GB
shared memory, Linux, Vulkan; Ollama 0.40.25/0.40.26.

The books: *Frankenstein* (Project Gutenberg EPUB, ebook 84, 438,820
characters) and Wilhelm Waiblinger, *Der kranke Hölderlin* (Projekt
Gutenberg EPUB, 97,709 characters). Focus of the flow runs: "the main
themes, characters and their roles".

## The flow *Summarize a document*

| Book | Model | Time | What the post says | Record |
|---|---|---|---|---|
| Frankenstein | gemma4:e4b | 2:51 | in order, never names Victor, one pair of events reversed | [cd965f7d](runs/2026-12-23_frankenstein_flow_gemma4-e4b_cd965f7d.md) |
| Frankenstein | gemma4:26b | 4:23 | the best; one garbled quote | [9f2cd7d9](runs/2026-12-23_frankenstein_flow_gemma4-26b_9f2cd7d9.md) |
| Frankenstein | gemma4:12b | 8:19 | leaves out Elizabeth's death | [084038a3](runs/2026-12-23_frankenstein_flow_gemma4-12b_084038a3.md) |
| Frankenstein | qwen4 | 10:14 | the richest; one line given to the wrong speaker | [40378616](runs/2026-12-23_frankenstein_flow_qwen4_40378616.md) |
| Hölderlin | gemma4:26b | 1:10 | narrator taken for "the Baron" | [b90129cf](runs/2026-12-23_hoelderlin_flow_gemma4-26b_b90129cf.md) |
| Hölderlin | qwen4 | 3:34 | invents a "Baron von Im Hof" | [00391fac](runs/2026-12-23_hoelderlin_flow_qwen4_00391fac.md) |

## Chats (`vaf_default`, gemma4:26b)

| Book | Context | Read | Time | What the post says | Session |
|---|---|---|---|---|---|
| Frankenstein | 32k | 15 % (opening, ch. 1, 5, 10; ch. 11 when asked) | about 70 s | confident summary, the rest told from memory | [32k](sessions/2026-12-23_frankenstein_chat_32k.json) |
| Frankenstein | 128k | 55 % | 2:52 | no mate in the summary although it read ch. 17 | [128k](sessions/2026-12-23_frankenstein_chat_128k.json) |
| Frankenstein | none (no book) | – | 24 s | a clean overview from memory | [no book](sessions/2026-12-27_frankenstein_chat_no-book.json) |
| Frankenstein | 32k, again | 66 %, then the limit of 10 tool rounds | 4:29 | answer covers ch. 11–18 only | [32k again](sessions/2026-12-27_frankenstein_chat_32k_again.json) |
| Hölderlin | 32k | all, 4 calls | 1:58 | the carpenter's house in Nürtingen; introduction left out | [32k](sessions/2026-12-23_hoelderlin_chat_32k.json) |
| Hölderlin | 128k | all, 3 calls | 1:05 | the carpenter's house in Nürtingen | [128k](sessions/2026-12-23_hoelderlin_chat_128k.json) |

Each session JSON has the messages, every tool call with its arguments
(the character ranges read) and result, the thinking, and per round the
prompt tokens and time (`telemetry.phases`).
