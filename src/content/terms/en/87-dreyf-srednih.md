---
title: "The drift of the averages"
group: "bandity"
order: 120
short: "Each step the average of an arm is shifted by a random value: μ(t+1) = μ(t) + σ·noise."
confusion: "With σ in the 68–95–99.7 rule: this is the step of the wandering of the average, not the spread of results between runs."
where:
  - title: "Session 4. Random walk of the averages"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 4. About σ = 0.05 and the 68–95–99.7 rule"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Lab 2. The assignment"
    href: "/en/students/mai/rl/labs/02-laboratornaya-2/"
---

## What it is

The drift of the averages is a process in which the average payoff of an arm is shifted step by step:

$$
\mu(t+1) = \mu(t) + \sigma \cdot \text{noise}
$$

Read term by term: the true average of an arm μ at the next step t + 1 equals its value of today plus a shift; the shift is σ (how strongly the average wanders per step, the standard deviation of the step) times a random number (“noise”). This is non-stationarity (see [Non-stationarity](/about/en/students/mai/rl/terms/86-nestacionarnost/)) written as a formula.

## What follows from it

The estimate over the whole history lags behind the current one: the accumulated shift over 100 sprints is ≈ 0.5, over 1000 sprints — ≈ 1.6 (at σ = 0.05 this is the standard deviation of the accumulated shift, that is, the typical spread; the range of the averages in our world is 0.1–1.9). The size of one step is seen by the 68–95–99.7 rule (see [The 68–95–99.7 rule](/about/en/students/mai/rl/terms/114-pravilo-689599-7/)): at σ = 0.05 about 68 % of steps stay within ±0.05, and 95 % — within ±0.1. That is exactly why “the average over all observations” stops being an honest answer.

## The world is a chain

In the bandit the agent does not see the state of the world: it sees only the reward. The state of the world is hidden inside the environment — it is the set of averages over the arms (μ₁, μ₂, …), and they change by the rule μ ← μ + σ·noise. Such a process is called a Markov chain (see [The Markov property](/about/en/students/mai/rl/terms/34-markovskoe-svoystvo/)): the next value depends only on the current one, not on how we came into it. So the “world” in the simulator is simply a list of averages over the arms that wanders slowly, and the agent knows exactly as much about it as its estimates have been told.

## How one fights it

By the choice of the update rule (see [The estimate update rule](/about/en/students/mai/rl/terms/79-pravilo-obnovleniya-ocenki/)): for 1/n the weight of old observations falls slowly, for α = 0.1 — fast; an observation made k steps ago weighs α(1 − α)^k, and over the whole still older history together with the starting estimate Q₀ there remains a share of (1 − α)^k. Hence the difference in spread: by the share of the current best, the IQR is 26 points for 1/n against 14 for α. The rule 1/n remembers longer and loses in the moving world.

## Example

> σ = 0.05: one step of the drift is almost always small — 95 % of steps fit into ±0.1. But the shifts accumulate with a square root: the typical departure of the average from the start is 0.05·√100 = 0.5 over 100 sprints and 0.05·√1000 ≈ 1.6 over 1000, with the range of the averages at 0.1–1.9. So an arm learnt at the beginning of a run may be the worst by the end, while the estimate over the whole history still pulls it up — and the longer the history, the worse.

## A common mistake

Confusing the drift with reward noise: noise is the spread inside one step, the drift is the systematic movement of the average. And second: trying to “remove the drift” — in problems of this kind it is the condition itself; what is removed is not the drift but the lag of the estimate.
