---
title: "Teaching a local model to draw a giraffe"
date: 2026-12-22
tags: [local models, svg, typst, agents, experiments]
image: "img/10-giraffe-cloud-model-with-skill.png"
draft: true
---

It started as a side quest. Visual Agent Forge can render documents with
Typst, and Typst can draw lines, circles and curves. So: an agent that
draws a simple line drawing of a giraffe, a house or a car, and a second
agent with a vision model that looks at the result and says what is
wrong. Two evenings, I thought.

It took a week, eight versions of one skill and a few dozen giraffes. The
giraffes got better, but the more interesting result is *why* they got
better, and how little the obvious idea (look at it, then correct it)
contributed.

## The setup

An agent `line_artist` with one skill, `typst_drawing`, and three tools:
`render_typst` to turn markup into a PNG, `edit_text_file` to correct
the kept source, and `run_sub_agent` to hand the PNG to
`vaf_image_analyzer`, which runs a vision model (gemma4, first 12b,
later 26b). The drawing models were qwen4 and qwen3.8:27b on my
computer, and at the end one cloud model for comparison.

The plan in the skill: plan the parts, draw them, render a PNG, let the
vision model look at it, correct, at most three rounds.

## Round one: our own drawing commands

The first skill gave the model a canvas of 200 × 200 points and five
little helper functions in Typst: `lines`, `shape`, `circ`, `oval`,
`bend`. The idea was to spare the model the Typst syntax; it only had to
write numbers. My own examples looked fine:

