---
title: "Bootstrapping"
group: "ocenivanie"
order: 210
short: "“The target is assembled from our own estimate of the next state, not only from facts.”"
confusion: "“With a ‘model error’: bootstrapping is not about a wrong model but about the target leaning on current estimates.”"
where:
  - title: "Topic 05. Temporal differences: a target of two parts"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Topic 05. Learning as you go"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

Bootstrapping — a way of assembling the update target (see
[The update target](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)): part of the target is
taken not from facts but from our own estimate of the next state. In the target formula
y = r + γ · max Q(s′, ·) the second part is our own, still imprecise estimate. The name comes from
“pulling yourself up by your bootstraps”: the estimate pulls itself.

## Why it is done this way

This way you can learn on every step without waiting for the end of the episode. The price — an
error can gain speed along a long chain of moves: a wrong estimate enters the target of the next
step and drags the rest with it.

## How it looks in our course

In chess γ = 0.99 (γ — the discount factor, the cut for the future, see
[Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/)) and a game is dozens of
moves: Monte-Carlo would wait the whole game, while TD corrects the estimate on every step — at
the price of the error being “passed” further along the chain. That is why chess uses γ = 0.99 and
not 1: the discount horizon at γ = 0.9 is ten steps, at 0.99 — a hundred (see
[[link|Horizon 1/(1−γ)]]), and this shortened horizon damps the swinging of the error: a wrong
estimate of far-away moves enters the target with an ever smaller weight, and the error does not
roll through the whole game at full strength. In a continuing task (the taxi park, variant B of
lab 3: γ = 0.95) waiting for the end of the episode is pointless — there is no episode there, and
learning has to happen on the go.

## Example

> The 3 × 4 maze. The neighbours’ estimates are still raw: Q(S7, ·) = 6.0, while the truth is 6.2.
> The agent stepped from S6 to the right (r = −1, γ = 0.9). TD target = −1 + 0.9 · 6.0 = 4.40 —
> someone else’s imprecision has already driven into the target (the true value is 4.58).
> Monte-Carlo would have waited for the end of the game and taken the fact 4.58; bootstrapping
> takes the belief in the neighbour right now. Hence both sides of the coin: you can learn on
> every step, but the neighbour’s error moves into the estimate of S6.

## Common mistake

Mixing bootstrapping up with a “model error of the environment” (see
[Model of the environment](/about/en/students/mai/rl/terms/36-model-sredy/)): bootstrapping is not
about wrong rules but about the target leaning on current estimates. And second: considering
bootstrapping a bug — it is not a bug but the price of speed, and it is paid with variance (see
[Bias and variance](/about/en/students/mai/rl/terms/62-smeschenie-i-razbros/)).
