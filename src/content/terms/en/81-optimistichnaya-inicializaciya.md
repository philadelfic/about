---
title: "Optimistic initialisation"
group: "bandity"
order: 60
short: "It starts from an inflated estimate Q₀ = 5: an untested arm looks better than an already tested one."
confusion: "With the greedy policy: both pull the best estimate greedily, but the optimist first checks everything, because Q₀ = 5 is above the ceiling of the reward."
where:
  - title: "Session 3. Five strategies"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 6. Five characters"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
  - title: "Session 6. The window of free runs"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
---

## What it is

Optimistic initialisation is starting the estimates from an inflated value: in our session Q₀ = 5, that is, above the ceiling of the return in this problem (the ceiling is 1.3, see [The oracle](/about/en/students/mai/rl/terms/85-orakul/)). Q₀ is the starting estimate with which all arms begin at once. Until an arm has been pulled, its estimate stays inflated, and an untested arm looks better than an already tested one.

## Why do that

It makes the agent start with the arm it has not touched yet: the inflated start starts the exploration by itself. Random steps are not needed — the arms are checked in turn, each one is “bought” by the inflated estimate. As soon as an arm is checked and turns out worse, its estimate falls — and the arm is not pulled any more.

## The numbers of the session

Session 3, the standing world: optimistic — 1.26 and 100 % of choices of the best arm. Session 6, the cafe world (seed 7, 100 days): the strategies got nicknames there — the greedy policy is the Regular, ε-greedy is Friday, UCB is the Curious One, the gradient policy is the Drawn One, optimistic initialisation is the Optimist. The Optimist has a return of 409.41 and regret 47.10, the Regular — 345.07 and 111.44, the Curious One (UCB) — 409.01 and 47.50. Optimism pays off on a short horizon and gets in the way on a long one: over 5 000 000 days the regret of the Optimist is 3 673 784 against 1 968 129 for ε-greedy with a constant step.

## Example

> The reference: the ceiling of the reward is 1.3, all arms start from Q₀ = 5. The very first probe of A drops its estimate from 5 to the real reward (about 0.3), while the untouched B and C still “stand” at 5 — greedy logic leads the agent to them, and the arms are checked in turn, without a single random step. After a circle the estimates are about 0.3 / 0.8 / 1.3, and the agent locks onto C. The result of session 3: a return of 1.26 and 100 % of choices of the best arm. All the exploration comes from one inflated five at the start.

## A common mistake

Taking Q₀ = 5 for “just a big number”: the point is that it is above any possible reward. If you start from estimates below the ceiling, an untested arm will not look better than a tested one — and the whole trick disappears.
