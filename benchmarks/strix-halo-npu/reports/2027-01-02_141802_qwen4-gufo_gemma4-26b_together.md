# vaf bench, 2027-01-02T14:15:11+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | vaf_default | 1 | 8.3 s | 3.7 s · 18,856 @ 5,029 T/s | 4.4 s · 563 @ 126.7 T/s | 0.0 s | **16.6 s** | 12,701 / 32,768 | ✔ 2/2 | – |
| qwen4-gufo | vaf_default | 2 | 0.0 s | 1.8 s · 31,087 @ 17,024 T/s | 4.2 s · 545 @ 130.4 T/s | 0.0 s | **6.0 s** | 18,755 / 32,768 | ✔ 2/2 | ✔ Munich |
| gemma4:26b | vaf_default | 1 | 16.8 s | 8.7 s · 18,270 @ 2,102 T/s | 8.6 s · 626 @ 72.8 T/s | 0.0 s | **34.2 s** | 12,462 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 9.8 s · 29,832 @ 3,059 T/s | 15.0 s · 1,029 @ 68.5 T/s | 0.0 s | **24.9 s** | 18,662 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- qwen4-gufo: qwen35; completion, tools, thinking, vision; context up to 98,304; thinking of earlier turns kept (auto: qwen35 family)
- gemma4:26b: gemma4; 25.2B; Q4_K_M; completion, vision, tools, thinking; context up to 262,144; loaded 1.9 GB by ollama ps (less than its weights: probably only part of it, e.g. a draft head), 100% on the GPU; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- qwen4-gufo (vaf_default), prompt 1: 6,594 · 2.0 s (3,251 T/s, all read) · 124; 12,262 (+5,544 new) · 1.7 s (3,221 new T/s) · 439
- qwen4-gufo (vaf_default), prompt 2: 12,740 · 0.1 s · 137; 18,347 (+5,470 new) · 1.7 s (3,138 new T/s) · 408
- gemma4:26b (vaf_default), prompt 1: 6,277 · 4.3 s (1,456 T/s, all read) · 157; 11,993 (+5,559 new) · 4.4 s (1,269 new T/s) · 469
- gemma4:26b (vaf_default), prompt 2: 12,153 · 4.6 s · 46; 17,679 (+5,480 new) · 5.1 s (1,073 new T/s) · 983

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | vaf_default | 1 | 0.0 s | 7.4 s · 31,705 @ 4,278 T/s | 16.3 s · 1,092 @ 67.2 T/s | 0.0 s | **24.0 s** | 13,322 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4-gufo | vaf_default | 2 | 0.0 s | 3.3 s · 51,588 @ 15,740 T/s | 13.3 s · 874 @ 65.8 T/s | 0.0 s | **16.7 s** | 19,730 / 32,768 | ✔ 2/2 (+calculator) | ✔ Munich |
| gemma4:26b | vaf_default | 1 | 0.0 s | 12.9 s · 18,279 @ 1,419 T/s | 15.5 s · 631 @ 40.8 T/s | 0.0 s | **29.5 s** | 12,467 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 11.5 s · 30,101 @ 2,619 T/s | 15.1 s · 944 @ 62.6 T/s | 0.0 s | **26.8 s** | 18,581 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | 128.5 | 66.5 | -48% | 3,251 | 1,538 | -53% | 22.6 s | 40.7 s | 100% of 41 s |
| gemma4:26b | 70.0 | 51.5 | -26% | 1,456 | 960 | -34% | 59.1 s | 56.3 s | 72% of 57 s |

Model calls per prompt, together:

- qwen4-gufo (vaf_default), prompt 1: 6,594 · 4.3 s (1,538 T/s, all read) · 142; 12,280 (+5,544 new) · 2.5 s (2,217 new T/s) · 459; 12,831 (+92 new) · 0.6 s · 491
- qwen4-gufo (vaf_default), prompt 2: 13,361 · 0.2 s · 136; 18,967 (+5,470 new) · 2.7 s (2,019 new T/s) · 268; 19,260 (+25 new) · 0.4 s · 470
- gemma4:26b (vaf_default), prompt 1: 6,277 · 6.5 s (960 T/s, all read) · 166; 12,002 (+5,559 new) · 6.3 s (876 new T/s) · 465
- gemma4:26b (vaf_default), prompt 2: 12,152 · 6.1 s · 312; 17,949 (+5,485 new) · 5.4 s (1,017 new T/s) · 632
