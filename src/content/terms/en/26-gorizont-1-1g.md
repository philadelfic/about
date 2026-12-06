---
title: "The horizon 1/(1−γ)"
group: "osnovy"
order: 190
short: "“How many steps ahead the agent really looks: at γ = 0.9 it is about ten.”"
confusion: "“With the length of an episode: the horizon is the far-sightedness, not how many steps the record lasted.”"
where:
  - title: "Topic 03. Discounting: why the future has a weight"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 04. The horizon 1/(1−γ)"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

Far-sightedness in steps: approximately 1/(1−γ). Not the length of an episode and not the number of
steps made, but how far ahead it makes sense to look: far-away rewards are taken with a decreasing
weight, and their contribution melts quickly.

## Where it comes from

Let us add up the weights of the future rewards: 1 + γ + γ² + … Denote this sum S. At γ < 1 the sum
is finite. Everything after the first one — the same sum multiplied by γ, so S = 1 + γS, hence
S = 1/(1−γ).

| γ | Horizon | Looks ahead about |
|---|---|---|
| 0 | 1 | 0 steps |
| 0.5 | 2 | 2 steps |
| 0.9 | 10 | 10 steps |
| 0.99 | 100 | 100 steps |

At γ = 1 the horizon is infinite: you can see as far ahead as you like, so in a continuing task
γ = 1 must not be taken.

## How it is visible in the numbers

The same map of the maze, but computed with different γ — for the cells S8 (1 step), S6 (3 steps)
and S1 (5 steps) from the exit. At γ = 0.5 the contribution of the exit (+10) barely reaches the
far cells: S8, one step from the exit, still has 10.00, S6 keeps 1.00, and S1 already has a
negative value, −1.25 — the agent will not go into such cells. At γ = 0.9 — 10.00 · 6.20 · 3.12,
at γ = 0.99 — 9.90 · 7.81 · 5.67: the agent is ready to wait a long time.

## Example

> How far γ = 0.9 reaches: the weights of the future rewards — 1; 0.9; 0.81; 0.73; … The first
> seven steps gather 5.2 out of the full sum of weights of 10 — more than half of the agent’s
> “vision” fits into seven steps. The weight of the twenty-first reward — 0.9²⁰ ≈ 0.12, the
> forty-first — 0.9⁴⁰ ≈ 0.01: the far tail is almost invisible. At γ = 0.99 half of the sum is
> gathered only by the 69th step — that is why 0.99 is called “looking about a hundred steps ahead”
> (1/(1−γ) = 100). And at γ = 0.9, “ten steps” does not mean “almost without a discount”: a reward
> twelve steps away weighs less than a third.

## Common mistake

Mixing the horizon up with the length of an episode: the horizon is about far-sightedness, the
length of an episode — about how many steps the record lasted. And the second mistake — taking
γ = 0.9 for “almost without a discount”: this is exactly ten steps ahead.
