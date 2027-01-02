# vaf bench, 2027-01-02T12:49:23+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | vaf_default | 1 | 16.0 s | 12.9 s · 31,804 @ 2,468 T/s | 27.9 s · 1,583 @ 56.8 T/s | 0.0 s | **56.8 s** | 13,799 / 32,768 | ✔ 2/2 (+calculator), 1 failed | – |
| qwen4:latest | vaf_default | 2 | 0.0 s | 6.7 s · 53,236 @ 8,002 T/s | 20.2 s · 1,206 @ 59.8 T/s | 0.0 s | **26.9 s** | 20,543 / 32,768 | ✔ 2/2 (+calculator) | ✔ Munich |
| gemma4:26b | vaf_default | 1 | 16.0 s | 8.9 s · 18,278 @ 2,063 T/s | 8.7 s · 668 @ 77.2 T/s | 0.0 s | **34.2 s** | 12,504 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 8.2 s · 27,992 @ 3,418 T/s | 8.3 s · 600 @ 72.0 T/s | 0.0 s | **16.6 s** | 16,413 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- qwen4:latest: qwen4exp; 56.4B; Q4_K_M; completion, vision, tools, thinking; context up to 1,048,576; loaded 22.5 GB by ollama ps (less than its weights: probably only part of it, e.g. a draft head), 100% on the GPU; thinking of earlier turns kept (auto: qwen4exp family)
- gemma4:26b: gemma4; 25.2B; Q4_K_M; completion, vision, tools, thinking; context up to 262,144; loaded 1.9 GB by ollama ps (less than its weights: probably only part of it, e.g. a draft head), 100% on the GPU; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- qwen4:latest (vaf_default), prompt 1: 6,594 · 7.1 s (926 T/s, all read) · 98; 12,235 (+5,543 new) · 5.4 s (1,020 new T/s) · 661; 12,975 (+79 new) · 0.3 s · 824
- qwen4:latest (vaf_default), prompt 2: 13,837 · 0.4 s · 160; 19,466 (+5,469 new) · 6.0 s (908 new T/s) · 436; 19,933 (+31 new) · 0.2 s · 610
- gemma4:26b (vaf_default), prompt 1: 6,277 · 4.4 s (1,432 T/s, all read) · 165; 12,001 (+5,559 new) · 4.5 s (1,242 new T/s) · 503
- gemma4:26b (vaf_default), prompt 2: 12,133 · 4.7 s · 46; 15,859 (+3,680 new) · 3.5 s (1,053 new T/s) · 554

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | vaf_default | 1 | 0.0 s | 21.2 s · 18,966 @ 893 T/s | 28.6 s · 716 @ 25.0 T/s | 0.0 s | **50.1 s** | 12,937 / 32,768 | ✔ 2/2 (+get_current_datetime) | – |
| qwen4:latest | vaf_default | 2 | 0.0 s | 9.4 s · 31,531 @ 3,372 T/s | 38.2 s · 1,510 @ 39.5 T/s | 0.0 s | **47.7 s** | 19,954 / 32,768 | ✔ 2/2 | ✔ Munich |
| gemma4:26b | vaf_default | 1 | 0.0 s | 11.8 s · 18,255 @ 1,553 T/s | 15.9 s · 643 @ 40.5 T/s | 0.0 s | **27.7 s** | 12,479 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 12.9 s · 30,126 @ 2,332 T/s | 50.0 s · 2,202 @ 44.0 T/s | 0.0 s | **63.2 s** | 19,843 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | 58.1 | 33.3 | -43% | 926 | 516 | -44% | 83.7 s | 97.8 s | 93% of 98 s |
| gemma4:26b | 74.6 | 43.2 | -42% | 1,432 | 979 | -32% | 50.8 s | 90.9 s | 100% of 91 s |

Model calls per prompt, together:

- qwen4:latest (vaf_default), prompt 1: 6,594 · 12.8 s (516 T/s, all read) · 151; 12,372 (+5,627 new) · 8.5 s (665 new T/s) · 565
- qwen4:latest (vaf_default), prompt 2: 12,975 · 0.5 s · 112; 18,556 (+5,469 new) · 8.9 s (617 new T/s) · 1,398
- gemma4:26b (vaf_default), prompt 1: 6,277 · 6.4 s (979 T/s, all read) · 142; 11,978 (+5,559 new) · 5.3 s (1,039 new T/s) · 501
- gemma4:26b (vaf_default), prompt 2: 12,156 · 6.2 s · 329; 17,970 (+5,485 new) · 6.7 s (814 new T/s) · 1,873
