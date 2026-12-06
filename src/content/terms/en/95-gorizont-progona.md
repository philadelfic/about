---
title: "The horizon of a run"
group: "strategii"
order: 80
short: "The length of a run in steps: the larger it is, the stronger the honest average pulls into the past."
confusion: "With the horizon of discounting γ: here it is the number of steps of the run, not the weight of a future reward."
where:
  - title: "Session 6. The window of free runs"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
  - title: "Session 6. The ladder of σ: where the champion loses"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
  - title: "Session 4. Why 1/n gives way"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
---

## What it is

The horizon of a run is the length of a run in steps: how far we look when evaluating a strategy. A run is one played game (see [Run (a measurement)](/about/en/students/mai/rl/terms/116-progon-izmereniya/)); in steps that is sprints in the bandit or days in the cafe world.

## Why it matters

The longer the run, the stronger the honest average pulls into the past. “The honest average” is the 1/n rule: the estimate of an arm is counted as the average over the whole history (see [The estimate update rule](/about/en/students/mai/rl/terms/79-pravilo-obnovleniya-ocenki/)). In a moving world old measurements go stale, and 1/n drags the estimate along with it, while the rule with a constant step α forgets fast. Hence: a short horizon favours those who reach a good arm fast (over ten days the Optimist leads), and a long one in a moving world — those who forget fast: ε with a constant step α leaves behind both the greedy one and ε with 1/n, which drags stale measurements.

## The numbers of the session

Regret (how much fell short of the best dish, see [Regret](/about/en/students/mai/rl/terms/107-regret/)) over the first 10 days: 21.28 / 8.87 / 17.26 / 17.26 / 12.82 / 6.70 (the Regular, UCB, ε with 1/n, ε with α, the gradient one, the Optimist; the regret of both ε-greedy coincided — that is how the probes fell on this seed). On a short horizon the Regular loses more than anybody, on a long one — ε with α: over 5 000 000 days its regret is 1 968 129 against 3 691 962 for the Regular and 3 683 731 for ε with 1/n. By return over ten days the Optimist leads (40.35 with regret 6.70), and ε-greedy with 1/n is second to last (29.79 / 17.26): on a short horizon the price of exploration has not paid off yet. All the numbers are one world and one seed (7), so what matters here is the order, not the figure.

## Example

> The same ε-greedy with a constant step α = 0.1, one world, one seed (7) — only the length of the run changed: 10 days — a return of 29.79 and regret 17.26, second to last place: the probes have not paid off yet; 100 days — 376.09, already ahead of Friday with 1/n (372.65); 5 000 000 days — a return of 20 594 200 and regret 1 968 129, first place by a wide margin (for ε with 1/n: 18 878 599 and 3 683 731). Not a single knob changed — only the length of the run, and the champion changed. Hence the rule: the horizon is announced in advance and kept the same for all compared strategies; a win on another horizon is a different study, and arguing “who is stronger” between different horizons is meaningless.

## A common mistake

Confusing the horizon of a run with the horizon of discounting 1/(1 − γ) (see [The horizon 1/(1−γ)](/about/en/students/mai/rl/terms/26-gorizont-1-1g/)): the first is how many steps we measure, the second is how far the agent looks inside the problem itself. And second: comparing strategies on different horizons and arguing about the win — the win can be a property of the horizon, not of the strategy.
