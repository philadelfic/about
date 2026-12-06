---
title: "Non-stationarity"
group: "bandity"
order: 110
short: "A world in which the payoffs change over time: the averages of the arms wander, and the honest average goes stale."
confusion: "With an “unlucky seed” and other random causes: the drift is built into the world, not into the bad luck of a particular run."
where:
  - title: "Session 4. What we did in this session"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 4. Random walk of the averages"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 6. The knob: one edit — another result"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
---

## What it is

Non-stationarity is a property of a world in which the payoffs change over time. The world of the bandit is the set of true averages of the arms (see [The world (a realisation of the drift)](/about/en/students/mai/rl/terms/93-mir-realizaciya-dreyfa/)); when the world is non-stationary, the average of each arm wanders, and the honest average over the whole history goes stale.

## Why it breaks the usual policies

An estimate computed over the whole history answers the question “which arm was good on average over all the time”, not “which is good now”. The longer the history, the stronger the harm from old data. So the main choice in such a problem is not “which arm to pull” but “how to update the estimate” (see [The estimate update rule](/about/en/students/mai/rl/terms/79-pravilo-obnovleniya-ocenki/)).

## The numbers of the session

Session 4: the reference — 240 seeds of 1000 sprints each, σ = 0.05 (σ is how strongly the average of an arm wanders in one step; a seed is the number that sets the randomness of a run). In the moving world the greedy policy gives 0.74 by return, 18 % best choices and regret 0.62; in session 3, the standing world, one run with seed 7 gave 0.31 and 0 %. What governs this is not the estimate but the update rule: by the share of the current best, the spread for 1/n is 26 points (corridor [41–67]), for α = 0.1 — 14 ([62–76]) (see [IQR (the corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/)).

## Example

> Standing world, seed 7: the greedy policy gave 0.31 — one could write it off as an unlucky run. Moving world (σ = 0.05, 240 seeds): the greedy policy is a steady 0.74 and 18 % best choices with a ceiling of 1.45 — this is no longer bad luck but a property of the world: the average of the arm it settled on has drifted away. The cure is not “train longer” but to change the update rule: the spread of the share of the best for 1/n is 26 points (corridor [41–67]), for α = 0.1 — 14 ([62–76]). The corridor halved — and the main risk dispersed with it.

## A common mistake

Thinking that it is enough to train longer: in a moving world a long history does not help, it harms. And second: confusing non-stationarity with “a bad world”: it is not a breakdown but a condition of the problem, and the rule has to be fitted to it.
