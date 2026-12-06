---
title: "The knobs of a strategy"
group: "strategii"
order: 20
short: "Four regulators — ε, α, c, η: a strategy with knobs is a family, not one strategy."
confusion: "With γ from the MDP: there is no γ in the bandit — there is no episode, nothing to discount."
where:
  - title: "Session 5. The knobs of the strategies"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 6. The letters out loud"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
  - title: "Session 5. The update rule — a separate axis"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

The knobs of a strategy are the numbers a strategy is tuned with. Four knobs:
- ε — the share of random probes: how often the agent pulls an arm at random;
- α — the step of updating the estimate: what share of the difference between the new reward and the old estimate goes into the estimate (at session 6 the same letter is called the “rate of forgetting”);
- c — the bonus for an unfamiliar arm in UCB (see [UCB](/about/en/students/mai/rl/terms/82-ucb/));
- η — the step of updating the preferences in the gradient policy (see [The gradient policy](/about/en/students/mai/rl/terms/83-gradientnaya-strategiya/)): how much one result redraws the probabilities.

Each knob pulls in its own direction:

| Knob | More | Less |
| --- | --- | --- |
| ε | more random probes | settled on a favourite |
| α | we trust the fresh, forget the old | we remember the old |
| c | frequent probes | exploitation |
| η | we skew the probabilities sharply | smoothly |

## Why they are separated

A strategy with knobs is a family, not one strategy. “UCB” without a value of c means nothing: the same with ε-greedy without ε. So in any comparison what is compared is not names but configurations (see [Configuration of a strategy](/about/en/students/mai/rl/terms/91-konfiguraciya-strategii/)): exploration and exploitation are one compromise, and the knobs set where exactly we stand (see [Exploration and exploitation](/about/en/students/mai/rl/terms/30-issledovanie-i-ispolzovanie/)).

## How it looks in our course

In the cafe world of session 6 the set of knobs is: α = 0.1; σ = 0.05 / 0.05 / 0.01 / 0.20 over the groups of dishes; ε = 0.1; c = 2.0; η = 0.1. σ here is not a knob of the strategy but a property of the world: how much the average of a dish wanders per day (see [Knobs: learning, strategy, world](/about/en/students/mai/rl/terms/90-ruchki-obuchenie-strategiya-mir/) and [Non-stationarity](/about/en/students/mai/rl/terms/86-nestacionarnost/)).

At session 5 this is exactly what was analysed: ε-greedy has its own knob ε, UCB — c, the gradient one — η, and the estimates of the arms can be updated in two ways — by a constant step α or the honest average 1/n. The greedy policy has no knobs at all: it always takes the arm that is best by estimate.

## Example

> One name — three behaviours. The world: the same three stalls (A 0.8, B 1.3, C 0.6), a hundred days. ε = 0: “ε-greedy” turns into the greedy policy — it gets stuck on the first lucky stall (in the tournament of session 5 greedy on world 1 gave 0 % of days with the best arm). ε = 0.1: roughly ten days out of a hundred — at random, stall B is found, and the probes cost about 10 % of the return (session 3: 1.12 with the ceiling at 1.30). ε = 0.5: half the days at random — B will be found fast, but half the return will be eaten by the probes. The name is one, the configurations are three, the results differ — so “UCB wins” without a value of c is a phrase without meaning: the same UCB with c = 1 and c = 4 behaves differently.

## A common mistake

Comparing “UCB” and “ε-greedy” as names: they have different knobs, and without their values the comparison is meaningless. And second: confusing σ with the knobs of the agent — σ is a property of the world (the drift), not a setting of the strategy.
