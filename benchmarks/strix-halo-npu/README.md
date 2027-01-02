# The NPU beside the GPU on a Ryzen AI Max (Strix Halo)

Two models at once on one computer: a model on the GPU (Gufo or Ollama)
and one on the NPU (FastFlowLM), against two models on the GPU. Measured
with `vaf bench --together` of Visual Agent Forge: each model alone
first, then both loaded one after the other and given the same prompts
at the same time.

Corsair AI Workstation 300, Ryzen AI Max 385, 64 GB shared memory (60.9 GiB
for the system), Ubuntu, Linux 7.0; Gufo 0.45.0 (the VAF Router's local
Gufo, in podman), FastFlowLM 1.0.18 (the router's local `flm serve`),
Ollama 0.40.26.

The test: the project template's agent `vaf_default` (its 30 tools, num_ctx
32768) asks a stand-in weather tool for four cities in two prompts of one
session, prompts of 6,000 to 20,000 tokens per model call; the second
prompt also asks which city is warmest tomorrow (checked against the
stand-in's numbers).

## Writing alone and together

| Pair | First model alone / together | Second model alone / together | Report |
|---|---|---|---|
| Qwen4 35B-A3B on Gufo (GPU) + Gemma 4 26B-A4B on FastFlowLM (NPU), run 1 | 147.4 / 130.2 tok/s (-12%) | 15.6 / 14.9 tok/s (-5%) | [124827](reports/2027-01-02_124827_qwen4-gufo_gemma4-26b-flm_together.md) |
| the same, run 2 | 122.4 / 127.0 tok/s (+4%) | 15.7 / 14.5 tok/s (-8%) | [134858](reports/2027-01-02_134858_qwen4-gufo_gemma4-26b-flm_together.md) |
| the same, run 3 | 145.9 / 115.8 tok/s (-21%) | 15.7 / 14.7 tok/s (-7%) | [135210](reports/2027-01-02_135210_qwen4-gufo_gemma4-26b-flm_together.md) |
| Qwen4 35B-A3B on Ollama (GPU) + Gemma 4 26B-A4B on FastFlowLM (NPU), run 1 | 55.0 / 58.7 tok/s (+7%) | 15.6 / 12.8 tok/s (-18%) | [130033](reports/2027-01-02_130033_qwen4-ollama_gemma4-26b-flm_together.md) |
| the same, run 2 | 57.3 / 52.8 tok/s (-8%) | 15.7 / 14.2 tok/s (-9%) | [131358](reports/2027-01-02_131358_qwen4-ollama_gemma4-26b-flm_together.md) |
| Gemma 4 26B-A4B on Ollama (GPU) + Gemma 4 26B-A4B on FastFlowLM (NPU), run 1 | 73.2 / 66.9 tok/s (-9%) | 15.6 / 13.6 tok/s (-13%) | [142135](reports/2027-01-02_142135_gemma4-26b_gemma4-26b-flm_together.md) |
| the same, run 2 | 72.5 / 65.8 tok/s (-9%) | 15.7 / 14.7 tok/s (-7%) | [142459](reports/2027-01-02_142459_gemma4-26b_gemma4-26b-flm_together.md) |
| Qwen4 35B-A3B on Gufo (GPU) + Gemma 4 26B-A4B on Ollama (GPU), run 1 | 147.4 / 59.3 tok/s (-60%) | 75.3 / 53.3 tok/s (-29%) | [124442](reports/2027-01-02_124442_qwen4-gufo_gemma4-26b_together.md) |
| the same, run 2 | 128.5 / 66.5 tok/s (-48%) | 70.0 / 51.5 tok/s (-26%) | [141802](reports/2027-01-02_141802_qwen4-gufo_gemma4-26b_together.md) |
| Qwen4 35B-A3B on Ollama (GPU) + Gemma 4 26B-A4B on Ollama (GPU), run 1 | 58.1 / 33.3 tok/s (-43%) | 74.6 / 43.2 tok/s (-42%) | [125352](reports/2027-01-02_125352_qwen4-ollama_gemma4-26b_together.md) |
| the same, run 2 | 59.6 / 28.2 tok/s (-53%) | 71.5 / 45.2 tok/s (-37%) | [142831](reports/2027-01-02_142831_qwen4-ollama_gemma4-26b_together.md) |

Averaged over these runs:

| Case | GPU model writing | Other model writing | GPU reading | Other reading |
|---|---|---|---|---|
| GPU + NPU (7 runs) | -7% (+7 to -21%) | NPU -10% (-5 to -18%) | -7% (-4 to -16%) | NPU -20% (-17 to -22%) |
| GPU + GPU (4 runs) | first -51%, second -34%: -42% | – | -40% (-32 to -53%) | – |

Writing: tokens per second over both prompts. Each report also has the
reading pace (the first call, which reads the whole prompt), every model
call, and *Beside the others*: the share of a model's run while the other
one ran. A model that finished early left the other alone for the rest,
so that one's slowdown looks smaller than it is (Gemma beside Qwen4 on
Gufo: 60%).

