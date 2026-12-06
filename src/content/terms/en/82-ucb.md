---
title: "UCB"
group: "bandity"
order: 70
short: "A bonus for uncertainty is added to the estimate of an arm: the more rarely the arm was pulled, the larger the bonus."
confusion: "With ε-greedy: the UCB bonus depends on the number of visits to the arm, while ε depends on the share of random steps."
where:
  - title: "Session 3. Five strategies"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 4. Three strategies in a moving world: the numbers"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 5. The knobs of the strategies"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

UCB is a policy that adds a bonus for uncertainty to the estimate of an arm:

$$
score_i = Q_i + c\,\sqrt{\frac{\ln t}{n_i}}
$$

Read term by term: for each arm i we take its estimate Q_i (our number of the arm's average return) and add the bonus c · √(ln t / n_i). Here c is the constant “price of curiosity”, t is how many sprints have passed in total, n_i is how many times exactly this arm was pulled, ln is the natural logarithm. The more rarely the arm was pulled (the smaller n_i), the larger the bonus; the more time has passed, the larger the bonus.

## Why do that

The greedy policy (see [The greedy policy](/about/en/students/mai/rl/terms/80-zhadnaya-strategiya/)) does not explore at all, and ε-greedy (see [The ε-greedy policy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/)) explores blindly — it takes at random. UCB explores meaningfully: the chance goes exactly to the arm we know least about. This is an explicit separation of two questions: “how much has been earned on this arm” (that is Q_i) and “how little we know about it” (that is the bonus).

## How it looks in our course

Session 3, the standing world: UCB (c = 2) — 1.22 by return and 93 % of choices of the best arm. Session 4, the moving world: UCB c = 2 with α = 0.1 — 1.36, 75 % best choices, regret 0.08. The same bonus in numbers: at c = 2, on the hundredth step, an arm taken once is in for a bonus of ≈ 4.3, and one taken a hundred times — ≈ 0.4: the unfamiliar is ten times dearer.

## Example

> Standing world, c = 2, the hundredth sprint. By this moment arm A had been pulled once: its bonus is 2·√(ln 100 / 1) ≈ 4.3 — with any reasonable estimate UCB will go exactly to A. Arm C was pulled almost always: its bonus is ≈ 0.4. The unfamiliar arm gets a chance ten times dearer than the familiar one — but as soon as the counter of A grows, the bonus collapses, and the agent returns to the best one. The result of session 3: 1.22 and 93 % — almost the ceiling of 1.30, paid for with rare meaningful probes instead of blind ones.

## A common mistake

Confusing the UCB bonus with a discount for risk: this is a reward for exploration, not for courage. And second: forgetting the counter n_i — without it the bonus cannot be counted, and “an estimate without a counter” is just the greedy policy said in different words.
