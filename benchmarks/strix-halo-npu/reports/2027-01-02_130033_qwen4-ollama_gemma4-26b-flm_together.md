# vaf bench, 2027-01-02T12:55:40+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | vaf_default | 1 | 74.3 s | 12.4 s · 31,539 @ 2,535 T/s | 15.7 s · 814 @ 51.8 T/s | 0.0 s | **102.5 s** | 12,975 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4:latest | vaf_default | 2 | 0.0 s | 6.3 s · 50,821 @ 8,030 T/s | 19.8 s · 1,142 @ 57.6 T/s | 0.0 s | **26.2 s** | 19,648 / 32,768 | ✔ 2/2 (+calculator) | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 15.3 s | 9.7 s · 18,485 @ 1,902 T/s | 18.9 s · 297 @ 15.7 T/s | 0.0 s | **45.8 s** | 12,296 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,387 @ 7,354 T/s | 16.8 s · 259 @ 15.4 T/s | 0.0 s | **21.7 s** | 16,272 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- qwen4:latest: qwen4exp; 56.4B; Q4_K_M; completion, vision, tools, thinking; context up to 1,048,576; loaded 22.5 GB by ollama ps (less than its weights: probably only part of it, e.g. a draft head), 100% on the GPU; thinking of earlier turns kept (auto: qwen4exp family)
- gemma4-26b-flm: gemma4; completion, tools, vision, thinking; context up to 32,768; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- qwen4:latest (vaf_default), prompt 1: 6,594 · 6.7 s (985 T/s, all read) · 149; 12,286 (+5,543 new) · 5.4 s (1,027 new T/s) · 349; 12,659 (+24 new) · 0.3 s · 316
- qwen4:latest (vaf_default), prompt 2: 13,013 · 0.2 s · 206; 18,688 (+5,469 new) · 6.0 s (919 new T/s) · 408; 19,120 (+24 new) · 0.2 s · 528
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 5.2 s (1,231 T/s, all read) · 42; 12,041 (+5,555 new) · 4.5 s (1,239 new T/s) · 255
- gemma4-26b-flm (vaf_default), prompt 2: 12,332 · 0.6 s · 42; 16,055 (+3,681 new) · 3.3 s (1,128 new T/s) · 217

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | vaf_default | 1 | 0.0 s | 13.0 s · 31,845 @ 2,455 T/s | 24.8 s · 1,407 @ 56.7 T/s | 0.0 s | **37.9 s** | 13,568 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4:latest | vaf_default | 2 | 0.0 s | 6.6 s · 52,662 @ 7,961 T/s | 17.2 s · 1,057 @ 61.5 T/s | 0.0 s | **23.9 s** | 20,156 / 32,768 | ✔ 2/2 (+calculator) | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 0.0 s | 12.7 s · 18,485 @ 1,455 T/s | 21.6 s · 280 @ 12.9 T/s | 0.0 s | **36.5 s** | 12,279 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 6.2 s · 28,353 @ 4,607 T/s | 14.1 s · 177 @ 12.6 T/s | 0.0 s | **21.8 s** | 16,173 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | 55.0 | 58.7 | +7% | 985 | 938 | -5% | 128.8 s | 61.7 s | 94% of 62 s |
| gemma4-26b-flm | 15.6 | 12.8 | -18% | 1,231 | 1,023 | -17% | 67.5 s | 58.3 s | 100% of 58 s |

Model calls per prompt, together:

- qwen4:latest (vaf_default), prompt 1: 6,594 · 7.0 s (938 T/s, all read) · 108; 12,245 (+5,543 new) · 5.8 s (964 new T/s) · 737; 13,006 (+24 new) · 0.2 s · 562
- qwen4:latest (vaf_default), prompt 2: 13,606 · 0.3 s · 109; 19,184 (+5,469 new) · 6.2 s (881 new T/s) · 664; 19,872 (+24 new) · 0.2 s · 284
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 6.3 s (1,023 T/s, all read) · 42; 12,041 (+5,555 new) · 6.4 s (868 new T/s) · 238
- gemma4-26b-flm (vaf_default), prompt 2: 12,315 · 1.0 s · 42; 16,038 (+3,681 new) · 5.1 s (716 new T/s) · 135
