---
title: "Deterministic and stochastic environments"
group: "osnovy"
order: 300
short: "“One unambiguous outcome or several: this decides whether we average over the environment.”"
confusion: "“With a deterministic and a stochastic policy: the determinism of the environment is a property of the world, of the policy — of the agent.”"
where:
  - title: "Topic 03. An example in numbers: the 3 × 4 maze"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 03. The rakes"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
---

## What it is

The environment is deterministic if an action always gives the same outcome, and stochastic if
there are several outcomes and each has its own probability. This is a property of the world, not
of the agent: the same maze can be run with slips and without them, and the agent is the same in
both cases.

## The maze: p = 1 and p = 0.8

**Without slips (p = 1).** A step always lands where it is led. The value of cell S6 = 4.58: three
steps of −1 and entering the exit, −1 − 0.9 − 0.81 + 0.729 · 10 = 4.58.

**With slips (p = 0.8).** From S6 to the right: 0.8 → S7 (the value 6 — it is 6.20 from the map,
rounded for manual counting), 0.1 → S2 (3 — it is 3.12), 0.1 → S10 (6 — it is 6.20). The mean value
of “later” = 0.8 · 6 + 0.1 · 3 + 0.1 · 6 = 5.7, and the value of the step = −1 + 0.9 · 5.7 = 4.13.
The same step from the same cell — but no longer 4.58: 0.45 less, because part of the value goes
into the side cells that are not reached. 4.13 — an approximation over rounded values; exact values
with slips are computed by lecture 5, and for S6 they give v*(S6) = 3.40 (see
[Policy evaluation and the optimum](/about/en/students/mai/rl/terms/42-ocenka-strategii-i-optimum/)).

## Two different random quantities

In the Bellman equation for the state

$$
v_\pi(s) = \sum_a \pi(a|s) \sum_{s', r} p(s', r \mid s, a)\left[\, r + \gamma v_\pi(s') \,\right]
$$

the two sums — two different random quantities. The outer sum — over actions, its weights π(a|s) —
is the choice of the agent: with probability ε it takes a random action, and that is the
[ε-greedy policy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/). The inner sum — over
the outcomes of the step, its weights p(s′, r | s, a) — is the answer of the environment, the very
[Slip](/about/en/students/mai/rl/terms/38-snos/). Notation: v_π — the estimate of the state under
policy π, γ — the discount factor, that is the weight of the future rewards.

The determinism of the environment means that in the inner sum there is one term with weight 1. The
determinism of the policy — that in the outer sum there is one term with weight 1. The first is a
property of the world, the second — of the agent; more detail — on the page
[Deterministic and stochastic policies](/about/en/students/mai/rl/terms/28-determinirovannaya-i-stohasticheskaya-strategiya/).

## Example

> An everyday one: the ride to work. A deterministic environment — you leave at 8:00, you are
> always there at 8:20: you plan one scenario, like a step at p = 1. A stochastic one — traffic
> jams: you arrive at 8:20 with a chance of 0.8, at 8:30 — 0.1, at 8:45 — 0.1. You have to plan the
> mean over the outcomes with their weights, not one scenario — exactly what the inner sum of the
> Bellman equation does: every outcome enters with its own probability, and the estimate of the
> step drops from the “ideal” 4.58 to the “honest on average” 4.13.

## Common mistake

Thinking that the ε-greedy policy makes the environment stochastic. No: randomness in the choice of
the agent and randomness in the response of the environment are different things, and in the
Bellman equation they stand in different sums. The second mistake — mixing them into one sum: these
are two different quantities, and they are confused most often.
