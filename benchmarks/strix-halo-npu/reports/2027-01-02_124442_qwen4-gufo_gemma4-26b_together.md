# vaf bench, 2027-01-02T12:41:38+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | vaf_default | 1 | 8.4 s | 3.9 s · 45,099 @ 11,592 T/s | 12.6 s · 1,809 @ 143.3 T/s | 0.0 s | **25.0 s** | 14,033 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4-gufo | vaf_default | 2 | 0.0 s | 2.0 s · 53,893 @ 27,363 T/s | 6.3 s · 981 @ 155.5 T/s | 0.0 s | **8.4 s** | 20,560 / 32,768 | ✔ 2/2 (+calculator) | ✔ Munich |
| gemma4:26b | vaf_default | 1 | 14.5 s | 8.6 s · 18,266 @ 2,119 T/s | 8.3 s · 656 @ 79.2 T/s | 0.0 s | **31.5 s** | 12,492 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 9.8 s · 30,029 @ 3,075 T/s | 19.5 s · 1,433 @ 73.6 T/s | 0.0 s | **29.6 s** | 19,087 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- qwen4-gufo: qwen35; completion, tools, thinking, vision; context up to 98,304; thinking of earlier turns kept (auto: qwen35 family)
- gemma4:26b: gemma4; 25.2B; Q4_K_M; completion, vision, tools, thinking; context up to 262,144; loaded 1.9 GB by ollama ps (less than its weights: probably only part of it, e.g. a draft head), 100% on the GPU; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- qwen4-gufo (vaf_default), prompt 1: 6,594 · 2.0 s (3,268 T/s, all read) · 95; 12,233 (+5,544 new) · 1.7 s (3,243 new T/s) · 412; 12,694 (+49 new) · 0.1 s · 847; 13,578 (+37 new) · 0.1 s · 455
- qwen4-gufo (vaf_default), prompt 2: 14,072 · 0.1 s · 99; 19,641 (+5,470 new) · 1.8 s (3,026 new T/s) · 502; 20,180 (+37 new) · 0.1 s · 380
- gemma4:26b (vaf_default), prompt 1: 6,277 · 4.3 s (1,477 T/s, all read) · 153; 11,989 (+5,559 new) · 4.4 s (1,272 new T/s) · 503
- gemma4:26b (vaf_default), prompt 2: 12,169 · 4.7 s · 206; 17,860 (+5,485 new) · 5.1 s (1,077 new T/s) · 1,227

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | vaf_default | 1 | 0.0 s | 7.6 s · 18,823 @ 2,492 T/s | 12.8 s · 636 @ 49.7 T/s | 0.0 s | **20.7 s** | 12,774 / 32,768 | ✔ 2/2 | – |
| qwen4-gufo | vaf_default | 2 | 0.0 s | 2.9 s · 31,332 @ 10,801 T/s | 9.0 s · 659 @ 72.9 T/s | 0.0 s | **12.0 s** | 18,942 / 32,768 | ✔ 2/2 | ✔ Munich |
| gemma4:26b | vaf_default | 1 | 0.0 s | 12.2 s · 18,154 @ 1,494 T/s | 18.7 s · 763 @ 40.7 T/s | 0.0 s | **32.2 s** | 12,594 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 5.8 s · 29,964 @ 5,208 T/s | 16.3 s · 1,107 @ 67.8 T/s | 0.0 s | **22.7 s** | 18,721 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | 147.4 | 59.3 | -60% | 3,268 | 1,693 | -48% | 33.3 s | 32.7 s | 100% of 33 s |
| gemma4:26b | 75.3 | 53.3 | -29% | 1,477 | 996 | -33% | 61.1 s | 55.0 s | 60% of 55 s |

Model calls per prompt, together:

- qwen4-gufo (vaf_default), prompt 1: 6,594 · 3.9 s (1,693 T/s, all read) · 91; 12,229 (+5,544 new) · 3.7 s (1,516 new T/s) · 545
- qwen4-gufo (vaf_default), prompt 2: 12,813 · 0.2 s · 236; 18,519 (+5,470 new) · 2.7 s (2,015 new T/s) · 423
- gemma4:26b (vaf_default), prompt 1: 6,277 · 6.3 s (996 T/s, all read) · 46; 11,877 (+5,554 new) · 5.9 s (949 new T/s) · 717
- gemma4:26b (vaf_default), prompt 2: 12,129 · 0.4 s · 221; 17,835 (+5,485 new) · 5.4 s (1,022 new T/s) · 886
