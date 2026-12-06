---
title: "TD(λ)"
group: "ocenivanie"
order: 280
short: "“A knob between the two extremes: wait for the end of the episode or learn on every step.”"
confusion: "“With Monte-Carlo and ordinary TD: λ is not about the method but about how far back the error reaches.”"
where:
  - title: "Topic 05. TD(λ): a knob between the two extremes"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Topic 05. The bridge: a table does not scale"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

TD(λ) — a training method with one setting (the course calls it a knob): the number λ from 0 to 1.
It moves the update target between two extremes. One extreme is
[Monte-Carlo](/about/en/students/mai/rl/terms/61-monte-karlo/): we wait for the end of the episode
and take the true return over the whole game. The other — the
[TD update](/about/en/students/mai/rl/terms/58-td-obnovlenie/): the target is assembled from a
single step and our own estimate further on, and it is available right away. λ mixes targets of
different depths, so choosing one extreme is not mandatory. In numbers: a game of three steps
S6 → S7 → S8 → exit (rewards −1, −1, −1 and +10 for the exit; γ = 0.9; all estimates still zero).
Targets for S6 of different depths: 1-step −1 + 0.9 · 0 = −1.00; 2-step −1 + 0.9 · (−1) + 0.81 · 0
= −1.90; the full one (almost Monte-Carlo) −1 − 0.9 − 0.81 + 0.729 · 10 = 4.58. A mixture at
λ = 0.5 gives ≈ 0.17 — between the poles; at λ = 0.9 — already ≈ 3.44.

## What λ does

λ is not about the method but about the depth: how far back the error (see
[TD error](/about/en/students/mai/rl/terms/05-td-oshibka/)) that corrects the estimate reaches.

- **λ = 0** — the error corrects only the current step: the target “a step plus a discounted own
  estimate further on”, pure TD.
- **λ close to 1** — the error reaches over the whole chain of the episode: the target leans more
  and more on the true return until the end of the game, this is almost Monte-Carlo.
- **In between** — a discount: near steps influence stronger, far ones weaker.

This is the same trade-off as on the page
[Bias and variance](/about/en/students/mai/rl/terms/62-smeschenie-i-razbros/): Monte-Carlo has a
factual but noisy target, TD — a steady but biased one. A common mistake is to think that λ sets a
new method: there are two methods, and λ chooses how deep to look.

## The two edges in the numbers of the course

In the 3 × 4 maze (α = 0.1 — the share of the difference the estimate takes per step; ε = 0.1 —
the share of random probes; a thousand episodes, seed 7) the course compares the extreme points by
error — the deviation of the estimate table from the correct answer (the threshold 2.00 — the
moment the error first dropped below two; the threshold 1.00 — below one):

- Monte-Carlo: 2.54 on the first episode, **0.89** on the thousandth; the threshold 2.00 is passed
  on episode 53, the threshold 1.00 — on episode 754.
- SARSA: 2.55 and **1.30**; the threshold 2.00 is passed on episode 266, and the threshold 1.00 is
  not reached.
- Q-learning: 2.52 and **0.94**; the threshold 2.00 is passed on episode 132, the threshold 1.00 —
  on episode 886.

The conclusion of the course is honest: on the simple maze the methods barely differ, and the
statement “Monte-Carlo is slower and noisier” is not confirmed by these numbers. The divergence
shows where the episodes are long and there are dangerous places. There are no separate numbers
for intermediate values of λ in the course — the knob is described in words.

## When the table is no longer enough

Everything discussed so far stood on the table of estimates Q(s, a): eleven rows, four columns,
forty-four numbers. While the states and actions are few, a table will do; in large spaces it is
replaced by a function — see [[link|Value function approximation]].

## Example

> The same game S6 → S7 → S8 → exit. λ = 0: only the shifts “a step plus zero further on” learn,
> −1.00 per step, but right after every move. λ = 1: nobody learns until the end of the game, but
> then S6 is pulled towards the fact 4.58 in one stroke. λ = 0.5: S6 gets a mixture of ≈ 0.17
> already after the game, the near steps are more influential than the far ones. One knob — the
> same two methods.
