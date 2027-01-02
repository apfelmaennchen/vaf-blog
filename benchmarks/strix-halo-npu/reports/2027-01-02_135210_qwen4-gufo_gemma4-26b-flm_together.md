# vaf bench, 2027-01-02T13:49:02+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | vaf_default | 1 | 8.3 s | 3.8 s · 32,436 @ 8,594 T/s | 13.2 s · 1,926 @ 145.5 T/s | 0.0 s | **25.4 s** | 14,094 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4-gufo | vaf_default | 2 | 0.0 s | 3.6 s · 50,769 @ 14,003 T/s | 6.8 s · 998 @ 146.7 T/s | 0.0 s | **10.5 s** | 18,911 / 32,768 | ✔ 2/2 (+calculator, get_current_datetime) | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 14.4 s | 9.7 s · 18,485 @ 1,904 T/s | 18.0 s · 287 @ 15.9 T/s | 0.0 s | **43.9 s** | 12,286 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,367 @ 7,297 T/s | 15.7 s · 244 @ 15.5 T/s | 0.0 s | **20.7 s** | 16,247 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- qwen4-gufo: qwen35; completion, tools, thinking, vision; context up to 98,304; thinking of earlier turns kept (auto: qwen35 family)
- gemma4-26b-flm: gemma4; completion, tools, vision, thinking; context up to 32,768; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- qwen4-gufo (vaf_default), prompt 1: 6,594 · 2.0 s (3,284 T/s, all read) · 201; 12,339 (+5,544 new) · 1.7 s (3,275 new T/s) · 1,134; 13,503 (+30 new) · 0.1 s · 591
- qwen4-gufo (vaf_default), prompt 2: 14,134 · 2.3 s · 201; 18,089 (+3,754 new) · 1.2 s (3,080 new T/s) · 432; 18,546 (+25 new) · 0.1 s · 365
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 5.2 s (1,234 T/s, all read) · 42; 12,041 (+5,555 new) · 4.5 s (1,238 new T/s) · 245
- gemma4-26b-flm (vaf_default), prompt 2: 12,322 · 0.6 s · 42; 16,045 (+3,681 new) · 3.3 s (1,119 new T/s) · 202

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | vaf_default | 1 | 0.0 s | 4.4 s · 31,686 @ 7,274 T/s | 8.8 s · 1,070 @ 122.2 T/s | 0.0 s | **13.2 s** | 13,251 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4-gufo | vaf_default | 2 | 0.0 s | 2.6 s · 49,907 @ 19,129 T/s | 10.7 s · 1,179 @ 110.5 T/s | 0.0 s | **13.3 s** | 21,811 / 32,768 | ✔ 2/2 | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 0.0 s | 13.1 s · 18,485 @ 1,415 T/s | 21.4 s · 300 @ 14.0 T/s | 0.0 s | **36.7 s** | 12,299 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,393 @ 7,297 T/s | 17.2 s · 266 @ 15.5 T/s | 0.0 s | **22.2 s** | 16,282 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | 145.9 | 115.8 | -21% | 3,284 | 2,756 | -16% | 35.9 s | 26.5 s | 100% of 27 s |
| gemma4-26b-flm | 15.7 | 14.7 | -7% | 1,234 | 966 | -22% | 64.6 s | 58.8 s | 45% of 59 s |

Model calls per prompt, together:

- qwen4-gufo (vaf_default), prompt 1: 6,594 · 2.4 s (2,756 T/s, all read) · 123; 12,261 (+5,544 new) · 1.9 s (2,952 new T/s) · 527; 12,831 (+43 new) · 0.1 s · 420
- qwen4-gufo (vaf_default), prompt 2: 13,290 · 0.1 s · 136; 15,298 (+1,872 new) · 0.7 s (2,772 new T/s) · 551; 21,319 (+5,470 new) · 1.8 s (2,974 new T/s) · 492
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 6.7 s (966 T/s, all read) · 42; 12,041 (+5,555 new) · 6.4 s (869 new T/s) · 258
- gemma4-26b-flm (vaf_default), prompt 2: 12,335 · 0.6 s · 42; 16,058 (+3,681 new) · 3.3 s (1,121 new T/s) · 224
