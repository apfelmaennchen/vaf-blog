# vaf bench, 2027-01-02T13:10:13+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | vaf_default | 1 | 16.0 s | 12.5 s · 31,505 @ 2,521 T/s | 19.1 s · 1,081 @ 56.6 T/s | 0.0 s | **47.7 s** | 13,260 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4:latest | vaf_default | 2 | 0.0 s | 6.4 s · 51,511 @ 8,063 T/s | 16.0 s · 931 @ 58.1 T/s | 0.0 s | **22.5 s** | 19,722 / 32,768 | ✔ 2/2 (+calculator) | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 15.0 s | 9.8 s · 18,485 @ 1,889 T/s | 19.6 s · 310 @ 15.9 T/s | 0.0 s | **46.2 s** | 12,309 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,413 @ 7,356 T/s | 16.6 s · 256 @ 15.4 T/s | 0.0 s | **21.5 s** | 16,282 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- qwen4:latest: qwen4exp; 56.4B; Q4_K_M; completion, vision, tools, thinking; context up to 1,048,576; loaded 22.5 GB by ollama ps (less than its weights: probably only part of it, e.g. a draft head), 100% on the GPU; thinking of earlier turns kept (auto: qwen4exp family)
- gemma4-26b-flm: gemma4; completion, tools, vision, thinking; context up to 32,768; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- qwen4:latest (vaf_default), prompt 1: 6,594 · 6.7 s (981 T/s, all read) · 111; 12,248 (+5,543 new) · 5.4 s (1,031 new T/s) · 373; 12,663 (+42 new) · 0.4 s · 597
- qwen4:latest (vaf_default), prompt 2: 13,298 · 0.2 s · 147; 18,914 (+5,469 new) · 6.0 s (915 new T/s) · 361; 19,299 (+24 new) · 0.2 s · 423
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 5.3 s (1,226 T/s, all read) · 42; 12,041 (+5,555 new) · 4.5 s (1,227 new T/s) · 268
- gemma4-26b-flm (vaf_default), prompt 2: 12,345 · 0.6 s · 42; 16,068 (+3,681 new) · 3.3 s (1,128 new T/s) · 214

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | vaf_default | 1 | 0.0 s | 13.0 s · 18,841 @ 1,449 T/s | 9.3 s · 462 @ 49.6 T/s | 0.0 s | **22.7 s** | 12,599 / 32,768 | ✔ 2/2 | – |
| qwen4:latest | vaf_default | 2 | 0.0 s | 2.3 s · 27,305 @ 11,660 T/s | 8.2 s · 461 @ 56.4 T/s | 0.0 s | **10.6 s** | 14,969 / 32,768 | ✔ 2/2 | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 0.0 s | 12.8 s · 18,485 @ 1,444 T/s | 21.5 s · 289 @ 13.4 T/s | 0.0 s | **36.6 s** | 12,288 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,371 @ 7,204 T/s | 13.7 s · 212 @ 15.5 T/s | 0.0 s | **18.7 s** | 16,217 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| qwen4:latest | 57.3 | 52.8 | -8% | 981 | 912 | -7% | 70.2 s | 33.3 s | 99% of 34 s |
| gemma4-26b-flm | 15.7 | 14.2 | -9% | 1,226 | 1,015 | -17% | 67.7 s | 55.3 s | 60% of 56 s |

Model calls per prompt, together:

- qwen4:latest (vaf_default), prompt 1: 6,594 · 7.2 s (912 T/s, all read) · 110; 12,247 (+5,543 new) · 5.8 s (960 new T/s) · 352
- qwen4:latest (vaf_default), prompt 2: 12,637 · 0.2 s · 160; 14,668 (+1,871 new) · 2.1 s (892 new T/s) · 301
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 6.3 s (1,015 T/s, all read) · 42; 12,041 (+5,555 new) · 6.5 s (860 new T/s) · 247
- gemma4-26b-flm (vaf_default), prompt 2: 12,324 · 0.6 s · 42; 16,047 (+3,681 new) · 3.3 s (1,101 new T/s) · 170
