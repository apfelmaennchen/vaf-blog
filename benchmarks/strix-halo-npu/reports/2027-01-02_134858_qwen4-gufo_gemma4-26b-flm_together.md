# vaf bench, 2027-01-02T13:45:56+01:00

Linux 7.0.0-56-generic (x86_64), Python 3.12.13; Ollama 0.40.26

Prompt 1 after unloading the model (cold start), prompt 2 in the same session (model loaded, the context's start cached).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | vaf_default | 1 | 8.4 s | 3.9 s · 18,871 @ 4,834 T/s | 8.1 s · 975 @ 120.8 T/s | 0.0 s | **20.4 s** | 13,113 / 32,768 | ✔ 2/2 | – |
| qwen4-gufo | vaf_default | 2 | 0.0 s | 1.8 s · 31,901 @ 17,580 T/s | 6.4 s · 794 @ 124.4 T/s | 0.0 s | **8.2 s** | 19,416 / 32,768 | ✔ 2/2 | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 13.7 s | 9.7 s · 18,485 @ 1,904 T/s | 18.0 s · 288 @ 16.0 T/s | 0.0 s | **43.3 s** | 12,287 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,369 @ 7,333 T/s | 17.3 s · 269 @ 15.5 T/s | 0.0 s | **22.3 s** | 16,273 / 32,768 | ✔ 2/2 | ✔ Munich |

Agents (the project template's, with the options given):

- vaf_default: num_ctx 32768, num_gpu 99

Models (Ollama's show and ps; the memory is what ollama ps says, which can be several GB off what the graphics card holds: amdgpu_top, nvidia-smi or Activity Monitor tell):

- qwen4-gufo: qwen35; completion, tools, thinking, vision; context up to 98,304; thinking of earlier turns kept (auto: qwen35 family)
- gemma4-26b-flm: gemma4; completion, tools, vision, thinking; context up to 32,768; thinking of earlier turns left out (auto: gemma4 family)

Model calls per prompt (tokens of the prompt as Ollama reported them · prefill seconds · generated tokens). A later call of a turn adds its new tokens (since the call before, whose prompt and answer are in the cache) and their reading pace: close to the cold call's pace, the cache worked; far below it, the whole prompt was read again.

- qwen4-gufo (vaf_default), prompt 1: 6,594 · 2.2 s (3,018 T/s, all read) · 139; 12,277 (+5,544 new) · 1.7 s (3,225 new T/s) · 836
- qwen4-gufo (vaf_default), prompt 2: 13,152 · 0.1 s · 127; 18,749 (+5,470 new) · 1.7 s (3,160 new T/s) · 667
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 5.2 s (1,233 T/s, all read) · 42; 12,041 (+5,555 new) · 4.5 s (1,239 new T/s) · 246
- gemma4-26b-flm (vaf_default), prompt 2: 12,323 · 0.6 s · 42; 16,046 (+3,681 new) · 3.3 s (1,125 new T/s) · 227

## Together

The same models at once, each in its own session with the same prompts, unloaded first, then loaded one after the other (the router's local Gufo first) and started together: no model read or wrote while another one loaded (load times: the runs alone).

| Model | Agent | Prompt | Load | Prefill | Generation | Tools | Total | Context | Cities | Warmest |
|---|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | vaf_default | 1 | 0.0 s | 4.3 s · 32,047 @ 7,367 T/s | 14.4 s · 1,843 @ 127.6 T/s | 0.0 s | **18.9 s** | 14,056 / 32,768 | ✔ 2/2 (+calculator) | – |
| qwen4-gufo | vaf_default | 2 | 0.0 s | 0.8 s · 46,831 @ 56,380 T/s | 7.6 s · 955 @ 125.9 T/s | 0.0 s | **8.5 s** | 16,958 / 32,768 | ✔ 2/2 (+calculator) | ✔ Munich |
| gemma4-26b-flm | vaf_default | 1 | 0.0 s | 12.9 s · 18,485 @ 1,431 T/s | 21.0 s · 289 @ 13.8 T/s | 0.0 s | **36.1 s** | 12,288 / 32,768 | ✔ 2/2 | – |
| gemma4-26b-flm | vaf_default | 2 | 0.0 s | 3.9 s · 28,371 @ 7,287 T/s | 15.6 s · 241 @ 15.5 T/s | 0.0 s | **20.6 s** | 16,246 / 32,768 | ✔ 2/2 | ✔ Munich |

Alone against together (writing: tokens per second over both prompts; reading: the first call, which reads the whole prompt; beside the others: the share of its run while another one ran, the rest it ran alone):

| Model | Writing alone | together | change | Reading alone | together | change | Total alone | together | Beside the others |
|---|---|---|---|---|---|---|---|---|---|
| qwen4-gufo | 122.4 | 127.0 | +4% | 3,018 | 2,774 | -8% | 28.7 s | 27.3 s | 100% of 28 s |
| gemma4-26b-flm | 15.7 | 14.5 | -8% | 1,233 | 969 | -21% | 65.5 s | 56.7 s | 48% of 57 s |

Model calls per prompt, together:

- qwen4-gufo (vaf_default), prompt 1: 6,594 · 2.4 s (2,774 T/s, all read) · 108; 12,246 (+5,544 new) · 1.9 s (2,962 new T/s) · 886; 13,207 (+75 new) · 0.1 s · 849
- qwen4-gufo (vaf_default), prompt 2: 14,095 · 0.1 s · 123; 16,090 (+1,872 new) · 0.7 s (2,854 new T/s) · 520; 16,646 (+36 new) · 0.1 s · 312
- gemma4-26b-flm (vaf_default), prompt 1: 6,444 · 6.6 s (969 T/s, all read) · 42; 12,041 (+5,555 new) · 6.3 s (886 new T/s) · 247
- gemma4-26b-flm (vaf_default), prompt 2: 12,324 · 0.6 s · 42; 16,047 (+3,681 new) · 3.3 s (1,119 new T/s) · 199
