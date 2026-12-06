---
title: "Slip"
group: "osnovy"
order: 310
short: "“The environment carried you aside: you went towards the goal and ended up elsewhere. The probability of a slip — 1 − p.”"
confusion: "“With losing the game: a slip is a step in another direction, not the end of the episode.”"
where:
  - title: "Topic 03. An example in numbers: the 3 × 4 maze"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Session 2. The numbers — from lecture 4, we do not recount"
    href: "/en/students/mai/rl/seminars/02-iz-lekcij-v-kod/"
---

## What it is

A slip is when the intended step did not quite happen: the agent makes an action, and the
environment with probability 1 − p carries it aside — into each of the two side cells with
probability (1 − p)/2: at p = 0.8 that is 0.1 and 0.1. Here p — the probability that the step goes
as intended, and the probability of a slip equals 1 − p. A slip is a property of the environment,
not a decision of the agent (see
[Deterministic and stochastic environments](/about/en/students/mai/rl/terms/37-determinirovannaya-i-stohasticheskaya-sreda/)).

## How it looks in our course

In the maze p = 0.8: from S6 to the right — 0.8 into S7, 0.1 up into S2, 0.1 down into S10. The
price of a slip on this step: 4.13 against 4.58 without one, minus 0.45 — see
[Deterministic and stochastic environments](/about/en/students/mai/rl/terms/37-determinirovannaya-i-stohasticheskaya-sreda/).
That is, the slip is built into the rules of the environment, not into the decision of the agent.

## Why know about it

Because of slips “went right” does not mean “ended up on the right”: the rule and the chance do
not coincide. That is why an averaging over the outcomes appears in the estimate of a state, and in
the Bellman equation (see
[The Bellman equation](/about/en/students/mai/rl/terms/43-uravnenie-bellmana/)) — a sum over the
outcomes, not a single number.

## Example

> A slip on fingers: make 10 attempts to leave S6 “to the right”. On average 8 times you will end
> up in S7 (as you wanted), once it will carry you up into S2 and once down into S10 — three
> different places from the same decision. Count the mean score: 0.8 · 6 + 0.1 · 3 + 0.1 · 6 = 5.7
> “later”, minus the step of −1, with the discount 0.9 → 4.13 instead of 4.58 for a comrade
> without slips. The same 0.45 are lost on every step — and it is not your miss: you made the same
> action, the spread was created by the environment.

## Common mistake

Considering a slip an error of the agent: it is a property of the environment, not a miss. And
mixing a slip up with the end of the episode (see
[Episode](/about/en/students/mai/rl/terms/21-epizod/)): a slip is a step into a neighbouring cell,
not the end of the game.
