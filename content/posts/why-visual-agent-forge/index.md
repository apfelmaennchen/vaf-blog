---
title: "Why I built Visual Agent Forge, and a first pre-release"
date: 2026-12-15
tags: [visual agent forge, local models, workflows, release]
image: "build-a-flow.png"
draft: false
---

In September I started a learning project: how far can local models go
when you give them real work and keep full control over what happens?
Three months and about 900 commits later it has a name, Visual Agent
Forge (VAF), I use it every day, and there is a first pre-release. This
post is about why it exists and what it is, and what it is not.

## A chat is good for a question, not for a job

A chat with a model is fine for one question. Work that comes back every
week is different: checking invoices, collecting sources on a topic,
summarizing a stack of documents, sorting the inbox. For that you want a
process you can rely on, that runs the same way next Monday.

The usual answer is an agent: give the model tools and let it decide
every next step itself. With a large cloud model that often works. With
the local models I can run at home, it often does not. In a long loop a
local model loses its way, calls the same tool again and again, or stops
early, and afterwards it is hard to tell why.

So VAF turns it around. A **flow** fixes the order of the steps, and
every model gets one small job inside it: rate this page, extract the
tasks from these minutes, write this letter. Tools and Python scripts
carry the data between the steps, and where it matters a person decides.
The model's judgment goes where it is needed, not into the plumbing.

## Three things I wanted

**To see everything.** I wanted to learn how agents really work, so
nothing may be hidden. An agent, a task, a skill and a flow are Markdown
files with a bit of YAML on top, in a project folder you can put in git.
There are no prompts behind the scenes: what an agent gets, you can read
in its file and in the inspector, with the context it filled and the time
each step took. Every flow run writes a run record: each step, what went
in, what came out, every tool call and every approval.

**To decide where it counts.** Nothing is sent, deleted or saved
without your yes. A review step stops a flow and shows you what the
model made, as a form you can correct. And a flow that would send a mail
without a review before it does not pass the check.

**To keep my data at home.** VAF runs on your computer with
[Ollama](https://ollama.com/). Nothing leaves unless you allow a cloud
model or a tool that goes online.

## A flow that builds flows

Writing a flow by hand is work, even with a block editor. So the most
interesting part of VAF became *Build a flow*: describe the job, add a few
lines of example data, and a flow of its own drafts the flow, checks it
(names, tool arguments, the fields each step gives, a review before every
step that sends or deletes) and tries it on the example data before you
take it over.

![Build a flow beside the block editor: a real run with qwen3.8:27b for a morning inbox digest](build-a-flow.png)

What I learned there is the most useful thing I can pass on so far:

- **The builder gets the mechanics right, not the wording.** Steps,
  loops, reviews and scripts come out sound. The prompts of the agents in
  the built flow are a first draft; you sharpen them after the first run,
  with what you corrected in the review. Domain knowledge stays yours.
- **Model size matters here, and nothing else replaced it.** qwen3.8:27b
  built most reliably, slowly. Smaller and faster models drafted flows
  that passed every check and still did not do the job. More thinking, a
  planner in front of small writers, a bigger dense model: none of it
  helped more than it cost. The numbers are in the
  [benchmarks](https://github.com/apfelmaennchen/VisualAgentForge/blob/0.1.0rc1/docs/reference/model_benchmarks.md).
- **A flow built on a big computer runs on a small one.** The builder is
  needed once, the flow every day.

## What it is, and what it is not

VAF is a forge and a lab, built and used by one person. It is tested on
one computer (a Ryzen AI Max+ 385 with 64 GB); the automated tests run on
Linux, macOS and Windows. Expect rough edges, and files and settings that
may still change before 0.1.0.

It is meant for one person per installation: the UI has no login and
listens on your own computer only. Script steps in flows run with your
rights, without a sandbox, so run flows you understand. It is not a
product with a support desk, and not a platform for a team.

## Trying it

The pre-release is 0.1.0rc1. You need [uv](https://docs.astral.sh/uv/)
and Ollama:

```
uv tool install git+https://github.com/apfelmaennchen/VisualAgentForge.git@0.1.0rc1
visual-agent-forge
```

The first start asks how big your computer is, pulls the models and opens
http://localhost:8000. `vaf examples list` shows example packs to start
from, for example invoices and serial letters as PDF, or sorting mail.

## This blog

This is VAF's lab notebook. I will write here what comes out of the work:
measurements of local models, experiments that worked and ones that did
not, and why the code looks the way it does. Next up: an agent that
learned to draw a giraffe, and what that taught me about what local models
can and cannot do.

Problems and ideas for VAF are welcome as
[issues](https://github.com/apfelmaennchen/VisualAgentForge/issues), and
comments here go through GitHub Discussions.
