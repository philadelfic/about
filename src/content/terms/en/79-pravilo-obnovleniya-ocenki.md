---
title: "The estimate update rule"
group: "bandity"
order: 40
short: "The estimate is shifted by a step times the difference between the reward and the estimate: the step is 1/n or α."
confusion: "With the TD update of tabular RL (the “TD error” page): there the next state and γ stand in the target, here the target is the reward that has already arrived."
where:
  - title: "Session 3. How the estimate moves"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 4. Why 1/n gives way"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 5. The update rule — a separate axis"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

The estimate update rule is the formula by which the estimate of an arm is shifted after a received reward:

$$
Q \leftarrow Q + \alpha (r - Q)
$$

Read term by term: the estimate Q (our number of the arm's average return) is increased by α (the update step, see [α: the learning step](/about/en/students/mai/rl/terms/60-a-shag-obucheniya/)) times the difference between the new reward r and the old estimate. If the reward is above the estimate, the estimate grows; if below — it falls; the step α sets how strongly.

A special case is the estimate over all observations equally: Q ← Q + (1/n)(r − Q), where n is the number of observations of this arm. Here the step is not fixed but equals 1/n every time, that is, the more observations, the smaller it is.

## Two ways and the difference between them

**1/n** — the weight of old observations falls by itself: the estimate converges to the average over the whole history, and every old measurement still counts, but ever more weakly. **α** — the weight is fixed, every new observation pulls the estimate by the same share, so the old is forgotten at a constant rate: an observation made k steps ago weighs α(1 − α)^k, and over the whole still older history together with the starting estimate Q₀ there remains a share of (1 − α)^k.

Why this difference matters: the update rule decides how much the agent remembers. In a standing world the honest average is more accurate — every measurement counts the same. In a moving world old measurements go stale, and 1/n drags the estimate into the past, while a constant step forgets fast (see [Non-stationarity](/about/en/students/mai/rl/terms/86-nestacionarnost/)).

## How it looks in our course

Session 4, a counterexample: the average of an arm stood at 1 for a long time — the estimate had time to converge to 1.0 — then the arm paid 0.5 for two steps and 1.25 for four steps. Then the rewards go 0.5, 0.5, 1.25, 1.25, 1.25, 1.25, and after them 1/n over the whole history (ten ones at the beginning) gives exactly 1.00 — the estimate is still in the old world; α = 0.5 reaches 1.21, α = 0.1 — only 1.02, though the arm already pays 1.25. The share of the old history at α = 0.1 falls as (1 − α)^k: after ten steps a third of it remains — the whole choice between the rules rests on this. In the moving world it is visible at once: the regret of ε with 1/n is 0.24, of ε with α = 0.3 — 0.10, of UCB with α = 0.1 — 0.08.

## Example

> The estimate of arm A stands at 0.5, a reward of 1.3 arrives. With α = 0.1: 0.5 + 0.1·(1.3 − 0.5) = 0.58 — the estimate has grown by a tenth of the gap. With α = 0.5: 0.5 + 0.5·0.8 = 0.9 — halfway in one step. If the reward is below the estimate, the bracket is negative and the estimate falls down — the formula is the same in both directions, “up” and “down” it tells apart by itself.

## A common mistake

Confusing this rule with the TD update (see [TD update](/about/en/students/mai/rl/terms/58-td-obnovlenie/)): here there is neither a state nor a next state — there is one number and a reward. And second: thinking that α and 1/n are the same thing: the first remembers the past with decay, the second evenly.
