# vaf bench, 2027-01-02T14:25:00+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | vaf_default | 1 | 15.7 s | 13.0 s · 31,696 @ 2,438 T/s | 20.0 s · 1,192 @ 59.6 T/s | 0.0 s | **48.8 s** | 13,377 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4:latest | vaf_default | 2 | 0.0 s | 6.6 s · 52,119 @ 7,957 T/s | 14.7 s · 876 @ 59.7 T/s | 0.0 s | **21.3 s** | 19,868 / 32,768 | ✔ 2/2 (+calculator, get_current_datetime) | ✔ Munich |
| gemma4:26b | vaf_default | 1 | 10.5 s | 8.8 s · 18,287 @ 2,089 T/s | 9.7 s · 716 @ 74.0 T/s | 0.0 s | **29.5 s** | 12,552 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 8.2 s · 28,068 @ 3,429 T/s | 15.8 s · 1,106 @ 70.0 T/s | 0.0 s | **24.1 s** | 16,957 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- qwen4:latest: qwen4exp; 56.4B; Q4_K_M; completion, vision, tools, thinking; context up to 1,048,576; loaded 22.5 GB by ollama ps (less than its weights: probably only part of it, e.g. a draft head), 100% on the GPU; thinking of earlier turns kept (auto: qwen4exp family)
- gemma4:26b: gemma4; 25.2B; Q4_K_M; completion, vision, tools, thinking; context up to 262,144; loaded 1.9 GB by ollama ps (less than its weights: probably only part of it, e.g. a draft head), 100% on the GPU; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- qwen4:latest (vaf_default), prompt 1: 6,594 · 7.1 s (926 T/s, all read) · 103; 12,240 (+5,543 new) · 5.5 s (1,014 new T/s) · 574; 12,862 (+48 new) · 0.4 s · 515
- qwen4:latest (vaf_default), prompt 2: 13,415 · 0.2 s · 170; 19,138 (+5,553 new) · 6.1 s (906 new T/s) · 404; 19,566 (+24 new) · 0.2 s · 302
- gemma4:26b (vaf_default), prompt 1: 6,277 · 4.3 s (1,452 T/s, all read) · 174; 12,010 (+5,559 new) · 4.4 s (1,254 new T/s) · 542
- gemma4:26b (vaf_default), prompt 2: 12,171 · 4.7 s · 46; 15,897 (+3,680 new) · 3.5 s (1,062 new T/s) · 1,060

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | vaf_default | 1 | 0.0 s | 21.2 s · 18,843 @ 890 T/s | 24.5 s · 587 @ 23.9 T/s | 0.0 s | **45.8 s** | 12,724 / 32,768 | ✔ 2/2 | – |
| qwen4:latest | vaf_default | 2 | 0.0 s | 3.5 s · 27,524 @ 7,790 T/s | 17.1 s · 589 @ 34.4 T/s | 0.0 s | **20.7 s** | 15,222 / 32,768 | ✔ 2/2 | ✔ Munich |
| gemma4:26b | vaf_default | 1 | 0.0 s | 12.1 s · 18,274 @ 1,516 T/s | 19.1 s · 815 @ 42.6 T/s | 0.0 s | **31.3 s** | 12,651 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 13.1 s · 29,774 @ 2,266 T/s | 20.4 s · 971 @ 47.6 T/s | 0.0 s | **33.9 s** | 18,575 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | 59.6 | 28.2 | -53% | 926 | 515 | -44% | 70.1 s | 66.5 s | 98% of 67 s |
| gemma4:26b | 71.5 | 45.2 | -37% | 1,452 | 958 | -34% | 53.6 s | 65.2 s | 100% of 66 s |

Model calls per prompt, together:

- qwen4:latest (vaf_default), prompt 1: 6,594 · 12.8 s (515 T/s, all read) · 112; 12,249 (+5,543 new) · 8.4 s (662 new T/s) · 475
- qwen4:latest (vaf_default), prompt 2: 12,762 · 0.5 s · 129; 14,762 (+1,871 new) · 3.1 s (613 new T/s) · 460
- gemma4:26b (vaf_default), prompt 1: 6,277 · 6.5 s (958 T/s, all read) · 161; 11,997 (+5,559 new) · 5.5 s (1,010 new T/s) · 654
- gemma4:26b (vaf_default), prompt 2: 12,124 · 6.3 s · 46; 17,650 (+5,480 new) · 6.8 s (803 new T/s) · 925