![The skill's examples with the Typst helpers](img/01-typst-helpers-examples.png)

The model's giraffes did not:

![qwen4 with the Typst helpers: first draft and two corrections](img/02-qwen4-typst-three-rounds.png)

Recognizable, yes. But every animal was a stack of circles and ovals,
and the three rounds of looking and correcting changed little. In the
second try the third version was not better than the first:

![qwen4, a second try: first draft and two corrections](img/03-qwen4-typst-second-try.png)

The vision model's comments explain part of it. It complained about
style ("too stylized", "spots too sparse", "legs lacking joint
definition"), misread parts ("three eyes" were the knobs of the horns)
and missed the real problems. The drawing agent dutifully fixed what it
was told and made things worse once: it added a snout where the vision
model had mistaken an ear for one.

That matches what I found when I went looking. A 2026 paper on
rendering feedback for SVG generation
([Render-in-the-Loop](https://arxiv.org/html/2604.20730)) reports that naive visual feedback
is ineffective for foundation models; it starts to help when a model is
trained for it. Looking at your own drawing is a skill, too.

## Round two: let it write SVG

The turn came from a simple question: in which language have these
models seen drawings? Not in our five helper functions. In SVG: icons,
illustrations, every web page. Simon Willison's well-known test asks
models for an SVG of a pelican on a bicycle
([pelicans on a bicycle](https://simonwillison.net/2024/oct/25/pelicans-on-a-bicycle/)),
for a reason.

So the skill changed: the model writes plain SVG paths with curves, and
Typst only renders it (the SVG sits in a raw block, `image(bytes(...),
format: "svg")`). Same model, same mouse:

![A mouse by qwen3.8:27b: left with the Typst helpers, middle and right with SVG](img/04-mouse-typst-vs-svg.png)

Left: circles. Middle: the first SVG draft. A body that runs into the
snout, an ear that grows out of the back, a tail with a swing. One round
of corrections (a bigger eye, a bigger ear), then the vision model
answered "Mouse / nothing" and the agent stopped.

The bottleneck was not the model. It was the language we made it draw
in.

## Round three: the giraffe fights back

The mouse is easy: one body, one ear, a tail. The giraffe is where it got
interesting. qwen4 with the SVG skill drew a real outline on the first
try, with the head, horns and a tufted tail, but only two legs, each a
single stroke, and the legs much too short:

![qwen4 with SVG: first draft, after one round, after my hint about the neck](img/05-giraffe-qwen4-svg.png)

Two of those mistakes were mine. My example in the skill said "legs 1.5
heads, neck 3 heads". A giraffe's legs are as long as its neck. And when
I moved to SVG, I had dropped a rule from an earlier version: four legs
in two pairs.

Then a version that made it worse. To make corrections easier, the skill
now asked for "one path per part, at most four commands". qwen3.8 drew
this:

![qwen3.8:27b: a giraffe without a back](img/06-giraffe-qwen38-no-back.png)

Look at the body: it has a belly, but no back. The neck is a single
line. The model had planned "back (42, 95) → rump (70, 118) → chest
(138, 118)": it walked down the rear and along the belly and never came
back over the top. With the outline split into many small paths, nothing
told it a side was missing. The vision model answered "Giraffe /
nothing".

The fix was structural, not a better sentence:

- **The silhouette is one closed path** (it ends in `Z`): body, neck and
  head for an animal. A closed path cannot have a gap. Legs, tail, ears
  and horns are short paths of their own.
- **Landmarks once all the way around:** tail root, back, withers, back
  of the neck, ears, forehead, nose tip, chin, throat, front of the neck,
  chest, belly, rump. Every part with width appears with both sides.
- **A worked example of a four-legged animal**, a horse, next to the cat
  and the car:

![The skill's examples: a cat, a horse, a car](img/07-skill-examples-cat-horse-car.png)

- **Proportions in one unit, made to fit first:** add up the units from
  the ground to the top, divide the canvas by that sum, and never shorten
  one part to make room.

That last rule came from a giraffe drawn after a photo. The vision model
read the photo well (neck about six head lengths, legs four), but a
giraffe of eleven head lengths at 17 points does not fit on 200 points.
The model quietly shortened the neck and kept everything else:

![qwen4 after a photo: a big head on a short neck](img/08-giraffe-from-photo-qwen4.png)

## The same model, with and without the skill

The clearest result came at the end. A cloud model, inkling-2-small,
first as Trico's default agent, without the drawing skill. It found no
drawing instructions, wrote Typst shapes and never looked at the result:

![The cloud model without the skill: stacked shapes](img/09-cloud-model-without-skill.png)

Then the same model as `line_artist` with the final skill:

![The cloud model with the skill: first draft and two corrections](img/10-giraffe-cloud-model-with-skill.png)

Closed outline, a neck that tapers, four legs in two pairs, the horse
visible underneath. One minute. The first draft was already the best;
the two rounds of corrections answered two false alarms ("legs not
connected", "ossicones missing").

## What to expect

One comparison keeps the expectations honest. Ask a leading chat model
for a line drawing of a giraffe and you get a fine line art, the kind a
colouring book would print. That picture comes from an image model,
which paints pixels. Ask the same model for the giraffe *as SVG* and you
get this:

![The same request as SVG from a leading model](img/11-svg-cartoon-leading-model.png)

A charming cartoon: a front-facing head on a side-facing body, two legs
floating above the ground. (It also had the SVG namespace wrong, which
Typst refuses and a browser shows as XML.) That is what a language model
does when it has to put every point down as a number. Pictograms and
children's book drawings are the realistic goal, and the local models
get there.

## What I take away

- **Give a model the language it learned in.** Our own helper functions
  looked friendly and made every drawing worse than plain SVG.
- **The plan decides, not the look.** A closed silhouette, landmarks all
  the way around, proportions from the real animal that fit the canvas,
  one worked example. Without them a large model stacks shapes like a
  small one.
- **A vision model as reviewer finds little.** Missing or tiny parts,
  yes. Proportions and structure, barely; it passed a body without a back
  and reported parts it could see as missing. Next to a reference photo
  it was useful.
- **Rules have side effects.** "One short path per part" made corrections
  easier and the outline worse. Every rule got tested on a fresh drawing,
  and two of them went out again.
- **Side quests find bugs.** Along the way the experiment found two real
  ones in VAF: the `.typ` file that `render_typst` tells you to edit
  could not be edited, and the text an agent writes between tool calls
  was glued together without a break. Both are fixed.

The skill and the agent are below, for anyone who wants to try. A tool
`render_svg` that takes SVG directly is on the roadmap.

*Models: qwen4, qwen3.8:27b and gemma4 (12b, 26b) locally on a Ryzen AI
Max+ 385 with 64 GB; inkling-2-small as a cloud model for comparison.
Drawings re-rendered from the run records.*
