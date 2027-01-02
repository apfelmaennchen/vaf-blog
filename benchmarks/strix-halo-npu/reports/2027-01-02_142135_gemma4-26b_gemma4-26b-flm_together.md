# vaf bench, 2027-01-02T14:18:04+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4:26b | vaf_default | 1 | 15.0 s | 8.7 s · 18,282 @ 2,100 T/s | 9.8 s · 723 @ 74.1 T/s | 0.0 s | **33.6 s** | 12,559 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 10.1 s · 42,778 @ 4,235 T/s | 14.1 s · 1,023 @ 72.5 T/s | 0.0 s | **24.5 s** | 18,771 / 32,768 | ✔ 2/2 (+get_current_datetime) | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 15.3 s | 9.8 s · 18,485 @ 1,895 T/s | 17.7 s · 280 @ 15.8 T/s | 0.0 s | **44.7 s** | 12,279 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,353 @ 7,347 T/s | 16.4 s · 254 @ 15.5 T/s | 0.0 s | **21.4 s** | 16,250 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- gemma4:26b: gemma4; 25.2B; Q4_K_M; completion, vision, tools, thinking; context up to 262,144; loaded 1.9 GB by ollama ps (less than its weights: probably only part of it, e.g. a draft head), 100% on the GPU; thinking of earlier turns left out (auto: gemma4 family)
- gemma4-26b-flm: gemma4; completion, tools, vision, thinking; context up to 32,768; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- gemma4:26b (vaf_default), prompt 1: 6,277 · 4.3 s (1,463 T/s, all read) · 169; 12,005 (+5,559 new) · 4.4 s (1,259 new T/s) · 554
- gemma4:26b (vaf_default), prompt 2: 12,169 · 4.7 s · 175; 12,439 (+95 new) · 0.3 s · 247; 18,170 (+5,484 new) · 5.1 s (1,069 new T/s) · 601
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 5.3 s (1,226 T/s, all read) · 42; 12,041 (+5,555 new) · 4.5 s (1,235 new T/s) · 238
- gemma4-26b-flm (vaf_default), prompt 2: 12,315 · 0.6 s · 42; 16,038 (+3,681 new) · 3.3 s (1,130 new T/s) · 212

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma4:26b | vaf_default | 1 | 0.0 s | 8.9 s · 18,288 @ 2,055 T/s | 12.3 s · 800 @ 65.0 T/s | 0.0 s | **21.4 s** | 12,636 / 32,768 | ✔ 2/2 | – |
| gemma4:26b | vaf_default | 2 | 0.0 s | 9.9 s · 30,203 @ 3,062 T/s | 14.7 s · 1,008 @ 68.6 T/s | 0.0 s | **24.8 s** | 18,725 / 32,768 | ✔ 2/2 | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 0.0 s | 14.5 s · 18,485 @ 1,278 T/s | 22.8 s · 293 @ 12.9 T/s | 0.0 s | **39.8 s** | 12,292 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 4.8 s · 28,379 @ 5,860 T/s | 13.2 s · 195 @ 14.8 T/s | 0.0 s | **19.6 s** | 16,204 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| gemma4:26b | 73.2 | 66.9 | -9% | 1,463 | 1,397 | -4% | 58.1 s | 46.2 s | 100% of 46 s |
| gemma4-26b-flm | 15.6 | 13.6 | -13% | 1,226 | 974 | -21% | 66.0 s | 59.4 s | 78% of 60 s |

Model calls per prompt, together:

- gemma4:26b (vaf_default), prompt 1: 6,277 · 4.5 s (1,397 T/s, all read) · 175; 12,011 (+5,559 new) · 4.4 s (1,261 new T/s) · 625
- gemma4:26b (vaf_default), prompt 2: 12,232 · 4.8 s · 254; 17,971 (+5,485 new) · 5.1 s (1,073 new T/s) · 754
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 6.6 s (974 T/s, all read) · 42; 12,041 (+5,555 new) · 7.8 s (708 new T/s) · 251
- gemma4-26b-flm (vaf_default), prompt 2: 12,328 · 1.1 s · 42; 16,051 (+3,681 new) · 3.8 s (974 new T/s) · 153
