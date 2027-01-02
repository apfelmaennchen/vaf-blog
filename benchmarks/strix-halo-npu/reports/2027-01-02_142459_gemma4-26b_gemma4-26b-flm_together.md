# vaf bench, 2027-01-02T14:21:36+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4:26b | vaf_default | 1 | 9.1 s | 8.7 s · 18,226 @ 2,097 T/s | 7.6 s · 588 @ 77.8 T/s | 0.0 s | **25.4 s** | 12,424 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 9.8 s · 30,228 @ 3,079 T/s | 16.2 s · 1,132 @ 70.0 T/s | 0.0 s | **26.1 s** | 18,736 / 32,768 | ✔ 2/2 | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 15.5 s | 9.7 s · 18,485 @ 1,899 T/s | 18.6 s · 296 @ 15.9 T/s | 0.0 s | **45.6 s** | 12,295 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,385 @ 7,334 T/s | 15.6 s · 243 @ 15.5 T/s | 0.0 s | **20.6 s** | 16,255 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- gemma4:26b: gemma4; 25.2B; Q4_K_M; completion, vision, tools, thinking; context up to 262,144; loaded 1.9 GB by ollama ps (less than its weights: probably only part of it, e.g. a draft head), 100% on the GPU; thinking of earlier turns left out (auto: gemma4 family)
- gemma4-26b-flm: gemma4; completion, tools, vision, thinking; context up to 32,768; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- gemma4:26b (vaf_default), prompt 1: 6,277 · 4.3 s (1,463 T/s, all read) · 113; 11,949 (+5,559 new) · 4.4 s (1,263 new T/s) · 475
- gemma4:26b (vaf_default), prompt 2: 12,119 · 4.7 s · 505; 18,109 (+5,485 new) · 5.2 s (1,061 new T/s) · 627
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 5.2 s (1,231 T/s, all read) · 42; 12,041 (+5,555 new) · 4.5 s (1,235 new T/s) · 254
- gemma4-26b-flm (vaf_default), prompt 2: 12,331 · 0.6 s · 42; 16,054 (+3,681 new) · 3.3 s (1,124 new T/s) · 201

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4:26b | vaf_default | 1 | 0.0 s | 8.9 s · 18,154 @ 2,046 T/s | 4.8 s · 300 @ 62.9 T/s | 0.0 s | **13.7 s** | 12,131 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 3.9 s · 28,052 @ 7,109 T/s | 9.9 s · 663 @ 67.2 T/s | 0.0 s | **13.9 s** | 16,506 / 32,768 | ✔ 2/2 | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 0.0 s | 13.6 s · 18,485 @ 1,361 T/s | 20.4 s · 287 @ 14.0 T/s | 0.0 s | **36.1 s** | 12,286 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,367 @ 7,295 T/s | 17.1 s · 263 @ 15.4 T/s | 0.0 s | **22.2 s** | 16,266 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| gemma4:26b | 72.5 | 65.8 | -9% | 1,463 | 1,406 | -4% | 51.5 s | 27.7 s | 100% of 28 s |
| gemma4-26b-flm | 15.7 | 14.7 | -7% | 1,231 | 1,009 | -18% | 66.2 s | 58.3 s | 48% of 58 s |

Model calls per prompt, together:

- gemma4:26b (vaf_default), prompt 1: 6,277 · 4.5 s (1,406 T/s, all read) · 46; 11,877 (+5,554 new) · 4.4 s (1,260 new T/s) · 254
- gemma4:26b (vaf_default), prompt 2: 12,163 · 0.4 s · 46; 15,889 (+3,680 new) · 3.5 s (1,050 new T/s) · 617
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 6.4 s (1,009 T/s, all read) · 42; 12,041 (+5,555 new) · 7.2 s (772 new T/s) · 245
- gemma4-26b-flm (vaf_default), prompt 2: 12,322 · 0.6 s · 42; 16,045 (+3,681 new) · 3.3 s (1,120 new T/s) · 221
