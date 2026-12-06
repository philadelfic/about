---
title: "Share of the best"
group: "izmereniya"
order: 20
short: "How often the agent took the best arm: in a standing world — the best at the start, in a moving one — the current one."
confusion: "With counting against “the best at the start”: in a standing world the “best” arm is one forever, and there is no difference; in a moving one it must be determined anew at every step, otherwise the metric counts against a leader that died long ago."
where:
  - title: "Session 4. Three strategies in a moving world: the numbers"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 5. Three metrics of one run"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 6. What the program prints"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
---

## What it is

Share of the best — the share of steps on which the agent took the arm with the largest average at that moment. “The current best” is the arm that is better than all others right now, not the one that was the best at the beginning: in a moving world the averages of the arms crawl (see [Non-stationarity](/about/en/students/mai/rl/terms/86-nestacionarnost/)).

## Why this metric is needed

Return says “how much was earned”, the share of the best — “how correctly we chose”. They diverge: in a moving world one can earn decently and still make mistakes often. The share of the best is counted by the true averages of the arms, not by the rewards: the environment knows which arm is the best now, the agent does not see it.

## How it looks here

Session 3, the standing world: greedy — 0 %, ε-greedy (ε = 0.1) — 76 %, optimistic — 100 %, UCB — 93 %, gradient — 94 %. Session 4, the moving world: greedy — 18 % with the corridor [5–33], ε with α = 0.3 — 76 % [69–81], the oracle — 100 %.

## Example

> At moment t the true averages of the arms are: A — 1.2, B — 1.1, C — 0.4. Over 1000 sprints the agent took A — 700 times, B — 200, C — 100. The share of the best is 700/1000 = 70 %. The world has started moving, and after 100 sprints the average of B rose to 1.3, while A fell to 1.0: now the best is B. The agent keeps pulling A, and the share of the best is counted against B: the very same choices begin to count as misses, although the agent changed nothing. Hence the rule of the term: “the best” is whoever is best right now, as of every step.

## A common mistake

To confuse the share of the best with [Win rate (the share of wins)](/about/en/students/mai/rl/terms/111-win-rate-dolya-pobed/): in a moving world the “best” arm changes with time (in a standing one it is one forever), while win rate is the share of wins in a game against an opponent. And the second one: to expect 100 % from this metric for exploration: ε-greedy has 76 % — and that is normal, exploration costs money.
