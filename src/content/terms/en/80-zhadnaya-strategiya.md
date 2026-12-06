---
title: "The greedy policy"
group: "bandity"
order: 50
short: "It always takes the arm with the best current estimate: it wins in a standing world, gets stuck in a moving one."
confusion: "With optimistic initialisation: the greedy one starts from zero and gets stuck, the optimist starts from Q₀ = 5 and therefore checks everything in turn."
where:
  - title: "Session 3. Five strategies"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 4. Three strategies in a moving world: the numbers"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 6. Five characters"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
---

## What it is

The greedy policy is always to take the arm with the best current estimate. The estimate is our number of how much the arm brings on average; the policy compares the estimates of all arms and takes the largest. No exploration: not a single random step (see [Exploration and exploitation](/about/en/students/mai/rl/terms/30-issledovanie-i-ispolzovanie/)).

## The numbers of the session

Session 3 (one run, seed 7), the standing world: greedy — 0.31 by return (see [Return per sprint](/about/en/students/mai/rl/terms/105-dohod-za-sprint/)) and 0 % of choices of the best arm (see [Share of the best](/about/en/students/mai/rl/terms/106-dolya-luchshego/)). Session 4 (240 seeds, the median), the moving world, σ = 0.05 (σ is how strongly the average of an arm wanders per step): 0.74 by return, 18 % best choices, regret 0.62 (see [Regret](/about/en/students/mai/rl/terms/107-regret/)). That is, in the moving world the greedy policy became worse, not better: 18 % is worse than a random choice among three arms, which gives 33 %.

## Why it gets stuck

It stands on the arm that is best by estimate and keeps pulling it, while its average has meanwhile drifted away. The greedy policy does not go exploring other arms — by estimate they are worse, and the estimate will never show that they became better. In session 3 that is exactly what happened: the greedy policy did not pick arm C even once.

## Example

> Standing world, seed 7: after the first probes the estimate of arm A by chance came out above the others — and from then on the greedy policy pulls only A (average 0.3), it never saw arm C (1.3) even once. The result: return 0.31, share of the best arm 0 %. Next to it ε-greedy on the same run: once in ten steps it tries at random — 1.12 and 76 %. And in the moving world (σ = 0.05) the greedy policy gives 18 % best choices — worse than pulling arms at random (33 %): its favourite average has drifted away, and it cannot learn about it — it does not look around.

## A common mistake

Taking greed for “the simplest and sufficient”: in a standing world one can understand it, in a moving one it loses to everyone who explores. And second: confusing the greedy policy of the bandit with greedy improvement in evaluation (see [Greedy improvement](/about/en/students/mai/rl/terms/51-zhadnoe-uluchshenie/)) — there the greedy step is made on the estimate of the value of a state, here on the current estimate of the arm's payoff.
