# vaf bench, 2027-01-02T12:45:11+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | vaf_default | 1 | 8.4 s | 4.0 s · 31,712 @ 7,943 T/s | 13.0 s · 1,948 @ 150.2 T/s | 0.0 s | **25.4 s** | 14,142 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4-gufo | vaf_default | 2 | 0.0 s | 1.3 s · 50,737 @ 37,583 T/s | 5.8 s · 815 @ 141.1 T/s | 0.0 s | **7.2 s** | 18,775 / 32,768 | ✔ 2/2 (+calculator, get_current_datetime) | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 14.9 s | 9.7 s · 18,485 @ 1,907 T/s | 22.9 s · 360 @ 15.7 T/s | 0.0 s | **49.3 s** | 12,359 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,513 @ 7,278 T/s | 19.3 s · 298 @ 15.4 T/s | 0.0 s | **24.4 s** | 16,374 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- qwen4-gufo: qwen35; completion, tools, thinking, vision; context up to 98,304; thinking of earlier turns kept (auto: qwen35 family)
- gemma4-26b-flm: gemma4; completion, tools, vision, thinking; context up to 32,768; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- qwen4-gufo (vaf_default), prompt 1: 6,594 · 2.2 s (3,017 T/s, all read) · 118; 12,256 (+5,544 new) · 1.7 s (3,222 new T/s) · 550; 12,862 (+56 new) · 0.1 s · 1,280
- qwen4-gufo (vaf_default), prompt 2: 14,181 · 0.1 s · 177; 18,112 (+3,754 new) · 1.2 s (3,140 new T/s) · 307; 18,444 (+25 new) · 0.1 s · 331
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 5.2 s (1,235 T/s, all read) · 42; 12,041 (+5,555 new) · 4.5 s (1,240 new T/s) · 318
- gemma4-26b-flm (vaf_default), prompt 2: 12,395 · 0.6 s · 42; 16,118 (+3,681 new) · 3.3 s (1,121 new T/s) · 256

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | vaf_default | 1 | 0.0 s | 4.3 s · 31,683 @ 7,346 T/s | 9.6 s · 1,248 @ 130.5 T/s | 0.0 s | **13.9 s** | 13,429 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4-gufo | vaf_default | 2 | 0.0 s | 3.6 s · 48,369 @ 13,417 T/s | 6.7 s · 864 @ 129.8 T/s | 0.0 s | **10.3 s** | 18,028 / 32,768 | ✔ 2/2 (+calculator) | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 0.0 s | 13.7 s · 18,485 @ 1,352 T/s | 20.8 s · 300 @ 14.4 T/s | 0.0 s | **36.8 s** | 12,299 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,393 @ 7,256 T/s | 15.9 s · 247 @ 15.5 T/s | 0.0 s | **20.9 s** | 16,263 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | 147.4 | 130.2 | -12% | 3,017 | 2,774 | -8% | 32.6 s | 24.3 s | 100% of 24 s |
| gemma4-26b-flm | 15.6 | 14.9 | -5% | 1,235 | 967 | -22% | 73.7 s | 57.7 s | 42% of 58 s |

Model calls per prompt, together:

- qwen4-gufo (vaf_default), prompt 1: 6,594 · 2.4 s (2,774 T/s, all read) · 173; 12,311 (+5,544 new) · 1.9 s (2,997 new T/s) · 424; 12,778 (+43 new) · 0.1 s · 651
- qwen4-gufo (vaf_default), prompt 2: 13,469 · 2.3 s · 135; 17,274 (+3,670 new) · 1.2 s (2,962 new T/s) · 327; 17,626 (+25 new) · 0.1 s · 402
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 6.7 s (967 T/s, all read) · 42; 12,041 (+5,555 new) · 7.0 s (793 new T/s) · 258
- gemma4-26b-flm (vaf_default), prompt 2: 12,335 · 0.6 s · 42; 16,058 (+3,681 new) · 3.3 s (1,113 new T/s) · 205
