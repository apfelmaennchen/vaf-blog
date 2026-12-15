---
title: "Which local model for your agents? Measure it on your own computer"
date: 2026-12-29
tags: [benchmarks, local models, ollama, how-to]
draft: true
---

"Which model should I use?" has no answer that fits every computer. A
model that flies on one graphics card crawls on another, and a model
that writes fast may still read slowly, which matters more for an agent
than most people think. So VAF comes with a small bench you run
yourself: `vaf bench`. This post shows how, and how to read what it
says. The next posts look at harder tests: models building workflows,
and models running a real flow.

## What the bench does

Each model gets the same two chat prompts, as an agent with tools,
exactly as in a normal chat with VAF:

1. **Cold:** the model is unloaded first, then asked for the weather
   forecast of Hamburg and Munich. That is the start after a reboot or
   after switching models.
2. **Warm:** in the same chat, Berlin and Cologne, and which of the four
   cities is warmest tomorrow. Now the model is loaded and Ollama has
   the start of the conversation cached, as for a follow-up question.

The weather comes from a stand-in tool with made-up forecasts, the same
on every computer and without network, so you measure the model and not
a weather service. Because the numbers are known, the bench can also
check the answer: did the model look up all cities, and does its last
line name the right one?

Nothing in your projects is touched; the bench works in a temporary copy.

## Running it

You need VAF and the models in Ollama:

```
ollama pull gemma4:12b
ollama pull gemma4:26b
vaf bench gemma4:12b gemma4:26b --note "my laptop, 32 GB"
```

`--note` goes into the report, so you know later what you measured on.
Each model takes one to a few minutes. The report is saved as Markdown
and JSON in `~/VisualAgentForge/bench/`, ready to paste into an issue.

Two options worth knowing:

- `--option think=false` (or another Ollama option): measure the model
  the way you will use it. A thinking model in a chat is a different
  model from the same one without thinking.
- `--agent vaf_slim,vaf_default,vaf_max`: run each model as each of the
  three default agents (few tools, the usual set, all tools). More tools
  mean a longer prompt, and you see what that costs.

## Reading the report

Five numbers per model tell most of the story:

| Column | What it means |
|---|---|
| **Total cold / warm** | seconds for the whole answer, first prompt and follow-up |
| **Writing** | tokens per second the model generates |
| **Reading** | tokens per second it reads the prompt (prefill) |
| **Cities, Warmest** | did it call the tools for every city, is the answer right |
| **Memory** | what Ollama says the loaded model takes |

The one people overlook is **reading**. An agent's prompt is long: the
instructions, the tools with their descriptions, every tool result. A
web page or a document of 5,000 tokens is read before the model writes a
word. At 200 tokens a second that is 25 seconds, at 2,000 it is
two and a half. For agents, reading speed often decides more than writing
speed.

Some rows from my computer (Ryzen AI Max+ 385, 64 GB, Vulkan):

| Model | Total cold / warm | Writing | Reading | Cities | Warmest |
|---|---|---|---|---|---|
| `gemma4:26b` | 34 / 31 s | 53–60 tok/s | 1,400–2,000 | ✔ | ✔ |
| `gemma4:12b` | 43–49 / 48–58 s | 41–46 tok/s | 700–1,560 | ✔ | ✔ |
| `gemma4:e2b` | 17 / 21 s | 96–105 tok/s | 2,800–3,800 | ✔ | ✔ |
| `qwen3.8:27b` | 108 / 81 s | 23–24 tok/s | 350–540 | ✔ | ✔ |
| `qwen3.5:4b` | 31 / 32 s | 48–51 tok/s | 1,600–2,400 | ✔ | ✘ |
| `phi4-mini:3.8b` | 7 / 1 s | 57–60 tok/s | – | ✘ none | – |

What stands out:

- **Bigger is not slower.** `gemma4:26b` is a mixture of experts: it
  only uses a part of its weights per token and is faster than the
  dense 12b.
- **Fast and wrong exists.** `qwen3.5:4b` looked everything up and then
  named the wrong city. A bench that only measures speed would rank it
  well.
- **Some models do not use tools at all.** `phi4-mini` answered in a
  second, without looking anything up. Whatever `ollama show` lists as its
  capabilities, as an agent it is of no use. The report notes such cases
  under the table, with the start of the model's answer.
- **The memory column is Ollama's guess.** On my machine it was several
  GB off what the graphics card really held, in both directions. If it
  matters, check with your system's tools (`nvidia-smi`, `amdgpu_top`,
  Activity Monitor).

## What this bench is not

It measures a model as an agent in a chat: tools, a follow-up, a short
judgment. It does not tell you whether a model can write a good letter,
merge a long document or build a workflow. Those need other tests, and
they are the next posts.

All my numbers, with the details per model, are in VAF's
[model benchmarks](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/reference/model_benchmarks.md).
If you run the bench on your computer, I would like to see the report:
an [issue](https://github.com/apfelmaennchen/VisualAgentForge/issues) or
a comment below is fine. Results from other graphics cards are exactly
what that page is missing.
