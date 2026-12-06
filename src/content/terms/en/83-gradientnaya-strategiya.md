---
title: "The gradient policy"
group: "bandity"
order: 80
short: "It keeps preferences of the arms and updates them by the reward, choosing with a soft maximum."
confusion: "With ε-greedy: the preferences flow from the losers to the winner instead of being reset to zero or picked at random."
where:
  - title: "Session 3. Five strategies"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 4. What we checked about the gradient one"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 6. The Drawn One: how he chooses and how he learns"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
---

## What it is

The gradient policy is a policy that keeps preferences of the arms (numbers H) and updates them by the reward, and makes the choice with a soft maximum (see [Softmax (the soft maximum)](/about/en/students/mai/rl/terms/84-softmax-myagkiy-maksimum/)). A preference is not an estimate of the return but “how much I want to try this arm right now”: the higher it is, the bigger the chance to pick it.

## How it is built

If the reward r turns out to be above the average R̄, the preference of the taken arm grows and the others fall a little; if below — the other way round:
$$
H(a) \leftarrow H(a) + \eta\,(r - \bar R)\,(1 - \pi(a)), \qquad H(b) \leftarrow H(b) - \eta\,(r - \bar R)\,\pi(b)
$$
Here η is the update step, π(a) and π(b) are the probabilities of the arms at this step. Then the choice goes by softmax over the preferences: the probability of each arm is computed from its preference, and the losers still keep a non-zero chance. The update step of the preferences is η: the larger it is, the more one observation skews the choice. The point of the policy is that it remembers its own success: the arm that just brought more than the average it will grow fond of — the more so, the larger the step.

## The numbers of the session

Session 3, the standing world: gradient — 1.24 and 94 % of choices of the best arm. Session 4, the moving world: 1.18, 54 % best choices, skew of the counters 21 (see [Skew of the counters](/about/en/students/mai/rl/terms/113-perekos-schetchikov/)), regret 0.22 — against 0.08 for UCB. That is, it explores noticeably more and pays for it in the moving world. Session 6, step η = 0.1: we picked a dish, reward 1.3, average 1.0 — shifts of +0.02 for the picked one and −0.01 for the others; the shares 33 / 33 / 33 turn into 34 / 33 / 33, and at η = 1 — into 40 / 30 / 30.

## Example

> Three arms, preferences H = (0, 0, 0), softmax gives 33 % to each. We picked dish C, reward 1.3, the average reward over past steps 1.0, step η = 0.1. The shifts: H(C) gets 0.1·(1.3 − 1.0)·(1 − ⅓) = +0.02, each of the others loses 0.1·0.3·⅓ = 0.01. The new shares: 34 / 33 / 33 — the choice has swung towards the winner. At η = 1 the same step would give 40 / 30 / 30: the larger the step, the more one observation skews the choice.

## A common mistake

Thinking that “the gradient policy is softmax itself”. Softmax is a way of choosing over preferences; the gradient policy is what preferences are kept and how they are updated by the reward.
