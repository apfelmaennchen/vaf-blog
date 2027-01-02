---
title: "From Ollama to the NPU, one detour at a time"
date: 2027-01-06
tags: [visual agent forge, local models, ollama, gufo, fastflowlm, npu, strix halo]
image: "gemma26b-neighbours.png"
draft: true
---

Visual Agent Forge was built on [Ollama](https://ollama.com/), and for a
good reason: it is comfortable. You name a model, Ollama loads it, and
when another one is needed, it swaps. Each agent can ask for its own
context size. I never had to think about what is loaded where.

This is the story of four days in which I left that comfort, found a lot
of speed, almost rebuilt half of VAF for it, and then didn't. It ends
with a model running on the NPU next to one on the GPU, which is not
where I expected to end up.

## Reddit, and a detour

After the first pre-release I started posting the blog on Reddit. I
wanted discussion more than downloads, and I got some. Reddit is a hard
place: people notice quickly when an answer sounds generated, and they
do not like it. But it is also where the useful questions come from.
Small model with a big context, or a big model reading in parts? That
one became a post of its own.

And through Reddit I came across [Gufo](https://gufo.blog), an inference
engine made only for AMD's Ryzen AI machines, the kind of box I work on:
a Ryzen AI Max with 64 GB of memory shared by CPU, GPU and NPU. Gufo
runs in a container, serves a few chosen models, and has its own
kernels for this GPU.

## Fast, and in the wrong shape

The first comparison was one agent turn, the same for both: a system
prompt with tools, a question, a tool result of a few thousand tokens,
a follow-up. Qwen4 35B-A3B on Gufo read the prompt about three times as
fast as Ollama and wrote about two and a half times as fast. The whole
turn took 9 seconds instead of 22.

That is the kind of number that makes you want to rewrite things. And
Gufo did not fit VAF at all:

- it speaks only the OpenAI API, VAF speaks Ollama's;
- it serves the model chosen when you start it, not whatever an agent
  asks for;
- it fixes the context size at start, while in VAF every agent sets its
  own.

Using it would have meant changing VAF's whole model layer, and giving
up the thing I liked about Ollama. My first decision was: nice, but not
for us.

## A proxy that became a router

A day later I looked at Lemonade, which
translates between the two APIs and can run Gufo as a backend. It looked
like a shortcut. It didn't stream the way an agent with tools needs, so
it wasn't one.

But it put the right idea in my head. VAF does not have to change if
something in front of it translates. The first plan was a proxy. Then:
if we are going to sit in the middle anyway, why not route? So the
**VAF Router** became a small server that speaks Ollama's API to VAF
and decides by the model's name where a request goes: to Ollama, to a
Gufo, to any OpenAI-style server, on this machine or another.

VAF did not notice. An agent that wants `qwen4-gufo` just names
`qwen4-gufo`. It shows up in the model list like any Ollama model. That
was the first lesson, and the most important one: **keep the contract,
and put the adapter at the edge.** The rewrite I had been planning would
have touched everything. The router touched nothing.

## The Ollama feeling, with Gufo's speed

It worked, and it was fast. And I noticed I was spoiled. With Gufo I had
to start a container by hand, with the right model, and stop it again
before Ollama could have the memory back. Ollama never made me do that.

So the router learned to do it. A **local Gufo** in its config file is
started on demand, in podman, with the model the request names and the
context the agent asks for. It unloads Ollama's chat models first, so
the two don't fight over memory, and it stops the container when it has
been idle for a while. One Gufo model at a time, about eight seconds to
load Qwen4.

From VAF's side it now feels like Ollama again: pick a model, it is
there. Just faster. For a lab, that is the right trade. The second
lesson: **speed alone did not win me over. Comfort plus speed did.**

## Then the NPU

The chip in this box has a third part that I had ignored so far: an NPU.
[FastFlowLM](https://fastflowlm.com/) runs models on it, with its own
server, `flm serve`. Once the router existed, adding it was one more
kind of route: start `flm serve` on demand, the same way as Gufo.

The first numbers were sobering. Gemma 4 E4B on the NPU read about half
as fast as on the GPU and wrote about a tenth as fast. Not a chat model.

But bigger models told a different story. Gemma 4 26B, a mixture of
experts, reads on the NPU about as fast as on the GPU under Ollama, about 1,200
tokens per second, and writes at a fifth of the pace. An agent that
reads a lot and writes little (rating web pages, picking the relevant
parts of a document) doesn't care much about the writing. And the NPU
draws little power. A rater running at night, on the NPU, while the GPU
sleeps or serves a chat: that started to sound useful.

## Side by side

That raised the real question. If the NPU runs a background agent, what
does it cost the chat on the GPU? They share the memory, so they share
its bandwidth.

I didn't want to guess, so `vaf bench` got an option, `--together`: each
model runs alone first, then all of them at once, each in its own
session with the same prompts. After some back and forth (the first
version let the models load at the same moment, which made the NPU's
reading look worse than it is), every pair ran two to four times.

On average, over those runs:

- next to a model on the NPU, the GPU model wrote about **7%** slower,
  and the NPU model about **10%** slower than alone;
- two models both on the GPU lost about **42%**, because they share the
  compute as well as the bandwidth.

![Gemma 4 26B on the GPU: 73 tokens per second alone, 66 beside a model on the NPU, 48 beside a second model on the GPU](gemma26b-neighbours.png)

Gemma 4 26B on the GPU, the cleanest case, lost 9 to 10% next to the
NPU in all four runs, and about a third next to a second GPU model. The
full tables are in the
[model benchmarks](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/reference/model_benchmarks.md),
the reports in this blog's
[evidence folder](https://github.com/apfelmaennchen/vaf-blog/tree/main/benchmarks/strix-halo-npu).

All runs used Ubuntu's default IOMMU setting (no `amd_iommu` override,
default domain type "Translated"), so the GPU figures alone were
measured with the IOMMU on as well. Someone on Reddit asked whether
`amd_iommu=off` changes the picture. It does, in one way for sure: the
NPU driver needs the IOMMU, so without it there is no NPU. The open
question is whether turning it off buys the GPU enough to be worth
losing the NPU. I haven't measured that.

## What I learned

**Measure more than once.** The first run of Qwen4 on Gufo next to the
NPU said −12%, the next +4%, the third −21%. With a draft model, the
writing speed depends on how well the draft guesses the text, so it
moves from run to run. One run would have told me a confident, wrong
story either way.

**Memory is the shared resource, twice.** Bandwidth, as above. And room:
Qwen4 on the NPU plus Qwen4 on the GPU froze the desktop. Memory the GPU
holds can't be swapped out, and the NPU can only use about half of the
system memory anyway. 64 GB goes faster than it sounds.

**The NPU is not free for the CPU either.** While FastFlowLM reads a
prompt, it keeps three to four CPU threads busy. While it writes, almost
none. Ollama on the GPU takes one to two and a half threads while it
reads, Gufo about one throughout. So a
background agent on the NPU mostly competes with the CPU while it reads,
not with the GPU.

**Pointers are cheap, phantoms are expensive.** The morning after the
router worked, Reddit showed me another engine that claimed to be
faster still. I read about it and left it there. Not every good idea
needs to be chased the same week.

## Where it stands

VAF still talks only to Ollama's API, and it still feels like Ollama.
Behind the router there is now a Gufo for speed, a FastFlowLM for the
NPU, and whatever server I point it at. None of it is needed: without a
router, VAF is what it was before.

What I haven't done yet is the thing this was all about: a real flow
with its reading agent on the NPU, running at night. That is the next
post, once it has run often enough to say something.

If you have a Ryzen AI machine and want to try the router: the
[router docs](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/reference/router.md)
show the config for a local Gufo and for FastFlowLM. New to VAF?
[Getting started](https://github.com/apfelmaennchen/VisualAgentForge/blob/main/docs/getting-started.md)
shows how to install it and set up a first project.

I'm writing these up as lab notes rather than product pitches. If you
run non-coding agent workflows locally, or have measured Strix Halo
yourself, I'd love to compare numbers.
