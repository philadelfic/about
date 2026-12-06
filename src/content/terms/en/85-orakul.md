---
title: "The oracle"
group: "bandity"
order: 100
short: "It always picks the current best arm: the upper bound of the return, unreachable by any policy."
confusion: "With the “ceiling of 1.3” of the standing world: in the moving world the ceiling is higher — 1.45, because the maximum of three wandering averages is larger than each of them."
where:
  - title: "Session 3. Reference numbers"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 4. Three strategies in a moving world: the numbers"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 5. What the tournament showed"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

The oracle is an imaginary policy that always picks the current best arm: it sees the true averages, which we do not have. “Current” means “best right now”: in the moving world the best arm changes over time, and the oracle knows each time where it is now. This is the upper bound of the return, unreachable by any real policy.

## What it is for

As a ceiling to compare against: the return of any policy cannot exceed the return of the oracle, and the difference between them is exactly regret (see [Regret](/about/en/students/mai/rl/terms/107-regret/)). The oracle turns “is that a lot or a little” into a concrete number.

## The numbers of the session

Session 3: the true average of the best arm C is 1.3; the oracle gives 1.30 and 100 % of choices, and the closest strategies to it are 1.26 (optimistic) and 1.24 (gradient). Session 4: the oracle — 1.45 with a corridor of [1.29–1.57] (the corridor is the interquartile range, see [IQR (the corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/)) and 100 % best choices. The ceiling in the moving world is higher than in the standing one (1.45 against 1.30): the oracle pulls the maximum of three wandering averages, and the maximum is larger than each of them.

## Example

> Standing world: the oracle is simply “always C”, a return of 1.30 and 100 % of choices. No living policy repeats this number: optimistic — 1.26, UCB — 1.22, because everyone has to spend sprints on probes. The difference from the oracle is the price of not knowing: for the optimistic one it is 1.30 − 1.26 = 0.04 per sprint. In the moving world (σ = 0.05) the ceiling is even higher — 1.45: every step the oracle knows which of the three wandering averages is best right now, and pulls exactly that one.

## A common mistake

Trying to “catch up with the oracle” with a living policy: it sees the true averages, while the agent only has its own estimates. And second: confusing the oracle with “the ideal agent of the course”: the oracle is a notion from bandits.