- Beside the NPU, the GPU model lost about 7% on average, the NPU model
  about 10%, its reading 17 to 22%. GPU and NPU share the memory's
  bandwidth, not the compute.
- Qwen4's change spreads most (+7 to -21%): with a drafter its pace
  depends on the text, and it spreads alone as well (122 to 147 tok/s on
  Gufo). Gemma 4 26B on Ollama, without a drafter, lost 9% in both runs
  beside the NPU and 26 to 42% beside Qwen4.
- Two models on the GPU lost 26 to 60%, 42% on average: they share the
  compute as well.
- The Gufo and Ollama rows are not a runtime comparison: the same Qwen4
  35B-A3B (Ollama shows 56.4B, probably counting the engram table), but
  different quantizations (Gufo UD-Q4_K_XL with an IQ4_NL table, Ollama
  Q4_K_M) and drafters (DFlash2, Ollama's draft_num_predict 4).

## Gemma 4 26B-A4B alone: NPU against GPU

| Gemma 4 26B-A4B | FastFlowLM, NPU | Ollama, GPU |
|---|---|---|
| Reading, new tokens per call | 1,105–1,234 tok/s | 1,056–1,421 tok/s |
| Writing | 15.5–15.9 tok/s | 68–78 tok/s |

Report: [110611](reports/2027-01-02_110611_gemma4-26b_npu_vs_gpu.md). FastFlowLM's
`gemma4-it:26b-a4b` is Q4_K with unsloth's importance matrix (16.9 GB plus
1.3 GB vision, its model card), Ollama's `gemma4:26b` Q4_K_M.

## Memory

Qwen4 on Gufo plus Gemma 26B on FastFlowLM: 56.6 of 60.9 GiB RAM (29.0 GB
GTT); Qwen4 on Gufo plus Gemma 26B on Ollama: 55.7 GiB (49.3 GB GTT). FastFlowLM keeps
its model in the normal RAM, not in the GPU's GTT. Qwen4 on FastFlowLM
(30 GiB) and on Gufo (29 GB) together froze the desktop; earlyoom at 5%
ends the largest process before that.

## To run it again

Entries like these in the VAF Router's `router.toml` (`VAF_ROUTER_CONFIG`, `OLLAMA_HOST` at the router):

```toml
[models.qwen4-gufo]
kind = "gufo"
gufo_model = "qwen4-35b-a3b-q4"
family = "qwen35"
capabilities = ["completion", "tools", "thinking", "vision"]

[models.gemma4-26b-flm]
kind = "flm"
model = "gemma4-it:26b-a4b"
family = "gemma4"
```

```console
$ vaf bench qwen4-gufo gemma4-26b-flm --together
$ vaf bench qwen4:latest gemma4-26b-flm --together
$ vaf bench gemma4:26b gemma4-26b-flm --together
$ vaf bench qwen4-gufo gemma4:26b --together
$ vaf bench qwen4:latest gemma4:26b --together
```

The reports are the output of `vaf bench` as it printed them (the
terminal's lines and the path where it saved them left out).
